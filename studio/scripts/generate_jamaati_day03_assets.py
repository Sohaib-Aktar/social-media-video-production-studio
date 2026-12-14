"""
generate_jamaati_day03_assets.py — Day 03 asset generator for Jamaati Post-Launch
("Historic Kahani of Tasbih-e-Fatimi + Multi-Feature App Play").
"""

import argparse
import base64
import json
import os
import shutil
import subprocess
import sys
import wave
from typing import Any, Dict, List

import numpy as np

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from media_engine import get_ffmpeg_cmd, inspect_media
from studio_paths import PROJECTS_DIR, REMOTION_DIR, load_studio_env

SAMPLE_RATE = 48000
FPS = 30
DEFAULT_VOICE_ID = "cjVigY5qzO86Huf0OWal"  # Eric - Smooth, Trustworthy

SCRIPT_TEXT = (
    "জানেন কি, ঘুমোতে যাওয়ার আগে ৩৩ বার সুবহানাল্লাহ, ৩৩ বার আলহামদুলিল্লাহ আর ৩৪ বার আল্লাহু আকবার পড়ার সুন্দর ইতিহাসটা কী? "
    "একসময় ঘরের কঠিন পরিশ্রমে ক্লান্ত হয়ে হযরত ফাতিমা (রাঃ) নবীজি (সাঃ)-এর কাছে একজন সাহায্যকারী চেয়েছিলেন। "
    "নবীজি (সাঃ) রাতে তাঁর ও হযরত আলী (রাঃ)-এর কাছে এসে বললেন— “আমি কি তোমাদের এর চেয়েও উত্তম কিছু দেব?” আর তিনি শেখালেন তসবিহ-এ-ফাতিমী। "
    "রাতে আলো নিভিয়ে শান্ত মনে সেই আমল করতেই বানানো হয়েছে Jamaati—ডিজিটাল তসবিহ অ্যাপ। "
    "Google Play-তে Jamaati লিখে খুঁজে নিন।"
)

SOURCE_VIDEO = os.path.join(PROJECTS_DIR, "jamaati", "references", "Record_2026-12-11-16-46-11.mp4")
GREEN_SHOT = os.path.join(PROJECTS_DIR, "jamaati", "references", "Screenshot_2026-12-06-08-07-22-49_45ab6a73dda2746d186b81d4c52a5f1a.jpg")
GOLD_SHOT = os.path.join(PROJECTS_DIR, "jamaati", "references", "Screenshot_2026-12-06-08-08-20-10_45ab6a73dda2746d186b81d4c52a5f1a.jpg")
LOGO_SOURCE = os.path.join(PROJECTS_DIR, "jamaati", "references", "jamaati_play_store_512.png")

