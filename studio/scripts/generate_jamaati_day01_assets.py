"""
generate_jamaati_day01_assets.py — Day 01 asset generator for Jamaati Post-Launch.

Steps:
  1. Loads .env via studio_paths.load_studio_env().
  2. Synthesizes calm human-oriented West Bengal Bengali 3-sentence narration in ONE
     single-pass `convert_with_timestamps` call:
       - Voice priority: `3vl8X3o2mxL44uBIHGkS` (Shreyash - Calm Bengali Conversational),
         falling back on 402 paid_plan_required to `cjVigY5qzO86Huf0OWal` (Eric) or
         `CwhRBWXzGAHq8TQ4Fs17` (Roger).
       - Model priority: `eleven_v3` (most human Bengali prosody, no previous/next_text
         or float stability), falling back on 400/403/422 to `eleven_multilingual_v2`.
  3. Slices Sentence 1, Sentence 2, and Sentence 3 at the quietest minimum-energy sample
     inside the inter-sentence pause windows from character alignment, with 20ms cosine
     micro-fades so intonation remains continuous and natural.
  4. Runs local `faster-whisper` via `voice_sync_engine.transcribe_and_align` (0 extra credits)
     to log Bengali ASR verification of "জিকির", "তসবিহ", and "জামাটি".
  5. Assembles & EBU R128 normalizes (-14.0 LUFS) both:
     - `narration_16s_master.wav` (16.00s for Instagram/Facebook Reels)
     - `narration_wa_short.wav` (11.0s-12.0s short WhatsApp Status cut)
  6. Extracts & crops authentic `Swipe up to count` (0 -> 1) clip from
     `projects/jamaati/references/Record_2026-12-11-16-46-11.mp4` (40.05s-42.80s),
     padded with tpad so the real swipe lands on the Bengali swipe phrase.
  7. Stages all media into `studio/remotion/public/jamaati_day01/` and emits `day01_timing.json`.
"""

import base64
import json
import os
import shutil
import subprocess
import sys
import wave
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from media_engine import get_ffmpeg_cmd, inspect_media
from studio_paths import PROJECTS_DIR, REMOTION_DIR, load_studio_env
from voice_sync_engine import chars_to_word_timings, transcribe_and_align

SAMPLE_RATE = 48000
MASTER_DURATION_SEC = 16.0

FULL_SCRIPT = (
    "জিকির গুনতে ফোনেই তসবিহ রাখতে চান? "
    "জামাটিতে সোয়াইপ করলেই কাউন্ট বাড়বে। "
    "Google Play-তে Jamaati লিখে খুঁজে নিন।"
)
S1_TEXT = "জিকির গুনতে ফোনেই তসবিহ রাখতে চান?"
S2_TEXT = "জামাটিতে সোয়াইপ করলেই কাউন্ট বাড়বে।"
S3_TEXT = "Google Play-তে Jamaati লিখে খুঁজে নিন।"
TARGET_KEYWORDS = ["জিকির", "তসবিহ", "জামাটি"]

VOICE_CANDIDATES = [
    ("3vl8X3o2mxL44uBIHGkS", "Shreyash - Calm Bengali Conversational"),
    ("cjVigY5qzO86Huf0OWal", "Eric - Smooth, Trustworthy"),
    ("CwhRBWXzGAHq8TQ4Fs17", "Roger - Laid-Back, Casual, Resonant"),
]

SOURCE_VIDEO = os.path.join(PROJECTS_DIR, "jamaati", "references", "Record_2026-12-11-16-46-11.mp4")
LOGO_SOURCE = os.path.join(PROJECTS_DIR, "jamaati", "references", "jamaati_play_store_512.png")
DAY01_OUT_DIR = os.path.join(PROJECTS_DIR, "jamaati", "outputs", "post-launch", "day-01")
AUDIO_OUT_DIR = os.path.join(DAY01_OUT_DIR, "audio")
PUBLIC_STAGE_DIR = os.path.join(REMOTION_DIR, "public", "jamaati_day01")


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


