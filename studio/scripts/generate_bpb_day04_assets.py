"""
generate_bpb_day04_assets.py — Synthesizes 26.0s reflective-to-cheerful BGM,
registers audio asset in studio catalog, and stages approved lifestyle images + CFR30 gameplay
for BPB_GROWTH_DAY_04 ("Your Brain Needs This Break").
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
    "bgm_growth_day04_puzzlebreak.wav",
)
PUBLIC_DIR = os.path.join(WORKSPACE_ROOT, "my-video", "public", "bpb_day04")
AUDIO_CATALOG_PATH = os.path.join(WORKSPACE_ROOT, "data", "audio_catalog.json")

GAMEPLAY_SOURCE = os.path.join(
    WORKSPACE_ROOT,
    "source_assets",
    "block-puzzle-burst",
    "gameplay",
    "recording_1.mp4",
)

LIFESTYLE_SOURCES = [
    ("scene_01_office.jpg", "day04_01_office.png"),
    ("scene_03_home_sofa.jpg", "day04_02_sofa.png"),
    ("scene_04_phone_unlock.jpg", "day04_03_phone.png"),
]

SFX_SOURCES = [
    os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "sound-effects", "sfx_block_place.wav"),
    os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "sound-effects", "sfx_line_clear.wav"),
    os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "sound-effects", "sfx_combo_burst.wav"),
    os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "sound-effects", "sfx_ui_pop.wav"),
]

SAMPLE_RATE = 48000
DURATION_SEC = 26.0


def midi_to_hz(midi: float) -> float:
    return 440.0 * (2.0 ** ((midi - 69.0) / 12.0))


def add_warm_epiano_chord(buf: np.ndarray, start_s: float, midis, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.minimum(1.0, t / 0.04) * np.exp(-t * 1.25)
    chord_wave = np.zeros(n, dtype=np.float64)
    for m in midis:
        f = midi_to_hz(m)
        chord_wave += (
            0.80 * np.sin(2 * np.pi * f * t)
            + 0.14 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 3.5)
            + 0.06 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t * 6.0)
        )
    chord_wave = (chord_wave / max(1, len(midis))) * env * amp
    buf[i0:i0 + n, 0] += chord_wave * 0.72
    buf[i0:i0 + n, 1] += chord_wave * 0.69


def add_marimba_note(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float, pan: float = 0.0):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    attack = np.minimum(1.0, t / 0.007)
    wave_mono = (
        0.72 * np.sin(2 * np.pi * f * t) * np.exp(-t * 5.8)
        + 0.22 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t * 15.0)
        + 0.06 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 8.5)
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
    env = np.minimum(1.0, t / 0.02) * np.exp(-t * 3.6)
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


def synthesize_day04_bgm(out_path: str) -> str:
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    total_samples = int(DURATION_SEC * SAMPLE_RATE)
    buf = np.zeros((total_samples, 2), dtype=np.float64)
    rng = np.random.default_rng(4040)

    # Phase 1 (0.0 - 8.0s): Soft, slightly tiring/reflective electric piano (Am7 -> Fmaj7 -> Dm7 -> E7sus4)
    reflective = [
        (0.0, [57, 60, 64, 67], 45, [69, 72]),
        (2.0, [53, 57, 60, 64], 41, [69, 72]),
        (4.0, [50, 53, 57, 60], 38, [65, 69]),
        (6.0, [52, 57, 59, 62], 40, [64, 67]),
    ]
    for st, chord, bass_m, top in reflective:
        add_warm_epiano_chord(buf, st, chord, 2.05, 0.25)
        add_bass_note(buf, st, bass_m, 1.60, 0.16)
        add_marimba_note(buf, st + 0.50, top[0], 0.70, 0.11, -0.20)
        add_marimba_note(buf, st + 1.25, top[1], 0.70, 0.12, 0.20)

    # Phase 2 (8.0 - 12.0s): Smooth lift to lighter warm positive atmosphere (Fmaj7 -> G6 -> Cmaj7)
    lift = [
        (8.0,  [53, 57, 60, 64], 41, [69, 72, 76]),
        (9.3,  [55, 59, 62, 64], 43, [71, 74, 79]),
        (10.6, [60, 64, 67, 71], 48, [72, 76, 84]),
    ]
    for st, chord, bass_m, arps in lift:
        add_warm_epiano_chord(buf, st, chord, 1.45, 0.24)
        add_bass_note(buf, st, bass_m, 1.10, 0.17)
        for j, m in enumerate(arps):
            add_marimba_note(buf, st + j * 0.35, m, 0.48, 0.17, -0.18 + 0.18 * j)

    # Phase 3 (12.0 - 21.0s): Cheerful playful marimba + light bass during gameplay
    playful = [
        (12.0, [72, 76, 79, 84], 48),
        (13.0, [74, 77, 81, 86], 53),
        (14.0, [76, 79, 83, 88], 43),
        (15.0, [72, 76, 79, 84], 45),
        (16.0, [72, 77, 81, 84], 41),
        (17.0, [74, 79, 83, 86], 43),
        (18.0, [76, 79, 84, 88], 48),
        (19.0, [72, 77, 81, 84], 41),
        (20.0, [74, 79, 83, 86], 43),
    ]
    for base_t, notes, bass_m in playful:
        add_warm_epiano_chord(buf, base_t, [m - 12 for m in notes[:3]], 0.95, 0.14)
        add_bass_note(buf, base_t, bass_m, 0.44, 0.22)
        add_bass_note(buf, base_t + 0.50, bass_m + 7, 0.38, 0.16)
        for j, m in enumerate(notes):
            add_marimba_note(buf, base_t + j * 0.25, m, 0.36, 0.24, -0.24 + 0.16 * j)
        add_shaker(buf, rng, base_t + 0.25, 0.065)
        add_shaker(buf, rng, base_t + 0.75, 0.065)

    # Phase 4 (21.0 - 26.0s): Warm memorable branded cadence
    outro_notes = [
        (21.00, 72, 0.45, 0.26, -0.2),
        (21.25, 76, 0.45, 0.26, 0.0),
        (21.50, 79, 0.45, 0.28, 0.2),
        (21.75, 84, 0.60, 0.30, 0.0),
        (22.25, 81, 0.50, 0.25, -0.15),
        (22.75, 79, 0.55, 0.26, 0.15),
        (23.50, 72, 2.20, 0.27, -0.2),
        (23.62, 76, 2.10, 0.24, 0.0),
        (23.75, 79, 2.00, 0.26, 0.2),
        (24.00, 84, 1.80, 0.28, 0.0),
    ]
    for st, m, d, a, p in outro_notes:
        add_marimba_note(buf, st, m, d, a, p)
    add_warm_epiano_chord(buf, 21.00, [53, 57, 60, 64], 2.20, 0.20)
    add_warm_epiano_chord(buf, 23.50, [60, 64, 67, 71], 2.40, 0.26)
    for st, bm in [(21.0, 41), (22.0, 43), (23.5, 48), (24.8, 48)]:
        add_bass_note(buf, st, bm, 1.10, 0.20)

    peak = np.max(np.abs(buf))
    if peak > 0:
        buf = buf / peak * (10 ** (-3.0 / 20.0))

    fade_n = int(0.35 * SAMPLE_RATE)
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


def update_audio_catalog(bgm_path: str):
    if not os.path.exists(AUDIO_CATALOG_PATH):
        return
    with open(AUDIO_CATALOG_PATH, "r", encoding="utf-8") as f:
        cat = json.load(f)
    rel_path = os.path.relpath(bgm_path, WORKSPACE_ROOT).replace("\\", "/")
    cat["assets"]["AUDIO_BPB_GROWTH_D04"] = {
        "asset_id": "AUDIO_BPB_GROWTH_D04",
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
        "energy_level": "reflective_to_cheerful",
        "mood": ["reflective", "warm", "relatable", "cheerful", "casual_gaming"],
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
            "license_source": "Pyapiras Studio Internal Synthesis (generate_bpb_day04_assets.py)",
            "commercial_use_allowed": True,
            "attribution_required": False,
        },
        "analyzed_at": datetime.now().isoformat(),
    }
    cat["total_assets"] = len(cat["assets"])
    with open(AUDIO_CATALOG_PATH, "w", encoding="utf-8") as f:
        json.dump(cat, f, indent=2)
    print(f"[OK] Registered AUDIO_BPB_GROWTH_D04 in {AUDIO_CATALOG_PATH}")


def stage_public_assets(bgm_path: str):
    os.makedirs(PUBLIC_DIR, exist_ok=True)
    shutil.copy2(bgm_path, os.path.join(PUBLIC_DIR, os.path.basename(bgm_path)))
    for sfx in SFX_SOURCES:
        shutil.copy2(sfx, os.path.join(PUBLIC_DIR, os.path.basename(sfx)))

    lifestyle_dir = os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "lifestyle-footage")
    for src_name, dst_name in LIFESTYLE_SOURCES:
        src_p = os.path.join(lifestyle_dir, src_name)
        with Image.open(src_p) as im:
            rgb = ImageOps.fit(im.convert("RGB"), (1080, 1920), method=Image.Resampling.LANCZOS)
            rgb.save(os.path.join(PUBLIC_DIR, dst_name), "PNG")
        print(f"[OK] Staged {dst_name} from {src_name}")

    gameplay_cfr30 = os.path.join(PUBLIC_DIR, "gameplay_day04_cfr30.mp4")
    if not os.path.exists(gameplay_cfr30):
        ff = get_ffmpeg_cmd()
        subprocess.run(
            ff + [
                "-y",
                "-ss", "135.50",
                "-t", "16.50",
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
    print(f"[OK] Staged all BPB_GROWTH_DAY_04 assets into {PUBLIC_DIR}")


if __name__ == "__main__":
    out_bgm = synthesize_day04_bgm(BGM_OUT_PATH)
    print(f"[OK] Synthesized 26.0s BGM: {out_bgm} ({os.path.getsize(out_bgm):,} bytes)")
    update_audio_catalog(out_bgm)
    stage_public_assets(out_bgm)
