"""
generate_bpb_day03_assets.py — Synthesizes 18.0s anticipation-to-payoff BGM,
registers audio asset in studio catalog, and stages reproducible CFR30 gameplay
from recording_2.mp4 for BPB_GROWTH_DAY_03 ("Wait for the Perfect Clear!").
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

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from media_engine import get_ffmpeg_cmd

BGM_OUT_PATH = os.path.join(
    WORKSPACE_ROOT,
    "source_assets",
    "block-puzzle-burst",
    "music",
    "bgm_growth_day03_perfectclear.wav",
)
PUBLIC_DIR = os.path.join(WORKSPACE_ROOT, "my-video", "public", "bpb_day03")
AUDIO_CATALOG_PATH = os.path.join(WORKSPACE_ROOT, "data", "audio_catalog.json")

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

SAMPLE_RATE = 48000
DURATION_SEC = 18.0


def midi_to_hz(midi: float) -> float:
    return 440.0 * (2.0 ** ((midi - 69.0) / 12.0))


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


def add_chord_bloom(buf: np.ndarray, start_s: float, midis, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.minimum(1.0, t / 0.03) * np.exp(-t * 1.55)
    chord_wave = np.zeros(n, dtype=np.float64)
    for m in midis:
        f = midi_to_hz(m)
        chord_wave += (
            0.76 * np.sin(2 * np.pi * f * t)
            + 0.18 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 3.2)
            + 0.06 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t * 5.5)
        )
    chord_wave = (chord_wave / max(1, len(midis))) * env * amp
    buf[i0:i0 + n, 0] += chord_wave * 0.71
    buf[i0:i0 + n, 1] += chord_wave * 0.70


def add_bass_note(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    env = np.minimum(1.0, t / 0.015) * np.exp(-t * 4.0)
    wave_mono = (0.85 * np.sin(2 * np.pi * f * t) + 0.15 * np.sin(2 * np.pi * 2.0 * f * t)) * env * amp
    buf[i0:i0 + n, 0] += wave_mono * 0.707
    buf[i0:i0 + n, 1] += wave_mono * 0.707


def add_tick(buf: np.ndarray, start_s: float, freq: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.08 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.minimum(1.0, t / 0.002) * np.exp(-t * 42.0)
    w = np.sin(2 * np.pi * freq * t) * env * amp
    buf[i0:i0 + n, 0] += w * 0.707
    buf[i0:i0 + n, 1] += w * 0.707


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


def synthesize_day03_bgm(out_path: str) -> str:
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    total_samples = int(DURATION_SEC * SAMPLE_RATE)
    buf = np.zeros((total_samples, 2), dtype=np.float64)
    rng = np.random.default_rng(3030)

    # Phase 1 (0.0 - 0.6s): Short attention-grabbing bright hook cue
    for st, m, pan in [(0.00, 72, -0.2), (0.12, 76, 0.0), (0.24, 79, 0.2), (0.36, 84, 0.0)]:
        add_marimba_note(buf, st, m, 0.45, 0.30, pan)
    add_bass_note(buf, 0.00, 48, 0.55, 0.22)

    # Phase 2 (0.6 - 8.0s): Rising anticipation pulse (Am -> F -> Dm -> G7)
    anticipation_bars = [
        (0.75, [69, 72, 76, 81], 45, 0.78),  # Am
        (1.75, [65, 69, 72, 77], 41, 0.82),  # F
        (2.75, [62, 65, 69, 74], 50, 0.86),  # Dm
        (3.75, [67, 71, 74, 79], 43, 0.90),  # G
        (4.75, [69, 72, 76, 81], 45, 0.95),  # Am
        (5.75, [65, 69, 72, 77], 41, 1.00),  # F
        (6.75, [67, 71, 74, 79, 83], 43, 1.08),  # G7 riser
    ]
    for base_t, notes, bass_m, intensity in anticipation_bars:
        add_bass_note(buf, base_t, bass_m, 0.48, 0.19 * intensity)
        add_bass_note(buf, base_t + 0.50, bass_m + 12, 0.38, 0.13 * intensity)
        for j, m in enumerate(notes[:4]):
            add_marimba_note(buf, base_t + j * 0.24, m, 0.32, 0.20 * intensity, -0.22 + 0.14 * j)
        add_shaker(buf, rng, base_t + 0.25, 0.055 * intensity)
        add_shaker(buf, rng, base_t + 0.75, 0.060 * intensity)

    # Tight anticipation build ticks leading right into the 8.00s payoff
    for st, freq in [(6.50, 920.0), (6.85, 980.0), (7.18, 1040.0), (7.48, 1120.0), (7.74, 1220.0)]:
        add_tick(buf, st, freq, 0.16)

    # Phase 3 (8.0 - 14.0s): Hero Clear Payoff Bloom @ 8.00s + bright energetic groove
    add_chord_bloom(buf, 8.00, [60, 64, 67, 72, 76], 2.20, 0.34)
    add_marimba_note(buf, 8.00, 84, 0.60, 0.34, 0.0)
    add_marimba_note(buf, 8.12, 88, 0.60, 0.30, 0.15)

    payoff_bars = [
        (8.0,  [72, 76, 79, 84], 48),
        (9.0,  [74, 77, 81, 86], 53),
        (10.0, [76, 79, 83, 88], 43),
        (11.0, [72, 76, 79, 84], 45),
        (12.0, [72, 77, 81, 84], 41),
        (13.0, [74, 79, 83, 86], 43),
    ]
    for base_t, notes, bass_m in payoff_bars:
        add_bass_note(buf, base_t, bass_m, 0.44, 0.24)
        add_bass_note(buf, base_t + 0.50, bass_m + 7, 0.38, 0.18)
        for j, m in enumerate(notes):
            add_marimba_note(buf, base_t + j * 0.25, m, 0.38, 0.26, -0.24 + 0.16 * j)
        add_shaker(buf, rng, base_t + 0.25, 0.08)
        add_shaker(buf, rng, base_t + 0.75, 0.08)

    # Phase 4 (14.0 - 18.0s): Short upbeat branded ending resolving cleanly
    outro_notes = [
        (14.00, 72, 0.45, 0.28, -0.2),
        (14.25, 76, 0.45, 0.28, 0.0),
        (14.50, 79, 0.45, 0.30, 0.2),
        (14.75, 84, 0.55, 0.32, 0.0),
        (15.10, 81, 0.45, 0.26, -0.15),
        (15.50, 79, 0.45, 0.28, 0.15),
        (16.00, 72, 1.85, 0.28, -0.2),
        (16.12, 76, 1.75, 0.25, 0.0),
        (16.25, 79, 1.65, 0.27, 0.2),
        (16.50, 84, 1.45, 0.30, 0.0),
    ]
    for st, m, d, a, p in outro_notes:
        add_marimba_note(buf, st, m, d, a, p)
    add_chord_bloom(buf, 16.00, [60, 64, 67, 71], 1.95, 0.28)
    for st, bm in [(14.0, 48), (14.5, 53), (15.0, 43), (16.0, 48), (17.0, 48)]:
        add_bass_note(buf, st, bm, 0.85, 0.22)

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


def update_audio_catalog(bgm_path: str):
    if not os.path.exists(AUDIO_CATALOG_PATH):
        return
    with open(AUDIO_CATALOG_PATH, "r", encoding="utf-8") as f:
        cat = json.load(f)
    rel_path = os.path.relpath(bgm_path, WORKSPACE_ROOT).replace("\\", "/")
    cat["assets"]["AUDIO_BPB_GROWTH_D03"] = {
        "asset_id": "AUDIO_BPB_GROWTH_D03",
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
        "energy_level": "building_to_energetic",
        "mood": ["anticipation", "satisfying", "playful", "cheerful", "casual_gaming"],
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
            "license_source": "Pyapiras Studio Internal Synthesis (generate_bpb_day03_assets.py)",
            "commercial_use_allowed": True,
            "attribution_required": False,
        },
        "analyzed_at": datetime.now().isoformat(),
    }
    cat["total_assets"] = len(cat["assets"])
    with open(AUDIO_CATALOG_PATH, "w", encoding="utf-8") as f:
        json.dump(cat, f, indent=2)
    print(f"[OK] Registered AUDIO_BPB_GROWTH_D03 in {AUDIO_CATALOG_PATH}")


def stage_public_assets(bgm_path: str):
    os.makedirs(PUBLIC_DIR, exist_ok=True)
    shutil.copy2(bgm_path, os.path.join(PUBLIC_DIR, os.path.basename(bgm_path)))
    for sfx in SFX_SOURCES:
        shutil.copy2(sfx, os.path.join(PUBLIC_DIR, os.path.basename(sfx)))

    ff = get_ffmpeg_cmd()
    gameplay_cfr30 = os.path.join(PUBLIC_DIR, "gameplay_day03_cfr30.mp4")
    if not os.path.exists(gameplay_cfr30):
        subprocess.run(
            ff + [
                "-y",
                "-ss", "111.15",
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

    # Extract exact frame 0 from CFR30 slice so opening board holds seamlessly at 1.6s
    board_png = os.path.join(PUBLIC_DIR, "board_111_15s.png")
    if not os.path.exists(board_png):
        subprocess.run(
            ff + ["-y", "-i", gameplay_cfr30, "-vframes", "1", board_png],
            check=True,
        )
        print(f"[OK] Extracted exact opening frame 0 to {board_png}")

    print(f"[OK] Staged all BPB_GROWTH_DAY_03 assets into {PUBLIC_DIR}")


if __name__ == "__main__":
    out_bgm = synthesize_day03_bgm(BGM_OUT_PATH)
    print(f"[OK] Synthesized 18.0s BGM: {out_bgm} ({os.path.getsize(out_bgm):,} bytes)")
    update_audio_catalog(out_bgm)
    stage_public_assets(out_bgm)