def _apply_edge_fade(arr: np.ndarray, fade_ms: int = 20) -> np.ndarray:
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


def _trim_silence_edges(arr: np.ndarray, threshold: float = 0.004, pad_ms: int = 35) -> Tuple[np.ndarray, float]:
    mono = np.max(np.abs(arr), axis=1)
    idx = np.where(mono > threshold)[0]
    if len(idx) == 0:
        return arr, 0.0
    pad = int(SAMPLE_RATE * pad_ms / 1000.0)
    i0 = max(0, int(idx[0]) - pad)
    i1 = min(len(arr), int(idx[-1]) + pad)
    return _apply_edge_fade(arr[i0:i1], fade_ms=18), i0 / float(SAMPLE_RATE)


def _quietest_sample_between(arr: np.ndarray, t_a: float, t_b: float) -> int:
    i_a = max(0, min(len(arr) - 1, int(round(t_a * SAMPLE_RATE))))
    i_b = max(i_a + 1, min(len(arr), int(round(t_b * SAMPLE_RATE))))
    window = np.abs(arr[i_a:i_b]).mean(axis=1)
    # Smooth slightly with 10ms RMS window
    win_n = max(1, int(0.01 * SAMPLE_RATE))
    if len(window) > win_n:
        kernel = np.ones(win_n) / win_n
        smoothed = np.convolve(window, kernel, mode="same")
        rel_idx = int(np.argmin(smoothed))
    else:
        rel_idx = int(np.argmin(window))
    return i_a + rel_idx


def _write_wav(path: str, buf: np.ndarray) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    pcm = np.clip(buf * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())


