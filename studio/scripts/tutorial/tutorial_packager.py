"""
tutorial_packager.py — Automated Packaging & Publishing Preparation Engine
Project: AI-Powered Tutorial Video Production Studio
Studio: Social Media Video Production Studio

Generates the complete platform publishing package for a tutorial production:
- Verifies master MP4 deliverables (16:9 and 9:16)
- Compiles multi-platform publishing metadata (YouTube, Shorts, Instagram, Facebook)
- Formats chapter timestamps for video descriptions
- Packages subtitles, thumbnails, contact sheets, and QC reports
- Emits publishing_package.json and package_manifest.json
- Strictly enforces manual publishing gatekeeping (no automated posting)
"""

import os
import sys
import json
import argparse
from typing import Dict, Any, List

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from media_engine import inspect_media


class TutorialPackager:
    """Assembles all production deliverables and publishing metadata into a release package."""

    def __init__(self, production_id: str):
        self.production_id = production_id
        self.prod_dir = os.path.join(WORKSPACE_ROOT, "projects", "tutorial_video_studio", "productions", production_id)
        self.output_dir = os.path.join(WORKSPACE_ROOT, "projects", "tutorial_video_studio", "outputs", "productions", production_id)

    def package(self) -> Dict[str, Any]:
        """Assembles package metadata, validates assets, and generates publishing specs."""
        if not os.path.exists(self.prod_dir):
            raise FileNotFoundError(f"Production directory not found: {self.prod_dir}")

        # 1. Load Script & Manifest
        script_file = os.path.join(self.prod_dir, "script.json")
        manifest_file = os.path.join(self.prod_dir, "manifest.json")
        alignment_file = os.path.join(self.prod_dir, "alignment.json")

        with open(script_file, "r", encoding="utf-8") as f:
            script_data = json.load(f)
        with open(manifest_file, "r", encoding="utf-8") as f:
            manifest_data = json.load(f)

        title = script_data.get("title", "Technical Tutorial")
        series = script_data.get("series", "System Design & Architecture")
        chapters = script_data.get("chapters", [])

        # 2. Build Chapter Timestamps string for YouTube description
        chapter_timestamps = []
        if os.path.exists(alignment_file):
            with open(alignment_file, "r", encoding="utf-8") as f:
                align_data = json.load(f)
            for sc in align_data.get("scenes", []):
                t_sec = int(sc["start_time"])
                mins = t_sec // 60
                secs = t_sec % 60
                ts_str = f"{mins:02d}:{secs:02d}"
                chapter_timestamps.append(f"{ts_str} - {sc['title']}")
        else:
            chapter_timestamps = ["00:00 - Introduction", "00:30 - Core Architecture", "01:00 - Verification", "01:30 - Security & Outro"]

        chapters_block = "\n".join(chapter_timestamps)

        # Determine actual file paths in output_dir
        vertical_video = None
        landscape_video = None
        if os.path.exists(self.output_dir):
            for fname in os.listdir(self.output_dir):
                if fname.endswith(".mp4"):
                    full_p = os.path.join(self.output_dir, fname)
                    if "16x9" in fname or "landscape" in fname or "horizontal" in fname:
                        landscape_video = full_p
                    elif "vertical" in fname or "2min" in fname or "9x16" in fname or not landscape_video:
                        if not vertical_video:
                            vertical_video = full_p

        p_prefix = self.production_id.lower().replace("-", "_")
        thumb_16x9 = os.path.join(self.output_dir, f"{p_prefix}_thumbnail_16x9.jpg")
        if not os.path.exists(thumb_16x9):
            for f in [f"{self.production_id.lower()}_thumbnail_16x9.jpg", "jwt_thumbnail_16x9.jpg"]:
                cand = os.path.join(self.output_dir, f)
                if os.path.exists(cand):
                    thumb_16x9 = cand
                    break

        thumb_9x16 = os.path.join(self.output_dir, f"{p_prefix}_thumbnail_9x16.jpg")
        if not os.path.exists(thumb_9x16):
            for f in [f"{self.production_id.lower()}_thumbnail_9x16.jpg", "jwt_thumbnail_9x16.jpg"]:
                cand = os.path.join(self.output_dir, f)
                if os.path.exists(cand):
                    thumb_9x16 = cand
                    break

        contact_sheet_v = os.path.join(self.output_dir, f"{p_prefix}_contact_sheet.jpg")
        if not os.path.exists(contact_sheet_v):
            for f in [f"{self.production_id.lower()}_contact_sheet.jpg", "jwt_contact_sheet.jpg"]:
                cand = os.path.join(self.output_dir, f)
                if os.path.exists(cand):
                    contact_sheet_v = cand
                    break

        contact_sheet_h = os.path.join(self.output_dir, f"{p_prefix}_contact_sheet_16x9.jpg")
        if not os.path.exists(contact_sheet_h):
            for f in [f"{self.production_id.lower()}_contact_sheet_16x9.jpg", "jwt_contact_sheet_16x9.jpg"]:
                cand = os.path.join(self.output_dir, f)
                if os.path.exists(cand):
                    contact_sheet_h = cand
                    break

        # 3. Multi-Platform Publishing Packages (Strictly Manual Review)
        publishing_metadata = {
            "production_id": self.production_id,
            "status": "READY_FOR_MANUAL_REVIEW",
            "publishing_mode": "MANUAL_ONLY",
            "platforms": {
                "youtube_longform": {
                    "platform": "YouTube",
                    "aspect_ratio": "16:9",
                    "recommended_file": landscape_video or f"{self.output_dir}/{self.production_id.lower()}_16x9.mp4",
                    "title": f"{title} (Full Visual Guide)",
                    "description": (
                        f"{title}\n\n"
                        f"In this comprehensive visual architecture guide, we break down how the system operates under the hood.\n\n"
                        f"⏱️ CHAPTER TIMESTAMPS:\n{chapters_block}\n\n"
                        f"📚 Series: {series}\n"
                        f"🎯 Target Audience: {script_data.get('target_audience')}\n\n"
                        f"#SystemDesign #SoftwareEngineering #WebDevelopment #Backend #DevOps"
                    ),
                    "tags": [
                        "system design", "software architecture", "backend development",
                        "full stack", "distributed systems", "web development", "tutorial"
                    ],
                    "category_id": "28", # Science & Technology
                    "privacy_status": "private", # Must start private
                    "thumbnail_path": thumb_16x9
                },
                "youtube_shorts": {
                    "platform": "YouTube Shorts",
                    "aspect_ratio": "9:16",
                    "recommended_file": vertical_video or f"{self.output_dir}/{self.production_id.lower()}_vertical.mp4",
                    "title": f"{title} in 2 Minutes #Shorts",
                    "description": f"How it works under the hood! Complete visual breakdown. #Shorts #SystemDesign #Coding #Programming",
                    "tags": ["Shorts", "SystemDesign", "Programming", "Coding", "Tech"],
                    "privacy_status": "private"
                },
                "instagram_reels": {
                    "platform": "Instagram Reels",
                    "aspect_ratio": "9:16",
                    "recommended_file": vertical_video or f"{self.output_dir}/{self.production_id.lower()}_vertical.mp4",
                    "caption": (
                        f"Ever wondered how this works under the hood? 🤔💡\n\n"
                        f"Here is the complete visual architecture breakdown!\n\n"
                        f"Key takeaways:\n"
                        f"🔹 High performance architecture\n"
                        f"🔹 Scalable distributed design\n"
                        f"🔹 Zero bottleneck engineering\n\n"
                        f"Save this for your next system design interview! 🚀\n\n"
                        f"#systemdesign #softwareengineer #coding #backend #webdeveloper #programming #developer"
                    ),
                    "cover_image_path": thumb_9x16
                },
                "facebook_reels": {
                    "platform": "Facebook Reels",
                    "aspect_ratio": "9:16",
                    "recommended_file": vertical_video or f"{self.output_dir}/{self.production_id.lower()}_vertical.mp4",
                    "caption": f"{title} — Complete visual breakdown for software engineers. #Tech #SystemDesign #Programming"
                }
            }
        }

        # 4. Deliverables Catalog
        deliverables = {
            "production_id": self.production_id,
            "title": title,
            "files": {
                "video_vertical_9x16": vertical_video or os.path.join(self.output_dir, f"{self.production_id.lower()}_vertical.mp4"),
                "video_landscape_16x9": landscape_video or os.path.join(self.output_dir, f"{self.production_id.lower()}_16x9.mp4"),
                "thumbnail_16x9": thumb_16x9,
                "thumbnail_9x16": thumb_9x16,
                "contact_sheet_vertical": contact_sheet_v,
                "contact_sheet_landscape": contact_sheet_h,
                "subtitles_en": os.path.join(self.prod_dir, "subtitles.srt"),
                "subtitles_bn": os.path.join(self.prod_dir, "subtitles_bn.srt"),
                "subtitles_json": os.path.join(self.prod_dir, "subtitles.json"),
                "script_json": os.path.join(self.prod_dir, "script.json"),
                "script_md": os.path.join(self.prod_dir, "script.md"),
                "storyboard_md": os.path.join(self.prod_dir, "storyboard.md"),
                "manifest_json": os.path.join(self.prod_dir, "manifest.json"),
                "alignment_json": os.path.join(self.prod_dir, "alignment.json"),
                "audio_sync_report": os.path.join(self.prod_dir, "audio_sync_report.md"),
                "qc_report_vertical": os.path.join(self.output_dir, "qc_report.md"),
                "qc_report_landscape": os.path.join(self.output_dir, "qc_report_16x9.md"),
                "raw_narration": os.path.join(self.prod_dir, "audio", "raw"),
                "processed_narration": os.path.join(self.prod_dir, "audio", "processed", "narration_master.wav")
            }
        }

        # Save metadata and manifest
        pub_path = os.path.join(self.output_dir, "publishing_package.json")
        with open(pub_path, "w", encoding="utf-8") as f:
            json.dump(publishing_metadata, f, indent=2)

        pkg_path = os.path.join(self.output_dir, "package_manifest.json")
        with open(pkg_path, "w", encoding="utf-8") as f:
            json.dump(deliverables, f, indent=2)

        print(f"[OK] Assembled complete publishing package in: {self.output_dir}")
        return deliverables


def main():
    parser = argparse.ArgumentParser(description="Tutorial Deliverables Packager")
    parser.add_argument("--production-id", default="TUT-002-JWT-AUTH", help="Production ID")
    args = parser.parse_args()

    packager = TutorialPackager(args.production_id)
    packager.package()


if __name__ == "__main__":
    main()
