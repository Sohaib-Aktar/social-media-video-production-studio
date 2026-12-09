"""
generate_bpb_day06_assets.py — Synthesizes 23.0s 5-phase suspense-to-payoff BGM,
registers audio asset in studio catalog, and stages cropped generated clips,
CFR30 authentic gameplay slice, critical board still, SFX, and brand icons
for BPB_GROWTH_DAY_06 ("The One Move That Changes Everything").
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
from PIL import Image

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from media_engine import get_ffmpeg_cmd

BGM_OUT_PATH = os.path.join(
    WORKSPACE_ROOT,
    "source_assets",
    "block-puzzle-burst",
    "music",
    "bgm_growth_day06_onemove.wav",
)
PUBLIC_DIR = os.path.join(WORKSPACE_ROOT, "my-video", "public", "bpb_day06")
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


def add_synth_brass(buf: np.ndarray, start_s: float, midis, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.minimum(1.0, t / 0.03) * np.exp(-t * 1.8)
    wave_sum = np.zeros(n, dtype=np.float64)
    for m in midis:
        f = midi_to_hz(m)
        wave_sum += (
            0.55 * np.sin(2 * np.pi * f * t)
            + 0.25 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 2.2)
            + 0.14 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t * 3.5)
            + 0.06 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t * 5.0)
        )
    out = (wave_sum / max(1, len(midis))) * env * amp
    buf[i0:i0 + n, 0] += out * 0.72
    buf[i0:i0 + n, 1] += out * 0.69


def add_marimba_pluck(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float, pan: float = 0.0):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    env = np.minimum(1.0, t / 0.005)
    mono = (
        0.74 * np.sin(2 * np.pi * f * t) * np.exp(-t * 6.5)
        + 0.20 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t * 16.0)
        + 0.06 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t * 9.0)
    ) * env * amp
    gl = np.sqrt(0.5 * (1.0 - pan))
    gr = np.sqrt(0.5 * (1.0 + pan))
    buf[i0:i0 + n, 0] += mono * gl
    buf[i0:i0 + n, 1] += mono * gr


def add_sub_pulse(buf: np.ndarray, start_s: float, midi: float, dur_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(dur_s * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f = midi_to_hz(midi)
    env = np.minimum(1.0, t / 0.015) * np.exp(-t * 4.2)
    mono = (0.85 * np.sin(2 * np.pi * f * t) + 0.15 * np.sin(2 * np.pi * 2.0 * f * t)) * env * amp
    buf[i0:i0 + n, 0] += mono * 0.707
    buf[i0:i0 + n, 1] += mono * 0.707


def add_kick(buf: np.ndarray, start_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.16 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    freq = 46.0 + 95.0 * np.exp(-t * 32.0)
    phase = 2 * np.pi * np.cumsum(freq) / SAMPLE_RATE
    kick = np.sin(phase) * np.exp(-t * 14.0) * amp
    buf[i0:i0 + n, 0] += kick * 0.707
    buf[i0:i0 + n, 1] += kick * 0.707


def add_hat(buf: np.ndarray, rng: np.random.Generator, start_s: float, amp: float):
    i0 = int(start_s * SAMPLE_RATE)
    n = min(int(0.038 * SAMPLE_RATE), len(buf) - i0)
    if i0 < 0 or n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    noise = rng.normal(0.0, 1.0, n)
    hp = np.diff(noise, prepend=0.0) * 0.45
    env = np.exp(-t * 68.0) * amp
    buf[i0:i0 + n, 0] += hp * env * 0.74
    buf[i0:i0 + n, 1] += hp * env * 0.66


def synthesize_day06_bgm(out_path: str):
    """
    5-Phase musical arc @ 120 BPM (0.50s / beat, 0.25s / 8th-note):
      1. 0.0-3.0s  : Energetic attention-grabbing brass/synth hook (Dm power motif)
      2. 3.0-7.0s  : Rising minor suspense ostinato (Dm -> Gm -> A7)
      3. 7.0-11.0s : Tense heartbeat sub-bass + crisp clock marimba ticks
      4. 11.0-18.0s: Triumphant major release (F -> Bb -> C -> F peaking at 12.95s & 14.85s)
      5. 18.0-23.0s: Upbeat branded major-9th resolve + smooth tail fade (22.45-23.0s)
    """
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    n_samples = int(DURATION_SEC * SAMPLE_RATE)
    buf = np.zeros((n_samples, 2), dtype=np.float64)
    rng = np.random.default_rng(6062026)

    # Phase 1: 0.0 - 3.0s — Energetic Opening Hook
    add_synth_brass(buf, 0.00, [50, 57, 62, 69], 1.35, 0.34)
    add_kick(buf, 0.00, 0.42)
    add_synth_brass(buf, 1.50, [53, 60, 65, 72], 1.35, 0.32)
    add_kick(buf, 1.50, 0.38)
    for idx, t_s in enumerate(np.arange(0.0, 2.85, 0.25)):
        note = [74, 77, 81, 79, 77, 74, 81, 84, 79, 77, 81, 86][idx % 12]
        add_marimba_pluck(buf, float(t_s), note, 0.28, 0.24, pan=(-0.22 if idx % 2 == 0 else 0.22))
        add_hat(buf, rng, float(t_s), 0.14)

    # Phase 2: 3.0 - 7.0s — Rising Minor Suspense Ostinato
    phase2_chords = [
        (3.0, [50, 53, 57, 62]),
        (4.0, [51, 55, 58, 63]),
        (5.0, [55, 58, 62, 67]),
        (6.0, [57, 61, 64, 69]),
    ]
    for st, ch in phase2_chords:
        add_synth_brass(buf, st, ch, 0.95, 0.26)
        add_sub_pulse(buf, st, ch[0] - 12, 0.45, 0.32)
        add_sub_pulse(buf, st + 0.5, ch[0] - 12, 0.45, 0.26)
        add_kick(buf, st, 0.34)

    ostinato = [62, 65, 69, 70, 69, 65, 72, 74]
    for i, t_s in enumerate(np.arange(3.0, 6.85, 0.25)):
        lift = 2 if t_s >= 5.0 else 0
        add_marimba_pluck(buf, float(t_s), ostinato[i % len(ostinato)] + lift, 0.24, 0.21 + 0.015 * (t_s - 3.0), pan=(0.25 if i % 2 else -0.25))
        add_hat(buf, rng, float(t_s) + 0.125, 0.12)

    # Phase 3: 7.0 - 11.0s — Critical Decision Heartbeat & Clock Ticks
    for beat_i in range(8):
        t_b = 7.0 + beat_i * 0.5
        add_sub_pulse(buf, t_b, 38 if beat_i < 4 else 40, 0.38, 0.38)
        add_kick(buf, t_b, 0.40)
        if beat_i in (3, 7):
            add_kick(buf, t_b + 0.25, 0.30)
        # Sharp decision clock tick on every 0.25s
        for sub in (0.0, 0.25):
            tick_note = 81 if (sub == 0.0) else 77
            add_marimba_pluck(buf, t_b + sub, tick_note + (2 if beat_i >= 4 else 0), 0.16, 0.22, pan=0.0)
            add_hat(buf, rng, t_b + sub, 0.13)
    add_synth_brass(buf, 9.0, [52, 57, 61, 64], 1.85, 0.25)

    # Phase 4: 11.0 - 18.0s — Triumphant Payoff & Chain Clear Release (F major / Bb / C / F)
    phase4_bars = [
        (11.0, [53, 57, 60, 65], 41),
        (12.5, [58, 62, 65, 70], 46),
        (14.0, [60, 64, 67, 72], 48),
        (15.5, [53, 57, 60, 65], 41),
        (17.0, [55, 60, 64, 67], 43),
    ]
    for st, ch, bass in phase4_bars:
        dur = 1.45 if st < 17.0 else 0.95
        add_synth_brass(buf, st, ch, dur, 0.36)
        add_sub_pulse(buf, st, bass, 0.48, 0.36)
        add_sub_pulse(buf, st + 0.5, bass + 12, 0.40, 0.28)
    # Extra sparkle accents right on Payoff #1 (~12.95s) & Chain Payoff #2 (~14.85s)
    add_synth_brass(buf, 12.90, [65, 69, 72, 77], 0.90, 0.34)
    add_synth_brass(buf, 14.80, [65, 69, 72, 77, 81], 1.10, 0.38)

    payoff_mel = [77, 81, 84, 86, 84, 81, 79, 77, 81, 84, 89, 86, 84, 81]
    for idx, t_s in enumerate(np.arange(11.0, 17.90, 0.25)):
        if idx % 2 == 0:
            add_kick(buf, float(t_s), 0.36)
        else:
            add_hat(buf, rng, float(t_s), 0.16)
        add_marimba_pluck(
            buf,
            float(t_s),
            payoff_mel[idx % len(payoff_mel)],
            0.32,
            0.26,
            pan=(-0.28 if idx % 2 == 0 else 0.28),
        )

    # Phase 5: 18.0 - 23.0s — Upbeat Branded Finish & Clean Tail Fade
    add_synth_brass(buf, 18.0, [53, 57, 60, 64, 67], 2.0, 0.33)  # Fmaj9
    add_sub_pulse(buf, 18.0, 41, 0.6, 0.32)
    add_synth_brass(buf, 20.0, [60, 64, 67, 72, 74], 2.3, 0.30)  # Cadd9
    add_sub_pulse(buf, 20.0, 48, 0.6, 0.28)
    end_mel = [77, 81, 84, 89, 84, 81, 77, 84, 81, 77, 84, 89]
    for idx, t_s in enumerate(np.arange(18.0, 22.30, 0.25)):
        if idx % 2 == 0 and t_s < 21.5:
            add_kick(buf, float(t_s), 0.30)
        add_marimba_pluck(
            buf,
            float(t_s),
            end_mel[idx % len(end_mel)],
            0.35,
            0.23 * max(0.35, 1.0 - max(0.0, t_s - 21.0) * 0.4),
            pan=(-0.20 if idx % 2 == 0 else 0.20),
        )

    # Normalize to -3 dBFS then clean 0.55s outro fade for AudioQC tail check
    peak = float(np.max(np.abs(buf)))
    if peak > 0:
        buf = buf / peak * (10 ** (-3.0 / 20.0))

    fade_n = int(0.55 * SAMPLE_RATE)
    buf[-fade_n:, 0] *= np.linspace(1.0, 0.015, fade_n)
    buf[-fade_n:, 1] *= np.linspace(1.0, 0.015, fade_n)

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
    cat["assets"]["AUDIO_BPB_GROWTH_D06"] = {
        "asset_id": "AUDIO_BPB_GROWTH_D06",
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
        "energy_level": "suspense_to_triumphant_payoff",
        "mood": ["suspenseful", "cinematic", "puzzle", "satisfying", "casual_gaming"],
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
            "license_source": "Pyapiras Studio Internal Synthesis (generate_bpb_day06_assets.py)",
            "commercial_use_allowed": True,
            "attribution_required": False,
        },
        "analyzed_at": datetime.now().isoformat(),
    }
    cat["total_assets"] = len(cat["assets"])
    with open(AUDIO_CATALOG_PATH, "w", encoding="utf-8") as f:
        json.dump(cat, f, indent=2)
    print(f"[OK] Registered AUDIO_BPB_GROWTH_D06 in {AUDIO_CATALOG_PATH}")


def stage_public_assets(bgm_path: str):
    os.makedirs(PUBLIC_DIR, exist_ok=True)
    shutil.copy2(bgm_path, os.path.join(PUBLIC_DIR, os.path.basename(bgm_path)))
    for sfx in SFX_SOURCES:
        shutil.copy2(sfx, os.path.join(PUBLIC_DIR, os.path.basename(sfx)))

    for icon_name in ("icon_block_game.png", "pyapiras_games_icon.png"):
        src_icon = os.path.join(LOGOS_DIR, icon_name)
        shutil.copy2(src_icon, os.path.join(PUBLIC_DIR, icon_name))

    ff = get_ffmpeg_cmd()

    # 1. Generated Clip 1A: commuter phone focus (0.60s slow-mo -> 0.90s @ 30fps, bottom Gemini sparkle cropped cleanly)
    gen_focus = os.path.join(PUBLIC_DIR, "day06_gen_focus.mp4")
    subprocess.run(
        ff + [
            "-y",
            "-ss", "7.53",
            "-t", "0.60",
            "-i", GEN_COMMUTE_SRC,
            "-vf", "setpts=1.5*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,crop=945:1680:30:0,scale=1080:1920:flags=lanczos",
            "-c:v", "libx264",
            "-crf", "15",
            "-preset", "fast",
            "-pix_fmt", "yuv420p",
            "-an",
            gen_focus,
        ],
        check=True,
    )
    print(f"[OK] Staged {gen_focus}")

    # 2. Generated Clip 1B: commuter holds up Block Puzzle Burst splash screen (2.20s @ 30fps, bottom Gemini sparkle cropped cleanly)
    gen_splash = os.path.join(PUBLIC_DIR, "day06_gen_splash.mp4")
    subprocess.run(
        ff + [
            "-y",
            "-ss", "0.25",
            "-t", "2.20",
            "-i", GEN_SPLASH_SRC,
            "-vf", "fps=30,crop=945:1680:30:0,scale=1080:1920:flags=lanczos",
            "-c:v", "libx264",
            "-crf", "15",
            "-preset", "fast",
            "-pix_fmt", "yuv420p",
            "-an",
            gen_splash,
        ],
        check=True,
    )
    print(f"[OK] Staged {gen_splash}")

    # 3. Authentic Raw Gameplay CFR30 slice: recording_2.mp4 t=41.60s -> 58.00s (492 frames @ 30fps)
    gameplay_cfr30 = os.path.join(PUBLIC_DIR, "gameplay_day06_cfr30.mp4")
    subprocess.run(
        ff + [
            "-y",
            "-ss", "41.60",
            "-t", "16.40",
            "-i", GAMEPLAY_SOURCE,
            "-vf", "fps=30",
            "-c:v", "libx264",
            "-crf", "16",
            "-preset", "fast",
            "-pix_fmt", "yuv420p",
            "-an",
            gameplay_cfr30,
        ],
        check=True,
    )
    print(f"[OK] Staged {gameplay_cfr30}")

    # 4. Exact critical-move still: frame 120 (src t=45.60s) from gameplay_day06_cfr30.mp4
    critical_png = os.path.join(PUBLIC_DIR, "critical_board_45_60s.png")
    subprocess.run(
        ff + [
            "-y",
            "-i", gameplay_cfr30,
            "-vf", r"select='eq(n\,120)'",
            "-vframes", "1",
            critical_png,
        ],
        check=True,
    )
    print(f"[OK] Extracted critical move board still: {critical_png}")


def inspect_staged_metrics():
    ff = get_ffmpeg_cmd()
    # Measure black phone screen bbox inside frame 30 of day06_gen_splash.mp4
    gen_splash = os.path.join(PUBLIC_DIR, "day06_gen_splash.mp4")
    tmp_png = os.path.join(PUBLIC_DIR, "_tmp_splash_f30.png")
    subprocess.run(
        ff + ["-y", "-i", gen_splash, "-vf", r"select='eq(n\,30)'", "-vframes", "1", tmp_png],
        capture_output=True, check=True,
    )
    arr = np.array(Image.open(tmp_png).convert("RGB"))
    black_mask = arr.max(axis=2) < 15
    ys, xs = np.where(black_mask[550:1700, 300:900])
    if len(xs):
        cx = int(300 + (xs.min() + xs.max()) / 2)
        cy = int(550 + (ys.min() + ys.max()) / 2)
        print(f"[MEASURE] day06_gen_splash phone black bbox: x={300+xs.min()}..{300+xs.max()}, y={550+ys.min()}..{550+ys.max()} | center=({cx}, {cy})")
    os.remove(tmp_png)

    # Verify exact frame events inside gameplay_day06_cfr30.mp4 (0..491)
    gp = os.path.join(PUBLIC_DIR, "gameplay_day06_cfr30.mp4")
    proc = subprocess.Popen(
        ff + ["-v", "error", "-i", gp, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        stdout=subprocess.PIPE,
    )
    W, H = 720, 1600
    fb = W * H * 3
    prev_tray = (0, 0, 0)
    print("[MEASURE] Exact gameplay events in gameplay_day06_cfr30.mp4:")
    for f_idx in range(492):
        raw = proc.stdout.read(fb)
        if len(raw) < fb:
            break
        im = np.frombuffer(raw, dtype=np.uint8).reshape((H, W, 3))
        white_px = int(np.sum((im[350:1080, 30:690, 0] > 235) & (im[350:1080, 30:690, 1] > 235) & (im[350:1080, 30:690, 2] > 235)))
        tray_l = int(np.sum(im[1280:1500, 40:250].max(axis=2) > 120))
        tray_m = int(np.sum(im[1280:1500, 250:470].max(axis=2) > 120))
        tray_r = int(np.sum(im[1280:1500, 470:680].max(axis=2) > 120))
        cur = (tray_l > 800, tray_m > 800, tray_r > 800)
        if white_px > 900 or cur != prev_tray:
            print(f"  gp_f={f_idx:03d} (src={41.60 + f_idx/30.0:.2f}s) | white_px={white_px:5d} | tray_active={cur} | counts=({tray_l},{tray_m},{tray_r})")
        prev_tray = cur
    proc.wait()


if __name__ == "__main__":
    out_bgm = synthesize_day06_bgm(BGM_OUT_PATH)
    print(f"[OK] Synthesized 23.0s 5-phase BGM: {out_bgm} ({os.path.getsize(out_bgm):,} bytes)")
    update_audio_catalog(out_bgm)
    stage_public_assets(out_bgm)
    inspect_staged_metrics()
