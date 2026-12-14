"""
generate_jamaati_day08_audio.py — Clean voice-only Bengali "Alhamdulillah x 3" audio
generator and voice-aligned timeline builder for Jamaati Post-Launch Day 08.

Uses acoustic speech-island detection (morphological gap bridging <= 180ms) rather than
character-alignment indices so syllables are NEVER sliced mid-word.
"""

import argparse
import base64
import json
import os
import shutil
import subprocess
import sys
import wave
from typing import List, Tuple

import numpy as np

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from media_engine import get_ffmpeg_cmd
from studio_paths import PROJECTS_DIR, REMOTION_DIR, load_studio_env

SAMPLE_RATE = 48000
FPS = 30
EXACT_SCRIPT = "আলহামদুলিল্লাহ।\nআলহামদুলিল্লাহ।\nআলহামদুলিল্লাহ।"

# Warm steady adult male candidates
DEFAULT_VOICE_ID = "nPczCjzI2devNBz1zQrb"  # Brian - Deep, Resonant and Comforting

LOGO_SOURCE = os.path.join(PROJECTS_DIR, "jamaati", "references", "jamaati_play_store_512.png")
PUBLIC_STAGE_DIR = os.path.join(REMOTION_DIR, "public", "jamaati_day08")
SCRATCH_DIR = (
    r"C:\Users\aktar\.gemini\antigravity\brain\728959e4-20b6-4866-8000-88e50abf2265"
    r"\scratch\day08"
)


def _run_ffmpeg(args: List[str]) -> None:
    cmd = get_ffmpeg_cmd() + args
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed ({res.returncode}):\n{' '.join(cmd)}\n{res.stderr}")


def _mp3_to_pcm_stereo(mp3_path: str, wav_path: str) -> np.ndarray:
    _run_ffmpeg([
        "-y", "-i", mp3_path,
        "-ar", str(SAMPLE_RATE),
        "-ac", "2",
        "-c:a", "pcm_s16le",
        wav_path,
    ])
    with wave.open(wav_path, "rb") as wf:
        frames = wf.readframes(wf.getnframes())
        arr = np.frombuffer(frames, dtype=np.int16).astype(np.float64) / 32768.0
        return arr.reshape(-1, 2)


