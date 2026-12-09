"""
generate_bpb_day09_assets.py — Synthesizes 23.0s warm lofi-to-playful 5-phase BGM,
registers audio asset in studio catalog, and stages same-character lifestyle clips,
cropped splash reveal, CFR30 authentic gameplay slice, SFX, and brand icons
for BPB_GROWTH_DAY_09 ("POV: You Found Your New Favourite Break").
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
    "bgm_growth_day09_favbreak.wav",
)
PUBLIC_DIR = os.path.join(WORKSPACE_ROOT, "my-video", "public", "bpb_day09")
AUDIO_CATALOG_PATH = os.path.join(WORKSPACE_ROOT, "data", "audio_catalog.json")

GEN_COMMUTE_SRC = os.path.join(WORKSPACE_ROOT, "my-video", "public", "lifestyle_commute_cfr30.mp4")
GEN_SPLASH_SRC = os.path.join(WORKSPACE_ROOT, "my-video", "public", "lifestyle_splash_cfr30.mp4")
GAMEPLAY_SOURCE = os.path.join(
    WORKSPACE_ROOT,
    "source_assets",
    "block-puzzle-burst",
    "gameplay",
    "recording_1.mp4",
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


def add_epiano_chord(buf: np.ndarray, start_s: float, midis, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.minimum(1.0, t / 0.035) * np.exp(-t * 1.25)
    sum_w = np.zeros(n, dtype=np.float64)
    for m in midis:
        f = midi_to_hz(m)
        sum_w += (
            0.78 * np.sin(2 * np.pi * f * t)
            + 0.16 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 3.0)
            + 0.06 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t * 5.5)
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
    env = np.minimum(1.0, t / 0.006)
    mono = (
        0.74 * np.sin(2 * np.pi * f * t) * np.exp(-t * 5.8)
        + 0.20 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t * 15.0)
        + 0.06 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 9.0)
    ) * env * amp
    gl = np.sqrt(0.5 * (1.0 - pan))
    gr = np.sqrt(0.5 * (1.0 + pan))
    buf[i0:i0 + n, 0] += mono * gl
    buf[i0:i0 + n, 1] += mono * gr


def add_warm_bass(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    env = np.minimum(1.0, t / 0.02) * np.exp(-t * 3.4)
    mono = (0.86 * np.sin(2 * np.pi * f * t) + 0.14 * np.sin(2 * np.pi * 2.0 * f * t)) * env * amp
    buf[i0:i0 + n, 0] += mono * 0.707
    buf[i0:i0 + n, 1] += mono * 0.707


def add_soft_kick(buf: np.ndarray, start_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.15 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    freq = 45.0 + 78.0 * np.exp(-t * 28.0)
    phase = 2 * np.pi * np.cumsum(freq) / SAMPLE_RATE
    kick = np.sin(phase) * np.exp(-t * 13.0) * amp
    buf[i0:i0 + n, 0] += kick * 0.707
    buf[i0:i0 + n, 1] += kick * 0.707


def add_shaker(buf: np.ndarray, rng: np.random.Generator, start_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.042 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    noise = rng.normal(0.0, 1.0, n)
    hp = np.diff(noise, prepend=0.0) * 0.42
    env = np.exp(-t * 62.0) * amp
    buf[i0:i0 + n, 0] += hp * env * 0.74
    buf[i0:i0 + n, 1] += hp * env * 0.66


def synthesize_day09_bgm(out_path: str):
    """
    5-Phase warm lifestyle-to-playful score @ ~114 BPM (step = 0.263s):
      1. 0.0-3.0s  : Relatable light modern e-piano hook (Fmaj7 -> G6)
      2. 3.0-7.0s  : Relaxed comfortable groove (Em7 -> Am7 -> Dm7 -> G7)
      3. 7.0-11.0s : Warm curiosity lift as phone reveals splash (Cmaj7 -> Fmaj7 -> G6)
      4. 11.0-18.0s: Upbeat playful puzzle-break groove (Cmaj7 -> Am7 -> Fmaj7 -> G6)
      5. 18.0-23.0s: Positive branded resolve + smooth 0.55s tail fade
    """
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    n_samples = int(DURATION_SEC * SAMPLE_RATE)
    buf = np.zeros((n_samples, 2), dtype=np.float64)
    rng = np.random.default_rng(9092026)
    step = 60.0 / 114.0 / 2.0  # ~0.263s

    # Phase 1: 0.0 - 3.0s
    add_epiano_chord(buf, 0.00, [53, 57, 60, 64], 1.45, 0.34)   # Fmaj7
    add_epiano_chord(buf, 1.50, [55, 59, 62, 64], 1.45, 0.34)   # G6
    add_warm_bass(buf, 0.00, 41, 0.70, 0.28)
    add_warm_bass(buf, 1.50, 43, 0.70, 0.28)
    p1_notes = [76, 79, 84, 79, 77, 76, 74, 79, 83, 84, 79, 76]
    for i, t_s in enumerate(np.arange(0.0, 2.90, step)):
        if i % 2 == 0:
            add_soft_kick(buf, float(t_s), 0.26)
        else:
            add_shaker(buf, rng, float(t_s), 0.10)
        add_marimba(buf, float(t_s), p1_notes[i % len(p1_notes)], 0.30, 0.19, pan=(-0.22 if i % 2 == 0 else 0.22))

    # Phase 2: 3.0 - 7.0s (Relaxed personal break)
    p2_chords = [
        (3.0, [52, 55, 59, 62], 40),   # Em7
        (4.0, [57, 60, 64, 67], 45),   # Am7
        (5.0, [50, 53, 57, 60], 38),   # Dm7
        (6.0, [55, 59, 62, 65], 43),   # G7
    ]
    for st, ch, b in p2_chords:
        add_epiano_chord(buf, st, ch, 0.95, 0.32)
        add_warm_bass(buf, st, b, 0.55, 0.30)
        add_soft_kick(buf, st, 0.28)
        add_shaker(buf, rng, st + 0.25, 0.11)
        add_soft_kick(buf, st + 0.50, 0.22)
        add_shaker(buf, rng, st + 0.75, 0.11)

    # Phase 3: 7.0 - 11.0s (Phone pickup & splash cue)
    add_epiano_chord(buf, 7.0, [60, 64, 67, 71], 1.45, 0.34)   # Cmaj7
    add_warm_bass(buf, 7.0, 48, 0.65, 0.30)
    add_epiano_chord(buf, 8.5, [53, 57, 60, 64], 1.25, 0.34)   # Fmaj7
    add_warm_bass(buf, 8.5, 41, 0.60, 0.30)
    add_epiano_chord(buf, 9.8, [55, 59, 62, 64], 1.15, 0.35)   # G6
    add_warm_bass(buf, 9.8, 43, 0.60, 0.30)
    for i, t_s in enumerate(np.arange(7.0, 10.90, step)):
        if i % 2 == 0:
            add_soft_kick(buf, float(t_s), 0.30)
        else:
            add_shaker(buf, rng, float(t_s), 0.13)
        add_marimba(buf, float(t_s), [76, 79, 83, 84][i % 4], 0.26, 0.22, pan=(-0.24 if i % 2 == 0 else 0.24))

    # Phase 4: 11.0 - 18.0s (Upbeat playful puzzle break)
    p4_bars = [
        (11.0, [60, 64, 67, 71], 48),   # Cmaj7
        (12.8, [57, 60, 64, 67], 45),   # Am7
        (14.5, [53, 57, 60, 64], 41),   # Fmaj7
        (16.2, [55, 59, 62, 64], 43),   # G6
    ]
    for st, ch, b in p4_bars:
        add_epiano_chord(buf, st, ch, 1.65, 0.34)
        add_warm_bass(buf, st, b, 0.55, 0.34)
        add_warm_bass(buf, st + 0.8, b + 12, 0.45, 0.24)
    p4_mel = [79, 84, 83, 79, 76, 79, 84, 88, 84, 83, 79, 84]
    for i, t_s in enumerate(np.arange(11.0, 17.90, step)):
        if i % 2 == 0:
            add_soft_kick(buf, float(t_s), 0.34)
        else:
            add_shaker(buf, rng, float(t_s), 0.15)
        add_marimba(buf, float(t_s), p4_mel[i % len(p4_mel)], 0.30, 0.25, pan=(-0.26 if i % 2 == 0 else 0.26))

    # Phase 5: 18.0 - 23.0s (Positive branded resolve + smooth tail fade)
    add_epiano_chord(buf, 18.0, [60, 64, 67, 71, 74], 2.1, 0.35)  # Cmaj9
    add_warm_bass(buf, 18.0, 48, 0.65, 0.32)
    add_epiano_chord(buf, 20.0, [53, 57, 60, 64, 67], 2.3, 0.31)  # Fmaj9
    add_warm_bass(buf, 20.0, 41, 0.65, 0.28)
    end_mel = [84, 83, 79, 76, 79, 84, 88, 84, 79, 84]
    for i, t_s in enumerate(np.arange(18.0, 22.35, step)):
        if i % 2 == 0 and t_s < 21.4:
            add_soft_kick(buf, float(t_s), 0.28)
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
    cat["assets"]["AUDIO_BPB_GROWTH_D09"] = {
        "asset_id": "AUDIO_BPB_GROWTH_D09",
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
        "bpm": 114.0,
        "energy_level": "relaxed_to_playful",
        "mood": ["relatable", "warm", "relaxed", "playful", "casual_gaming"],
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
            "license_source": "Pyapiras Studio Internal Synthesis (generate_bpb_day09_assets.py)",
            "commercial_use_allowed": True,
            "attribution_required": False,
        },
        "analyzed_at": datetime.now().isoformat(),
    }
    cat["total_assets"] = len(cat["assets"])
    with open(AUDIO_CATALOG_PATH, "w", encoding="utf-8") as f:
        json.dump(cat, f, indent=2)
    print(f"[OK] Registered AUDIO_BPB_GROWTH_D09 in {AUDIO_CATALOG_PATH}")


def stage_public_assets(bgm_path: str):
    os.makedirs(PUBLIC_DIR, exist_ok=True)
    shutil.copy2(bgm_path, os.path.join(PUBLIC_DIR, os.path.basename(bgm_path)))
    for sfx in SFX_SOURCES:
        shutil.copy2(sfx, os.path.join(PUBLIC_DIR, os.path.basename(sfx)))
    for icon_name in ("icon_block_game.png", "pyapiras_games_icon.png"):
        shutil.copy2(os.path.join(LOGOS_DIR, icon_name), os.path.join(PUBLIC_DIR, icon_name))

    ff = get_ffmpeg_cmd()

    # 1. Office fatigue & breather (0.00s - 3.20s -> >= 90 frames, clean crop removing Gemini sparkle)
    gen_office = os.path.join(PUBLIC_DIR, "day09_gen_office.mp4")
    subprocess.run(
        ff + [
            "-y", "-ss", "0.00", "-t", "3.20", "-i", GEN_COMMUTE_SRC,
            "-vf", "fps=30,crop=945:1680:30:0,scale=1080:1920:flags=lanczos",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gen_office,
        ],
        check=True, capture_output=True,
    )
    print(f"[OK] Staged {gen_office} -> {inspect_media(gen_office)['duration_seconds']}s")

    # 2. Evening commute breather (3.55s - 7.60s -> >= 120 frames, crop removes metro sign & sparkle)
    gen_commute = os.path.join(PUBLIC_DIR, "day09_gen_commute.mp4")
    subprocess.run(
        ff + [
            "-y", "-ss", "3.55", "-t", "4.05", "-i", GEN_COMMUTE_SRC,
            "-vf", "fps=30,crop=864:1536:0:80,scale=1080:1920:flags=lanczos",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gen_commute,
        ],
        check=True, capture_output=True,
    )
    print(f"[OK] Staged {gen_commute} -> {inspect_media(gen_commute)['duration_seconds']}s")

    # 3. Phone pickup & focus (7.53s - 8.13s -> ~1.3s slowed smoothly, rear camera only)
    gen_phone = os.path.join(PUBLIC_DIR, "day09_gen_phone.mp4")
    subprocess.run(
        ff + [
            "-y", "-ss", "7.53", "-t", "0.60", "-i", GEN_COMMUTE_SRC,
            "-vf", "setpts=2.2*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,crop=945:1680:30:0,scale=1080:1920:flags=lanczos",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gen_phone,
        ],
        check=True, capture_output=True,
    )
    print(f"[OK] Staged {gen_phone} -> {inspect_media(gen_phone)['duration_seconds']}s")

    # 4. Phone splash reveal (0.00s - 2.67s, 80 frames, clean crop removing Gemini sparkle)
    gen_splash = os.path.join(PUBLIC_DIR, "day09_gen_splash.mp4")
    subprocess.run(
        ff + [
            "-y", "-ss", "0.00", "-t", "2.67", "-i", GEN_SPLASH_SRC,
            "-vf", "fps=30,crop=945:1680:30:0,scale=1080:1920:flags=lanczos",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gen_splash,
        ],
        check=True, capture_output=True,
    )
    print(f"[OK] Staged {gen_splash} -> {inspect_media(gen_splash)['duration_seconds']}s")

    # 5. Authentic Raw Gameplay CFR30 slice: recording_1.mp4 t=83.33s -> 96.33s (13.00s, unused in Days 1-8)
    gameplay_cfr30 = os.path.join(PUBLIC_DIR, "gameplay_day09_cfr30.mp4")
    subprocess.run(
        ff + [
            "-y", "-ss", "83.33", "-t", "13.00", "-i", GAMEPLAY_SOURCE,
            "-vf", "fps=30",
            "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gameplay_cfr30,
        ],
        check=True, capture_output=True,
    )
    print(f"[OK] Staged {gameplay_cfr30} -> {inspect_media(gameplay_cfr30)['duration_seconds']}s")


if __name__ == "__main__":
    out_bgm = synthesize_day09_bgm(BGM_OUT_PATH)
    print(f"[OK] Synthesized 23.0s 5-phase BGM: {out_bgm} ({os.path.getsize(out_bgm):,} bytes)")
    update_audio_catalog(out_bgm)
    stage_public_assets(out_bgm)
