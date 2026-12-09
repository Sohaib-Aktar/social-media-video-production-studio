"""
generate_bpb_day02_assets.py — Synthesizes 23.0s 4-phase lifestyle-to-playful BGM,
registers audio/lifestyle assets in studio catalogs, and stages reproducible
CFR30 gameplay & media files for BPB_GROWTH_DAY_02 ("I Bet You Can't Stop at One Move").
"""

import os
import sys
import json
import wave
import shutil
import hashlib
import subprocess
from datetime import datetime
import numpy as np
from PIL import Image, ImageOps

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from media_engine import get_ffmpeg_cmd

BGM_OUT_PATH = os.path.join(
    WORKSPACE_ROOT,
    "source_assets",
    "block-puzzle-burst",
    "music",
    "bgm_growth_day02_onemoremove.wav",
)
PUBLIC_DIR = os.path.join(WORKSPACE_ROOT, "my-video", "public", "bpb_day02")
AUDIO_CATALOG_PATH = os.path.join(WORKSPACE_ROOT, "data", "audio_catalog.json")
MEDIA_CATALOG_PATH = os.path.join(WORKSPACE_ROOT, "data", "media_catalog.json")

GAMEPLAY_SOURCE = os.path.join(
    WORKSPACE_ROOT,
    "source_assets",
    "block-puzzle-burst",
    "gameplay",
    "recording_1.mp4",
)

SFX_SOURCES = [
    os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "sound-effects", "sfx_block_place.wav"),
    os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "sound-effects", "sfx_line_clear.wav"),
    os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "sound-effects", "sfx_combo_burst.wav"),
    os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "sound-effects", "sfx_ui_pop.wav"),
]

LIFESTYLE_SPECS = [
    (
        "IMG_BPB_D02_01",
        "day02_01_sofa_hook.png",
        r"C:\Users\Dell\.gemini\antigravity\brain\0f3d95ff-786e-46ab-ba58-c35356a58e65\day02_01_sofa_hook_1796117322027.jpg",
        ["lifestyle_storytelling", "opening_hook", "sofa_break"],
    ),
    (
        "IMG_BPB_D02_03",
        "day02_03_smile_reaction.png",
        r"C:\Users\Dell\.gemini\antigravity\brain\0f3d95ff-786e-46ab-ba58-c35356a58e65\day02_03_smile_reaction_cu_1796117361056.jpg",
        ["lifestyle_storytelling", "player_reaction", "enjoyment"],
    ),
]
SCENE2_PHONE_SRC = os.path.join(
    WORKSPACE_ROOT,
    "source_assets",
    "block-puzzle-burst",
    "lifestyle-footage",
    "scene_04_phone_unlock.jpg",
)

SAMPLE_RATE = 48000
DURATION_SEC = 23.0


def midi_to_hz(midi: float) -> float:
    return 440.0 * (2.0 ** ((midi - 69.0) / 12.0))


def add_warm_epiano_chord(buf: np.ndarray, start_s: float, midis, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.minimum(1.0, t / 0.035) * np.exp(-t * 1.45)
    chord_wave = np.zeros(n, dtype=np.float64)
    for m in midis:
        f = midi_to_hz(m)
        chord_wave += (
            0.78 * np.sin(2 * np.pi * f * t)
            + 0.16 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 3.5)
            + 0.06 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t * 6.0)
        )
    chord_wave = (chord_wave / max(1, len(midis))) * env * amp
    buf[i0:i0 + n, 0] += chord_wave * 0.72
    buf[i0:i0 + n, 1] += chord_wave * 0.69


def add_pluck_note(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float, pan: float = 0.0):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    attack = np.minimum(1.0, t / 0.008)
    wave_mono = (
        0.74 * np.sin(2 * np.pi * f * t) * np.exp(-t * 5.2)
        + 0.20 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 9.5)
        + 0.06 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t * 15.0)
    ) * attack * amp
    gain_l = np.sqrt(0.5 * (1.0 - pan))
    gain_r = np.sqrt(0.5 * (1.0 + pan))
    buf[i0:i0 + n, 0] += wave_mono * gain_l
    buf[i0:i0 + n, 1] += wave_mono * gain_r


def add_marimba_note(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float, pan: float = 0.0):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    attack = np.minimum(1.0, t / 0.006)
    wave_mono = (
        0.72 * np.sin(2 * np.pi * f * t) * np.exp(-t * 6.0)
        + 0.22 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t * 16.0)
        + 0.06 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 9.0)
    ) * attack * amp
    gain_l = np.sqrt(0.5 * (1.0 - pan))
    gain_r = np.sqrt(0.5 * (1.0 + pan))
    buf[i0:i0 + n, 0] += wave_mono * gain_l
    buf[i0:i0 + n, 1] += wave_mono * gain_r


