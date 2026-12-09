"""
audio_importer.py — Audio Import & Intake Engine for Tutorial Video Studio
Project: AI-Powered Tutorial Video Production Studio
Studio: Social Media Video Production Studio

Handles the mandatory manual ElevenLabs audio workflow:
- Ingests uploaded MP3 / WAV audio (single master file or per-scene files)
- Performs non-destructive preservation of raw uploads
- Detects format, sample rate, channels, bit rate, and exact duration
- Runs silence detection and broadcast EBU R128 loudness normalization
- Provides offline local TTS fallback for complete offline testability
"""

import os
import sys
import json
import shutil
import subprocess
import argparse
from typing import Dict, Any, List, Optional, Tuple

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from media_engine import get_ffmpeg_cmd, get_ffprobe_cmd, run_command
from audio_engine import generate_voiceover, normalize_audio


class AudioImporter:
    """Manages audio ingestion, technical inspection, normalization, and archiving."""

    def __init__(self, production_dir: str):
        self.production_dir = os.path.abspath(production_dir)
        self.audio_dir = os.path.join(self.production_dir, "audio")
        self.raw_dir = os.path.join(self.audio_dir, "raw")
        self.processed_dir = os.path.join(self.audio_dir, "processed")
        os.makedirs(self.raw_dir, exist_ok=True)
        os.makedirs(self.processed_dir, exist_ok=True)

    def inspect_audio(self, filepath: str) -> Dict[str, Any]:
        """Extracts technical stream metadata via ffprobe."""
        ffprobe = get_ffprobe_cmd()
        cmd = ffprobe + [
            "-v", "error",
            "-show_entries", "format=duration,size,bit_rate,format_name:stream=codec_name,sample_rate,channels",
            "-of", "json",
            filepath
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        if res.returncode != 0:
            raise RuntimeError(f"FFprobe failed on {filepath}: {res.stderr}")

        info = json.loads(res.stdout)
        fmt = info.get("format", {})
        streams = info.get("streams", [])
        astream = streams[0] if streams else {}

        duration = float(fmt.get("duration", astream.get("duration", 0.0)))
        sample_rate = int(astream.get("sample_rate", 44100))
        channels = int(astream.get("channels", 2))
        codec = astream.get("codec_name", os.path.splitext(filepath)[1].lstrip("."))
        bitrate = int(fmt.get("bit_rate", astream.get("bit_rate", 0))) if fmt.get("bit_rate") or astream.get("bit_rate") else None
        size = int(fmt.get("size", os.path.getsize(filepath) if os.path.exists(filepath) else 0))

        return {
            "filepath": filepath,
            "filename": os.path.basename(filepath),
            "duration_seconds": round(duration, 3),
            "sample_rate": sample_rate,
            "channels": channels,
            "codec": codec,
            "bitrate": bitrate,
            "file_size_bytes": size,
            "format": os.path.splitext(filepath)[1].lstrip(".").lower()
        }

    def detect_silence(self, filepath: str, noise_db: float = -35.0, min_duration: float = 0.3) -> List[Dict[str, float]]:
        """Detects pause and silence intervals using FFmpeg silencedetect."""
        ffmpeg = get_ffmpeg_cmd()
        cmd = ffmpeg + [
            "-hide_banner",
            "-i", filepath,
            "-af", f"silencedetect=noise={noise_db}dB:d={min_duration}",
            "-f", "null",
            "-"
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        stderr = res.stderr

        silence_intervals = []
        cur_start = None
        for line in stderr.splitlines():
            line = line.strip()
            if "silence_start:" in line:
                try:
                    parts = line.split("silence_start:")
                    cur_start = float(parts[1].split()[0])
                except (IndexError, ValueError):
                    pass
            elif "silence_end:" in line and cur_start is not None:
                try:
                    parts = line.split("silence_end:")
                    subparts = parts[1].split("|")
                    cur_end = float(subparts[0].split()[0])
                    dur = cur_end - cur_start
                    silence_intervals.append({
                        "start": round(cur_start, 3),
                        "end": round(cur_end, 3),
                        "duration": round(dur, 3)
                    })
                    cur_start = None
                except (IndexError, ValueError):
                    pass

        return silence_intervals

    def import_external_narration(self, uploaded_filepath: str, destination_name: str = "narration_master.wav") -> Dict[str, Any]:
        """
        Non-destructively archives the uploaded MP3/WAV into audio/raw,
        then normalizes and converts to pristine 48kHz stereo WAV in audio/processed.
        """
        abs_src = os.path.abspath(uploaded_filepath)
        if not os.path.exists(abs_src):
            raise FileNotFoundError(f"Uploaded audio not found at: {abs_src}")

        ext = os.path.splitext(abs_src)[1].lower()
        if ext not in [".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg"]:
            raise ValueError(f"Unsupported audio format: {ext}. Expected MP3 or WAV.")

        # 1. Non-destructive Raw Archive
        raw_dest = os.path.join(self.raw_dir, f"uploaded_{os.path.basename(abs_src)}")
        shutil.copy2(abs_src, raw_dest)

        raw_meta = self.inspect_audio(raw_dest)

        # 2. Normalize and standardize to 48kHz WAV
        processed_dest = os.path.join(self.processed_dir, destination_name)
        ffmpeg = get_ffmpeg_cmd()
        norm_cmd = ffmpeg + [
            "-y",
            "-i", raw_dest,
            "-af", "loudnorm=I=-14:LRA=11:TP=-1.5",
            "-ar", "48000",
            "-ac", "2",
            "-c:a", "pcm_s16le",
            processed_dest
        ]
        run_command(norm_cmd)

        proc_meta = self.inspect_audio(processed_dest)
        silences = self.detect_silence(processed_dest)

        result = {
            "status": "IMPORTED",
            "raw_file": raw_dest,
            "processed_file": processed_dest,
            "raw_metadata": raw_meta,
            "processed_metadata": proc_meta,
            "silence_intervals_count": len(silences),
            "silence_intervals": silences
        }

        # Save metadata record
        meta_path = os.path.join(self.audio_dir, "audio_metadata.json")
        with open(meta_path, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)

        print(f"[OK] Ingested audio: {processed_dest} (Duration: {proc_meta['duration_seconds']}s, Silences: {len(silences)})")
        return result

    def generate_offline_test_narration(self, script_path: str) -> Dict[str, Any]:
        """
        Offline fallback: Synthesizes narration directly from script.json using Windows SAPI5,
        allowing complete end-to-end testing without external ElevenLabs credits or API keys.
        """
        with open(script_path, "r", encoding="utf-8") as f:
            script_data = json.load(f)

        scenes = script_data.get("scenes", [])
        temp_wavs = []

        print(f"[INFO] Synthesizing offline fallback narration for {len(scenes)} scenes...")
        for idx, sc in enumerate(scenes):
            sc_wav = os.path.join(self.raw_dir, f"temp_scene_{idx+1:02d}.wav")
            # Synthesize with pleasant natural pacing (rate=-1 is slightly slower, clear technical pace)
            generate_voiceover(sc["narration"], sc_wav, rate=-1, volume=100)
            temp_wavs.append(sc_wav)

        # Concat all scenes with 0.8s silence padding between scenes
        concat_list = os.path.join(self.raw_dir, "concat_list.txt")
        # Create 0.8s silence wav
        silence_wav = os.path.join(self.raw_dir, "silence_pad.wav")
        ffmpeg = get_ffmpeg_cmd()
        cmd_silence = ffmpeg + [
            "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
            "-t", "0.8", "-c:a", "pcm_s16le", silence_wav
        ]
        run_command(cmd_silence)

        with open(concat_list, "w", encoding="utf-8") as f:
            for i, tw in enumerate(temp_wavs):
                f.write(f"file '{tw.replace(chr(92), '/')}'\n")
                if i < len(temp_wavs) - 1:
                    f.write(f"file '{silence_wav.replace(chr(92), '/')}'\n")

        master_raw = os.path.join(self.raw_dir, "synthesized_master_narration.wav")
        cmd_concat = ffmpeg + [
            "-y", "-f", "concat", "-safe", "0",
            "-i", concat_list,
            "-c:a", "pcm_s16le", master_raw
        ]
        run_command(cmd_concat)

        # Clean up temporary scene fragments
        for tw in temp_wavs:
            try:
                os.remove(tw)
            except OSError:
                pass
        try:
            os.remove(concat_list)
            os.remove(silence_wav)
        except OSError:
            pass

        # Now import through the standard pipeline
        return self.import_external_narration(master_raw, destination_name="narration_master.wav")

    def generate_elevenlabs_audio(
        self,
        text: str,
        language: str = "en",
        voice_id: Optional[str] = None,
        model_id: str = "eleven_multilingual_v2",
        fps: int = 30,
    ) -> Dict[str, Any]:
        """Generate narration via ElevenLabs API with word-level timing manifest."""
        from voice_sync_engine import generate_elevenlabs_narration

        result = generate_elevenlabs_narration(
            text=text,
            output_dir=self.processed_dir,
            voice_id=voice_id,
            model_id=model_id,
            language=language,
            fps=fps,
        )
        raw_mp3 = result["paths"].get("raw_mp3")
        if raw_mp3 and os.path.exists(raw_mp3):
            shutil.copy2(raw_mp3, os.path.join(self.raw_dir, os.path.basename(raw_mp3)))
        return result


def main():
    parser = argparse.ArgumentParser(description="Tutorial Studio Audio Importer")
    parser.add_argument("--production-dir", required=True, help="Path to production folder")
    parser.add_argument("--upload", help="Path to uploaded MP3/WAV file from ElevenLabs")
    parser.add_argument("--synthesize-test", action="store_true", help="Generate offline test narration")
    parser.add_argument("--script", help="Path to script.json for synthesis")

    args = parser.parse_args()
    importer = AudioImporter(args.production_dir)

    if args.upload:
        importer.import_external_narration(args.upload)
    elif args.synthesize_test:
        script_file = args.script or os.path.join(args.production_dir, "script.json")
        importer.generate_offline_test_narration(script_file)
    else:
        print("Specify either --upload <file> or --synthesize-test")


if __name__ == "__main__":
    main()
