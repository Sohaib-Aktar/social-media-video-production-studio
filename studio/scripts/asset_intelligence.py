"""
asset_intelligence.py — Visual, Acoustic & Speech Asset Intelligence Engine.

Indexes raw project assets (`projects/*/raw_input/`) into the unified SQLite
database (`studio/data/campaign_tracker.sqlite`) using:
  - FFprobe (`media_engine.inspect_media`) for technical streams & dimensions
  - PySceneDetect (`ContentDetector`) for scene boundaries
  - OpenCV (`cv2`) for frame brightness, sharpness, dominant colors, and face cues
  - pyloudnorm (`pyloudnorm.Meter`) for integrated LUFS loudness
  - `voice_sync_engine` (optional `--transcribe`) for speech & language detection
"""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import wave
from typing import Any, Dict, List, Optional, Tuple

import cv2
import numpy as np

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import campaign_manager
from media_engine import get_ffmpeg_cmd, inspect_media
from studio_paths import DATA_DIR, PROJECTS_DIR, REPO_ROOT

VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".avi", ".webm"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
AUDIO_EXTS = {".wav", ".mp3", ".m4a", ".aac", ".ogg", ".flac"}


def _sha256_file(path: str, chunk_size: int = 65536) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(chunk_size), b""):
            h.update(block)
    return h.hexdigest()


def _aspect_and_orientation(w: int, h: int) -> Tuple[str, str]:
    if w <= 0 or h <= 0:
        return "unknown", "unknown"
    ratio = w / float(h)
    if abs(ratio - 9 / 16) < 0.06:
        return "9:16", "vertical"
    if abs(ratio - 16 / 9) < 0.06:
        return "16:9", "horizontal"
    if abs(ratio - 1.0) < 0.06:
        return "1:1", "square"
    if abs(ratio - 4 / 5) < 0.06:
        return "4:5", "vertical"
    return f"{w}:{h}", ("vertical" if h > w else "horizontal")


def _analyze_cv_frame(frame_bgr: np.ndarray) -> Dict[str, Any]:
    """Compute brightness, Laplacian sharpness, dominant hex color, and face count on a BGR frame."""
    if frame_bgr is None or frame_bgr.size == 0:
        return {"brightness": 0.0, "sharpness": 0.0, "dominant_colors": "#000000", "faces": 0}

    gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
    brightness = float(np.mean(gray))
    sharpness = float(cv2.Laplacian(gray, cv2.CV_64F).var())

    small = cv2.resize(frame_bgr, (32, 32), interpolation=cv2.INTER_AREA)
    mean_bgr = np.mean(small.reshape(-1, 3), axis=0)
    b, g, r = int(mean_bgr[0]), int(mean_bgr[1]), int(mean_bgr[2])
    dom_hex = f"#{r:02X}{g:02X}{b:02X}"

    faces = 0
    try:
        cascade_path = os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml")
        if os.path.exists(cascade_path):
            face_cascade = cv2.CascadeClassifier(cascade_path)
            detected = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5, minSize=(40, 40))
            faces = len(detected) if detected is not None else 0
    except Exception:
        faces = 0

    return {
        "brightness": round(brightness, 2),
        "sharpness": round(sharpness, 2),
        "dominant_colors": dom_hex,
        "faces": faces,
    }


def _describe_visual_metrics(brightness: float, sharpness: float, faces: int, orientation: str) -> str:
    tone = "dark" if brightness < 65 else ("bright" if brightness > 175 else "balanced")
    clarity = "soft" if sharpness < 40 else ("crisp" if sharpness > 200 else "moderate_detail")
    subject = f"{faces}_face_detected" if faces > 0 else "no_face_detected"
    return f"{orientation}, {tone}_lighting (luma={brightness:.0f}), {clarity}, {subject}"


