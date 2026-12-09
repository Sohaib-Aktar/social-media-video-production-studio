"""
generate_bpb_day07_assets.py — Synthesizes 23.0s 5-phase rising-to-payoff BGM,
registers audio asset in studio catalog, and stages cropped generated clips,
CFR30 authentic gameplay slice, SFX, and brand icons for BPB_GROWTH_DAY_07
("When You Finally Get the Perfect Combination").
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
from media_engine import get_ffmpeg_cmd, inspect_media

BGM_OUT_PATH = os.path.join(
    WORKSPACE_ROOT,
    "source_assets",
    "block-puzzle-burst",
    "music",
    "bgm_growth_day07_perfectcombo.wav",
)
PUBLIC_DIR = os.path.join(WORKSPACE_ROOT, "my-video", "public", "bpb_day07")
AUDIO_CATALOG_PATH = os.path.join(WORKSPACE_ROOT, "data", "audio_catalog.json")

GEN_COMMUTE_SRC = os.path.join(WORKSPACE_ROOT, "my-video", "public", "lifestyle_commute_cfr30.mp4")
GEN_SPLASH_SRC = os.path.join(WORKSPACE_ROOT, "my-video", "public", "lifestyle_splash_cfr30.mp4")
GAMEPLAY_SOURCE = os.path.join(
    WORKSPACE_ROOT,
    "source_assets",
    "block-puzzle-burst",
    "gameplay",
    "recording_2.mp4",
)
LOGOS_DIR = os.path.join(WORKSPACE_ROOT, "source_assets", "block-puzzle-burst", "logos")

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


def add_warm_pad(buf: np.ndarray, start_s: float, midis, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.minimum(1.0, t / 0.04) * np.exp(-t * 1.45)
    sum_w = np.zeros(n, dtype=np.float64)
    for m in midis:
        f = midi_to_hz(m)
        sum_w += (
            0.70 * np.sin(2 * np.pi * f * t)
            + 0.20 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 2.5)
            + 0.10 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t * 4.5)
        )
    out = (sum_w / max(1, len(midis))) * env * amp
    buf[i0:i0 + n, 0] += out * 0.72
    buf[i0:i0 + n, 1] += out * 0.69


def add_marimba(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float, pan: float = 0.0):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    env = np.minimum(1.0, t / 0.005)
    mono = (
        0.74 * np.sin(2 * np.pi * f * t) * np.exp(-t * 6.0)
        + 0.20 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t * 15.0)
        + 0.06 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 9.0)
    ) * env * amp
    gl = np.sqrt(0.5 * (1.0 - pan))
    gr = np.sqrt(0.5 * (1.0 + pan))
    buf[i0:i0 + n, 0] += mono * gl
    buf[i0:i0 + n, 1] += mono * gr


def add_bass(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    env = np.minimum(1.0, t / 0.015) * np.exp(-t * 3.8)
    mono = (0.85 * np.sin(2 * np.pi * f * t) + 0.15 * np.sin(2 * np.pi * 2.0 * f * t)) * env * amp
    buf[i0:i0 + n, 0] += mono * 0.707
    buf[i0:i0 + n, 1] += mono * 0.707


def add_kick(buf: np.ndarray, start_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.15 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    freq = 48.0 + 92.0 * np.exp(-t * 30.0)
    phase = 2 * np.pi * np.cumsum(freq) / SAMPLE_RATE
    kick = np.sin(phase) * np.exp(-t * 13.5) * amp
    buf[i0:i0 + n, 0] += kick * 0.707
    buf[i0:i0 + n, 1] += kick * 0.707


def add_hat(buf: np.ndarray, rng: np.random.Generator, start_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.036 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    noise = rng.normal(0.0, 1.0, n)
    hp = np.diff(noise, prepend=0.0) * 0.44
    env = np.exp(-t * 68.0) * amp
    buf[i0:i0 + n, 0] += hp * env * 0.74
    buf[i0:i0 + n, 1] += hp * env * 0.66


def synthesize_day07_bgm(out_path: str):
    """
    5-Phase musical progression (D major uplifting groove):
      1. 0.0-3.0s  : Light curiosity & warm Rhodes shimmer (Gmaj7 -> Asus4)
      2. 3.0-7.0s  : Gradual anticipation groove (Bm7 -> Gmaj7 -> Asus4)
      3. 7.0-12.0s : Ascending rhythmic progression (D -> E -> F#m -> A7sus4) across 1-2-AND
      4. 12.0-18.0s: Radiant D major payoff celebration peaking at 12.25s & 15.90s
      5. 18.0-23.0s: Upbeat branded Dmaj9 finish with smooth 0.55s tail fade
    """
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    n_samples = int(DURATION_SEC * SAMPLE_RATE)
    buf = np.zeros((n_samples, 2), dtype=np.float64)
    rng = np.random.default_rng(7072026)

    # Phase 1: 0.0 - 3.0s (Light curiosity)
    add_warm_pad(buf, 0.00, [55, 62, 66, 71], 1.45, 0.28)   # Gmaj7
    add_warm_pad(buf, 1.50, [57, 62, 64, 69], 1.45, 0.29)   # Asus4
    add_bass(buf, 0.00, 43, 0.65, 0.26)
    add_bass(buf, 1.50, 45, 0.65, 0.26)
    p1_notes = [74, 78, 81, 78, 83, 81, 78, 74, 76, 81, 85, 88]
    for i, t_s in enumerate(np.arange(0.0, 2.90, 0.25)):
        add_marimba(buf, float(t_s), p1_notes[i % len(p1_notes)], 0.30, 0.22, pan=(-0.24 if i % 2 == 0 else 0.24))
        if i % 2 == 1:
            add_hat(buf, rng, float(t_s), 0.10)

    # Phase 2: 3.0 - 7.0s (Gradual anticipation groove)
    p2_chords = [
        (3.0, [59, 62, 66, 69], 47),   # Bm7
        (4.5, [55, 59, 62, 66], 43),   # Gmaj7
        (6.0, [57, 62, 64, 69], 45),   # Asus4
    ]
    for st, ch, b in p2_chords:
        dur = 1.45 if st < 6.0 else 0.95
        add_warm_pad(buf, st, ch, dur, 0.30)
        add_bass(buf, st, b, 0.45, 0.30)
        add_bass(buf, st + 0.5, b + 12, 0.38, 0.24)
    for i, t_s in enumerate(np.arange(3.0, 6.90, 0.25)):
        if i % 2 == 0:
            add_kick(buf, float(t_s), 0.30)
        else:
            add_hat(buf, rng, float(t_s), 0.13)
        add_marimba(buf, float(t_s), [74, 78, 81, 86][i % 4] + (2 if t_s >= 5.0 else 0), 0.25, 0.22, pan=(0.22 if i % 2 else -0.22))

    # Phase 3: 7.0 - 12.0s (Ascending rhythmic step progression across 1..2..AND)
    p3_steps = [
        (7.0, [62, 66, 69, 74], 50, 0),    # D
        (8.5, [64, 68, 71, 76], 52, 2),    # E
        (10.0, [66, 69, 73, 78], 54, 4),   # F#m lift
        (11.25, [57, 62, 64, 69, 76], 45, 5), # A7sus4 build
    ]
    for st, ch, b, _ in p3_steps:
        dur = 1.45 if st < 11.0 else 0.72
        add_warm_pad(buf, st, ch, dur, 0.33)
        add_bass(buf, st, b, 0.42, 0.34)
    for i, t_s in enumerate(np.arange(7.0, 11.90, 0.25)):
        lift = 0 if t_s < 8.5 else (2 if t_s < 10.0 else 4)
        add_kick(buf, float(t_s), 0.36 if i % 2 == 0 else 0.22)
        add_hat(buf, rng, float(t_s) + 0.125, 0.15)
        add_marimba(buf, float(t_s), [74, 78, 81, 86][i % 4] + lift, 0.24, 0.25, pan=(-0.26 if i % 2 == 0 else 0.26))

    # Phase 4: 12.0 - 18.0s (Radiant D major payoff celebration)
    p4_bars = [
        (12.0, [62, 66, 69, 73, 78], 50),  # Dmaj9
        (13.5, [55, 59, 62, 66, 74], 43),  # Gmaj9
        (15.0, [57, 61, 64, 69, 76], 45),  # A6
        (16.5, [62, 66, 69, 74], 50),      # D
    ]
    for st, ch, b in p4_bars:
        add_warm_pad(buf, st, ch, 1.45, 0.36)
        add_bass(buf, st, b, 0.48, 0.36)
        add_bass(buf, st + 0.5, b + 12, 0.40, 0.28)
    # Extra sparkle chords right on Combo x4 (12.25s) & Row Clear #4 (15.90s)
    add_warm_pad(buf, 12.25, [74, 78, 81, 86], 0.90, 0.34)
    add_warm_pad(buf, 15.85, [74, 78, 81, 86, 90], 0.95, 0.34)

    payoff_mel = [86, 85, 81, 78, 81, 86, 90, 88, 86, 81, 78, 81]
    for i, t_s in enumerate(np.arange(12.0, 17.90, 0.25)):
        if i % 2 == 0:
            add_kick(buf, float(t_s), 0.38)
        else:
            add_hat(buf, rng, float(t_s), 0.16)
        add_marimba(buf, float(t_s), payoff_mel[i % len(payoff_mel)], 0.30, 0.27, pan=(-0.28 if i % 2 == 0 else 0.28))

    # Phase 5: 18.0 - 23.0s (Upbeat Dmaj9 branded resolve + smooth tail fade)
    add_warm_pad(buf, 18.0, [62, 66, 69, 73, 76], 2.1, 0.34)
    add_bass(buf, 18.0, 50, 0.60, 0.32)
    add_warm_pad(buf, 20.0, [55, 59, 62, 66, 74], 2.3, 0.30)
    add_bass(buf, 20.0, 43, 0.60, 0.28)
    end_mel = [86, 81, 78, 74, 78, 81, 86, 90, 86, 81, 78, 86]
    for i, t_s in enumerate(np.arange(18.0, 22.35, 0.25)):
        if i % 2 == 0 and t_s < 21.5:
            add_kick(buf, float(t_s), 0.28)
        decay = max(0.32, 1.0 - max(0.0, t_s - 21.0) * 0.42)
        add_marimba(buf, float(t_s), end_mel[i % len(end_mel)], 0.34, 0.22 * decay, pan=(-0.20 if i % 2 == 0 else 0.20))

    peak = float(np.max(np.abs(buf)))
    if peak > 0:
        buf = buf / peak * (10 ** (-3.0 / 20.0))

    fade_n = int(0.55 * SAMPLE_RATE)
    buf[-fade_n:, 0] *= np.linspace(1.0, 0.012, fade_n)
    buf[-fade_n:, 1] *= np.linspace(1.0, 0.012, fade_n)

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
    cat["assets"]["AUDIO_BPB_GROWTH_D07"] = {
        "asset_id": "AUDIO_BPB_GROWTH_D07",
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
        "energy_level": "curiosity_to_satisfying_payoff",
        "mood": ["curious", "building", "satisfying", "triumphant", "casual_gaming"],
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
            "license_source": "Pyapiras Studio Internal Synthesis (generate_bpb_day07_assets.py)",
            "commercial_use_allowed": True,
            "attribution_required": False,
        },
        "analyzed_at": datetime.now().isoformat(),
    }
    cat["total_assets"] = len(cat["assets"])
    with open(AUDIO_CATALOG_PATH, "w", encoding="utf-8") as f:
        json.dump(cat, f, indent=2)
    print(f"[OK] Registered AUDIO_BPB_GROWTH_D07 in {AUDIO_CATALOG_PATH}")


def stage_public_assets(bgm_path: str):
    os.makedirs(PUBLIC_DIR, exist_ok=True)
    shutil.copy2(bgm_path, os.path.join(PUBLIC_DIR, os.path.basename(bgm_path)))
    for sfx in SFX_SOURCES:
        shutil.copy2(sfx, os.path.join(PUBLIC_DIR, os.path.basename(sfx)))
    for icon_name in ("icon_block_game.png", "pyapiras_games_icon.png"):
        shutil.copy2(os.path.join(LOGOS_DIR, icon_name), os.path.join(PUBLIC_DIR, icon_name))

    ff = get_ffmpeg_cmd()

    # 1. Generated Clip 1A: relaxed office satisfaction smile (0.60s -> 1.20s @ 30fps, clean 945x1680 crop)
    gen_sat = os.path.join(PUBLIC_DIR, "day07_gen_satisfaction.mp4")
    subprocess.run(
        ff + [
            "-y",
            "-ss", "2.75",
            "-t", "0.60",
            "-i", GEN_COMMUTE_SRC,
            "-vf", "setpts=2.0*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,crop=945:1680:30:0,scale=1080:1920:flags=lanczos",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gen_sat,
        ],
        check=True, capture_output=True,
    )
    print(f"[OK] Staged {gen_sat} -> {inspect_media(gen_sat)['duration_seconds']}s")

    # 2. Generated Clip 1B: commuter reveals official Block Puzzle Burst splash screen (1.95s @ 30fps, clean crop)
    gen_splash = os.path.join(PUBLIC_DIR, "day07_gen_splash.mp4")
    subprocess.run(
        ff + [
            "-y",
            "-ss", "0.65",
            "-t", "1.95",
            "-i", GEN_SPLASH_SRC,
            "-vf", "fps=30,crop=945:1680:30:0,scale=1080:1920:flags=lanczos",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gen_splash,
        ],
        check=True, capture_output=True,
    )
    print(f"[OK] Staged {gen_splash} -> {inspect_media(gen_splash)['duration_seconds']}s")

    # 3. Authentic Raw Gameplay CFR30 slice: recording_2.mp4 t=23.63s -> 44.23s (~618 frames @ 30fps)
    gameplay_cfr30 = os.path.join(PUBLIC_DIR, "gameplay_day07_cfr30.mp4")
    subprocess.run(
        ff + [
            "-y",
            "-ss", "23.63",
            "-t", "20.60",
            "-i", GAMEPLAY_SOURCE,
            "-vf", "fps=30",
            "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gameplay_cfr30,
        ],
        check=True, capture_output=True,
    )
    print(f"[OK] Staged {gameplay_cfr30} -> {inspect_media(gameplay_cfr30)['duration_seconds']}s")


if __name__ == "__main__":
    out_bgm = synthesize_day07_bgm(BGM_OUT_PATH)
    print(f"[OK] Synthesized 23.0s 5-phase BGM: {out_bgm} ({os.path.getsize(out_bgm):,} bytes)")
    update_audio_catalog(out_bgm)
    stage_public_assets(out_bgm)