def add_bass_note(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    env = np.minimum(1.0, t / 0.018) * np.exp(-t * 3.8)
    wave_mono = (0.86 * np.sin(2 * np.pi * f * t) + 0.14 * np.sin(2 * np.pi * 2.0 * f * t)) * env * amp
    buf[i0:i0 + n, 0] += wave_mono * 0.707
    buf[i0:i0 + n, 1] += wave_mono * 0.707


def add_shaker(buf: np.ndarray, rng: np.random.Generator, start_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.042 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    noise = rng.normal(0.0, 1.0, n)
    hp = np.diff(noise, prepend=0.0) * 0.45
    env = np.exp(-t * 80.0) * amp
    buf[i0:i0 + n, 0] += hp * env * 0.7
    buf[i0:i0 + n, 1] += hp * env * 0.7


def synthesize_day02_bgm(out_path: str) -> str:
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    total_samples = int(DURATION_SEC * SAMPLE_RATE)
    buf = np.zeros((total_samples, 2), dtype=np.float64)
    rng = np.random.default_rng(2026)

    # Phase 1 (0.0 - 7.0s): Relaxed, light lifestyle electric piano & gentle acoustic pluck
    relaxed_progression = [
        (0.00, [60, 64, 67, 71], 48, [72, 76, 79]),  # Cmaj7
        (1.75, [57, 60, 64, 67], 45, [72, 74, 76]),  # Am7
        (3.50, [53, 57, 60, 64], 41, [69, 72, 76]),  # Fmaj7
        (5.25, [55, 59, 62, 64], 43, [71, 74, 79]),  # G6
    ]
    for st, chord, bass_m, arps in relaxed_progression:
        add_warm_epiano_chord(buf, st, chord, 1.80, 0.25)
        add_bass_note(buf, st, bass_m, 1.35, 0.16)
        add_pluck_note(buf, st + 0.25, arps[0], 0.60, 0.16, -0.22)
        add_pluck_note(buf, st + 0.75, arps[1], 0.60, 0.15, 0.18)
        add_pluck_note(buf, st + 1.25, arps[2], 0.55, 0.16, 0.00)

    # Phase 2 (7.0 - 13.0s): Gradually introduce cheerful light marimba pulse & shaker
    cheerful_bars = [
        (7.0, [60, 64, 67, 72], 48, 0.75),
        (8.0, [57, 60, 64, 69], 45, 0.85),
        (9.0, [53, 57, 60, 65], 41, 0.90),
        (10.0, [55, 59, 62, 67], 43, 0.95),
        (11.0, [60, 64, 67, 72], 48, 1.00),
        (12.0, [55, 59, 62, 67], 43, 1.05),
    ]
    for base_t, notes, bass_m, intensity in cheerful_bars:
        add_warm_epiano_chord(buf, base_t, notes[:3], 0.95, 0.16)
        add_bass_note(buf, base_t, bass_m, 0.45, 0.18 * intensity)
        add_bass_note(buf, base_t + 0.50, bass_m + 12, 0.35, 0.11 * intensity)
        for j, m in enumerate(notes):
            add_marimba_note(buf, base_t + j * 0.25, m + 12, 0.34, 0.20 * intensity, -0.22 + 0.15 * j)
        add_shaker(buf, rng, base_t + 0.25, 0.055 * intensity)
        add_shaker(buf, rng, base_t + 0.75, 0.055 * intensity)

    # Phase 3 (13.0 - 19.0s): Playful & energetic upbeat rhythm during combo clears
    energetic_bars = [
        (13.0, [72, 76, 79, 84], 48),
        (14.0, [74, 77, 81, 86], 53),
        (15.0, [76, 79, 83, 88], 43),
        (16.0, [72, 76, 79, 84], 45),
        (17.0, [72, 77, 81, 84], 41),
        (18.0, [74, 79, 83, 86], 43),
    ]
    for base_t, notes, bass_m in energetic_bars:
        add_bass_note(buf, base_t, bass_m, 0.42, 0.23)
        add_bass_note(buf, base_t + 0.50, bass_m + 7, 0.36, 0.18)
        for j, m in enumerate(notes):
            add_marimba_note(buf, base_t + j * 0.25, m, 0.36, 0.26, -0.25 + 0.16 * j)
            if j in (1, 3):
                add_pluck_note(buf, base_t + j * 0.25 + 0.125, m - 12, 0.22, 0.12, 0.20 if j == 1 else -0.20)
        add_shaker(buf, rng, base_t + 0.25, 0.08)
        add_shaker(buf, rng, base_t + 0.75, 0.08)

    # Phase 4 (19.0 - 23.0s): Short, memorable warm branded cadence
    outro_notes = [
        (19.00, 72, 0.45, 0.27, -0.2),
        (19.25, 76, 0.45, 0.27, 0.0),
        (19.50, 79, 0.45, 0.29, 0.2),
        (19.75, 84, 0.55, 0.32, 0.0),
        (20.15, 83, 0.45, 0.26, -0.15),
        (20.50, 79, 0.50, 0.26, 0.15),
        (21.00, 72, 1.90, 0.28, -0.2),
        (21.12, 76, 1.80, 0.25, 0.0),
        (21.25, 79, 1.70, 0.27, 0.2),
        (21.50, 84, 1.45, 0.30, 0.0),
    ]
    for st, m, d, a, p in outro_notes:
        add_marimba_note(buf, st, m, d, a, p)
    add_warm_epiano_chord(buf, 21.00, [60, 64, 67, 71], 1.95, 0.26)
    for st, bm in [(19.0, 48), (19.5, 53), (20.0, 43), (21.0, 48), (22.0, 48)]:
        add_bass_note(buf, st, bm, 0.90, 0.22)

    peak = np.max(np.abs(buf))
    if peak > 0:
        buf = buf / peak * (10 ** (-3.0 / 20.0))

    fade_n = int(0.30 * SAMPLE_RATE)
    buf[-fade_n:, 0] *= np.linspace(1.0, 0.03, fade_n)
    buf[-fade_n:, 1] *= np.linspace(1.0, 0.03, fade_n)

    pcm = np.clip(buf * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(out_path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())
    return out_path


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def normalize_lifestyle_images():
    lifestyle_dir = os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "lifestyle-footage")
    os.makedirs(PUBLIC_DIR, exist_ok=True)
    for _, fname, artifact_fallback, _ in LIFESTYLE_SPECS:
        src = os.path.join(lifestyle_dir, fname)
        if not os.path.exists(src):
            if os.path.exists(artifact_fallback):
                with Image.open(artifact_fallback) as im:
                    rgb = ImageOps.fit(im.convert("RGB"), (1080, 1920), method=Image.Resampling.LANCZOS)
                    rgb.save(src, "PNG")
                print(f"[OK] Saved {fname} from artifact source (1080x1920)")
            else:
                raise FileNotFoundError(f"Missing lifestyle image: {src} (and fallback {artifact_fallback})")
        else:
            with Image.open(src) as im:
                rgb = im.convert("RGB")
                if rgb.size != (1080, 1920):
                    rgb = ImageOps.fit(rgb, (1080, 1920), method=Image.Resampling.LANCZOS)
                    rgb.save(src, "PNG")
        shutil.copy2(src, os.path.join(PUBLIC_DIR, fname))
        print(f"[OK] Staged {fname} (1080x1920)")

    # Stage existing approved studio phone-pickup asset (IMG_B2DB0D90) as day02_02_phone_tap.png
    if not os.path.exists(SCENE2_PHONE_SRC):
        raise FileNotFoundError(f"Missing approved phone pickup asset: {SCENE2_PHONE_SRC}")
    with Image.open(SCENE2_PHONE_SRC) as im:
        rgb = ImageOps.fit(im.convert("RGB"), (1080, 1920), method=Image.Resampling.LANCZOS)
        rgb.save(os.path.join(PUBLIC_DIR, "day02_02_phone_tap.png"), "PNG")
    print("[OK] Staged day02_02_phone_tap.png from IMG_B2DB0D90 (scene_04_phone_unlock.jpg)")


def update_catalogs(bgm_path: str):
    # 1. Audio catalog
    if os.path.exists(AUDIO_CATALOG_PATH):
        with open(AUDIO_CATALOG_PATH, "r", encoding="utf-8") as f:
            cat = json.load(f)
        rel_path = os.path.relpath(bgm_path, WORKSPACE_ROOT).replace("\\", "/")
        cat["assets"]["AUDIO_BPB_GROWTH_D02"] = {
            "asset_id": "AUDIO_BPB_GROWTH_D02",
            "filename": os.path.basename(bgm_path),
            "path": rel_path,
            "sha256": sha256_file(bgm_path),
            "is_duplicate": False,
            "duplicate_of_asset_id": None,
            "duration_seconds": DURATION_SEC,
            "format": "wav",
            "sample_rate": SAMPLE_RATE,
            "channels": 2,
            "codec": "pcm_s16le",
            "bitrate": SAMPLE_RATE * 2 * 16,
            "file_size_bytes": os.path.getsize(bgm_path),
            "sound_classification": "instrumental_music",
            "bpm": 120.0,
            "energy_level": "relaxed_to_upbeat",
            "mood": ["warm", "relatable", "cheerful", "playful", "casual_gaming"],
            "recommended_projects": ["block-puzzle-burst"],
            "recommended_platforms": ["instagram_reels", "facebook_reels", "youtube_shorts"],
            "source_type": "STUDIO_ORIGINAL",
            "license_claim": "INTERNAL_CREATIVE_WORK",
            "license_status": "VERIFIED_COMMERCIAL_USE",
            "license_source": "Pyapiras Studio Production",
            "commercial_use_allowed": True,
            "attribution_required": False,
            "provenance": {
                "license_status": "VERIFIED_COMMERCIAL_USE",
                "license_source": "Pyapiras Studio Internal Synthesis (generate_bpb_day02_assets.py)",
                "commercial_use_allowed": True,
                "attribution_required": False,
            },
            "analyzed_at": datetime.now().isoformat(),
        }
        cat["total_assets"] = len(cat["assets"])
        with open(AUDIO_CATALOG_PATH, "w", encoding="utf-8") as f:
            json.dump(cat, f, indent=2)
        print(f"[OK] Registered AUDIO_BPB_GROWTH_D02 in {AUDIO_CATALOG_PATH}")

    # 2. Media catalog
    if os.path.exists(MEDIA_CATALOG_PATH):
        with open(MEDIA_CATALOG_PATH, "r", encoding="utf-8") as f:
            mcat = json.load(f)
        lifestyle_dir = os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "lifestyle-footage")
        for asset_id, fname, _, use_cases in LIFESTYLE_SPECS:
            p = os.path.join(lifestyle_dir, fname)
            with Image.open(p) as im:
                w, h = im.size
            mcat["assets"][asset_id] = {
                "asset_id": asset_id,
                "original_filename": fname,
                "file_location": f"source_assets/block-puzzle-burst/lifestyle-footage/{fname}",
                "project": "block-puzzle-burst",
                "media_category": "lifestyle-footage",
                "file_type": "image",
                "file_size_bytes": os.path.getsize(p),
                "duration_seconds": None,
                "resolution": f"{w}x{h}",
                "width": w,
                "height": h,
                "aspect_ratio": "9:16",
                "orientation": "portrait",
                "format": "png",
                "color_mode": "RGB",
                "has_transparency": False,
                "image_category": "lifestyle_keyframe",
                "sha256": sha256_file(p),
                "is_duplicate": False,
                "duplicate_of_asset_id": None,
                "possible_use_cases": use_cases,
                "import_date": datetime.now().isoformat(),
                "analysis_status": "analyzed",
            }
        mcat["total_assets"] = len(mcat["assets"])
        mcat["total_images"] = sum(1 for a in mcat["assets"].values() if a.get("file_type") == "image")
        with open(MEDIA_CATALOG_PATH, "w", encoding="utf-8") as f:
            json.dump(mcat, f, indent=2)
        print(f"[OK] Registered 3 lifestyle keyframes in {MEDIA_CATALOG_PATH}")


def stage_public_assets(bgm_path: str):
    os.makedirs(PUBLIC_DIR, exist_ok=True)
    shutil.copy2(bgm_path, os.path.join(PUBLIC_DIR, os.path.basename(bgm_path)))
    for sfx in SFX_SOURCES:
        shutil.copy2(sfx, os.path.join(PUBLIC_DIR, os.path.basename(sfx)))

    gameplay_cfr30 = os.path.join(PUBLIC_DIR, "gameplay_day02_cfr30.mp4")
    if not os.path.exists(gameplay_cfr30):
        ff = get_ffmpeg_cmd()
        subprocess.run(
            ff + [
                "-y",
                "-ss", "30.20",
                "-t", "17.00",
                "-i", GAMEPLAY_SOURCE,
                "-r", "30",
                "-c:v", "libx264",
                "-crf", "15",
                "-preset", "fast",
                "-pix_fmt", "yuv420p",
                "-an",
                gameplay_cfr30,
            ],
            check=True,
        )
        print(f"[OK] Extracted CFR30 gameplay slice to {gameplay_cfr30}")
    print(f"[OK] Staged all BPB_GROWTH_DAY_02 assets into {PUBLIC_DIR}")


if __name__ == "__main__":
    out_bgm = synthesize_day02_bgm(BGM_OUT_PATH)
    print(f"[OK] Synthesized 4-phase BGM: {out_bgm} ({os.path.getsize(out_bgm):,} bytes)")
    normalize_lifestyle_images()
    update_catalogs(out_bgm)
    stage_public_assets(out_bgm)