PUBLIC_STAGE_DIR = os.path.join(REMOTION_DIR, "public", "jamaati_day03")
SCRATCH_DIR = (
    r"C:\Users\aktar\.gemini\antigravity\brain\728959e4-20b6-4866-8000-88e50abf2265"
    r"\scratch\day03"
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


def _write_wav(path: str, buf: np.ndarray) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    pcm = np.clip(buf * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())


def _add_gentle_room_tone_and_pad(arr: np.ndarray, pad_lead_sec: float, pad_tail_sec: float) -> np.ndarray:
    lead_n = int(round(pad_lead_sec * SAMPLE_RATE))
    tail_n = int(round(pad_tail_sec * SAMPLE_RATE))
    total_n = lead_n + len(arr) + tail_n
    out = np.zeros((total_n, 2), dtype=np.float64)
    out[lead_n:lead_n + len(arr)] = arr

    t = np.arange(total_n, dtype=np.float64) / SAMPLE_RATE
    tone = (0.65 * np.sin(2 * np.pi * 110.0 * t) + 0.35 * np.sin(2 * np.pi * 165.0 * t)) * 0.008
    fade_n = min(total_n // 4, int(0.25 * SAMPLE_RATE))
    if fade_n > 0:
        tone[:fade_n] *= np.linspace(0.0, 1.0, fade_n)
        tone[-fade_n:] *= np.linspace(1.0, 0.05, fade_n)
    out[:, 0] += tone
    out[:, 1] += tone
    return out


def _normalize_lufs(src_wav: str, dst_wav: str, target_i: float = -14.0) -> None:
    _run_ffmpeg([
        "-y", "-i", src_wav,
        "-af", f"loudnorm=I={target_i}:LRA=11:TP=-1.5",
        "-ar", str(SAMPLE_RATE),
        "-ac", "2",
        "-c:a", "pcm_s16le",
        dst_wav,
    ])


def _extract_cues(chars: List[str], starts: List[float], ends: List[float], vo_dur: float) -> Dict[str, float]:
    joined = "".join(chars)
    q_idx = joined.find("?")
    danda_story = joined.find("তসবিহ-এ-ফাতিমী।")
    cta_idx = joined.find("Google Play-তে")

    t_hook_end = float(ends[q_idx]) + 0.15 if q_idx >= 0 and q_idx < len(ends) else vo_dur * 0.22
    if danda_story >= 0:
        end_pos = min(len(ends) - 1, danda_story + len("তসবিহ-এ-ফাতিমী।") - 1)
        t_story_end = float(ends[end_pos]) + 0.15
    else:
        t_story_end = vo_dur * 0.65

    t_cta_start = float(starts[cta_idx]) - 0.10 if cta_idx >= 0 and cta_idx < len(starts) else vo_dur * 0.85

    return {
        "t_hook_end": round(t_hook_end, 3),
        "t_story_end": round(t_story_end, 3),
        "t_cta_start": round(t_cta_start, 3),
        "t_vo_end": round(vo_dur, 3),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Day 03 storytelling audio and multi-feature clips")
    parser.add_argument("--voice-id", default=DEFAULT_VOICE_ID, help="ElevenLabs voice ID")
    parser.add_argument("--reuse-audio", action="store_true", help="Reuse cached raw MP3 and alignment JSON")
    args = parser.parse_args()

    os.makedirs(SCRATCH_DIR, exist_ok=True)
    os.makedirs(PUBLIC_STAGE_DIR, exist_ok=True)

    raw_mp3 = os.path.join(SCRATCH_DIR, f"day03_{args.voice_id[:8]}.mp3")
    raw_wav = os.path.join(SCRATCH_DIR, f"day03_{args.voice_id[:8]}.wav")
    align_path = os.path.join(SCRATCH_DIR, "elevenlabs_alignment.json")

    if args.reuse_audio and os.path.exists(raw_mp3) and os.path.exists(align_path):
        print(f"Reusing cached audio {raw_mp3} and alignment {align_path}...")
        pcm = _mp3_to_pcm_stereo(raw_mp3, raw_wav)
        vo_dur = len(pcm) / float(SAMPLE_RATE)
        with open(align_path, "r", encoding="utf-8") as f:
            align_data = json.load(f)
        cues = _extract_cues(align_data["characters"], align_data["starts"], align_data["ends"], vo_dur)
    else:
        load_studio_env()
        api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError("ELEVENLABS_API_KEY is missing from environment / .env.")

        from elevenlabs.client import ElevenLabs
        client = ElevenLabs(api_key=api_key)

        print(f"Synthesizing Day 03 Bengali storytelling script (eleven_v3, voice={args.voice_id})...")
        resp = client.text_to_speech.convert_with_timestamps(
            voice_id=args.voice_id,
            text=SCRIPT_TEXT,
            model_id="eleven_v3",
            output_format="mp3_44100_128",
        )

        with open(raw_mp3, "wb") as fh:
            fh.write(base64.b64decode(resp.audio_base_64))

        pcm = _mp3_to_pcm_stereo(raw_mp3, raw_wav)
        vo_dur = len(pcm) / float(SAMPLE_RATE)

        align = resp.alignment or resp.normalized_alignment
        if align and align.characters:
            chars = list(align.characters)
            starts = list(align.character_start_times_seconds)
            ends = list(align.character_end_times_seconds)
            with open(align_path, "w", encoding="utf-8") as f:
                json.dump({"characters": chars, "starts": starts, "ends": ends}, f, ensure_ascii=False, indent=2)
            cues = _extract_cues(chars, starts, ends, vo_dur)
        else:
            cues = {
                "t_hook_end": round(vo_dur * 0.22, 3),
                "t_story_end": round(vo_dur * 0.65, 3),
                "t_cta_start": round(vo_dur * 0.85, 3),
                "t_vo_end": round(vo_dur, 3),
            }

    # Add subtle 0.25s lead-in and 2.10s clean end-card tail, snapped to exact 30fps frame count
    pad_lead = 0.25
    raw_total = pad_lead + vo_dur + 2.10
    total_frames = int(round(raw_total * FPS))
    total_sec = round(total_frames / float(FPS), 3)
    pad_tail = max(1.60, total_sec - pad_lead - vo_dur)

    bed_wav = os.path.join(SCRATCH_DIR, "day03_bed.wav")
    master_wav = os.path.join(PUBLIC_STAGE_DIR, "narration_day03_master.wav")
    _write_wav(bed_wav, _add_gentle_room_tone_and_pad(pcm, pad_lead, pad_tail))
    _normalize_lufs(bed_wav, master_wav, target_i=-14.0)

    # Shift cues by pad_lead
    hook_end_sec = round(cues["t_hook_end"] + pad_lead, 3)
    story_end_sec = round(cues["t_story_end"] + pad_lead, 3)
    cta_start_sec = round(cues["t_cta_start"] + pad_lead, 3)
    vo_end_sec = round(cues["t_vo_end"] + pad_lead, 3)

    # Multi-feature authentic app-play video segments (cropped 720x1500, 30fps, muted)
    seg_a = os.path.join(SCRATCH_DIR, "seg_a_subhanallah.mp4")
    seg_b = os.path.join(SCRATCH_DIR, "seg_b_alhamdulillah.mp4")
    seg_c = os.path.join(SCRATCH_DIR, "seg_c_allahuakbar_or_dhikr.mp4")
    clip_story = os.path.join(PUBLIC_STAGE_DIR, "clip_story_dhikr_play.mp4")
    clip_features = os.path.join(PUBLIC_STAGE_DIR, "clip_features_swipe_settings.mp4")

    _run_ffmpeg([
        "-y", "-ss", "19.50", "-t", "9.00", "-i", SOURCE_VIDEO,
        "-vf", "crop=720:1500:0:64,fps=30,setsar=1", "-an",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
        seg_a,
    ])
    _run_ffmpeg([
        "-y", "-ss", "05.50", "-t", "9.50", "-i", SOURCE_VIDEO,
        "-vf", "crop=720:1500:0:64,fps=30,setsar=1", "-an",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
        seg_b,
    ])
    _run_ffmpeg([
        "-y", "-ss", "38.00", "-t", "9.50", "-i", SOURCE_VIDEO,
        "-vf", "crop=720:1500:0:64,fps=30,setsar=1", "-an",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
        seg_c,
    ])
    concat_txt = os.path.join(SCRATCH_DIR, "concat_story.txt")
    with open(concat_txt, "w", encoding="utf-8") as cf:
        cf.write(f"file '{seg_a.replace(chr(92), '/')}'\n")
        cf.write(f"file '{seg_b.replace(chr(92), '/')}'\n")
        cf.write(f"file '{seg_c.replace(chr(92), '/')}'\n")
    _run_ffmpeg([
        "-y", "-f", "concat", "-safe", "0", "-i", concat_txt,
        "-vf", "tpad=stop_duration=4:stop_mode=clone",
        "-an", "-r", "30",
        "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
        clip_story,
    ])

    _run_ffmpeg([
        "-y", "-ss", "27.80", "-t", "7.50", "-i", SOURCE_VIDEO,
        "-vf", "crop=720:1500:0:64,fps=30,setsar=1,tpad=stop_duration=4:stop_mode=clone",
        "-an", "-r", "30",
        "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
        clip_features,
    ])

    # Crop authentic Green & Gold Allahu Akbar theme screenshots proportionally (remove top/bottom Android bars)
    for src_shot, dst_name in [
        (GREEN_SHOT, "theme_green_allahuakbar.png"),
        (GOLD_SHOT, "theme_gold_allahuakbar.png"),
    ]:
        _run_ffmpeg([
            "-y", "-i", src_shot,
            "-vf", "crop=iw:ih*1500/1600:0:ih*64/1600",
            os.path.join(PUBLIC_STAGE_DIR, dst_name),
        ])
    shutil.copy2(LOGO_SOURCE, os.path.join(PUBLIC_STAGE_DIR, "jamaati_play_store_512.png"))

    timing = {
        "voice_id": args.voice_id,
        "model_id": "eleven_v3",
        "fps": FPS,
        "total_duration_sec": total_sec,
        "total_frames": total_frames,
        "vo_duration_sec": round(vo_dur, 3),
        "hook_end_sec": hook_end_sec,
        "hook_end_frame": int(round(hook_end_sec * FPS)),
        "story_end_sec": story_end_sec,
        "story_end_frame": int(round(story_end_sec * FPS)),
        "cta_start_sec": cta_start_sec,
        "cta_start_frame": int(round(cta_start_sec * FPS)),
        "vo_end_sec": vo_end_sec,
        "story_clip_duration_sec": round(float(inspect_media(clip_story)["duration_seconds"]), 3),
        "features_clip_duration_sec": round(float(inspect_media(clip_features)["duration_seconds"]), 3),
    }

    with open(os.path.join(SCRATCH_DIR, "day03_timing.json"), "w", encoding="utf-8") as f:
        json.dump(timing, f, ensure_ascii=False, indent=2)

    print(json.dumps(timing, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
