"""
voice_sync_engine.py — Audio-First Speech-to-Video Synchronization Engine.

Supports two primary production flows across all studio projects:
1. Generated Narration (ElevenLabs API):
   - Generates narration via ElevenLabs `convert_with_timestamps`.
   - Saves raw MP3, broadcast-normalized 48kHz stereo WAV, original narration text,
     character-to-word timing manifest (`timing_manifest.json`), and `captions.srt`.
2. Existing Recordings / Reference Footage (`faster-whisper`):
   - Extracts mono 16kHz WAV via FFmpeg.
   - Transcribes with `faster-whisper` (`word_timestamps=True`, `vad_filter=True`,
     auto CPU `int8` / CUDA config from `hardware_profile.py`).
   - Preserves per-word confidence scores and flags low-confidence words (< 0.65).
   - Explicitly flags Bengali (`bn`) as `forced_alignment_verified = False` and
     `review_required = True` (never assuming English alignment parity).
   - Supports manual timing/text corrections via `alignment_override.json`.
"""

import argparse
import base64
import json
import math
import os
import subprocess
import sys
import tempfile
import wave
from typing import Any, Dict, List, Optional, Sequence

import numpy as np

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from hardware_profile import get_hardware_profile
from media_engine import get_ffmpeg_cmd, inspect_media
from studio_paths import load_studio_env

DEFAULT_ELEVENLABS_VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"  # George (clear narration default)
DEFAULT_ELEVENLABS_MODEL = "eleven_multilingual_v2"
LOW_CONFIDENCE_THRESHOLD = 0.65


