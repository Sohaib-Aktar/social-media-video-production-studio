"""
generate_bpb_day01_audio.py — Synthesizes 23.0s cheerful puzzle BGM and stages
verified studio audio assets for BPB_GROWTH_DAY_01 ("Can You Solve This?").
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
BGM_OUT_PATH = os.path.join(
    WORKSPACE_ROOT,
    "source_assets",
    "block-puzzle-burst",
    "music",
    "bgm_growth_day01_playful.wav",
)
PUBLIC_AUDIO_DIR = os.path.join(WORKSPACE_ROOT, "my-video", "public", "bpb_day01")
AUDIO_CATALOG_PATH = os.path.join(WORKSPACE_ROOT, "data", "audio_catalog.json")

SFX_SOURCES = [
    os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "sound-effects", "sfx_block_place.wav"),
    os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "sound-effects", "sfx_line_clear.wav"),
    os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "sound-effects", "sfx_combo_burst.wav"),
    os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "sound-effects", "sfx_ui_pop.wav"),
]

SAMPLE_RATE = 48000
DURATION_SEC = 23.0


def midi_to_hz(midi: float) -> float:
    return 440.0 * (2.0 ** ((midi - 69.0) / 12.0))


def add_marimba_note(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float, pan: float = 0.0):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    attack = np.minimum(1.0, t / 0.008)
    # Warm wooden marimba harmonics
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
    env = np.minimum(1.0, t / 0.015) * np.exp(-t * 4.2)
    wave_mono = (0.85 * np.sin(2 * np.pi * f * t) + 0.15 * np.sin(2 * np.pi * 2.0 * f * t)) * env * amp
    buf[i0:i0 + n, 0] += wave_mono * 0.707
    buf[i0:i0 + n, 1] += wave_mono * 0.707


def add_woodblock_tick(buf: np.ndarray, start_s: float, freq: float, amp: float, pan: float = 0.0):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.14 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.minimum(1.0, t / 0.002) * np.exp(-t * 36.0)
    wave_mono = (np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 1.48 * t)) * env * amp
    gain_l = np.sqrt(0.5 * (1.0 - pan))
    gain_r = np.sqrt(0.5 * (1.0 + pan))
    buf[i0:i0 + n, 0] += wave_mono * gain_l
    buf[i0:i0 + n, 1] += wave_mono * gain_r


def add_shaker(buf: np.ndarray, rng: np.random.Generator, start_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.045 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    noise = rng.normal(0.0, 1.0, n)
    # Simple high-pass differencing
    hp = np.diff(noise, prepend=0.0) * 0.5
    env = np.exp(-t * 75.0) * amp
    buf[i0:i0 + n, 0] += hp * env * 0.7
    buf[i0:i0 + n, 1] += hp * env * 0.7


def synthesize_playful_bgm(out_path: str) -> str:
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    total_samples = int(DURATION_SEC * SAMPLE_RATE)
    buf = np.zeros((total_samples, 2), dtype=np.float64)
    rng = np.random.default_rng(42)

    # 120 BPM => eighth note = 0.25s, quarter = 0.50s
    # Progression across 23s matching story arc:
    # 0.0-3.0s: Attention-grabbing cheerful C -> G arpeggio hook
    hook_notes = [
        (0.00, 72, 0.45, 0.32, -0.2), (0.12, 76, 0.45, 0.30, 0.0), (0.25, 79, 0.50, 0.34, 0.2),
        (0.50, 84, 0.55, 0.36, 0.0), (0.75, 79, 0.35, 0.24, -0.1), (1.00, 81, 0.45, 0.32, 0.15),
        (1.25, 79, 0.35, 0.26, -0.15), (1.50, 76, 0.45, 0.32, 0.0), (1.75, 79, 0.35, 0.26, 0.2),
        (2.00, 74, 0.45, 0.30, -0.2), (2.25, 79, 0.40, 0.28, 0.1), (2.50, 83, 0.55, 0.34, 0.0),
    ]
    for st, m, d, a, p in hook_notes:
        add_marimba_note(buf, st, m, d, a, p)
    for st, bm in [(0.0, 48), (0.5, 48), (1.0, 53), (1.5, 53), (2.0, 43), (2.5, 43)]:
        add_bass_note(buf, st, bm, 0.45, 0.24)

    # 3.0-11.0s: Curious playful pizzicato/marimba thinking pulse + 3-2-1 woodblock ticks
    # Chord cycle: Am - F - C - G
    think_chords = [
        (3.0, [69, 72, 76], 45),
        (4.0, [65, 69, 72], 41),
        (5.0, [60, 64, 67], 48),
        (6.0, [67, 71, 74], 43),
        (7.0, [69, 72, 76], 45),
        (8.0, [65, 69, 72], 41),
        (9.0, [62, 65, 69], 50),
        (10.0, [67, 71, 74], 43),
    ]
    for base_t, chord, bass_m in think_chords:
        add_bass_note(buf, base_t, bass_m, 0.45, 0.20)
        add_bass_note(buf, base_t + 0.5, bass_m + 12, 0.35, 0.14)
        add_marimba_note(buf, base_t + 0.00, chord[0], 0.32, 0.22, -0.25)
        add_marimba_note(buf, base_t + 0.25, chord[1], 0.32, 0.20, 0.20)
        add_marimba_note(buf, base_t + 0.50, chord[2], 0.32, 0.24, -0.10)
        add_marimba_note(buf, base_t + 0.75, chord[1], 0.30, 0.18, 0.25)
        add_shaker(buf, rng, base_t + 0.25, 0.06)
        add_shaker(buf, rng, base_t + 0.75, 0.06)

    # Countdown crisp ticks aligned to Scene 3 (3 @ 7.80s, 2 @ 8.80s, 1 @ 9.80s, Go chime @ 10.80s)
    add_woodblock_tick(buf, 7.80, 980.0, 0.32, 0.0)
    add_woodblock_tick(buf, 8.80, 1100.0, 0.34, 0.0)
    add_woodblock_tick(buf, 9.80, 1240.0, 0.38, 0.0)
    add_marimba_note(buf, 10.80, 84, 0.45, 0.32, 0.0)
    add_marimba_note(buf, 10.88, 88, 0.45, 0.28, 0.15)

    # 11.0-19.0s: Energetic upbeat reveal melody
    reveal_progression = [
        (11.0, [72, 76, 79, 84], 48),
        (12.0, [74, 77, 81, 86], 53),
        (13.0, [76, 79, 83, 88], 43),
        (14.0, [72, 76, 79, 84], 45),
        (15.0, [72, 77, 81, 84], 41),
        (16.0, [74, 79, 83, 86], 43),
        (17.0, [76, 79, 84, 88], 48),
        (18.0, [74, 79, 83, 86], 43),
    ]
    for base_t, notes, bass_m in reveal_progression:
        add_bass_note(buf, base_t, bass_m, 0.42, 0.25)
        add_bass_note(buf, base_t + 0.5, bass_m + 7, 0.38, 0.20)
        for j, m in enumerate(notes):
            add_marimba_note(buf, base_t + j * 0.25, m, 0.36, 0.26, -0.25 + 0.16 * j)
        add_shaker(buf, rng, base_t + 0.25, 0.08)
        add_shaker(buf, rng, base_t + 0.75, 0.08)

    # 19.0-23.0s: Cheerful CTA outro cadence resolving gently with sustained end chord (keeps tail non-silent until 22.88s)
    outro_notes = [
        (19.00, 72, 0.45, 0.28, -0.2), (19.25, 76, 0.45, 0.28, 0.0), (19.50, 79, 0.45, 0.30, 0.2),
        (19.75, 84, 0.55, 0.32, 0.0), (20.00, 81, 0.45, 0.28, -0.15), (20.25, 79, 0.45, 0.28, 0.15),
        (20.50, 76, 0.45, 0.28, 0.0), (20.75, 74, 0.45, 0.26, -0.1),
        (21.00, 72, 1.90, 0.30, -0.2), (21.12, 76, 1.80, 0.26, 0.0), (21.25, 79, 1.70, 0.28, 0.2), (21.50, 84, 1.45, 0.30, 0.0),
    ]
    for st, m, d, a, p in outro_notes:
        add_marimba_note(buf, st, m, d, a, p)
    for st, bm in [(19.0, 48), (19.5, 48), (20.0, 53), (20.5, 43), (21.0, 48), (22.0, 48)]:
        add_bass_note(buf, st, bm, 0.90, 0.24)

    # Normalize safely to peak -3.0 dBFS and apply gentle 120ms tail fade (22.88s -> 23.00s)
    peak = np.max(np.abs(buf))
    if peak > 0:
        buf = buf / peak * (10 ** (-3.0 / 20.0))

    fade_n = int(0.12 * SAMPLE_RATE)
    buf[-fade_n:, 0] *= np.linspace(1.0, 0.05, fade_n)
    buf[-fade_n:, 1] *= np.linspace(1.0, 0.05, fade_n)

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
    fsize = os.path.getsize(bgm_path)
    sha = sha256_file(bgm_path)

    cat["assets"]["AUDIO_BPB_GROWTH_D01"] = {
        "asset_id": "AUDIO_BPB_GROWTH_D01",
        "filename": os.path.basename(bgm_path),
        "path": rel_path,
        "sha256": sha,
        "is_duplicate": False,
        "duplicate_of_asset_id": None,
        "duration_seconds": DURATION_SEC,
        "format": "wav",
        "sample_rate": SAMPLE_RATE,
        "channels": 2,
        "codec": "pcm_s16le",
        "bitrate": SAMPLE_RATE * 2 * 16,
        "file_size_bytes": fsize,
        "sound_classification": "instrumental_music",
        "bpm": 120.0,
        "energy_level": "medium_high",
        "mood": ["playful", "cheerful", "curious", "upbeat", "casual_gaming"],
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
            "license_source": "Pyapiras Studio Internal Synthesis (generate_bpb_day01_audio.py)",
            "commercial_use_allowed": True,
            "attribution_required": False,
        },
        "analyzed_at": datetime.now().isoformat(),
    }
    cat["total_assets"] = len(cat["assets"])

    with open(AUDIO_CATALOG_PATH, "w", encoding="utf-8") as f:
        json.dump(cat, f, indent=2)
    print(f"[OK] Registered AUDIO_BPB_GROWTH_D01 in {AUDIO_CATALOG_PATH}")


def stage_public_audio(bgm_path: str):
    os.makedirs(PUBLIC_AUDIO_DIR, exist_ok=True)
    shutil.copy2(bgm_path, os.path.join(PUBLIC_AUDIO_DIR, os.path.basename(bgm_path)))
    for sfx in SFX_SOURCES:
        shutil.copy2(sfx, os.path.join(PUBLIC_AUDIO_DIR, os.path.basename(sfx)))

    challenge_png = os.path.join(PUBLIC_AUDIO_DIR, "challenge_board_72_80s.png")
    recording_src = os.path.join(
        WORKSPACE_ROOT,
        "source_assets",
        "block-puzzle-burst",
        "gameplay",
        "recording_1.mp4",
    )
    if not os.path.exists(challenge_png) and os.path.exists(recording_src):
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-ss",
                "72.80",
                "-i",
                recording_src,
                "-frames:v",
                "1",
                challenge_png,
            ],
            check=True,
        )
        print(f"[OK] Extracted challenge frame to {challenge_png}")

    print(f"[OK] Staged BGM, 4 SFX, and challenge frame into {PUBLIC_AUDIO_DIR}")


if __name__ == "__main__":
    out = synthesize_playful_bgm(BGM_OUT_PATH)
    print(f"[OK] Synthesized playful BGM: {out} ({os.path.getsize(out):,} bytes)")
    update_audio_catalog(out)
    stage_public_audio(out)