def _apply_edge_fade(arr: np.ndarray, fade_ms: int = 18) -> np.ndarray:
    out = arr.copy()
    n = len(out)
    fn = min(n // 4, int(SAMPLE_RATE * fade_ms / 1000.0))
    if fn > 1:
        t = np.linspace(0.0, np.pi * 0.5, fn)
        ramp = np.sin(t) ** 2
        out[:fn, 0] *= ramp
        out[:fn, 1] *= ramp
        out[-fn:, 0] *= ramp[::-1]
        out[-fn:, 1] *= ramp[::-1]
    return out


def _detect_speech_islands(arr: np.ndarray, hop_ms: int = 10, bridge_ms: int = 180) -> List[Tuple[int, int]]:
    """Find contiguous speech islands in 10ms RMS frames, bridging intra-word dips <= 180ms."""
    hop = int(SAMPLE_RATE * hop_ms / 1000.0)
    mono = np.mean(arr, axis=1)
    n_frames = len(mono) // hop
    rms = np.array([
        float(np.sqrt(np.mean(mono[i * hop:(i + 1) * hop] ** 2)))
        for i in range(n_frames)
    ])
    noise_floor = float(np.percentile(rms, 15))
    thresh = max(0.004, noise_floor * 3.5)
    active = rms > thresh

    # Bridge short pauses <= bridge_ms inside a single word
    max_bridge = max(1, bridge_ms // hop_ms)
    closed = active.copy()
    i = 0
    while i < len(closed):
        if not closed[i]:
            j = i
            while j < len(closed) and not closed[j]:
                j += 1
            if i > 0 and j < len(closed) and (j - i) <= max_bridge:
                closed[i:j] = True
            i = j
        else:
            i += 1

    islands: List[Tuple[int, int]] = []
    i = 0
    while i < len(closed):
        if closed[i]:
            j = i
            while j < len(closed) and closed[j]:
                j += 1
            dur_ms = (j - i) * hop_ms
            if dur_ms >= 350:
                islands.append((i * hop, min(len(arr), j * hop)))
            i = j
        else:
            i += 1
    return islands


def _extract_island(arr: np.ndarray, start_idx: int, end_idx: int, prev_end: int, next_start: int) -> np.ndarray:
    lead = int(SAMPLE_RATE * 0.045)
    tail = int(SAMPLE_RATE * 0.110)
    i0 = max(prev_end, start_idx - lead)
    i1 = min(next_start, end_idx + tail)
    return _apply_edge_fade(arr[i0:i1], fade_ms=18)


def _level_match_rms(arr: np.ndarray, target_rms_db: float = -15.5, max_peak_db: float = -1.5) -> np.ndarray:
    mono = np.mean(arr, axis=1)
    active = mono[np.abs(mono) > 0.005]
    if len(active) < 100:
        active = mono
    rms = float(np.sqrt(np.mean(active ** 2))) + 1e-12
    target_rms = 10.0 ** (target_rms_db / 20.0)
    scaled = arr * (target_rms / rms)
    peak = float(np.max(np.abs(scaled))) + 1e-12
    max_peak = 10.0 ** (max_peak_db / 20.0)
    if peak > max_peak:
        scaled = scaled * (max_peak / peak)
    return scaled


def _write_wav(path: str, buf: np.ndarray) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    pcm = np.clip(buf * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())


def _place_pcm(dst: np.ndarray, src: np.ndarray, start_sec: float) -> float:
    i0 = max(0, int(round(start_sec * SAMPLE_RATE)))
    avail = len(dst) - i0
    if avail <= 0:
        return start_sec
    n = min(len(src), avail)
    dst[i0:i0 + n] += src[:n]
    return round((i0 + n) / float(SAMPLE_RATE), 3)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Day 08 voice-only Alhamdulillah x3 audio")
    parser.add_argument("--voice-id", default=DEFAULT_VOICE_ID, help="ElevenLabs voice ID")
    parser.add_argument("--reuse-raw", action="store_true", help="Reuse cached raw WAV in scratch without API call")
    args = parser.parse_args()

    os.makedirs(SCRATCH_DIR, exist_ok=True)
    os.makedirs(PUBLIC_STAGE_DIR, exist_ok=True)

    raw_mp3 = os.path.join(SCRATCH_DIR, f"raw_{args.voice_id[:8]}.mp3")
    raw_wav = os.path.join(SCRATCH_DIR, f"raw_{args.voice_id[:8]}.wav")

    if args.reuse_raw and os.path.exists(raw_mp3):
        print(f"Reusing cached raw MP3: {raw_mp3}")
    else:
        load_studio_env()
        api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError("ELEVENLABS_API_KEY is missing from environment / .env.")

        from elevenlabs.client import ElevenLabs
        client = ElevenLabs(api_key=api_key)

        print(f"Synthesizing exact 3-repetition script with ElevenLabs eleven_v3, voice_id={args.voice_id}...")
        resp = client.text_to_speech.convert_with_timestamps(
            voice_id=args.voice_id,
            text=EXACT_SCRIPT,
            model_id="eleven_v3",
            output_format="mp3_44100_128",
        )
        with open(raw_mp3, "wb") as fh:
            fh.write(base64.b64decode(resp.audio_base_64))

    full_pcm = _mp3_to_pcm_stereo(raw_mp3, raw_wav)
    islands = _detect_speech_islands(full_pcm, hop_ms=10, bridge_ms=180)
    print(f"Detected {len(islands)} acoustic speech island(s): {[(round(a/SAMPLE_RATE, 3), round(b/SAMPLE_RATE, 3)) for a, b in islands]}")

    if len(islands) != 3:
        # Retry with tighter bridge (120ms) before failing
        islands = _detect_speech_islands(full_pcm, hop_ms=10, bridge_ms=120)
        print(f"Retry 120ms bridge -> {len(islands)} island(s): {[(round(a/SAMPLE_RATE, 3), round(b/SAMPLE_RATE, 3)) for a, b in islands]}")
    if len(islands) != 3:
        raise RuntimeError(f"Expected 3 acoustic speech islands, got {len(islands)}: {islands}")

    mid01 = (islands[0][1] + islands[1][0]) // 2
    mid12 = (islands[1][1] + islands[2][0]) // 2

    rep1 = _level_match_rms(_extract_island(full_pcm, islands[0][0], islands[0][1], 0, mid01))
    rep2 = _level_match_rms(_extract_island(full_pcm, islands[1][0], islands[1][1], mid01, mid12))
    rep3 = _level_match_rms(_extract_island(full_pcm, islands[2][0], islands[2][1], mid12, len(full_pcm)))

    d1 = round(len(rep1) / float(SAMPLE_RATE), 3)
    d2 = round(len(rep2) / float(SAMPLE_RATE), 3)
    d3 = round(len(rep3) / float(SAMPLE_RATE), 3)

    _write_wav(os.path.join(SCRATCH_DIR, "rep1.wav"), rep1)
    _write_wav(os.path.join(SCRATCH_DIR, "rep2.wav"), rep2)
    _write_wav(os.path.join(SCRATCH_DIR, "rep3.wav"), rep3)

    rep1_start = 1.00
    rep1_end = round(rep1_start + d1, 3)

    target_voice_span = 9.70
    gap_sec = round(max(1.45, min(2.75, (target_voice_span - (d1 + d2 + d3)) / 2.0)), 3)

    rep2_start = round(rep1_end + gap_sec, 3)
    rep2_end = round(rep2_start + d2, 3)

    rep3_start = round(rep2_end + gap_sec, 3)
    rep3_end = round(rep3_start + d3, 3)

    end_card_start = round(rep3_end + 0.55, 3)
    dissolve_sec = 0.45
    total_duration_sec = round(end_card_start + dissolve_sec + 3.10, 2)
    total_frames = int(round(total_duration_sec * FPS))
    total_duration_sec = round(total_frames / float(FPS), 3)

    master_buf = np.zeros((int(round(total_duration_sec * SAMPLE_RATE)), 2), dtype=np.float64)
    _place_pcm(master_buf, rep1, rep1_start)
    _place_pcm(master_buf, rep2, rep2_start)
    _place_pcm(master_buf, rep3, rep3_start)

    stage_wav = os.path.join(PUBLIC_STAGE_DIR, "narration_day08_voice_only.wav")
    _write_wav(stage_wav, master_buf)
    shutil.copy2(stage_wav, os.path.join(SCRATCH_DIR, "narration_day08_voice_only.wav"))
    shutil.copy2(LOGO_SOURCE, os.path.join(PUBLIC_STAGE_DIR, "jamaati_play_store_512.png"))

    timing = {
        "voice_id": args.voice_id,
        "model_id": "eleven_v3",
        "fps": FPS,
        "total_duration_sec": total_duration_sec,
        "total_frames": total_frames,
        "gap_between_reps_sec": gap_sec,
        "reps": [
            {"index": 1, "start_sec": rep1_start, "end_sec": rep1_end, "duration_sec": d1, "start_frame": int(round(rep1_start * FPS))},
            {"index": 2, "start_sec": rep2_start, "end_sec": rep2_end, "duration_sec": d2, "start_frame": int(round(rep2_start * FPS))},
            {"index": 3, "start_sec": rep3_start, "end_sec": rep3_end, "duration_sec": d3, "start_frame": int(round(rep3_start * FPS))},
        ],
        "end_card": {
            "start_sec": end_card_start,
            "start_frame": int(round(end_card_start * FPS)),
            "dissolve_sec": dissolve_sec,
            "dissolve_frames": int(round(dissolve_sec * FPS)),
            "fully_visible_sec": round(total_duration_sec - (end_card_start + dissolve_sec), 3),
        },
        "trailing_silence_sec": round(total_duration_sec - rep3_end, 3),
    }

    timing_path = os.path.join(SCRATCH_DIR, "day08_timing.json")
    with open(timing_path, "w", encoding="utf-8") as f:
        json.dump(timing, f, ensure_ascii=False, indent=2)

    print(json.dumps(timing, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
