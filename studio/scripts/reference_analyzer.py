"""
Reference Video Analysis Engine (Phase 4)
---------------------------------------
Inspects reference videos using FFprobe, PySceneDetect, OpenCV, pyloudnorm,
and faster-whisper to produce structured breakdowns separating measured
OBSERVATIONS from inferred ASSUMPTIONS (never guessing authoring software).

Outputs JSON + Markdown reports under projects/<project>/reference/analysis/
and indexes summaries into studio/data/campaign_tracker.sqlite (reference_analyses).
"""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import cv2
import numpy as np

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from studio_paths import PROJECTS_DIR, REPO_ROOT, project_reference_dir


def to_repo_relative(path_str: str) -> str:
    return os.path.relpath(os.path.abspath(path_str), REPO_ROOT).replace("\\", "/")
from media_engine import get_ffmpeg_cmd, inspect_media
from campaign_manager import (
    get_reference_analysis,
    list_reference_analyses,
    upsert_reference_analysis,
)

VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".webm", ".avi"}

_HAAR_CASCADE = None


def _get_face_cascade() -> Optional[cv2.CascadeClassifier]:
    global _HAAR_CASCADE
    if _HAAR_CASCADE is None:
        cascade_path = os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml")
        if os.path.isfile(cascade_path):
            _HAAR_CASCADE = cv2.CascadeClassifier(cascade_path)
    return _HAAR_CASCADE


def _infer_project_from_path(abs_path: str) -> str:
    rel = Path(abs_path).resolve().relative_to(Path(REPO_ROOT).resolve())
    parts = rel.parts
    if len(parts) >= 2 and parts[0].lower() == "projects":
        return parts[1]
    return "general"


def _compute_sha256(file_path: str) -> str:
    h = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _detect_scenes(video_path: str, duration: float) -> List[Tuple[float, float]]:
    """Detect scene cut boundaries via PySceneDetect ContentDetector."""
    try:
        from scenedetect import ContentDetector, SceneManager, open_video

        video = open_video(video_path)
        manager = SceneManager()
        manager.add_detector(ContentDetector(threshold=27.0))
        manager.detect_scenes(video)
        scene_list = manager.get_scene_list()
        if scene_list:
            return [
                (round(start.seconds, 3), round(end.seconds, 3))
                for start, end in scene_list
            ]
    except Exception:
        pass

    # Fallback: single continuous shot (or 5s segments for very long clips)
    if duration <= 0:
        return [(0.0, 0.0)]
    return [(0.0, round(duration, 3))]


