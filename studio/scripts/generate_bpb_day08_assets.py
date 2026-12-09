"""
generate_bpb_day08_assets.py — Synthesizes 23.0s energetic 5-phase motivational BGM,
registers audio asset in studio catalog, and stages cropped generated clips,
CFR30 authentic high-score gameplay slice, SFX, and brand icons for BPB_GROWTH_DAY_08
("Can You Beat Your Previous Score?").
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
    "bgm_growth_day08_highscore.wav",
)
PUBLIC_DIR = os.path.join(WORKSPACE_ROOT, "my-video", "public", "bpb_day08")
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


def add_synth_chord(buf: np.ndarray, start_s: float, midis, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.minimum(1.0, t / 0.025) * np.exp(-t * 1.65)
    sum_w = np.zeros(n, dtype=np.float64)
    for m in midis:
        f = midi_to_hz(m)
        sum_w += (
            0.62 * np.sin(2 * np.pi * f * t)
            + 0.24 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 2.2)
            + 0.14 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t * 3.8)
        )
    out = (sum_w / max(1, len(midis))) * env * amp
    buf[i0:i0 + n, 0] += out * 0.72
    buf[i0:i0 + n, 1] += out * 0.69


def add_arp_pluck(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float, pan: float = 0.0):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    env = np.minimum(1.0, t / 0.004)
    mono = (
        0.72 * np.sin(2 * np.pi * f * t) * np.exp(-t * 6.2)
        + 0.20 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t * 14.0)
        + 0.08 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 8.5)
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
    env = np.minimum(1.0, t / 0.012) * np.exp(-t * 4.0)
    mono = (0.85 * np.sin(2 * np.pi * f * t) + 0.15 * np.sin(2 * np.pi * 2.0 * f * t)) * env * amp
    buf[i0:i0 + n, 0] += mono * 0.707
    buf[i0:i0 + n, 1] += mono * 0.707


def add_kick(buf: np.ndarray, start_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.14 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    freq = 48.0 + 98.0 * np.exp(-t * 32.0)
    phase = 2 * np.pi * np.cumsum(freq) / SAMPLE_RATE
    kick = np.sin(phase) * np.exp(-t * 14.0) * amp
    buf[i0:i0 + n, 0] += kick * 0.707
    buf[i0:i0 + n, 1] += kick * 0.707


def add_hat(buf: np.ndarray, rng: np.random.Generator, start_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.036 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    noise = rng.normal(0.0, 1.0, n)
    hp = np.diff(noise, prepend=0.0) * 0.45
    env = np.exp(-t * 70.0) * amp
    buf[i0:i0 + n, 0] += hp * env * 0.74
    buf[i0:i0 + n, 1] += hp * env * 0.66


def synthesize_day08_bgm(out_path: str):
    """
    5-Phase energetic 124 BPM score (beat = 0.4839s, eighth = 0.2419s):
      1. 0.0-3.0s  : Punchy synth/kick opening hook (Em -> G)
      2. 3.0-7.0s  : Motivational driving groove (C -> D -> Em)
      3. 7.0-12.0s : Upbeat arpeggio build (Am -> Bm -> C -> D)
      4. 12.0-18.0s: Achievement highlight peaking on 15.50s column clear (G -> Em -> C -> D)
      5. 18.0-23.0s: Energetic branded resolve + smooth 0.55s tail fade
    """
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    n_samples = int(DURATION_SEC * SAMPLE_RATE)
    buf = np.zeros((n_samples, 2), dtype=np.float64)
    rng = np.random.default_rng(8082026)
    step = 60.0 / 124.0 / 2.0  # ~0.2419s 8th note

    # Phase 1: 0.0 - 3.0s
    add_synth_chord(buf, 0.00, [52, 59, 64, 67], 1.40, 0.34)  # Em
    add_synth_chord(buf, 1.45, [55, 59, 62, 67], 1.45, 0.34)  # G
    p1_notes = [76, 79, 83, 86, 83, 79, 76, 83, 86, 88, 91, 86]
    for i, t_s in enumerate(np.arange(0.0, 2.90, step)):
        if i % 2 == 0:
            add_kick(buf, float(t_s), 0.38)
            add_bass(buf, float(t_s), 40 if t_s < 1.45 else 43, 0.28, 0.30)
        else:
            add_hat(buf, rng, float(t_s), 0.14)
        add_arp_pluck(buf, float(t_s), p1_notes[i % len(p1_notes)], 0.24, 0.24, pan=(-0.22 if i % 2 == 0 else 0.22))

    # Phase 2: 3.0 - 7.0s
    p2_chords = [
        (3.0, [48, 55, 60, 64], 36),   # C
        (4.2, [50, 57, 62, 66], 38),   # D
        (5.4, [52, 59, 64, 67], 40),   # Em
    ]
    for st, ch, b in p2_chords:
        add_synth_chord(buf, st, ch, 1.35, 0.31)
        add_bass(buf, st, b, 0.40, 0.32)
    for i, t_s in enumerate(np.arange(3.0, 6.90, step)):
        if i % 2 == 0:
            add_kick(buf, float(t_s), 0.35)
        else:
            add_hat(buf, rng, float(t_s), 0.14)
        add_arp_pluck(buf, float(t_s), [72, 76, 79, 83, 79, 76][i % 6] + (2 if t_s >= 4.2 else 0), 0.24, 0.23, pan=(0.24 if i % 2 else -0.24))

    # Phase 3: 7.0 - 12.0s
    p3_steps = [
        (7.0, [57, 60, 64, 69], 45),   # Am
        (8.3, [59, 62, 66, 71], 47),   # Bm
        (9.6, [60, 64, 67, 72], 48),   # C
        (10.8, [62, 66, 69, 74], 50),  # D lift
    ]
    for st, ch, b in p3_steps:
        add_synth_chord(buf, st, ch, 1.25, 0.33)
        add_bass(buf, st, b - 12, 0.38, 0.34)
    for i, t_s in enumerate(np.arange(7.0, 11.90, step)):
        lift = 0 if t_s < 8.3 else (2 if t_s < 9.6 else 4)
        add_kick(buf, float(t_s), 0.36 if i % 2 == 0 else 0.22)
        add_hat(buf, rng, float(t_s) + step * 0.5, 0.15)
        add_arp_pluck(buf, float(t_s), [76, 79, 81, 83][i % 4] + lift, 0.22, 0.24, pan=(-0.26 if i % 2 == 0 else 0.26))

    # Phase 4: 12.0 - 18.0s — Achievement Focus & SCORE 2,000 Column Clear @ 15.50s
    p4_bars = [
        (12.0, [55, 59, 62, 67, 74], 43),  # Gmaj9
        (13.8, [52, 59, 64, 67, 74], 40),  # Em7
        (15.4, [60, 64, 67, 71, 76], 48),  # Cmaj7 burst on 15.50s clear
        (16.7, [62, 66, 69, 74, 79], 50),  # Dadd11
    ]
    for st, ch, b in p4_bars:
        add_synth_chord(buf, st, ch, 1.65, 0.36)
        add_bass(buf, st, b, 0.45, 0.35)
    add_synth_chord(buf, 15.50, [67, 71, 74, 79, 83], 1.00, 0.36)
    p4_mel = [79, 83, 86, 91, 86, 83, 79, 83, 86, 88, 91, 86]
    for i, t_s in enumerate(np.arange(12.0, 17.90, step)):
        if i % 2 == 0:
            add_kick(buf, float(t_s), 0.38)
        else:
            add_hat(buf, rng, float(t_s), 0.16)
        add_arp_pluck(buf, float(t_s), p4_mel[i % len(p4_mel)], 0.28, 0.26, pan=(-0.25 if i % 2 == 0 else 0.25))

    # Phase 5: 18.0 - 23.0s — Energetic Branded Finish & Tail Fade
    add_synth_chord(buf, 18.0, [55, 59, 62, 66, 74], 2.1, 0.34)
    add_bass(buf, 18.0, 43, 0.60, 0.32)
    add_synth_chord(buf, 20.0, [62, 66, 69, 74, 79], 2.3, 0.30)
    add_bass(buf, 20.0, 50, 0.60, 0.28)
    p5_mel = [83, 86, 91, 86, 83, 79, 83, 86, 91, 86]
    for i, t_s in enumerate(np.arange(18.0, 22.35, step)):
        if i % 2 == 0 and t_s < 21.5:
            add_kick(buf, float(t_s), 0.30)
        decay = max(0.32, 1.0 - max(0.0, t_s - 21.0) * 0.42)
        add_arp_pluck(buf, float(t_s), p5_mel[i % len(p5_mel)], 0.30, 0.22 * decay, pan=(-0.20 if i % 2 == 0 else 0.20))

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
    cat["assets"]["AUDIO_BPB_GROWTH_D08"] = {
        "asset_id": "AUDIO_BPB_GROWTH_D08",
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
        "bpm": 124.0,
        "energy_level": "energetic_motivational",
        "mood": ["energetic", "motivational", "competitive", "upbeat", "casual_gaming"],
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
            "license_source": "Pyapiras Studio Internal Synthesis (generate_bpb_day08_assets.py)",
            "commercial_use_allowed": True,
            "attribution_required": False,
        },
        "analyzed_at": datetime.now().isoformat(),
    }
    cat["total_assets"] = len(cat["assets"])
    with open(AUDIO_CATALOG_PATH, "w", encoding="utf-8") as f:
        json.dump(cat, f, indent=2)
    print(f"[OK] Registered AUDIO_BPB_GROWTH_D08 in {AUDIO_CATALOG_PATH}")


def stage_public_assets(bgm_path: str):
    os.makedirs(PUBLIC_DIR, exist_ok=True)
    shutil.copy2(bgm_path, os.path.join(PUBLIC_DIR, os.path.basename(bgm_path)))
    for sfx in SFX_SOURCES:
        shutil.copy2(sfx, os.path.join(PUBLIC_DIR, os.path.basename(sfx)))
    for icon_name in ("icon_block_game.png", "pyapiras_games_icon.png"):
        shutil.copy2(os.path.join(LOGOS_DIR, icon_name), os.path.join(PUBLIC_DIR, icon_name))

    ff = get_ffmpeg_cmd()

    # 1. Generated Clip 1A: commuter raises & focuses on phone (0.60s -> ~0.83s @ 30fps, clean crop)
    gen_focus = os.path.join(PUBLIC_DIR, "day08_gen_focus.mp4")
    subprocess.run(
        ff + [
            "-y", "-ss", "7.53", "-t", "0.60", "-i", GEN_COMMUTE_SRC,
            "-vf", "setpts=1.5*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,crop=945:1680:30:0,scale=1080:1920:flags=lanczos",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gen_focus,
        ],
        check=True, capture_output=True,
    )
    print(f"[OK] Staged {gen_focus} -> {inspect_media(gen_focus)['duration_seconds']}s")

    # 2. Generated Clip 1B: commuter holds up official splash screen (2.20s @ 30fps, clean crop)
    gen_splash = os.path.join(PUBLIC_DIR, "day08_gen_splash.mp4")
    subprocess.run(
        ff + [
            "-y", "-ss", "0.25", "-t", "2.20", "-i", GEN_SPLASH_SRC,
            "-vf", "fps=30,crop=945:1680:30:0,scale=1080:1920:flags=lanczos",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gen_splash,
        ],
        check=True, capture_output=True,
    )
    print(f"[OK] Staged {gen_splash} -> {inspect_media(gen_splash)['duration_seconds']}s")

    # 3. Authentic Raw Gameplay CFR30 slice: recording_1.mp4 t=140.53s -> 161.13s (20.60s @ 30fps)
    gameplay_cfr30 = os.path.join(PUBLIC_DIR, "gameplay_day08_cfr30.mp4")
    subprocess.run(
        ff + [
            "-y", "-ss", "140.53", "-t", "20.60", "-i", GAMEPLAY_SOURCE,
            "-vf", "fps=30",
            "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gameplay_cfr30,
        ],
        check=True, capture_output=True,
    )
    print(f"[OK] Staged {gameplay_cfr30} -> {inspect_media(gameplay_cfr30)['duration_seconds']}s")


if __name__ == "__main__":
    out_bgm = synthesize_day08_bgm(BGM_OUT_PATH)
    print(f"[OK] Synthesized 23.0s 5-phase BGM: {out_bgm} ({os.path.getsize(out_bgm):,} bytes)")
    update_audio_catalog(out_bgm)
    stage_public_assets(out_bgm)