def _detect_video_scenes_and_frames(video_path: str, duration: float) -> Tuple[List[Dict[str, Any]], str, str]:
    """Use PySceneDetect + OpenCV to extract scene boundaries and frame-level visual metrics."""
    scenes_raw: List[Tuple[float, float]] = []
    try:
        from scenedetect import ContentDetector, SceneManager, open_video

        video = open_video(video_path)
        sm = SceneManager()
        sm.add_detector(ContentDetector(threshold=27.0))
        sm.detect_scenes(video, show_progress=False)
        scene_list = sm.get_scene_list()
        for start_tc, end_tc in scene_list:
            scenes_raw.append((float(start_tc.seconds), float(end_tc.seconds)))
    except Exception:
        scenes_raw = []

    if not scenes_raw:
        scenes_raw = [(0.0, max(0.0, duration))]

    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)

    scene_records: List[Dict[str, Any]] = []
    face_hits = 0
    brightness_vals: List[float] = []

    for idx, (st, en) in enumerate(scenes_raw):
        mid_sec = (st + en) / 2.0
        target_frame = max(0, min(max(0, total_frames - 1), int(round(mid_sec * fps)))) if total_frames > 0 else 0
        cap.set(cv2.CAP_PROP_POS_FRAMES, target_frame)
        ok, frame = cap.read()
        metrics = _analyze_cv_frame(frame) if ok else {"brightness": 0.0, "sharpness": 0.0, "dominant_colors": "#000000", "faces": 0}
        face_hits = max(face_hits, int(metrics["faces"]))
        brightness_vals.append(float(metrics["brightness"]))
        desc = f"Scene {idx + 1} ({st:.2f}s-{en:.2f}s): luma={metrics['brightness']:.0f}, sharp={metrics['sharpness']:.0f}, color={metrics['dominant_colors']}, faces={metrics['faces']}"
        scene_records.append(
            {
                "scene_index": idx,
                "start_seconds": round(st, 3),
                "end_seconds": round(en, 3),
                "duration_seconds": round(max(0.0, en - st), 3),
                "brightness": metrics["brightness"],
                "sharpness": metrics["sharpness"],
                "dominant_colors": metrics["dominant_colors"],
                "description": desc,
            }
        )

    cap.release()
    avg_luma = sum(brightness_vals) / len(brightness_vals) if brightness_vals else 0.0
    subject_info = "human_subject_detected" if face_hits > 0 else "screen_or_graphic_or_object"
    summary = f"{len(scene_records)} scene(s), avg_luma={avg_luma:.1f}, {subject_info}"
    return scene_records, summary, subject_info