def _dominant_colors_hex(bgr_frame: np.ndarray, k: int = 3) -> List[str]:
    small = cv2.resize(bgr_frame, (96, 96), interpolation=cv2.INTER_AREA)
    rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
    quantized = (rgb.reshape(-1, 3) // 32) * 32 + 16
    colors, counts = np.unique(quantized, axis=0, return_counts=True)
    top_idx = np.argsort(-counts)[:k]
    return [f"#{int(colors[i][0]):02x}{int(colors[i][1]):02x}{int(colors[i][2]):02x}" for i in top_idx]


def _flat_background_ratio(bgr_frame: np.ndarray) -> float:
    """Fraction of pixels matching the single most common quantized color bin."""
    small = cv2.resize(bgr_frame, (96, 96), interpolation=cv2.INTER_AREA)
    quantized = (small.reshape(-1, 3) // 24) * 24
    _, counts = np.unique(quantized, axis=0, return_counts=True)
    if len(counts) == 0:
        return 0.0
    return float(counts.max()) / float(small.shape[0] * small.shape[1])


def _analyze_frame(bgr_frame: np.ndarray) -> Dict[str, Any]:
    gray = cv2.cvtColor(bgr_frame, cv2.COLOR_BGR2GRAY)
    h, w = gray.shape
    brightness = float(np.mean(gray))
    sharpness = float(cv2.Laplacian(gray, cv2.CV_64F).var())
    edges = cv2.Canny(gray, 80, 180)
    edge_density = float(np.count_nonzero(edges)) / float(h * w)

    # Spatial edge distribution for caption/header band heuristics
    upper_band = edges[int(h * 0.06):int(h * 0.24), :]
    center_band = edges[int(h * 0.38):int(h * 0.62), :]
    lower_band = edges[int(h * 0.72):int(h * 0.92), :]
    upper_density = float(np.count_nonzero(upper_band)) / max(1, upper_band.size)
    center_density = float(np.count_nonzero(center_band)) / max(1, center_band.size)
    lower_density = float(np.count_nonzero(lower_band)) / max(1, lower_band.size)

    face_count = 0
    cascade = _get_face_cascade()
    if cascade is not None:
        scaled = cv2.resize(gray, (min(480, w), int(h * min(480, w) / max(1, w))))
        faces = cascade.detectMultiScale(scaled, scaleFactor=1.15, minNeighbors=5, minSize=(24, 24))
        face_count = int(len(faces))

    return {
        "brightness": round(brightness, 2),
        "sharpness": round(sharpness, 2),
        "edge_density": round(edge_density, 4),
        "flat_bg_ratio": round(_flat_background_ratio(bgr_frame), 3),
        "upper_band_edges": round(upper_density, 4),
        "center_band_edges": round(center_density, 4),
        "lower_band_edges": round(lower_density, 4),
        "face_count": face_count,
        "dominant_colors": _dominant_colors_hex(bgr_frame, k=3),
    }


def _inspect_scenes_visually(video_path: str, scenes: List[Tuple[float, float]]) -> List[Dict[str, Any]]:
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise RuntimeError(f"OpenCV failed to open video: {video_path}")

    scene_records: List[Dict[str, Any]] = []
    try:
        for idx, (start_s, end_s) in enumerate(scenes, start=1):
            dur_s = max(0.0, round(end_s - start_s, 3))
            t_start = start_s + min(0.15, dur_s * 0.15)
            t_mid = start_s + dur_s * 0.5
            t_end = max(t_start, end_s - min(0.15, dur_s * 0.15))

            sampled_frames: List[np.ndarray] = []
            for t_sec in (t_start, t_mid, t_end):
                cap.set(cv2.CAP_PROP_POS_MSEC, t_sec * 1000.0)
                ok, frame = cap.read()
                if ok and frame is not None:
                    sampled_frames.append(frame)

            if not sampled_frames:
                continue

            mid_stats = _analyze_frame(sampled_frames[len(sampled_frames) // 2])

            motion_diffs = []
            for i in range(1, len(sampled_frames)):
                g1 = cv2.cvtColor(cv2.resize(sampled_frames[i - 1], (160, 90)), cv2.COLOR_BGR2GRAY)
                g2 = cv2.cvtColor(cv2.resize(sampled_frames[i], (160, 90)), cv2.COLOR_BGR2GRAY)
                motion_diffs.append(float(np.mean(cv2.absdiff(g1, g2))) / 255.0)
            motion_score = round(float(np.mean(motion_diffs)) if motion_diffs else 0.0, 4)

            if mid_stats["flat_bg_ratio"] >= 0.45 and mid_stats["brightness"] < 70:
                bg_style = "dark_canvas_or_ui"
            elif mid_stats["flat_bg_ratio"] >= 0.45 and mid_stats["brightness"] > 185:
                bg_style = "bright_canvas_or_whiteboard"
            elif mid_stats["flat_bg_ratio"] >= 0.45:
                bg_style = "flat_graphic_canvas"
            else:
                bg_style = "photographic_or_gameplay"

            scene_records.append({
                "scene_index": idx,
                "start_seconds": start_s,
                "end_seconds": end_s,
                "duration_seconds": dur_s,
                "brightness": mid_stats["brightness"],
                "sharpness": mid_stats["sharpness"],
                "edge_density": mid_stats["edge_density"],
                "flat_bg_ratio": mid_stats["flat_bg_ratio"],
                "motion_score": motion_score,
                "face_detected": mid_stats["face_count"] > 0,
                "dominant_colors": mid_stats["dominant_colors"],
                "upper_band_edges": mid_stats["upper_band_edges"],
                "center_band_edges": mid_stats["center_band_edges"],
                "lower_band_edges": mid_stats["lower_band_edges"],
                "background_style": bg_style,
            })
    finally:
        cap.release()

    return scene_records


def _analyze_audio_design(video_path: str, has_audio: bool, transcribe: bool) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """Extract WAV via FFmpeg and measure loudness, acoustics, and optional narration."""
    music_and_sfx: Dict[str, Any] = {
        "has_audio_stream": has_audio,
        "integrated_lufs": None,
        "true_peak_dbtp": None,
        "loudness_range_lu": None,
        "rms_dbfs": None,
        "peak_dbfs": None,
        "clipping_detected": False,
        "silence_ratio": None,
        "estimated_bpm": None,
    }
    narration: Dict[str, Any] = {
        "transcribed": False,
        "has_speech": False,
        "language": None,
        "language_probability": None,
        "word_count": 0,
        "words_per_minute": 0.0,
        "segment_count": 0,
        "segments_preview": [],
    }

    if not has_audio:
        return music_and_sfx, narration

    from audio_analyzer import (
        analyze_acoustic_properties,
        load_pcm_samples,
        measure_ebur128_loudness,
    )

    with tempfile.TemporaryDirectory(prefix="ref_aud_") as tmpdir:
        wav_path = os.path.join(tmpdir, "audio.wav")
        cmd = get_ffmpeg_cmd() + [
            "-y", "-v", "error",
            "-i", video_path,
            "-vn", "-acodec", "pcm_s16le", "-ar", "16000", "-ac", "1",
            wav_path,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0 or not os.path.isfile(wav_path):
            return music_and_sfx, narration

        try:
            ebur = measure_ebur128_loudness(wav_path)
            music_and_sfx.update({
                "integrated_lufs": ebur.get("integrated_lufs"),
                "true_peak_dbtp": ebur.get("true_peak_dbtp"),
                "loudness_range_lu": ebur.get("loudness_range_lu"),
            })
        except Exception:
            pass

        try:
            samples, sr = load_pcm_samples(wav_path)
            if len(samples) > 0:
                acoustic = analyze_acoustic_properties(samples, sr)
                music_and_sfx.update({
                    "rms_dbfs": acoustic.get("rms_dbfs"),
                    "peak_dbfs": acoustic.get("peak_dbfs"),
                    "clipping_detected": acoustic.get("clipping_detected", False),
                    "silence_ratio": acoustic.get("silence_ratio"),
                    "estimated_bpm": acoustic.get("estimated_bpm"),
                })
        except Exception:
            pass

        if transcribe:
            try:
                import wave
                from faster_whisper import WhisperModel

                with wave.open(wav_path, "rb") as wf:
                    pcm_bytes = wf.readframes(wf.getnframes())
                audio_16k = np.frombuffer(pcm_bytes, dtype=np.int16).astype(np.float32) / 32768.0

                model = WhisperModel("tiny", device="cpu", compute_type="int8")
                raw_segs, info = model.transcribe(audio_16k, vad_filter=False, beam_size=1)
                segs = [{"start": float(s.start), "end": float(s.end), "text": s.text.strip()} for s in raw_segs]
                full_text = " ".join(s["text"] for s in segs).strip()
                words = [w for w in full_text.split() if w]
                dur_min = max(1e-6, float(getattr(info, "duration", 1.0) or 1.0) / 60.0)
                narration.update({
                    "transcribed": True,
                    "has_speech": len(words) > 0,
                    "language": getattr(info, "language", None),
                    "language_probability": round(float(getattr(info, "language_probability", 0.0) or 0.0), 3),
                    "word_count": len(words),
                    "words_per_minute": round(len(words) / dur_min, 1),
                    "segment_count": len(segs),
                    "segments_preview": [
                        {
                            "start": round(s["start"], 2),
                            "end": round(s["end"], 2),
                            "text": s["text"],
                        }
                        for s in segs[:8]
                    ],
                })
            except Exception as exc:
                narration["transcription_error"] = str(exc)

    return music_and_sfx, narration


def _build_assumptions_and_recommendations(
    media: Dict[str, Any],
    scenes: List[Dict[str, Any]],
    editing_pace: Dict[str, Any],
    music_and_sfx: Dict[str, Any],
    narration: Dict[str, Any],
) -> Dict[str, Any]:
    """Derive clearly labeled assumptions, complexity tier, and Remotion component mapping."""
    n_scenes = max(1, len(scenes))
    avg_flat = float(np.mean([s["flat_bg_ratio"] for s in scenes])) if scenes else 0.0
    avg_motion = float(np.mean([s["motion_score"] for s in scenes])) if scenes else 0.0
    avg_lower = float(np.mean([s["lower_band_edges"] for s in scenes])) if scenes else 0.0
    avg_center = float(np.mean([s["center_band_edges"] for s in scenes])) if scenes else 0.0
    avg_upper = float(np.mean([s["upper_band_edges"] for s in scenes])) if scenes else 0.0
    face_ratio = float(sum(1 for s in scenes if s["face_detected"])) / n_scenes
    avg_brightness = float(np.mean([s["brightness"] for s in scenes])) if scenes else 128.0

    orientation = media.get("orientation", "unknown")
    cuts_pm = editing_pace["cuts_per_minute"]
    dur = float(media.get("duration_seconds") or 0.0)

    # Typography & caption placement heuristic
    if avg_lower >= max(avg_center, avg_upper) and avg_lower > 0.03:
        caption_zone = "lower_third"
    elif avg_center >= max(avg_lower, avg_upper) and avg_center > 0.04:
        caption_zone = "center_overlay"
    elif avg_upper > 0.03:
        caption_zone = "upper_header_banner"
    else:
        caption_zone = "minimal_or_none"

    # Animation style assumption (explicitly never claiming authoring software)
    if avg_flat >= 0.45:
        animation_style = "2d_motion_graphics_or_technical_diagrams"
        vfx_notes = [
            "High flat-color canvas ratio indicates vector/UI/diagram layers rather than raw camera footage.",
            "Original authoring tool cannot be verified from visual frames alone.",
        ]
    elif face_ratio >= 0.4:
        animation_style = "presenter_or_character_led_with_overlays"
        vfx_notes = [
            "Frequent face/subject presence suggests presenter, AI avatar, or talking-head framing with text overlays.",
            "Original authoring tool cannot be verified from visual frames alone.",
        ]
    else:
        animation_style = "screen_capture_or_gameplay_with_cuts"
        vfx_notes = [
            "Continuous textured imagery indicates screen recording, gameplay, or real-world b-roll with edit cuts.",
            "Original authoring tool cannot be verified from visual frames alone.",
        ]

    # Complexity scoring
    score = 0
    drivers: List[str] = []
    if cuts_pm >= 18:
        score += 2
        drivers.append(f"Fast editing pace ({cuts_pm:.1f} cuts/min)")
    elif cuts_pm >= 8:
        score += 1
        drivers.append(f"Moderate editing pace ({cuts_pm:.1f} cuts/min)")
    if len(scenes) >= 10:
        score += 2
        drivers.append(f"High scene count ({len(scenes)} scenes)")
    elif len(scenes) >= 4:
        score += 1
        drivers.append(f"Multi-scene structure ({len(scenes)} scenes)")
    if avg_flat >= 0.45:
        score += 2
        drivers.append("Custom 2D diagram/motion-graphics visual density")
    if narration.get("has_speech") or (music_and_sfx.get("has_audio_stream") and dur >= 20):
        score += 1
        drivers.append("Audio/narration synchronization required")
    if dur >= 45:
        score += 1
        drivers.append(f"Extended duration ({dur:.1f}s)")

    if score >= 5:
        complexity = "HIGH"
    elif score >= 3:
        complexity = "MEDIUM"
    else:
        complexity = "LOW"

    # Map directly to existing studio/remotion/src components
    recommended_components: List[Dict[str, str]] = []
    if narration.get("has_speech") or caption_zone in ("lower_third", "center_overlay"):
        recommended_components.append({
            "component": "SyncedCaptions",
            "path": "studio/remotion/src/shared/SyncedCaptions.tsx",
            "reason": "Word/phrase-level synchronized captions aligned to ElevenLabs or WhisperX timings.",
        })
    if avg_flat >= 0.45:
        recommended_components.extend([
            {
                "component": "TutorialHeader",
                "path": "studio/remotion/src/tutorial/components/TutorialHeader.tsx",
                "reason": "Structured top header bar for diagram/tutorial scenes.",
            },
            {
                "component": "ChapterNavBar",
                "path": "studio/remotion/src/tutorial/components/ChapterNavBar.tsx",
                "reason": "Multi-chapter progress indicator for structured explainer pacing.",
            },
            {
                "component": "ConnectingLine & TravelingDataPacket",
                "path": "studio/remotion/src/tutorial/components/ConnectingLine.tsx",
                "reason": "Animated flow arrows and packets for architectural/diagram transitions.",
            },
        ])
    if orientation == "portrait":
        recommended_components.extend([
            {
                "component": "HookBanner",
                "path": "studio/remotion/src/components/HookBanner.tsx",
                "reason": "High-contrast top hook banner for 9:16 vertical retention.",
            },
            {
                "component": "OutroCard",
                "path": "studio/remotion/src/components/OutroCard.tsx",
                "reason": "Branded vertical CTA/outro card.",
            },
        ])
    if face_ratio >= 0.3 and orientation == "portrait":
        recommended_components.append({
            "component": "SanaVideoLayer & SanaSubtitles",
            "path": "studio/remotion/src/sana/SanaVideoLayer.tsx",
            "reason": "Presenter/character video framing with styled vertical subtitles.",
        })
    if not recommended_components:
        recommended_components.append({
            "component": "TutorialSubtitles & OutroCard",
            "path": "studio/remotion/src/tutorial/components/TutorialSubtitles.tsx",
            "reason": "Baseline captioning and closing CTA structure.",
        })

    return {
        "typography_and_caption_style": {
            "observed_edge_bands": {
                "upper": round(avg_upper, 4),
                "center": round(avg_center, 4),
                "lower": round(avg_lower, 4),
            },
            "assumed_caption_zone": caption_zone,
            "assumed_theme_polarity": "dark" if avg_brightness < 100 else "light",
        },
        "animation_and_vfx": {
            "observed_flat_canvas_ratio": round(avg_flat, 3),
            "observed_avg_motion_score": round(avg_motion, 4),
            "assumed_style": animation_style,
            "notes": vfx_notes,
        },
        "camera_and_composition": {
            "observed_aspect_ratio": media.get("aspect_ratio"),
            "observed_orientation": orientation,
            "observed_face_presence_ratio": round(face_ratio, 3),
            "assumed_framing": "talking_head_or_avatar" if face_ratio >= 0.4 else "full_canvas_graphic_or_capture",
        },
        "estimated_production_complexity": {
            "tier": complexity,
            "score": score,
            "drivers": drivers,
        },
        "recommended_remotion_components": recommended_components,
    }


def _render_markdown_report(report: Dict[str, Any]) -> str:
    obs = report["observations"]
    asm = report["assumptions"]
    media = obs["media"]
    pace = obs["editing_pace"]
    aud = obs["music_and_sound_design"]
    nar = obs["narration_structure"]

    lines = [
        f"# Reference Video Analysis — `{obs['filename']}`",
        "",
        f"- **Ref ID:** `{report['ref_id']}`",
        f"- **Project:** `{report['project']}`",
        f"- **Source Path:** `{obs['file_path']}`",
        f"- **Analyzed At:** {report['analyzed_at']}",
        "",
        "## Observed Metrics (Measured Directly from Media)",
        "",
        f"- **Resolution / Aspect Ratio:** {media['resolution']} ({media['aspect_ratio']}, {media['orientation']})",
        f"- **Duration / FPS:** {media['duration_seconds']:.2f}s @ {media['fps']:.2f} fps",
        f"- **Codecs:** video=`{media['video_codec']}`, audio=`{media['audio_codec']}`",
        f"- **Editing Pace:** {pace['scene_count']} scenes, {pace['cut_count']} cuts, **{pace['cuts_per_minute']:.1f} cuts/min** (`{pace['pace_tier']}`), avg scene {pace['avg_scene_duration_sec']:.2f}s",
        f"- **Audio / Sound Design:** LUFS=`{aud['integrated_lufs']}`, True Peak=`{aud['true_peak_dbtp']}`, Silence Ratio=`{aud['silence_ratio']}`, Est. BPM=`{aud['estimated_bpm']}`",
        f"- **Narration Structure:** transcribed=`{nar['transcribed']}`, language=`{nar['language']}`, words=`{nar['word_count']}`, WPM=`{nar['words_per_minute']}`",
        "",
        "### Scene-by-Scene Breakdown",
        "",
        "| # | Start (s) | End (s) | Dur (s) | Brightness | Motion | Flat BG | Face | Background Style |",
        "|---:|---:|---:|---:|---:|---:|---:|---|---|",
    ]
    for sc in obs["scenes"]:
        lines.append(
            f"| {sc['scene_index']} | {sc['start_seconds']:.2f} | {sc['end_seconds']:.2f} | "
            f"{sc['duration_seconds']:.2f} | {sc['brightness']:.1f} | {sc['motion_score']:.3f} | "
            f"{sc['flat_bg_ratio']:.2f} | {'Yes' if sc['face_detected'] else 'No'} | {sc['background_style']} |"
        )

    lines.extend([
        "",
        "## Inferred Assumptions (Not Verified Authoring Metadata)",
        "",
        "> **Evidence Boundary:** Observations above are measured from pixels, frames, and audio streams. "
        "Items below are structural assumptions; original production software cannot be determined from visual evidence alone.",
        "",
        f"- **Assumed Animation Approach:** `{asm['animation_and_vfx']['assumed_style']}`",
        f"- **Assumed Caption / Typography Zone:** `{asm['typography_and_caption_style']['assumed_caption_zone']}` (theme: `{asm['typography_and_caption_style']['assumed_theme_polarity']}`)",
        f"- **Assumed Camera / Framing:** `{asm['camera_and_composition']['assumed_framing']}`",
        f"- **Estimated Production Complexity:** **{asm['estimated_production_complexity']['tier']}** (score={asm['estimated_production_complexity']['score']})",
    ])
    for drv in asm["estimated_production_complexity"]["drivers"]:
        lines.append(f"  - {drv}")

    lines.extend(["", "### Recommended Reusable Remotion Components", ""])
    for rec in asm["recommended_remotion_components"]:
        lines.append(f"- **`{rec['component']}`** (`{rec['path']}`) — {rec['reason']}")

    return "\n".join(lines) + "\n"


def analyze_reference_video(
    video_path: str,
    project: Optional[str] = None,
    transcribe: bool = True,
    force: bool = False,
) -> Dict[str, Any]:
    abs_path = os.path.abspath(video_path)
    if not os.path.isfile(abs_path):
        raise FileNotFoundError(f"Reference video not found: {abs_path}")

    rel_path = to_repo_relative(abs_path)
    proj = project or _infer_project_from_path(abs_path)
    sha256 = _compute_sha256(abs_path)

    existing = get_reference_analysis(rel_path)
    if existing and not force and existing.get("sha256") == sha256:
        json_path = os.path.join(REPO_ROOT, existing["report_json_path"]) if existing.get("report_json_path") else ""
        if json_path and os.path.isfile(json_path):
            with open(json_path, "r", encoding="utf-8") as f:
                return json.load(f)

    media = inspect_media(abs_path)
    w = int(media.get("width") or 0)
    h = int(media.get("height") or 0)
    has_audio = bool(media.get("audio_codec"))
    if w > 0 and h > 0:
        from math import gcd
        g = gcd(w, h)
        aspect_ratio = f"{w // g}:{h // g}"
        orientation = "portrait" if h > w else ("landscape" if w > h else "square")
    else:
        aspect_ratio = "unknown"
        orientation = "unknown"
    media["has_audio"] = has_audio
    media["aspect_ratio"] = aspect_ratio
    media["orientation"] = orientation

    duration = float(media.get("duration_seconds") or 0.0)
    raw_scenes = _detect_scenes(abs_path, duration)
    scenes = _inspect_scenes_visually(abs_path, raw_scenes)

    cut_count = max(0, len(raw_scenes) - 1)
    cuts_pm = round((cut_count / (duration / 60.0)) if duration > 0 else 0.0, 2)
    durs = [s["duration_seconds"] for s in scenes] or [duration]
    avg_dur = float(np.mean(durs))
    if cuts_pm >= 20.0 or avg_dur <= 3.0:
        pace_tier = "fast"
    elif cuts_pm >= 8.0:
        pace_tier = "moderate"
    else:
        pace_tier = "deliberate"

    editing_pace = {
        "scene_count": len(scenes),
        "cut_count": cut_count,
        "cuts_per_minute": cuts_pm,
        "avg_scene_duration_sec": round(avg_dur, 3),
        "min_scene_duration_sec": round(float(min(durs)), 3),
        "max_scene_duration_sec": round(float(max(durs)), 3),
        "pace_tier": pace_tier,
    }

    music_and_sfx, narration = _analyze_audio_design(
        abs_path, has_audio=has_audio, transcribe=transcribe
    )
    assumptions = _build_assumptions_and_recommendations(
        media=media,
        scenes=scenes,
        editing_pace=editing_pace,
        music_and_sfx=music_and_sfx,
        narration=narration,
    )

    ref_id = f"REF_{sha256[:12].upper()}"
    analysis_dir = os.path.join(project_reference_dir(proj), "analysis")
    os.makedirs(analysis_dir, exist_ok=True)
    stem = Path(abs_path).stem
    report_json_abs = os.path.join(analysis_dir, f"{stem}_analysis.json")
    report_md_abs = os.path.join(analysis_dir, f"{stem}_analysis.md")
    analyzed_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report: Dict[str, Any] = {
        "ref_id": ref_id,
        "project": proj,
        "analyzed_at": analyzed_at,
        "observations": {
            "filename": os.path.basename(abs_path),
            "file_path": rel_path,
            "sha256": sha256,
            "media": {
                "duration_seconds": round(duration, 3),
                "width": media.get("width"),
                "height": media.get("height"),
                "resolution": f"{media.get('width', 0)}x{media.get('height', 0)}",
                "aspect_ratio": media.get("aspect_ratio"),
                "orientation": media.get("orientation"),
                "fps": media.get("fps"),
                "video_codec": media.get("video_codec"),
                "audio_codec": media.get("audio_codec"),
                "has_audio": media.get("has_audio"),
            },
            "editing_pace": editing_pace,
            "scenes": scenes,
            "narration_structure": narration,
            "music_and_sound_design": music_and_sfx,
        },
        "assumptions": assumptions,
        "report_json_path": to_repo_relative(report_json_abs),
        "report_md_path": to_repo_relative(report_md_abs),
    }

    with open(report_json_abs, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    with open(report_md_abs, "w", encoding="utf-8") as f:
        f.write(_render_markdown_report(report))

    upsert_reference_analysis({
        "ref_id": ref_id,
        "project": proj,
        "file_path": rel_path,
        "sha256": sha256,
        "duration_seconds": round(duration, 3),
        "resolution": report["observations"]["media"]["resolution"],
        "fps": media.get("fps"),
        "scene_count": len(scenes),
        "cuts_per_minute": cuts_pm,
        "complexity": assumptions["estimated_production_complexity"]["tier"],
        "report_json_path": report["report_json_path"],
        "report_md_path": report["report_md_path"],
        "analyzed_at": analyzed_at,
    })

    return report


def scan_reference_videos(
    project: Optional[str] = None,
    transcribe: bool = True,
    force: bool = False,
) -> Dict[str, Any]:
    targets: List[Path] = []
    if not os.path.isdir(PROJECTS_DIR):
        return {"analyzed": 0, "errors": [], "results": []}

    for proj_entry in sorted(Path(PROJECTS_DIR).iterdir()):
        if not proj_entry.is_dir():
            continue
        if project and proj_entry.name.lower() != project.lower():
            continue
        ref_dir = proj_entry / "reference"
        if not ref_dir.is_dir():
            continue
        for f in sorted(ref_dir.iterdir()):
            if f.is_file() and f.suffix.lower() in VIDEO_EXTS:
                targets.append(f)

    results = []
    errors = []
    for video_file in targets:
        try:
            rep = analyze_reference_video(str(video_file), project=video_file.parent.parent.name, transcribe=transcribe, force=force)
            results.append({
                "ref_id": rep["ref_id"],
                "project": rep["project"],
                "file_path": rep["observations"]["file_path"],
                "scenes": rep["observations"]["editing_pace"]["scene_count"],
                "cuts_per_minute": rep["observations"]["editing_pace"]["cuts_per_minute"],
                "complexity": rep["assumptions"]["estimated_production_complexity"]["tier"],
                "report_md_path": rep["report_md_path"],
            })
        except Exception as exc:
            errors.append({"file_path": str(video_file), "error": str(exc)})

    return {"analyzed": len(results), "errors": errors, "results": results}


def main():
    parser = argparse.ArgumentParser(description="Studio Reference Video Analyzer (Phase 4)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_an = sub.add_parser("analyze", help="Analyze a single reference video")
    p_an.add_argument("video", help="Path to reference video file")
    p_an.add_argument("--project", help="Project slug override")
    p_an.add_argument("--no-transcribe", action="store_true", help="Skip faster-whisper transcription")
    p_an.add_argument("--force", action="store_true", help="Re-analyze even if unchanged in SQLite")

    p_sc = sub.add_parser("scan", help="Scan projects/*/reference/ for reference videos")
    p_sc.add_argument("--project", help="Filter to a specific project slug")
    p_sc.add_argument("--no-transcribe", action="store_true", help="Skip faster-whisper transcription")
    p_sc.add_argument("--force", action="store_true", help="Re-analyze all videos")

    p_ls = sub.add_parser("list", help="List indexed reference analyses from SQLite")
    p_ls.add_argument("--project", help="Filter by project slug")

    args = parser.parse_args()
    if args.cmd == "analyze":
        rep = analyze_reference_video(
            args.video,
            project=args.project,
            transcribe=not args.no_transcribe,
            force=args.force,
        )
        print(json.dumps({
            "ref_id": rep["ref_id"],
            "project": rep["project"],
            "resolution": rep["observations"]["media"]["resolution"],
            "duration_seconds": rep["observations"]["media"]["duration_seconds"],
            "editing_pace": rep["observations"]["editing_pace"],
            "complexity": rep["assumptions"]["estimated_production_complexity"],
            "report_json_path": rep["report_json_path"],
            "report_md_path": rep["report_md_path"],
        }, indent=2))
    elif args.cmd == "scan":
        out = scan_reference_videos(
            project=args.project,
            transcribe=not args.no_transcribe,
            force=args.force,
        )
        print(json.dumps(out, indent=2))
    elif args.cmd == "list":
        print(json.dumps(list_reference_analyses(project=args.project), indent=2))


if __name__ == "__main__":
    main()
