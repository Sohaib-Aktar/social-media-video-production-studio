"""
generate_bpb_day10_assets.py — Synthesizes 27.0s high-energy milestone BGM,
registers audio asset AUDIO_BPB_GROWTH_D10 in data/audio_catalog.json,
and stages clean phone focus, cropped official splash reveal, CFR30 authentic
gameplay cascade slice (recording_1.mp4 t=64.53s..89.23s), SFX, and brand icons
for BPB_GROWTH_DAY_10 ("Think You're Good at Block Puzzles?").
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
    "bgm_growth_day10_milestone.wav",
)
PUBLIC_DIR = os.path.join(WORKSPACE_ROOT, "my-video", "public", "bpb_day10")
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
DURATION_SEC = 27.0


def midi_to_hz(midi: float) -> float:
    return 440.0 * (2.0 ** ((midi - 69.0) / 12.0))


def add_synth_pad(buf: np.ndarray, start_s: float, midis, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.minimum(1.0, t / 0.03) * np.exp(-t * 1.15)
    sum_w = np.zeros(n, dtype=np.float64)
    for m in midis:
        f = midi_to_hz(m)
        sum_w += (
            0.70 * np.sin(2 * np.pi * f * t)
            + 0.22 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 2.6)
            + 0.08 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t * 4.8)
        )
    out = (sum_w / max(1, len(midis))) * env * amp
    buf[i0:i0 + n, 0] += out * 0.72
    buf[i0:i0 + n, 1] += out * 0.69


def add_pluck(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float, pan: float = 0.0):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    env = np.minimum(1.0, t / 0.005)
    mono = (
        0.68 * np.sin(2 * np.pi * f * t) * np.exp(-t * 6.5)
        + 0.24 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 11.0)
        + 0.08 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t * 18.0)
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
    mono = (
        0.80 * np.sin(2 * np.pi * f * t)
        + 0.20 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 4.5)
    ) * env * amp
    buf[i0:i0 + n, 0] += mono * 0.707
    buf[i0:i0 + n, 1] += mono * 0.707


def add_punch_kick(buf: np.ndarray, start_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.16 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    freq = 48.0 + 95.0 * np.exp(-t * 32.0)
    phase = 2 * np.pi * np.cumsum(freq) / SAMPLE_RATE
    kick = np.sin(phase) * np.exp(-t * 14.0) * amp
    buf[i0:i0 + n, 0] += kick * 0.707
    buf[i0:i0 + n, 1] += kick * 0.707


def add_hihat(buf: np.ndarray, rng: np.random.Generator, start_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.045 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    noise = rng.normal(0.0, 1.0, n)
    hp = np.diff(noise, prepend=0.0) * 0.45
    env = np.exp(-t * 68.0) * amp
    buf[i0:i0 + n, 0] += hp * env * 0.74
    buf[i0:i0 + n, 1] += hp * env * 0.66


def synthesize_day10_bgm(out_path: str) -> str:
    """
    6-Phase high-energy 10-day milestone score @ 126 BPM (eighth-step ~0.238s):
      1. 0.0-3.0s   : Energetic challenge hook (Am7 -> Fmaj7 -> G6)
      2. 3.0-7.0s   : Focused puzzle groove (Dm9 -> Em7 -> Am7 -> G6)
      3. 7.0-12.0s  : Strategic tension build (Fmaj7 -> G6 -> Am7 -> E7)
      4. 12.0-19.0s : Peak cascade drop & accents @ 12.65s / 14.80s / 18.30s
      5. 19.0-23.0s : Competitive friend-challenge drive & accent @ 19.95s
      6. 23.0-27.0s : Confident upbeat milestone resolve + 0.55s tail fade
    """
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    n_samples = int(DURATION_SEC * SAMPLE_RATE)
    buf = np.zeros((n_samples, 2), dtype=np.float64)
    rng = np.random.default_rng(10102026)
    step = 60.0 / 126.0 / 2.0  # ~0.238s

    # Phase 1: 0.0 - 3.0s (Energetic Hook)
    add_synth_pad(buf, 0.00, [57, 60, 64, 67], 1.15, 0.34)  # Am7
    add_synth_pad(buf, 1.15, [53, 57, 60, 64], 0.95, 0.34)  # Fmaj7
    add_synth_pad(buf, 2.10, [55, 59, 62, 64], 0.90, 0.36)  # G6
    add_bass(buf, 0.00, 45, 0.55, 0.34)
    add_bass(buf, 1.15, 41, 0.55, 0.34)
    add_bass(buf, 2.10, 43, 0.55, 0.34)
    p1_notes = [81, 84, 88, 84, 79, 81, 84, 88, 91, 88, 84, 81, 88]
    for i, t_s in enumerate(np.arange(0.0, 2.95, step)):
        if i % 2 == 0:
            add_punch_kick(buf, float(t_s), 0.36)
        else:
            add_hihat(buf, rng, float(t_s), 0.14)
        add_pluck(buf, float(t_s), p1_notes[i % len(p1_notes)], 0.28, 0.24, pan=(-0.25 if i % 2 == 0 else 0.25))

    # Phase 2: 3.0 - 7.0s (Focused puzzle groove)
    p2_bars = [
        (3.0, [50, 53, 57, 60, 64], 38),  # Dm9
        (4.0, [52, 55, 59, 62], 40),      # Em7
        (5.0, [57, 60, 64, 67], 45),      # Am7
        (6.0, [55, 59, 62, 64], 43),      # G6
    ]
    for st, ch, b in p2_bars:
        add_synth_pad(buf, st, ch, 0.95, 0.30)
        add_bass(buf, st, b, 0.55, 0.32)
        add_bass(buf, st + 0.50, b + 12, 0.35, 0.22)
    p2_notes = [76, 81, 84, 81, 79, 83, 86, 83]
    for i, t_s in enumerate(np.arange(3.0, 6.90, step)):
        if i % 2 == 0:
            add_punch_kick(buf, float(t_s), 0.30)
        else:
            add_hihat(buf, rng, float(t_s), 0.13)
        add_pluck(buf, float(t_s), p2_notes[i % len(p2_notes)], 0.26, 0.20, pan=(-0.22 if i % 2 == 0 else 0.22))

    # Phase 3: 7.0 - 12.0s (Tension build)
    p3_bars = [
        (7.0, [53, 57, 60, 64], 41),      # Fmaj7
        (8.25, [55, 59, 62, 67], 43),     # G6
        (9.5, [57, 60, 64, 69], 45),      # Am
        (10.75, [52, 56, 59, 62], 40),    # E7
    ]
    for st, ch, b in p3_bars:
        add_synth_pad(buf, st, ch, 1.20, 0.34)
        add_bass(buf, st, b, 0.55, 0.34)
        add_bass(buf, st + 0.62, b + 12, 0.45, 0.26)
    p3_notes = [81, 84, 88, 86, 84, 88, 91, 93]
    for i, t_s in enumerate(np.arange(7.0, 11.95, step)):
        intensity = 1.0 + max(0.0, (float(t_s) - 9.0) * 0.12)
        if i % 2 == 0 or t_s >= 11.0:
            add_punch_kick(buf, float(t_s), 0.31 * min(intensity, 1.25))
        add_hihat(buf, rng, float(t_s) + 0.12, 0.14 * min(intensity, 1.3))
        add_pluck(buf, float(t_s), p3_notes[i % len(p3_notes)], 0.24, 0.22 * min(intensity, 1.2), pan=(-0.28 if i % 2 == 0 else 0.28))

    # Phase 4: 12.0 - 19.0s (Peak cascade payoff drop)
    p4_bars = [
        (12.0, [53, 57, 60, 64], 41),
        (13.75, [55, 59, 62, 64], 43),
        (15.5, [60, 64, 67, 71], 48),
        (17.25, [57, 60, 64, 67], 45),
    ]
    for st, ch, b in p4_bars:
        add_synth_pad(buf, st, ch, 1.65, 0.38)
        add_bass(buf, st, b, 0.55, 0.38)
        add_bass(buf, st + 0.85, b + 12, 0.45, 0.28)
    p4_mel = [88, 91, 93, 91, 88, 84, 88, 91, 96, 91, 88, 84]
    for i, t_s in enumerate(np.arange(12.0, 18.95, step)):
        if i % 2 == 0:
            add_punch_kick(buf, float(t_s), 0.40)
        else:
            add_hihat(buf, rng, float(t_s), 0.18)
        add_pluck(buf, float(t_s), p4_mel[i % len(p4_mel)], 0.30, 0.28, pan=(-0.28 if i % 2 == 0 else 0.28))

    # Cascade accent hits at 12.65s, 14.80s, 18.30s
    for acc_t, notes in [(12.65, [88, 93, 96]), (14.80, [91, 95, 98]), (18.30, [91, 96, 100])]:
        add_punch_kick(buf, acc_t, 0.44)
        for j, m in enumerate(notes):
            add_pluck(buf, acc_t + j * 0.03, m, 0.45, 0.30, pan=(-0.2 + j * 0.2))

    # Phase 5: 19.0 - 23.0s (Friend Challenge Drive + accent @ 19.95s)
    p5_bars = [
        (19.0, [53, 57, 60, 64], 41),
        (21.0, [55, 59, 62, 67], 43),
    ]
    for st, ch, b in p5_bars:
        add_synth_pad(buf, st, ch, 1.90, 0.36)
        add_bass(buf, st, b, 0.60, 0.35)
        add_bass(buf, st + 1.0, b + 12, 0.45, 0.26)
    add_punch_kick(buf, 19.95, 0.44)
    add_pluck(buf, 19.95, 96, 0.50, 0.32, pan=0.0)
    p5_mel = [84, 88, 91, 93, 91, 88, 84, 88]
    for i, t_s in enumerate(np.arange(19.0, 22.95, step)):
        if i % 2 == 0:
            add_punch_kick(buf, float(t_s), 0.36)
        else:
            add_hihat(buf, rng, float(t_s), 0.16)
        add_pluck(buf, float(t_s), p5_mel[i % len(p5_mel)], 0.28, 0.25, pan=(-0.22 if i % 2 == 0 else 0.22))

    # Phase 6: 23.0 - 27.0s (Upbeat resolve + tail fade)
    add_synth_pad(buf, 23.0, [60, 64, 67, 71, 74], 2.0, 0.36)  # Cmaj9
    add_bass(buf, 23.0, 48, 0.65, 0.34)
    add_synth_pad(buf, 25.0, [55, 59, 62, 64, 67], 1.9, 0.31)  # G13
    add_bass(buf, 25.0, 43, 0.65, 0.28)
    end_mel = [88, 91, 96, 91, 88, 84, 88, 91, 96]
    for i, t_s in enumerate(np.arange(23.0, 26.35, step)):
        if i % 2 == 0 and t_s < 25.4:
            add_punch_kick(buf, float(t_s), 0.30)
        decay = max(0.32, 1.0 - max(0.0, t_s - 25.0) * 0.42)
        add_pluck(buf, float(t_s), end_mel[i % len(end_mel)], 0.34, 0.23 * decay, pan=(-0.18 if i % 2 == 0 else 0.18))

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
    cat["assets"]["AUDIO_BPB_GROWTH_D10"] = {
        "asset_id": "AUDIO_BPB_GROWTH_D10",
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
        "bpm": 126.0,
        "energy_level": "energetic_milestone",
        "mood": ["energetic", "challenging", "strategic", "rewarding", "milestone"],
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
            "license_source": "Pyapiras Studio Internal Synthesis (generate_bpb_day10_assets.py)",
            "commercial_use_allowed": True,
            "attribution_required": False,
        },
        "analyzed_at": datetime.now().isoformat(),
    }
    cat["total_assets"] = len(cat["assets"])
    with open(AUDIO_CATALOG_PATH, "w", encoding="utf-8") as f:
        json.dump(cat, f, indent=2)
    print(f"[OK] Registered AUDIO_BPB_GROWTH_D10 in {AUDIO_CATALOG_PATH}")


def stage_public_assets(bgm_path: str):
    os.makedirs(PUBLIC_DIR, exist_ok=True)
    shutil.copy2(bgm_path, os.path.join(PUBLIC_DIR, os.path.basename(bgm_path)))
    for sfx in SFX_SOURCES:
        shutil.copy2(sfx, os.path.join(PUBLIC_DIR, os.path.basename(sfx)))
    for icon_name in ("icon_block_game.png", "pyapiras_games_icon.png"):
        shutil.copy2(os.path.join(LOGOS_DIR, icon_name), os.path.join(PUBLIC_DIR, icon_name))

    ff = get_ffmpeg_cmd()

    # 1. Rear phone pickup focus (7.53s - 8.13s, 1.5x optical minterpolate, clean crop)
    gen_focus = os.path.join(PUBLIC_DIR, "day10_gen_focus.mp4")
    subprocess.run(
        ff + [
            "-y", "-ss", "7.53", "-t", "0.60", "-i", GEN_COMMUTE_SRC,
            "-vf", "setpts=1.5*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,crop=945:1680:30:0,scale=1080:1920:flags=lanczos",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gen_focus,
        ],
        check=True, capture_output=True,
    )
    info_focus = inspect_media(gen_focus)
    print(f"[OK] Staged {gen_focus} -> {info_focus['duration_seconds']}s, {info_focus.get('nb_frames', 'n/a')} frames")

    # 2. Phone splash reveal (0.25s - 2.45s -> 2.20s = 66 frames, clean crop removing Gemini sparkle)
    gen_splash = os.path.join(PUBLIC_DIR, "day10_gen_splash.mp4")
    subprocess.run(
        ff + [
            "-y", "-ss", "0.25", "-t", "2.20", "-i", GEN_SPLASH_SRC,
            "-vf", "fps=30,crop=945:1680:30:0,scale=1080:1920:flags=lanczos",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gen_splash,
        ],
        check=True, capture_output=True,
    )
    info_splash = inspect_media(gen_splash)
    print(f"[OK] Staged {gen_splash} -> {info_splash['duration_seconds']}s, {info_splash.get('nb_frames', 'n/a')} frames")

    # 3. Authentic Raw Gameplay CFR30 cascade slice: recording_1.mp4 t=64.53s -> 89.23s (24.70s)
    gameplay_cfr30 = os.path.join(PUBLIC_DIR, "gameplay_day10_cfr30.mp4")
    subprocess.run(
        ff + [
            "-y", "-ss", "64.53", "-t", "24.70", "-i", GAMEPLAY_SOURCE,
            "-vf", "fps=30",
            "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-an",
            gameplay_cfr30,
        ],
        check=True, capture_output=True,
    )
    info_gp = inspect_media(gameplay_cfr30)
    print(f"[OK] Staged {gameplay_cfr30} -> {info_gp['duration_seconds']}s, {info_gp.get('nb_frames', 'n/a')} frames")


if __name__ == "__main__":
    out_bgm = synthesize_day10_bgm(BGM_OUT_PATH)
    print(f"[OK] Synthesized 27.0s 6-phase BGM: {out_bgm} ({os.path.getsize(out_bgm):,} bytes)")
    update_audio_catalog(out_bgm)
    stage_public_assets(out_bgm)