def format_srt_timestamp(seconds: float) -> str:
    """Format float seconds into SRT timestamp string `HH:MM:SS,mmm`."""
    safe_sec = max(0.0, float(seconds))
    hrs = int(safe_sec // 3600)
    mins = int((safe_sec % 3600) // 60)
    secs = int(safe_sec % 60)
    millis = int(round((safe_sec - int(safe_sec)) * 1000))
    if millis >= 1000:
        secs += 1
        millis -= 1000
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{millis:03d}"


def _to_frame(seconds: float, fps: int) -> int:
    return max(0, int(round(float(seconds) * fps)))


def chars_to_word_timings(
    characters: Sequence[str],
    char_starts: Sequence[float],
    char_ends: Sequence[float],
    fps: int = 30,
) -> List[Dict[str, Any]]:
    """
    Convert character-level alignment arrays (e.g. ElevenLabs `/with-timestamps`)
    into word-level timing dictionaries for Latin and UTF-8 scripts (including Bengali).
    """
    words: List[Dict[str, Any]] = []
    cur_chars: List[str] = []
    cur_start: Optional[float] = None
    cur_end: Optional[float] = None

    n = min(len(characters), len(char_starts), len(char_ends))
    for i in range(n):
        ch = characters[i]
        st = float(char_starts[i])
        en = float(char_ends[i])

        if ch.isspace():
            if cur_chars and cur_start is not None and cur_end is not None:
                token = "".join(cur_chars).strip()
                if token:
                    words.append(
                        {
                            "index": len(words),
                            "word": token,
                            "start": round(cur_start, 3),
                            "end": round(max(cur_start, cur_end), 3),
                            "start_frame": _to_frame(cur_start, fps),
                            "end_frame": _to_frame(max(cur_start, cur_end), fps),
                            "confidence": 1.0,
                        }
                    )
                cur_chars = []
                cur_start = None
                cur_end = None
            continue

        if cur_start is None:
            cur_start = st
        cur_end = en
        cur_chars.append(ch)

    if cur_chars and cur_start is not None and cur_end is not None:
        token = "".join(cur_chars).strip()
        if token:
            words.append(
                {
                    "index": len(words),
                    "word": token,
                    "start": round(cur_start, 3),
                    "end": round(max(cur_start, cur_end), 3),
                    "start_frame": _to_frame(cur_start, fps),
                    "end_frame": _to_frame(max(cur_start, cur_end), fps),
                    "confidence": 1.0,
                }
            )

    return words


def group_words_into_captions(
    words: List[Dict[str, Any]],
    fps: int = 30,
    max_words: int = 6,
    max_chars: int = 44,
    max_pause_sec: float = 0.45,
) -> List[Dict[str, Any]]:
    """Group word-level timings into readable caption chunks for Remotion and SRT."""
    if not words:
        return []

    captions: List[Dict[str, Any]] = []
    chunk: List[Dict[str, Any]] = []
    chunk_chars = 0

    def _flush() -> None:
        nonlocal chunk, chunk_chars
        if not chunk:
            return
        start = float(chunk[0]["start"])
        end = float(chunk[-1]["end"])
        text = " ".join(w["word"] for w in chunk).strip()
        min_conf = min(float(w.get("confidence", 1.0)) for w in chunk)
        captions.append(
            {
                "index": len(captions),
                "text": text,
                "start": round(start, 3),
                "end": round(end, 3),
                "start_frame": _to_frame(start, fps),
                "end_frame": max(_to_frame(start, fps) + 1, _to_frame(end, fps)),
                "min_confidence": round(min_conf, 3),
                "words": chunk,
            }
        )
        chunk = []
        chunk_chars = 0

    for w in words:
        word_text = str(w["word"]).strip()
        if not word_text:
            continue

        if chunk:
            prev_end = float(chunk[-1]["end"])
            gap = float(w["start"]) - prev_end
            ends_sentence = str(chunk[-1]["word"]).endswith((".", "!", "?", "।"))
            if (
                len(chunk) >= max_words
                or (chunk_chars + 1 + len(word_text)) > max_chars
                or gap > max_pause_sec
                or ends_sentence
            ):
                _flush()

        chunk.append(w)
        chunk_chars += (1 if chunk_chars > 0 else 0) + len(word_text)

    _flush()
    return captions


def write_srt(captions: Sequence[Dict[str, Any]], srt_path: str) -> str:
    """Write standard UTF-8 `.srt` subtitle file from caption chunks."""
    lines: List[str] = []
    for idx, cap in enumerate(captions, start=1):
        lines.append(str(idx))
        lines.append(
            f"{format_srt_timestamp(cap['start'])} --> {format_srt_timestamp(cap['end'])}"
        )
        lines.append(str(cap["text"]))
        lines.append("")

    os.makedirs(os.path.dirname(os.path.abspath(srt_path)), exist_ok=True)
    with open(srt_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    return srt_path


def _build_timing_manifest(
    *,
    fps: int,
    language: str,
    alignment_source: str,
    forced_alignment_verified: bool,
    review_required: bool,
    review_notes: List[str],
    audio_file: str,
    duration_seconds: float,
    original_text: str,
    words: List[Dict[str, Any]],
    scenes: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    captions = group_words_into_captions(words, fps=fps)
    low_conf = [w for w in words if float(w.get("confidence", 1.0)) < LOW_CONFIDENCE_THRESHOLD]
    if low_conf and not review_required:
        review_required = True
        review_notes.append(
            f"{len(low_conf)} word(s) fell below confidence {LOW_CONFIDENCE_THRESHOLD}; inspect low_confidence_words."
        )

    scene_list = scenes or [
        {
            "scene_id": "scene_01",
            "start": 0.0,
            "end": round(duration_seconds, 3),
            "start_frame": 0,
            "end_frame": _to_frame(duration_seconds, fps),
            "text": original_text,
        }
    ]

    return {
        "schema_version": "2.0",
        "fps": fps,
        "language": language,
        "alignment_source": alignment_source,
        "forced_alignment_verified": forced_alignment_verified,
        "review_required": review_required,
        "review_notes": review_notes,
        "audio_file": os.path.abspath(audio_file),
        "duration_seconds": round(duration_seconds, 3),
        "duration_frames": _to_frame(duration_seconds, fps),
        "original_text": original_text,
        "word_count": len(words),
        "caption_count": len(captions),
        "words": words,
        "captions": captions,
        "scenes": scene_list,
        "low_confidence_words": low_conf,
    }


def _save_manifest_bundle(manifest: Dict[str, Any], output_dir: str) -> Dict[str, str]:
    os.makedirs(output_dir, exist_ok=True)
    manifest_path = os.path.join(output_dir, "timing_manifest.json")
    srt_path = os.path.join(output_dir, "captions.srt")
    script_path = os.path.join(output_dir, "script_original.txt")

    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2, ensure_ascii=False)

    write_srt(manifest.get("captions", []), srt_path)

    with open(script_path, "w", encoding="utf-8") as fh:
        fh.write(manifest.get("original_text", ""))

    return {
        "timing_manifest": manifest_path,
        "captions_srt": srt_path,
        "script_original": script_path,
    }


def _convert_to_master_wav(src_audio: str, dst_wav: str) -> str:
    ffmpeg = get_ffmpeg_cmd()
    os.makedirs(os.path.dirname(os.path.abspath(dst_wav)), exist_ok=True)
    cmd = ffmpeg + [
        "-y",
        "-v",
        "error",
        "-i",
        src_audio,
        "-ar",
        "48000",
        "-ac",
        "2",
        "-c:a",
        "pcm_s16le",
        dst_wav,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg WAV conversion failed: {res.stderr}")
    return dst_wav


def generate_elevenlabs_narration(
    text: str,
    output_dir: str,
    voice_id: Optional[str] = None,
    model_id: str = DEFAULT_ELEVENLABS_MODEL,
    language: Optional[str] = None,
    fps: int = 30,
    scenes: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """
    Generate narration using ElevenLabs `/with-timestamps` API and emit
    audio + `timing_manifest.json` + `captions.srt` ready for Remotion.
    """
    load_studio_env()
    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError(
            "ELEVENLABS_API_KEY is not configured in environment or .env."
        )

    from elevenlabs.client import ElevenLabs

    client = ElevenLabs(api_key=api_key)
    chosen_voice = (
        voice_id
        or os.environ.get("ELEVENLABS_DEFAULT_VOICE_ID", "").strip()
        or DEFAULT_ELEVENLABS_VOICE_ID
    )

    kwargs: Dict[str, Any] = {
        "voice_id": chosen_voice,
        "text": text,
        "model_id": model_id,
        "output_format": "mp3_44100_128",
    }
    if language and model_id in ("eleven_turbo_v2_5", "eleven_flash_v2_5"):
        kwargs["language_code"] = language

    response = client.text_to_speech.convert_with_timestamps(**kwargs)

    os.makedirs(output_dir, exist_ok=True)
    raw_mp3 = os.path.join(output_dir, "narration_raw.mp3")
    master_wav = os.path.join(output_dir, "narration_master.wav")

    audio_bytes = base64.b64decode(response.audio_base_64)
    with open(raw_mp3, "wb") as fh:
        fh.write(audio_bytes)

    _convert_to_master_wav(raw_mp3, master_wav)
    media_info = inspect_media(master_wav)
    duration_sec = float(media_info.get("duration_seconds", 0.0))

    alignment = response.alignment or response.normalized_alignment
    if alignment:
        words = chars_to_word_timings(
            alignment.characters,
            alignment.character_start_times_seconds,
            alignment.character_end_times_seconds,
            fps=fps,
        )
    else:
        words = []

    detected_lang = language or "en"
    review_notes: List[str] = []
    if not words:
        review_notes.append("ElevenLabs returned empty alignment payload.")

    manifest = _build_timing_manifest(
        fps=fps,
        language=detected_lang,
        alignment_source="elevenlabs_char_alignment",
        forced_alignment_verified=bool(words),
        review_required=not bool(words),
        review_notes=review_notes,
        audio_file=master_wav,
        duration_seconds=duration_sec,
        original_text=text,
        words=words,
        scenes=scenes,
    )
    paths = _save_manifest_bundle(manifest, output_dir)
    paths["raw_mp3"] = raw_mp3
    paths["master_wav"] = master_wav
    return {"manifest": manifest, "paths": paths}


def _transcribe_with_elevenlabs_scribe(
    wav_16k: str,
    language: Optional[str],
    fps: int,
    diarize: bool = False,
) -> Dict[str, Any]:
    """Transcribe and word-align audio using ElevenLabs Scribe (`scribe_v1`)."""
    load_studio_env()
    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("ELEVENLABS_API_KEY is not configured.")

    from elevenlabs.client import ElevenLabs

    client = ElevenLabs(api_key=api_key)
    lang_map = {"bn": "ben", "en": "eng"}
    lang_code = lang_map.get(language, language) if language else None

    kwargs: Dict[str, Any] = {
        "model_id": "scribe_v1",
        "timestamps_granularity": "word",
        "diarize": diarize,
    }
    if lang_code:
        kwargs["language_code"] = lang_code

    with open(wav_16k, "rb") as fh:
        kwargs["file"] = fh
        response = client.speech_to_text.convert(**kwargs)

    words: List[Dict[str, Any]] = []
    for w in getattr(response, "words", None) or []:
        if getattr(w, "type", "word") != "word":
            continue
        tok = (getattr(w, "text", None) or "").strip()
        if not tok:
            continue
        st = float(getattr(w, "start", 0.0) or 0.0)
        en = max(st, float(getattr(w, "end", st) or st))
        logprob = getattr(w, "logprob", None)
        if logprob is not None:
            conf = max(0.0, min(1.0, math.exp(float(logprob))))
        else:
            conf = 0.95
        entry: Dict[str, Any] = {
            "index": len(words),
            "word": tok,
            "start": round(st, 3),
            "end": round(en, 3),
            "start_frame": _to_frame(st, fps),
            "end_frame": _to_frame(en, fps),
            "confidence": round(conf, 3),
        }
        speaker_id = getattr(w, "speaker_id", None)
        if speaker_id is not None:
            entry["speaker_id"] = speaker_id
        words.append(entry)

    detected_raw = getattr(response, "language_code", None) or language or "unknown"
    rev_lang_map = {"ben": "bn", "eng": "en"}
    detected_lang = rev_lang_map.get(detected_raw, detected_raw)
    full_text = (getattr(response, "text", None) or "").strip() or " ".join(w["word"] for w in words)

    return {
        "language": detected_lang,
        "text": full_text,
        "words": words,
        "alignment_source": "elevenlabs_scribe_word_timestamps",
        "asr_metadata": {
            "provider": "elevenlabs-scribe",
            "model_id": "scribe_v1",
            "diarize": diarize,
            "detected_language": detected_lang,
            "language_probability": round(float(getattr(response, "language_probability", 1.0) or 1.0), 3),
        },
    }


def transcribe_and_align(
    media_path: str,
    output_dir: str,
    language: Optional[str] = None,
    model_size: Optional[str] = None,
    fps: int = 30,
    max_seconds: Optional[float] = None,
    scenes: Optional[List[Dict[str, Any]]] = None,
    provider: str = "auto",
    diarize: bool = False,
) -> Dict[str, Any]:
    """
    Extract audio from an existing video/audio file with FFmpeg and transcribe
    with hybrid routing:
      - `auto`: uses ElevenLabs Scribe for Bengali (`bn`) when ELEVENLABS_API_KEY is
        configured (falling back to `faster-whisper` on error), and `faster-whisper`
        CPU `int8` / CUDA locally for English and general audio.
      - `faster-whisper`: local offline ASR only.
      - `elevenlabs-scribe`: cloud Scribe ASR + optional speaker diarization.
    """
    abs_media = os.path.abspath(media_path)
    if not os.path.exists(abs_media):
        raise FileNotFoundError(f"Media file not found: {abs_media}")

    load_studio_env()
    hw = get_hardware_profile()
    asr_cfg = hw["recommended_asr_config"]
    chosen_model = model_size or (
        asr_cfg["default_whisper_model_bn"]
        if language == "bn"
        else asr_cfg["default_whisper_model_en"]
    )

    has_el_key = bool(os.environ.get("ELEVENLABS_API_KEY", "").strip())
    if provider == "auto":
        selected_provider = "elevenlabs-scribe" if (language == "bn" and has_el_key) else "faster-whisper"
    else:
        selected_provider = provider

    ffmpeg = get_ffmpeg_cmd()
    extra_notes: List[str] = []
    with tempfile.TemporaryDirectory(prefix="vsync_asr_") as tmp_dir:
        wav_16k = os.path.join(tmp_dir, "asr_16k_mono.wav")
        cmd = ffmpeg + ["-y", "-v", "error"]
        if max_seconds is not None and max_seconds > 0:
            cmd += ["-t", str(max_seconds)]
        cmd += ["-i", abs_media, "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", wav_16k]

        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        if res.returncode != 0:
            raise RuntimeError(f"FFmpeg audio extraction failed: {res.stderr}")

        wav_info = inspect_media(wav_16k)
        duration_sec = float(wav_info.get("duration_seconds", 0.0))

        scribe_result: Optional[Dict[str, Any]] = None
        if selected_provider == "elevenlabs-scribe":
            try:
                scribe_result = _transcribe_with_elevenlabs_scribe(
                    wav_16k=wav_16k,
                    language=language,
                    fps=fps,
                    diarize=diarize,
                )
            except Exception as exc:
                if provider == "elevenlabs-scribe":
                    raise
                extra_notes.append(
                    f"ElevenLabs Scribe failed ({type(exc).__name__}); fell back to local faster-whisper."
                )
                selected_provider = "faster-whisper"

        if scribe_result is not None:
            detected_lang = scribe_result["language"]
            full_text = scribe_result["text"]
            words = scribe_result["words"]
            alignment_source = scribe_result["alignment_source"]
            asr_metadata = scribe_result["asr_metadata"]
            asr_metadata["max_seconds_analyzed"] = max_seconds
        else:
            # Load 16kHz mono PCM directly as float32 NumPy array (bypasses PyAV 19 metadata_errors incompatibility)
            with wave.open(wav_16k, "rb") as wf:
                pcm_bytes = wf.readframes(wf.getnframes())
            audio_np = np.frombuffer(pcm_bytes, dtype=np.int16).astype(np.float32) / 32768.0

            from faster_whisper import WhisperModel

            model = WhisperModel(
                chosen_model,
                device=asr_cfg["device"],
                compute_type=asr_cfg["compute_type"],
                cpu_threads=int(asr_cfg["cpu_threads"]),
            )

            segments, info = model.transcribe(
                audio_np,
                language=language,
                task="transcribe",
                word_timestamps=True,
                vad_filter=True,
                condition_on_previous_text=False if language == "bn" else True,
            )

            words = []
            seg_texts: List[str] = []
            for seg in segments:
                if seg.text and seg.text.strip():
                    seg_texts.append(seg.text.strip())
                for w in seg.words or []:
                    tok = (w.word or "").strip()
                    if not tok:
                        continue
                    st = float(w.start)
                    en = max(st, float(w.end))
                    conf = float(getattr(w, "probability", 0.0))
                    words.append(
                        {
                            "index": len(words),
                            "word": tok,
                            "start": round(st, 3),
                            "end": round(en, 3),
                            "start_frame": _to_frame(st, fps),
                            "end_frame": _to_frame(en, fps),
                            "confidence": round(conf, 3),
                        }
                    )

            detected_lang = language or getattr(info, "language", "unknown")
            full_text = " ".join(seg_texts).strip()
            alignment_source = "faster_whisper_word_timestamps"
            asr_metadata = {
                "provider": "faster-whisper",
                "model_size": chosen_model,
                "device": asr_cfg["device"],
                "compute_type": asr_cfg["compute_type"],
                "detected_language": getattr(info, "language", detected_lang),
                "language_probability": round(float(getattr(info, "language_probability", 0.0)), 3),
                "max_seconds_analyzed": max_seconds,
            }

    # Never assume Bengali transcription guarantees forced-alignment accuracy
    is_bengali = detected_lang == "bn"
    forced_verified = False if is_bengali else bool(words)
    review_required = True if is_bengali or not words else False
    review_notes: List[str] = list(extra_notes)
    if is_bengali:
        if selected_provider == "elevenlabs-scribe":
            review_notes.append(
                "Bengali word timestamps from ElevenLabs Scribe should be spot-checked for timing drift; "
                "apply alignment_override.json if needed before final Remotion render."
            )
        else:
            review_notes.append(
                "Local faster-whisper small/medium on CPU can drift into Devanagari/English for Bengali "
                "(not wav2vec2 forced alignment); use --provider elevenlabs-scribe or alignment_override.json."
            )
    if not words:
        review_notes.append("ASR produced zero words; verify input audio track or speech presence.")

    manifest = _build_timing_manifest(
        fps=fps,
        language=detected_lang,
        alignment_source=alignment_source,
        forced_alignment_verified=forced_verified,
        review_required=review_required,
        review_notes=review_notes,
        audio_file=abs_media,
        duration_seconds=duration_sec,
        original_text=full_text,
        words=words,
        scenes=scenes,
    )
    manifest["asr_metadata"] = asr_metadata
    paths = _save_manifest_bundle(manifest, output_dir)
    return {"manifest": manifest, "paths": paths}


def apply_alignment_override(manifest_path: str, override_path: str) -> Dict[str, Any]:
    """
    Apply manual word or caption timing/text corrections from `alignment_override.json`
    onto an existing `timing_manifest.json` and regenerate `captions.srt`.
    """
    with open(manifest_path, "r", encoding="utf-8") as fh:
        manifest = json.load(fh)
    with open(override_path, "r", encoding="utf-8") as fh:
        override = json.load(fh)

    fps = int(manifest.get("fps", 30))
    words: List[Dict[str, Any]] = list(manifest.get("words", []))

    for patch in override.get("word_overrides", []):
        idx = int(patch["index"])
        if 0 <= idx < len(words):
            if "word" in patch:
                words[idx]["word"] = str(patch["word"])
            if "start" in patch:
                words[idx]["start"] = round(float(patch["start"]), 3)
            if "end" in patch:
                words[idx]["end"] = round(float(patch["end"]), 3)
            words[idx]["start_frame"] = _to_frame(words[idx]["start"], fps)
            words[idx]["end_frame"] = _to_frame(words[idx]["end"], fps)
            words[idx]["confidence"] = 1.0
            words[idx]["manually_corrected"] = True

    captions = group_words_into_captions(words, fps=fps)

    for cap_patch in override.get("caption_overrides", []):
        cidx = int(cap_patch["index"])
        if 0 <= cidx < len(captions):
            if "text" in cap_patch:
                captions[cidx]["text"] = str(cap_patch["text"])
            if "start" in cap_patch:
                captions[cidx]["start"] = round(float(cap_patch["start"]), 3)
            if "end" in cap_patch:
                captions[cidx]["end"] = round(float(cap_patch["end"]), 3)
            captions[cidx]["start_frame"] = _to_frame(captions[cidx]["start"], fps)
            captions[cidx]["end_frame"] = _to_frame(captions[cidx]["end"], fps)

    manifest["words"] = words
    manifest["captions"] = captions
    manifest["original_text"] = " ".join(w["word"] for w in words).strip()
    manifest["alignment_source"] = "manual_override"
    manifest["forced_alignment_verified"] = True
    manifest["review_required"] = False
    manifest["low_confidence_words"] = [
        w for w in words if float(w.get("confidence", 1.0)) < LOW_CONFIDENCE_THRESHOLD
    ]

    output_dir = os.path.dirname(os.path.abspath(manifest_path))
    paths = _save_manifest_bundle(manifest, output_dir)
    return {"manifest": manifest, "paths": paths}


def main() -> None:
    parser = argparse.ArgumentParser(description="Audio-First Speech-to-Video Sync Engine")
    sub = parser.add_subparsers(dest="command", required=True)

    p_gen = sub.add_parser("generate", help="Generate narration + timestamps with ElevenLabs")
    p_gen.add_argument("--text", required=True, help="Narration text")
    p_gen.add_argument("--out", required=True, help="Output directory")
    p_gen.add_argument("--lang", default="en", help="Language code (e.g. en, bn)")
    p_gen.add_argument("--voice-id", default=None, help="ElevenLabs voice ID")
    p_gen.add_argument("--model", default=DEFAULT_ELEVENLABS_MODEL, help="ElevenLabs model ID")
    p_gen.add_argument("--fps", type=int, default=30, help="Target video FPS")

    p_tr = sub.add_parser("transcribe", help="Transcribe & align existing audio/video")
    p_tr.add_argument("--input", required=True, help="Input audio/video file")
    p_tr.add_argument("--out", required=True, help="Output directory")
    p_tr.add_argument("--lang", default=None, help="Language code (en, bn, or omit for auto)")
    p_tr.add_argument("--model", default=None, help="Whisper model size (tiny, base, small, medium)")
    p_tr.add_argument("--provider", default="auto", choices=["auto", "faster-whisper", "elevenlabs-scribe"], help="ASR provider")
    p_tr.add_argument("--diarize", action="store_true", help="Enable speaker diarization (ElevenLabs Scribe)")
    p_tr.add_argument("--fps", type=int, default=30, help="Target video FPS")
    p_tr.add_argument("--max-seconds", type=float, default=None, help="Optional cap on seconds to transcribe")

    p_ov = sub.add_parser("override", help="Apply manual alignment_override.json")
    p_ov.add_argument("--manifest", required=True, help="Path to timing_manifest.json")
    p_ov.add_argument("--override", required=True, help="Path to alignment_override.json")

    args = parser.parse_args()
    if args.command == "generate":
        res = generate_elevenlabs_narration(
            text=args.text,
            output_dir=args.out,
            voice_id=args.voice_id,
            model_id=args.model,
            language=args.lang,
            fps=args.fps,
        )
        print(json.dumps({"paths": res["paths"], "word_count": res["manifest"]["word_count"]}, indent=2))
    elif args.command == "transcribe":
        res = transcribe_and_align(
            media_path=args.input,
            output_dir=args.out,
            language=args.lang,
            model_size=args.model,
            fps=args.fps,
            max_seconds=args.max_seconds,
            provider=args.provider,
            diarize=args.diarize,
        )
        print(
            json.dumps(
                {
                    "paths": res["paths"],
                    "language": res["manifest"]["language"],
                    "word_count": res["manifest"]["word_count"],
                    "forced_alignment_verified": res["manifest"]["forced_alignment_verified"],
                    "review_required": res["manifest"]["review_required"],
                },
                indent=2,
            )
        )
    elif args.command == "override":
        res = apply_alignment_override(args.manifest, args.override)
        print(json.dumps({"paths": res["paths"], "alignment_source": res["manifest"]["alignment_source"]}, indent=2))


if __name__ == "__main__":
    main()
