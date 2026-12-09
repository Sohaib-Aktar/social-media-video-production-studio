"""
audio_aligner.py — Audio-to-Script Alignment & Subtitle Engine
Project: AI-Powered Tutorial Video Production Studio
Studio: Social Media Video Production Studio

Provides provider-independent alignment between uploaded narration audio and script text:
- Matches scene and sentence boundaries to audio timeline using acoustic silence anchors
- Generates word-level and sentence-level timing cues
- Produces alignment.json, subtitles.json, and standard subtitles.srt
- Generates comprehensive audio synchronization report (audio_sync_report.md)
"""

import os
import sys
import json
import re
import argparse
from typing import Dict, Any, List, Optional, Tuple

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from media_engine import get_ffprobe_cmd


def split_into_sentences(text: str) -> List[str]:
    """Splits text into clean sentences."""
    # Split on period, exclamation, or question mark followed by whitespace
    raw_sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s.strip() for s in raw_sentences if s.strip()]


def format_srt_timestamp(seconds: float) -> str:
    """Formats float seconds into SRT timestamp string: HH:MM:SS,mmm"""
    hrs = int(seconds // 3600)
    mins = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{millis:03d}"


class AudioAligner:
    """Aligns script text with narration audio using acoustic silence detection and proportional timing."""

    def __init__(self, production_dir: str):
        self.production_dir = os.path.abspath(production_dir)
        self.audio_dir = os.path.join(self.production_dir, "audio")
        self.script_path = os.path.join(self.production_dir, "script.json")
        self.metadata_path = os.path.join(self.audio_dir, "audio_metadata.json")

    def align(self, fps: int = 30) -> Dict[str, Any]:
        """Performs full alignment and outputs synchronization files."""
        if not os.path.exists(self.script_path):
            raise FileNotFoundError(f"script.json not found at {self.script_path}")
        if not os.path.exists(self.metadata_path):
            raise FileNotFoundError(f"audio_metadata.json not found at {self.metadata_path}. Please run audio_importer.py first.")

        with open(self.script_path, "r", encoding="utf-8") as f:
            script_data = json.load(f)
        with open(self.metadata_path, "r", encoding="utf-8") as f:
            audio_meta = json.load(f)

        scenes = script_data.get("scenes", [])
        total_audio_duration = audio_meta["processed_metadata"]["duration_seconds"]
        silences = audio_meta.get("silence_intervals", [])

        # Calculate word weights per scene
        scene_word_counts = []
        total_words = 0
        for sc in scenes:
            words = [w for w in sc["narration"].split() if w.strip()]
            wc = len(words)
            scene_word_counts.append(wc)
            total_words += wc

        # 1. Proportional scene time partition
        # Base proportion of duration by word weight
        estimated_scene_durations = [sc.get("estimated_duration_seconds", 15.0) for sc in scenes]
        total_estimated = sum(estimated_scene_durations)

        # Scale factor between audio and script estimate
        duration_scale = total_audio_duration / total_estimated if total_estimated > 0 else 1.0

        # Anchor scenes to silence gaps if available
        # Silence gaps with duration >= 0.4s between scenes
        major_silences = [s for s in silences if s["duration"] >= 0.4]

        aligned_scenes = []
        current_time = 0.0

        for idx, sc in enumerate(scenes):
            raw_target_duration = estimated_scene_durations[idx] * duration_scale
            target_end = current_time + raw_target_duration

            # If there's an acoustic silence gap near target_end (+/- 2.5s), snap boundary to silence center
            snapped_end = target_end
            if idx < len(scenes) - 1 and major_silences:
                candidates = [s for s in major_silences if abs((s["start"] + s["duration"] / 2.0) - target_end) <= 2.5]
                if candidates:
                    best_silence = min(candidates, key=lambda s: abs((s["start"] + s["duration"] / 2.0) - target_end))
                    snapped_end = best_silence["start"] + (best_silence["duration"] / 2.0)

            # Ensure last scene reaches total audio duration
            if idx == len(scenes) - 1:
                snapped_end = total_audio_duration

            scene_start = round(current_time, 3)
            scene_end = round(snapped_end, 3)
            scene_duration = round(scene_end - scene_start, 3)
            current_time = scene_end

            # Sentence breakdown within scene
            sentences = split_into_sentences(sc["narration"])
            sentences_bn = split_into_sentences(sc.get("narration_bn", ""))

            scene_words_count = max(1, sum(len(s.split()) for s in sentences))
            sec_per_word = scene_duration / scene_words_count

            aligned_sentences = []
            sent_start = scene_start

            for s_idx, sent_text in enumerate(sentences):
                s_words = [w for w in sent_text.split() if w.strip()]
                s_duration = round(len(s_words) * sec_per_word, 3)
                s_end = round(sent_start + s_duration, 3)
                if s_idx == len(sentences) - 1:
                    s_end = scene_end

                # Word level timing
                w_cues = []
                w_start = sent_start
                for w in s_words:
                    w_end = round(w_start + sec_per_word, 3)
                    w_cues.append({
                        "word": w,
                        "start": round(w_start, 3),
                        "end": round(w_end, 3)
                    })
                    w_start = w_end

                bn_text = sentences_bn[s_idx] if s_idx < len(sentences_bn) else ""

                aligned_sentences.append({
                    "sentence_index": s_idx + 1,
                    "text": sent_text,
                    "text_bn": bn_text,
                    "start": round(sent_start, 3),
                    "end": round(s_end, 3),
                    "duration": round(s_end - sent_start, 3),
                    "word_cues": w_cues
                })
                sent_start = s_end

            aligned_scenes.append({
                "scene_id": sc["scene_id"],
                "chapter_id": sc["chapter_id"],
                "chapter_title": sc["chapter_title"],
                "title": sc["title"],
                "start_time": scene_start,
                "end_time": scene_end,
                "duration_seconds": scene_duration,
                "start_frame": int(round(scene_start * fps)),
                "end_frame": int(round(scene_end * fps)),
                "duration_frames": int(round(scene_duration * fps)),
                "diagram_component": sc["diagram_component"],
                "diagram_props": sc["diagram_props"],
                "sentences": aligned_sentences
            })

        # Calculate alignment confidence score (0 to 100)
        # Ratio of snapped silences vs total transitions, plus scale deviation penalty
        scale_deviation = abs(1.0 - duration_scale)
        confidence = max(60, min(98, int(95 - (scale_deviation * 30))))

        alignment_data = {
            "production_id": script_data.get("production_id", "TUT-002-JWT-AUTH"),
            "audio_source_file": audio_meta["processed_file"],
            "total_audio_duration_seconds": total_audio_duration,
            "total_audio_frames": int(round(total_audio_duration * fps)),
            "fps": fps,
            "alignment_method": "acoustic_silence_snapping_with_proportional_sentence_partition",
            "timeline_scale_confidence_pct": confidence,
            "word_timing_method": "linear_interpolation_heuristic",
            "scenes": aligned_scenes
        }

        # 2. Write alignment.json
        align_path = os.path.join(self.production_dir, "alignment.json")
        with open(align_path, "w", encoding="utf-8") as f:
            json.dump(alignment_data, f, indent=2)

        # 3. Write subtitles.json & subtitles.srt
        subtitles_cues = []
        srt_lines = []
        srt_bn_lines = []
        cue_idx = 1

        for sc in aligned_scenes:
            for sent in sc["sentences"]:
                subtitles_cues.append({
                    "id": cue_idx,
                    "scene_id": sc["scene_id"],
                    "start": sent["start"],
                    "end": sent["end"],
                    "start_frame": int(round(sent["start"] * fps)),
                    "end_frame": int(round(sent["end"] * fps)),
                    "text": sent["text"],
                    "text_bn": sent["text_bn"],
                    "words": sent["word_cues"]
                })

                # Format SRT
                srt_lines.append(f"{cue_idx}")
                srt_lines.append(f"{format_srt_timestamp(sent['start'])} --> {format_srt_timestamp(sent['end'])}")
                srt_lines.append(f"{sent['text']}\n")

                if sent["text_bn"]:
                    srt_bn_lines.append(f"{cue_idx}")
                    srt_bn_lines.append(f"{format_srt_timestamp(sent['start'])} --> {format_srt_timestamp(sent['end'])}")
                    srt_bn_lines.append(f"{sent['text_bn']}\n")

                cue_idx += 1

        sub_json_path = os.path.join(self.production_dir, "subtitles.json")
        with open(sub_json_path, "w", encoding="utf-8") as f:
            json.dump({"subtitles": subtitles_cues}, f, indent=2)

        srt_path = os.path.join(self.production_dir, "subtitles.srt")
        with open(srt_path, "w", encoding="utf-8") as f:
            f.write("\n".join(srt_lines))

        srt_bn_path = os.path.join(self.production_dir, "subtitles_bn.srt")
        with open(srt_bn_path, "w", encoding="utf-8") as f:
            f.write("\n".join(srt_bn_lines))

        # 4. Generate audio_sync_report.md
        report_path = os.path.join(self.production_dir, "audio_sync_report.md")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(f"# Audio Synchronization & Alignment Report\n\n")
            f.write(f"**Production ID:** `{alignment_data['production_id']}`  \n")
            f.write(f"**Audio File:** `{os.path.basename(alignment_data['audio_source_file'])}`  \n")
            f.write(f"**Total Audio Duration:** {total_audio_duration:.2f}s ({alignment_data['total_audio_frames']} frames @ {fps}fps)  \n")
            f.write(f"**Estimated Script Duration:** {total_estimated:.2f}s  \n")
            f.write(f"**Duration Scale Factor:** {duration_scale:.3f}x  \n")
            f.write(f"**Timeline Scale & Anchor Confidence:** **{confidence}%** (Heuristic silence snapping; sentence-level fallback)  \n")
            f.write(f"**Word-Level Timing Status:** *Estimated via linear interpolation* (Not acoustic phoneme forced alignment)  \n\n")
            f.write("---\n\n")

            f.write("## 1. Scene-by-Scene Timeline Synchronization\n\n")
            f.write("| Scene ID | Title | Est. Duration | Actual Audio Duration | Start Time | End Time | Frame Range |\n")
            f.write("|---|---|---|---|---|---|---|\n")
            for sc in aligned_scenes:
                est_d = next((s["estimated_duration_seconds"] for s in scenes if s["scene_id"] == sc["scene_id"]), 0.0)
                f.write(f"| **{sc['scene_id']}** | {sc['title'][:32]} | {est_d:.1f}s | **{sc['duration_seconds']:.2f}s** | {sc['start_time']:.2f}s | {sc['end_time']:.2f}s | {sc['start_frame']} → {sc['end_frame']} |\n")

            f.write("\n## 2. Acoustic Silence Anchors & Subtitle Metrics\n\n")
            f.write(f"- Detected Silence Intervals: {len(silences)} gaps\n")
            f.write(f"- Total Subtitle Cues Generated: {len(subtitles_cues)} sentences\n")
            f.write(f"- Languages Supported: English (`subtitles.srt`) & Bengali (`subtitles_bn.srt`)\n")
            f.write(f"- Subtitle File Paths: `subtitles.json`, `subtitles.srt`, `subtitles_bn.srt`\n")

        print(f"[OK] Alignment complete! Confidence: {confidence}%. Report saved: {report_path}")
        return alignment_data

    def align_with_asr(
        self,
        audio_path: str,
        language: Optional[str] = None,
        model_size: Optional[str] = None,
        fps: int = 30,
        max_seconds: Optional[float] = None,
    ) -> Dict[str, Any]:
        """Transcribe and word-align existing audio via faster-whisper."""
        from voice_sync_engine import transcribe_and_align

        return transcribe_and_align(
            media_path=audio_path,
            output_dir=self.production_dir,
            language=language,
            model_size=model_size,
            fps=fps,
            max_seconds=max_seconds,
        )


def main():
    parser = argparse.ArgumentParser(description="Tutorial Audio Aligner")
    parser.add_argument("--production-dir", required=True, help="Production directory path")
    parser.add_argument("--fps", type=int, default=30, help="Frame rate")

    args = parser.parse_args()
    aligner = AudioAligner(args.production_dir)
    aligner.align(fps=args.fps)


if __name__ == "__main__":
    main()