def _add_gentle_room_tone(buf: np.ndarray) -> np.ndarray:
    """Adds subtle low-frequency warmth (-40 dBFS) so silent intervals are natural, not -91dB dead air."""
    n = len(buf)
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    tone = (0.65 * np.sin(2 * np.pi * 110.0 * t) + 0.35 * np.sin(2 * np.pi * 165.0 * t)) * 0.0085
    fade_n = min(n // 4, int(0.25 * SAMPLE_RATE))
    if fade_n > 0:
        tone[:fade_n] *= np.linspace(0.0, 1.0, fade_n)
        tone[-fade_n:] *= np.linspace(1.0, 0.05, fade_n)
    out = buf.copy()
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


def _synthesize_single_pass(client: Any) -> Dict[str, Any]:
    from elevenlabs import VoiceSettings
    from elevenlabs.core.api_error import ApiError

    env_voice = os.environ.get("ELEVENLABS_DEFAULT_VOICE_ID", "").strip()
    candidates = list(VOICE_CANDIDATES)
    if env_voice and all(v[0] != env_voice for v in candidates):
        candidates.insert(0, (env_voice, "Env Default Voice"))

    last_err: Optional[Exception] = None
    for vid, vname in candidates:
        for model_id in ("eleven_v3", "eleven_multilingual_v2"):
            try:
                kwargs: Dict[str, Any] = {
                    "voice_id": vid,
                    "text": FULL_SCRIPT,
                    "model_id": model_id,
                    "output_format": "mp3_44100_128",
                }
                if model_id == "eleven_multilingual_v2":
                    kwargs["voice_settings"] = VoiceSettings(
                        stability=0.50,
                        similarity_boost=0.78,
                        style=0.18,
                        use_speaker_boost=True,
                    )
                print(f"Trying ElevenLabs single-pass synthesis: voice='{vname}' ({vid}), model='{model_id}'...")
                resp = client.text_to_speech.convert_with_timestamps(**kwargs)
                print(f"ElevenLabs synthesis succeeded with voice='{vname}', model='{model_id}'!")
                return {
                    "voice_id": vid,
                    "voice_name": vname,
                    "model_id": model_id,
                    "response": resp,
                }
            except ApiError as exc:
                last_err = exc
                status = getattr(exc, "status_code", None)
                body_str = str(getattr(exc, "body", exc))
                print(f"  -> ApiError ({status}) on {vname} / {model_id}: {body_str[:220]}")
                if status == 401 and "quota_exceeded" in body_str:
                    raise
                if status == 402:
                    # Free-tier library voice restriction — skip straight to next voice
                    break
                # On 400/403/422 model issue, try next model (eleven_multilingual_v2)
                continue

    raise RuntimeError(f"All ElevenLabs voice/model attempts failed. Last error: {last_err}")


def _place_pcm(dst: np.ndarray, src: np.ndarray, start_sec: float) -> float:
    i0 = max(0, int(round(start_sec * SAMPLE_RATE)))
    avail = len(dst) - i0
    if avail <= 0:
        return start_sec
    n = min(len(src), avail)
    dst[i0:i0 + n] += src[:n]
    return round((i0 + n) / float(SAMPLE_RATE), 3)


def _find_sentence_boundaries(
    chars: List[str],
    starts: List[float],
    ends: List[float],
) -> Dict[str, Any]:
    joined = "".join(chars)
    # Locate '?' end of S1 and first '।' end of S2
    q_idx = joined.find("?")
    danda1 = joined.find("।", q_idx + 1 if q_idx >= 0 else 0)
    if q_idx < 0 or danda1 < 0:
        total_t = float(ends[-1]) if ends else 9.0
        return {
            "s1_end_t": round(total_t * 0.34, 3),
            "s2_start_t": round(total_t * 0.35, 3),
            "s2_end_t": round(total_t * 0.67, 3),
            "s3_start_t": round(total_t * 0.68, 3),
            "swipe_offset_in_s2": round(total_t * 0.11, 3),
        }

    # First non-space after q_idx is S2 start
    s2_idx = q_idx + 1
    while s2_idx < len(chars) and chars[s2_idx].isspace():
        s2_idx += 1

    # First non-space after danda1 is S3 start
    s3_idx = danda1 + 1
    while s3_idx < len(chars) and chars[s3_idx].isspace():
        s3_idx += 1

    s1_end_t = float(ends[q_idx])
    s2_start_t = float(starts[min(s2_idx, len(starts) - 1)])
    s2_end_t = float(ends[danda1])
    s3_start_t = float(starts[min(s3_idx, len(starts) - 1)])

    # Locate "সোয়াইপ" inside S2
    words = chars_to_word_timings(chars, starts, ends, fps=30)
    swipe_offset = round((s2_end_t - s2_start_t) * 0.32, 3)
    for w in words:
        if "সোয়াইপ" in w.get("word", "") or "সোয়া" in w.get("word", ""):
            swipe_offset = round(max(0.15, float(w["start"]) - s2_start_t), 3)
            break

    return {
        "s1_end_t": round(s1_end_t, 3),
        "s2_start_t": round(s2_start_t, 3),
        "s2_end_t": round(s2_end_t, 3),
        "s3_start_t": round(s3_start_t, 3),
        "swipe_offset_in_s2": swipe_offset,
        "char_words": words,
    }


def main() -> None:
    load_studio_env()
    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("ELEVENLABS_API_KEY is missing from environment / .env.")

    from elevenlabs.client import ElevenLabs
    client = ElevenLabs(api_key=api_key)

    os.makedirs(AUDIO_OUT_DIR, exist_ok=True)
    os.makedirs(PUBLIC_STAGE_DIR, exist_ok=True)

    synth = _synthesize_single_pass(client)
    resp = synth["response"]

    raw_mp3 = os.path.join(AUDIO_OUT_DIR, "elevenlabs_full_raw.mp3")
    raw_wav = os.path.join(AUDIO_OUT_DIR, "elevenlabs_full_raw.wav")
    with open(raw_mp3, "wb") as fh:
        fh.write(base64.b64decode(resp.audio_base_64))

    full_pcm = _mp3_to_pcm_stereo(raw_mp3, raw_wav)
    full_dur = len(full_pcm) / float(SAMPLE_RATE)

    align = resp.alignment or resp.normalized_alignment
    if align and align.characters:
        bounds = _find_sentence_boundaries(
            list(align.characters),
            list(align.character_start_times_seconds),
            list(align.character_end_times_seconds),
        )
        with open(os.path.join(AUDIO_OUT_DIR, "elevenlabs_alignment.json"), "w", encoding="utf-8") as f:
            json.dump(
                {
                    "characters": list(align.characters),
                    "starts": list(align.character_start_times_seconds),
                    "ends": list(align.character_end_times_seconds),
                    "bounds": bounds,
                },
                f,
                ensure_ascii=False,
                indent=2,
            )
    else:
        # Fallback if alignment missing
        bounds = {
            "s1_end_t": round(full_dur * 0.34, 3),
            "s2_start_t": round(full_dur * 0.36, 3),
            "s2_end_t": round(full_dur * 0.67, 3),
            "s3_start_t": round(full_dur * 0.69, 3),
            "swipe_offset_in_s2": round(full_dur * 0.10, 3),
        }

    # Slice at quietest sample inside the two inter-sentence pauses
    cut1 = _quietest_sample_between(full_pcm, bounds["s1_end_t"], bounds["s2_start_t"])
    cut2 = _quietest_sample_between(full_pcm, bounds["s2_end_t"], bounds["s3_start_t"])

    s1_pcm, s1_lead_cut = _trim_silence_edges(full_pcm[:cut1])
    s2_pcm, s2_lead_cut = _trim_silence_edges(full_pcm[cut1:cut2])
    s3_pcm, _ = _trim_silence_edges(full_pcm[cut2:])

    s1_dur = round(len(s1_pcm) / float(SAMPLE_RATE), 3)
    s2_dur = round(len(s2_pcm) / float(SAMPLE_RATE), 3)
    s3_dur = round(len(s3_pcm) / float(SAMPLE_RATE), 3)

    _write_wav(os.path.join(AUDIO_OUT_DIR, "s1_slice.wav"), s1_pcm)
    _write_wav(os.path.join(AUDIO_OUT_DIR, "s2_slice.wav"), s2_pcm)
    _write_wav(os.path.join(AUDIO_OUT_DIR, "s3_slice.wav"), s3_pcm)

    # Adjust swipe offset inside sliced s2_pcm
    cut1_sec = cut1 / float(SAMPLE_RATE)
    swipe_offset_in_s2 = round(
        max(0.15, (bounds["s2_start_t"] + bounds["swipe_offset_in_s2"]) - (cut1_sec + s2_lead_cut)),
        3,
    )

    # Assemble Master 16.00s Voiceover
    master_buf = np.zeros((int(round(MASTER_DURATION_SEC * SAMPLE_RATE)), 2), dtype=np.float64)
    s1_start = 0.25
    s1_end = _place_pcm(master_buf, s1_pcm, s1_start)

    s2_start = round(max(3.50, s1_end + 0.35), 3)
    if s2_start + s2_dur > 9.75:
        s2_start = round(max(3.10, 9.70 - s2_dur), 3)
    s2_end = _place_pcm(master_buf, s2_pcm, s2_start)

    s3_start = 10.15
    if s3_start + s3_dur > 15.25:
        s3_start = round(max(10.05, 15.25 - s3_dur), 3)
    s3_end = _place_pcm(master_buf, s3_pcm, s3_start)

    t_swipe_trigger = round(s2_start + swipe_offset_in_s2, 3)

    master_raw_wav = os.path.join(AUDIO_OUT_DIR, "narration_16s_raw.wav")
    master_norm_wav = os.path.join(AUDIO_OUT_DIR, "narration_16s_master.wav")
    _write_wav(master_raw_wav, _add_gentle_room_tone(master_buf))
    _normalize_lufs(master_raw_wav, master_norm_wav, target_i=-14.0)

    # Local faster-whisper pronunciation verification (0 extra ElevenLabs credits)
    final_sync = transcribe_and_align(
        master_norm_wav,
        AUDIO_OUT_DIR,
        language="bn",
        fps=30,
        provider="faster-whisper",
    )
    asr_transcript = final_sync["manifest"].get("transcript_text", "")
    print(f"Local faster-whisper BN transcript: {asr_transcript!r}")

    # Assemble Short WhatsApp Status Voiceover (11.0s - 12.0s)
    total_speech = s1_dur + s2_dur + s3_dur
    if total_speech + 0.90 <= 11.40:
        wa_duration_sec = 12.0
        wa_buf = np.zeros((int(round(wa_duration_sec * SAMPLE_RATE)), 2), dtype=np.float64)
        wa_s1_start = 0.15
        wa_s1_end = _place_pcm(wa_buf, s1_pcm, wa_s1_start)
        wa_s2_start = round(wa_s1_end + 0.22, 3)
        wa_s2_end = _place_pcm(wa_buf, s2_pcm, wa_s2_start)
        wa_end_card_sec = round(max(7.20, wa_s2_end + 0.25), 3)
        if wa_end_card_sec + s3_dur > 11.40:
            wa_end_card_sec = round(11.40 - s3_dur, 3)
        wa_s3_start = round(wa_end_card_sec + 0.10, 3)
        _place_pcm(wa_buf, s3_pcm, wa_s3_start)
        wa_swipe_trigger = round(wa_s2_start + swipe_offset_in_s2, 3)
        wa_swipe_overlay_start_sec = round(max(1.50, wa_s2_start - 0.15), 3)
        wa_mode = "all_3_sentences_12s"
    else:
        wa_duration_sec = 11.0
        wa_buf = np.zeros((int(round(wa_duration_sec * SAMPLE_RATE)), 2), dtype=np.float64)
        wa_s2_start = 2.15
        wa_s2_end = _place_pcm(wa_buf, s2_pcm, wa_s2_start)
        wa_end_card_sec = round(max(6.80, wa_s2_end + 0.35), 3)
        if wa_end_card_sec + s3_dur > 10.50:
            wa_end_card_sec = round(10.50 - s3_dur, 3)
        wa_s3_start = round(wa_end_card_sec + 0.15, 3)
        _place_pcm(wa_buf, s3_pcm, wa_s3_start)
        wa_swipe_trigger = round(wa_s2_start + swipe_offset_in_s2, 3)
        wa_swipe_overlay_start_sec = 2.0
        wa_mode = "s2_s3_11s"

    wa_raw_wav = os.path.join(AUDIO_OUT_DIR, "narration_wa_raw.wav")
    wa_norm_wav = os.path.join(AUDIO_OUT_DIR, "narration_wa_short.wav")
    _write_wav(wa_raw_wav, _add_gentle_room_tone(wa_buf))
    _normalize_lufs(wa_raw_wav, wa_norm_wav, target_i=-14.0)

    # Extract & pad real Jamaati Tasbih swipe clip (40.05s - 42.80s, swipe occurs ~0.85s in)
    crop_clip = os.path.join(AUDIO_OUT_DIR, "counter_swipe_base.mp4")
    _run_ffmpeg([
        "-y",
        "-ss", "40.05",
        "-i", SOURCE_VIDEO,
        "-t", "2.75",
        "-vf", "crop=720:1500:0:64,fps=30",
        "-an",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
        crop_clip,
    ])
    base_info = inspect_media(crop_clip)
    base_dur = float(base_info["duration_seconds"])

    # Pad for 16s master (10.00s counter segment)
    t_start_pad = round(max(3.15, min(5.10, t_swipe_trigger - 0.85)), 3)
    t_stop_pad = round(max(0.50, 10.00 - (t_start_pad + base_dur)), 3)
    counter_10s = os.path.join(PUBLIC_STAGE_DIR, "jamaati_day01_counter_10s.mp4")
    _run_ffmpeg([
        "-y", "-i", crop_clip,
        "-vf", f"tpad=start_duration={t_start_pad}:start_mode=clone:stop_duration={t_stop_pad}:stop_mode=clone,trim=duration=10.0,setpts=PTS-STARTPTS",
        "-an", "-r", "30",
        "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
        counter_10s,
    ])

    # Pad for WhatsApp short cut (wa_end_card_sec counter segment)
    wa_start_pad = round(max(1.20, min(wa_end_card_sec - base_dur - 1.20, wa_swipe_trigger - 0.85)), 3)
    wa_stop_pad = round(max(0.80, wa_end_card_sec - (wa_start_pad + base_dur)), 3)
    counter_wa = os.path.join(PUBLIC_STAGE_DIR, "jamaati_day01_counter_wa.mp4")
    _run_ffmpeg([
        "-y", "-i", crop_clip,
        "-vf", f"tpad=start_duration={wa_start_pad}:start_mode=clone:stop_duration={wa_stop_pad}:stop_mode=clone,trim=duration={wa_end_card_sec:.3f},setpts=PTS-STARTPTS",
        "-an", "-r", "30",
        "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
        counter_wa,
    ])

    # Stage audio + logo + clean counter=1 still frame into Remotion public/jamaati_day01/
    preview_still = os.path.join(PUBLIC_STAGE_DIR, "counter_preview_1.png")
    _run_ffmpeg([
        "-y", "-ss", "41.50", "-i", SOURCE_VIDEO,
        "-frames:v", "1",
        "-vf", "crop=720:1500:0:64",
        preview_still,
    ])
    shutil.copy2(master_norm_wav, os.path.join(PUBLIC_STAGE_DIR, "narration_16s_master.wav"))
    shutil.copy2(wa_norm_wav, os.path.join(PUBLIC_STAGE_DIR, "narration_wa_short.wav"))
    shutil.copy2(LOGO_SOURCE, os.path.join(PUBLIC_STAGE_DIR, "jamaati_play_store_512.png"))

    timing_meta = {
        "voice": {"voice_id": synth["voice_id"], "voice_name": synth["voice_name"], "model_id": synth["model_id"]},
        "full_raw_duration_sec": round(full_dur, 3),
        "pronunciation_transcript": asr_transcript,
        "keyword_hits": {kw: (kw in asr_transcript) for kw in TARGET_KEYWORDS},
        "master": {
            "duration_sec": MASTER_DURATION_SEC,
            "s1": {"start": s1_start, "end": s1_end, "duration": s1_dur},
            "s2": {"start": s2_start, "end": s2_end, "duration": s2_dur},
            "s3": {"start": s3_start, "end": s3_end, "duration": s3_dur},
            "swipe_trigger_sec": t_swipe_trigger,
            "counter_start_pad_sec": t_start_pad,
            "counter_real_swipe_window_sec": [round(t_start_pad + 0.80, 2), round(t_start_pad + 1.25, 2)],
        },
        "whatsapp": {
            "mode": wa_mode,
            "duration_sec": wa_duration_sec,
            "duration_frames": int(round(wa_duration_sec * 30)),
            "end_card_start_sec": wa_end_card_sec,
            "end_card_start_frame": int(round(wa_end_card_sec * 30)),
            "swipe_overlay_start_frame": int(round(wa_swipe_overlay_start_sec * 30)),
            "swipe_trigger_sec": wa_swipe_trigger,
            "counter_start_pad_sec": wa_start_pad,
        },
    }
    timing_path = os.path.join(AUDIO_OUT_DIR, "day01_timing.json")
    with open(timing_path, "w", encoding="utf-8") as f:
        json.dump(timing_meta, f, ensure_ascii=False, indent=2)

    print(json.dumps(timing_meta, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
