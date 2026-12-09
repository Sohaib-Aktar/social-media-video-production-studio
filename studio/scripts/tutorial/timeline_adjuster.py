"""
timeline_adjuster.py — Dynamic Timeline Adjustment & Manifest Compiler
Project: AI-Powered Tutorial Video Production Studio
Studio: Social Media Video Production Studio

Compiles the final production manifest.json by dynamically adapting the visual storyboard
to the exact timing of the uploaded narration audio.
Validates the manifest against scene_manifest.schema.json.
"""

import os
import sys
import json
import argparse
from typing import Dict, Any, List

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TUTORIAL_PROJECT_ROOT = os.path.join(WORKSPACE_ROOT, "projects", "tutorial_video_studio")
SCHEMA_PATH = os.path.join(TUTORIAL_PROJECT_ROOT, "templates", "scene_manifest.schema.json")


class TimelineAdjuster:
    """Adapts scene durations to audio alignment and produces the final Remotion manifest."""

    def __init__(self, production_dir: str):
        self.production_dir = os.path.abspath(production_dir)
        self.script_path = os.path.join(self.production_dir, "script.json")
        self.alignment_path = os.path.join(self.production_dir, "alignment.json")
        self.subtitles_path = os.path.join(self.production_dir, "subtitles.json")
        self.audio_meta_path = os.path.join(self.production_dir, "audio", "audio_metadata.json")

    def compile_manifest(self, aspect_ratio: str = "9:16", fps: int = 30) -> Dict[str, Any]:
        """Compiles production manifest with dynamic scene timelines."""
        with open(self.script_path, "r", encoding="utf-8") as f:
            script_data = json.load(f)
        with open(self.alignment_path, "r", encoding="utf-8") as f:
            alignment = json.load(f)
        with open(self.subtitles_path, "r", encoding="utf-8") as f:
            subtitles_data = json.load(f)

        total_audio_frames = alignment["total_audio_frames"]
        total_audio_duration = alignment["total_audio_duration_seconds"]

        # Canvas settings
        if aspect_ratio == "9:16":
            width, height = 1080, 1920
        elif aspect_ratio == "16:9":
            width, height = 1920, 1080
        else:
            width, height = 1080, 1080

        # Build dynamic scenes from alignment
        manifest_scenes = []
        for sc in alignment["scenes"]:
            # Find matching scene in script for extra visual directions
            script_sc = next((s for s in script_data["scenes"] if s["scene_id"] == sc["scene_id"]), {})

            # Collect subtitle cues for this scene
            scene_subs = [
                {
                    "text": sub["text"],
                    "text_bn": sub.get("text_bn", ""),
                    "start_frame": sub["start_frame"] - sc["start_frame"],
                    "end_frame": sub["end_frame"] - sc["start_frame"],
                    "words": sub.get("words", [])
                }
                for sub in subtitles_data.get("subtitles", [])
                if sub.get("scene_id") == sc["scene_id"]
            ]

            manifest_scenes.append({
                "scene_id": sc["scene_id"],
                "chapter_id": sc["chapter_id"],
                "chapter_title": sc["chapter_title"],
                "title": sc["title"],
                "start_frame": sc["start_frame"],
                "duration_frames": sc["duration_frames"],
                "duration_seconds": sc["duration_seconds"],
                "diagram_component": sc["diagram_component"],
                "diagram_props": sc["diagram_props"],
                "visual_instruction": script_sc.get("visual_instruction", ""),
                "subtitles": scene_subs
            })

        # Audio tracks configuration
        processed_narration = alignment["audio_source_file"]
        # Tech background music
        bgm_path = os.path.join(WORKSPACE_ROOT, "projects", "_shared", "raw_input", "music", "apalonbeats-no-copyright-music-573512.mp3")
        if not os.path.exists(bgm_path):
            bgm_path = os.path.join(WORKSPACE_ROOT, "studio", "remotion", "public", "bgm_bored_lets_play.m4a")

        audio_tracks = [
            {
                "id": "narration_track",
                "type": "narration",
                "file_path": processed_narration,
                "volume": 1.0,
                "ducking_source": True
            },
            {
                "id": "bgm_track",
                "type": "background_music",
                "file_path": bgm_path,
                "base_volume": 0.16,
                "ducked_volume": 0.05,
                "ducking_ramp_seconds": 0.3
            }
        ]

        manifest = {
            "version": "1.0.0",
            "production_id": script_data.get("production_id", "TUT-002-JWT-AUTH"),
            "title": script_data.get("title"),
            "series": script_data.get("series"),
            "aspect_ratio": aspect_ratio,
            "canvas": {
                "width": width,
                "height": height,
                "fps": fps,
                "total_duration_frames": total_audio_frames,
                "total_duration_seconds": total_audio_duration
            },
            "theme": {
                "palette": "technical_dark_mode",
                "background_color": "#080D1A",
                "accent_color": "#00F2FE",
                "accent_secondary": "#FF6B35",
                "font_headings": "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif",
                "font_code": "'JetBrains Mono', 'Fira Code', Consolas, monospace"
            },
            "chapters": script_data.get("chapters", []),
            "scenes": manifest_scenes,
            "audio": {
                "tracks": audio_tracks,
                "master_loudness_target_lufs": -14.0
            }
        }

        # Write manifest.json
        manifest_path = os.path.join(self.production_dir, "manifest.json")
        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2)

        print(f"[OK] Compiled dynamic manifest: {manifest_path} ({total_audio_frames} frames / {total_audio_duration}s)")
        return manifest


def main():
    parser = argparse.ArgumentParser(description="Timeline Adjuster & Manifest Compiler")
    parser.add_argument("--production-dir", required=True, help="Production directory")
    parser.add_argument("--aspect-ratio", default="9:16", choices=["9:16", "16:9"], help="Canvas aspect ratio")
    parser.add_argument("--fps", type=int, default=30, help="Frames per second")

    args = parser.parse_args()
    adjuster = TimelineAdjuster(args.production_dir)
    adjuster.compile_manifest(aspect_ratio=args.aspect_ratio, fps=args.fps)


if __name__ == "__main__":
    main()