def _measure_lufs_pyloudnorm(media_path: str) -> Optional[float]:
    """Measure integrated EBU R128 LUFS using FFmpeg -> WAV + pyloudnorm."""
    try:
        import pyloudnorm as pyln

        ffmpeg = get_ffmpeg_cmd()
        with tempfile.TemporaryDirectory(prefix="lufs_") as tmp:
            wav_path = os.path.join(tmp, "audio_48k.wav")
            cmd = ffmpeg + ["-y", "-v", "error", "-t", "60", "-i", media_path, "-vn", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", wav_path]
            res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
            if res.returncode != 0 or not os.path.exists(wav_path):
                return None
            with wave.open(wav_path, "rb") as wf:
                sr = wf.getframerate()
                ch = wf.getnchannels()
                raw = wf.readframes(wf.getnframes())
            if not raw:
                return None
            samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
            if ch > 1:
                samples = samples.reshape(-1, ch)
            if len(samples) < sr * 0.5:
                return None
            meter = pyln.Meter(sr)
            loudness = float(meter.integrated_loudness(samples))
            if np.isfinite(loudness):
                return round(loudness, 2)
    except Exception:
        return None
    return None


def _load_known_licensing() -> Dict[str, str]:
    lic_map: Dict[str, str] = {}
    insp_path = os.path.join(DATA_DIR, "real_audio_inspection.json")
    if os.path.exists(insp_path):
        try:
            with open(insp_path, "r", encoding="utf-8") as fh:
                for item in json.load(fh):
                    fn = item.get("filename")
                    status = item.get("provenance", {}).get("license_status")
                    if fn and status:
                        lic_map[fn] = status
        except Exception:
            pass
    return lic_map


def _infer_licensing(filename: str, category: str, known_map: Dict[str, str]) -> str:
    if filename in known_map:
        return known_map[filename]
    fn = filename.lower()
    if "no-copyright" in fn or "no_copyright" in fn:
        return "NEEDS_REVIEW"
    if fn.startswith(("bgm_", "sfx_", "vo_")) or category in ("gameplay", "voiceovers", "sound-effects", "logos", "screenshots"):
        return "STUDIO_OWNED"
    return "UNVERIFIED"


def analyze_and_index_asset(
    file_path: str,
    project: str,
    category: str = "raw_input",
    campaign: Optional[str] = None,
    transcribe_speech: bool = False,
    force: bool = False,
    known_licensing: Optional[Dict[str, str]] = None,
) -> Dict[str, Any]:
    """Analyze a single media asset and persist searchable metadata in SQLite."""
    abs_path = os.path.abspath(file_path)
    rel_path = os.path.relpath(abs_path, REPO_ROOT).replace("\\", "/")
    filename = os.path.basename(abs_path)
    ext = os.path.splitext(filename)[1].lower()
    sha = _sha256_file(abs_path)
    short = sha[:8].upper()

    existing = campaign_manager.get_asset_by_path(rel_path)
    if existing and existing.get("sha256") == sha and not force:
        return {"status": "cached", "asset_id": existing["asset_id"], "file_path": rel_path}

    lic_map = known_licensing if known_licensing is not None else _load_known_licensing()
    licensing = _infer_licensing(filename, category, lic_map)

    if ext in VIDEO_EXTS:
        asset_type = "video"
        prefix = "VID"
    elif ext in IMAGE_EXTS:
        asset_type = "image"
        prefix = "IMG"
    elif ext in AUDIO_EXTS:
        asset_type = "audio"
        prefix = "AUDIO"
    else:
        return {"status": "skipped", "file_path": rel_path}

    asset_id = f"{prefix}_{short}"
    same_hash_existing = campaign_manager.get_asset_by_sha256(sha)
    duplicate_of = None
    if same_hash_existing and same_hash_existing.get("file_path") != rel_path:
        path_tag = hashlib.sha256(rel_path.encode("utf-8")).hexdigest()[:4].upper()
        asset_id = f"{prefix}_{short}_{path_tag}"
        duplicate_of = same_hash_existing.get("asset_id")
    info = inspect_media(abs_path)
    w = int(info.get("width") or 0)
    h = int(info.get("height") or 0)
    aspect, orient = _aspect_and_orientation(w, h)
    dur = float(info.get("duration_seconds") or 0.0)
    fps = float(info.get("fps") or 0.0)
    has_audio = bool(info.get("has_audio"))

    scenes: List[Dict[str, Any]] = []
    scene_summary = ""
    subject_info = None
    lufs: Optional[float] = None
    detected_speech: Optional[str] = None
    language: Optional[str] = None

    if asset_type == "video":
        scenes, scene_summary, subject_info = _detect_video_scenes_and_frames(abs_path, dur)
        if has_audio:
            lufs = _measure_lufs_pyloudnorm(abs_path)
    elif asset_type == "image":
        img = cv2.imread(abs_path)
        metrics = _analyze_cv_frame(img)
        subject_info = "human_subject_detected" if metrics["faces"] > 0 else "static_graphic_or_photo"
        scene_summary = _describe_visual_metrics(metrics["brightness"], metrics["sharpness"], metrics["faces"], orient)
        scenes = [
            {
                "scene_index": 0,
                "start_seconds": 0.0,
                "end_seconds": 0.0,
                "duration_seconds": 0.0,
                "brightness": metrics["brightness"],
                "sharpness": metrics["sharpness"],
                "dominant_colors": metrics["dominant_colors"],
                "description": scene_summary,
            }
        ]
    elif asset_type == "audio":
        has_audio = True
        lufs = _measure_lufs_pyloudnorm(abs_path)
        scene_summary = f"audio_track ({dur:.1f}s, lufs={lufs})"
        subject_info = "music_or_sfx" if category in ("music", "sound-effects") else "speech_or_audio"

    if transcribe_speech and has_audio and category not in ("music", "sound-effects"):
        try:
            from voice_sync_engine import transcribe_and_align

            with tempfile.TemporaryDirectory(prefix="ai_asr_") as asr_tmp:
                asr_res = transcribe_and_align(
                    media_path=abs_path,
                    output_dir=asr_tmp,
                    language=None,
                    model_size="base",
                    max_seconds=30.0,
                    provider="faster-whisper",
                )
                detected_speech = asr_res["manifest"].get("original_text") or None
                language = asr_res["manifest"].get("language") or None
        except Exception:
            pass

    record = {
        "asset_id": asset_id,
        "sha256": sha,
        "filename": filename,
        "file_path": rel_path,
        "asset_type": asset_type,
        "project": project,
        "campaign": campaign,
        "category": category,
        "duration_seconds": round(dur, 3),
        "width": w,
        "height": h,
        "aspect_ratio": aspect,
        "orientation": orient,
        "fps": round(fps, 2),
        "has_audio": has_audio,
        "audio_codec": info.get("audio_codec"),
        "sample_rate": int(info.get("audio_sample_rate") or 0),
        "channels": int(info.get("audio_channels") or 0),
        "lufs": lufs,
        "detected_speech": detected_speech,
        "language": language,
        "subject_info": subject_info,
        "scene_summary": scene_summary,
        "licensing_status": licensing,
        "metadata_json": json.dumps({
            "file_size_bytes": info.get("file_size_bytes"),
            "video_codec": info.get("video_codec"),
            "duplicate_of": duplicate_of,
        }),
    }
    campaign_manager.upsert_asset(record)
    if scenes:
        campaign_manager.replace_asset_scenes(asset_id, scenes)

    return {"status": "indexed", "asset_id": asset_id, "file_path": rel_path, "scenes": len(scenes)}


def scan_projects(
    project_filter: Optional[str] = None,
    transcribe_speech: bool = False,
    force: bool = False,
) -> Dict[str, Any]:
    """Scan `projects/*/raw_input/` (and `reference/` optional) into SQLite without copying files."""
    campaign_manager.init_db()
    known_lic = _load_known_licensing()
    summary = {"indexed": 0, "cached": 0, "skipped": 0, "errors": [], "projects": []}

    if not os.path.exists(PROJECTS_DIR):
        return summary

    for proj in sorted(os.listdir(PROJECTS_DIR)):
        proj_path = os.path.join(PROJECTS_DIR, proj)
        if not os.path.isdir(proj_path) or proj == "_template":
            continue
        if project_filter and proj.lower() != project_filter.lower():
            continue

        raw_root = os.path.join(proj_path, "raw_input")
        if not os.path.exists(raw_root):
            continue

        summary["projects"].append(proj)
        for root, _, files in os.walk(raw_root):
            for fname in sorted(files):
                fpath = os.path.join(root, fname)
                rel_to_raw = os.path.relpath(root, raw_root).replace("\\", "/")
                category = "raw_input" if rel_to_raw == "." else rel_to_raw.split("/")[0]
                try:
                    res = analyze_and_index_asset(
                        file_path=fpath,
                        project=proj,
                        category=category,
                        transcribe_speech=transcribe_speech,
                        force=force,
                        known_licensing=known_lic,
                    )
                    summary[res["status"]] = summary.get(res["status"], 0) + 1
                except Exception as exc:
                    summary["errors"].append({"file": fpath, "error": str(exc)})

    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Studio Asset Intelligence (SQLite + OpenCV + PySceneDetect)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_scan = sub.add_parser("scan", help="Index raw_input assets across projects into SQLite")
    p_scan.add_argument("--project", default=None, help="Filter to a single project slug")
    p_scan.add_argument("--transcribe", action="store_true", help="Run faster-whisper speech detection on speech assets")
    p_scan.add_argument("--force", action="store_true", help="Re-analyze even if SHA-256 unchanged")

    p_search = sub.add_parser("search", help="Search indexed assets in SQLite")
    p_search.add_argument("--query", default=None, help="Search term")
    p_search.add_argument("--project", default=None, help="Filter by project")
    p_search.add_argument("--type", default=None, choices=["video", "image", "audio"], help="Filter by asset type")
    p_search.add_argument("--lang", default=None, help="Filter by language")

    sub.add_parser("summary", help="Print counts of indexed assets by project & type")

    args = parser.parse_args()
    if args.command == "scan":
        res = scan_projects(project_filter=args.project, transcribe_speech=args.transcribe, force=args.force)
        print(json.dumps(res, indent=2))
    elif args.command == "search":
        rows = campaign_manager.search_assets(
            query=args.query,
            project=args.project,
            asset_type=args.type,
            language=args.lang,
        )
        print(json.dumps({"count": len(rows), "assets": rows}, indent=2, ensure_ascii=False))
    elif args.command == "summary":
        rows = campaign_manager.search_assets()
        counts: Dict[str, Dict[str, int]] = {}
        for r in rows:
            p = r["project"]
            t = r["asset_type"]
            counts.setdefault(p, {})
            counts[p][t] = counts[p].get(t, 0) + 1
        print(json.dumps({"total_assets": len(rows), "by_project": counts}, indent=2))


if __name__ == "__main__":
    main()
