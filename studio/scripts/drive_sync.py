"""
drive_sync.py — Google Drive Sync Integration
Synchronizes generated final video packages to Google Drive for Desktop (G:\\My Drive\\Vids\\generated).
Provides instant phone access for social media posting.
"""

import os
import sys
import shutil
import argparse
from typing import Dict, Any

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GDRIVE_ROOT = r"G:\My Drive\Vids\generated"


def sync_to_drive(
    content_id: str,
    project_id: str = "block-puzzle-burst",
    source_dir: str = None
) -> Dict[str, Any]:
    """
    Copies the rendered video, captions, and editing plan to Google Drive.
    """
    if not os.path.exists(r"G:\My Drive"):
        raise FileNotFoundError("Google Drive for Desktop is not detected at G:\\My Drive.")

    if not source_dir:
        cid_lower = content_id.lower().replace("_", "-")
        candidates = []
        if "growth-day-04" in cid_lower or "puzzle-break" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "instagram-growth", "day-04-puzzle-break"),
            ])
        elif "growth-day-05" in cid_lower or "three-blocks" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "instagram-growth", "day-05-three-blocks-challenge"),
            ])
        elif "growth-day-06" in cid_lower or "one-move-changes" in cid_lower or "day-06" in cid_lower or "day06" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "instagram-growth", "day-06-one-move-changes-everything"),
            ])
        elif "growth-day-07" in cid_lower or "perfect-combination" in cid_lower or "day-07" in cid_lower or "day07" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "instagram-growth", "day-07-perfect-combination"),
            ])
        elif "growth-day-08" in cid_lower or "beat-your-high-score" in cid_lower or "high-score" in cid_lower or "day-08" in cid_lower or "day08" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "instagram-growth", "day-08-beat-your-high-score"),
            ])
        elif "growth-day-09" in cid_lower or "favourite-break" in cid_lower or "favorite-break" in cid_lower or "day-09" in cid_lower or "day09" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "instagram-growth", "day-09-favourite-break"),
            ])
        elif "growth-day-10" in cid_lower or "prove-your-skills" in cid_lower or "day-10" in cid_lower or "day10" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "instagram-growth", "day-10-prove-your-skills"),
            ])
        elif "day-04" in cid_lower or "day04" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "generated_outputs", project_id, "day-04"),
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "30-day-challenge", "day-04-offline-proof"),
            ])
        elif "day-05" in cid_lower or "day05" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "30-day-challenge", "day-05-puzzle-break"),
                os.path.join(WORKSPACE_ROOT, "generated_outputs", project_id, "day-05"),
            ])
        elif "bored" in cid_lower or "lifestyle" in cid_lower or "commute" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "lifestyle-reels", "bored-lets-play"),
                os.path.join(WORKSPACE_ROOT, "generated_outputs", project_id, "bored-lets-play"),
            ])
        elif "growth-day-01" in cid_lower or "day-01" in cid_lower or "day01" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "instagram-growth", "day-01-can-you-solve-this"),
            ])
        elif "growth-day-02" in cid_lower or "one-more-move" in cid_lower or "day-02" in cid_lower or "day02" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "instagram-growth", "day-02-one-more-move"),
            ])
        elif "growth-day-03" in cid_lower or "perfect-clear" in cid_lower or "day-03" in cid_lower or "day03" in cid_lower:
            candidates.extend([
                os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", "instagram-growth", "day-03-perfect-clear"),
            ])
        candidates.extend([
            os.path.join(WORKSPACE_ROOT, "generated_outputs", project_id, content_id),
            os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", content_id),
            os.path.join(WORKSPACE_ROOT, "generated_outputs", project_id, cid_lower),
            os.path.join(WORKSPACE_ROOT, "projects", project_id, "outputs", cid_lower),
        ])
        for c in candidates:
            if os.path.exists(c):
                source_dir = c
                break

    if not source_dir or not os.path.exists(source_dir):
        raise FileNotFoundError(f"Source output directory not found: {source_dir}")

    dest_folder = os.path.join(GDRIVE_ROOT, content_id)
    os.makedirs(dest_folder, exist_ok=True)

    synced_files = []
    for item in os.listdir(source_dir):
        src_item = os.path.join(source_dir, item)
        dst_item = os.path.join(dest_folder, item)
        if os.path.isfile(src_item) and item.endswith((".mp4", ".txt", ".md", ".json", ".png", ".jpg")):
            shutil.copy2(src_item, dst_item)
            synced_files.append(item)
        elif os.path.isdir(src_item):
            # Special handling for final/ and contact_sheet/ to avoid copying hundreds of temporary diagnostic frames
            if item == "final":
                for f in os.listdir(src_item):
                    if f.endswith((".mp4", ".png", ".jpg", ".wav", ".mp3", ".txt", ".srt", ".md", ".json")):
                        shutil.copy2(os.path.join(src_item, f), os.path.join(dest_folder, f))
                        synced_files.append(f)
            elif item == "contact_sheet":
                # Only copy top-level contact sheet images, not intermediate debug subdirectories
                for f in os.listdir(src_item):
                    p = os.path.join(src_item, f)
                    if os.path.isfile(p) and f.endswith((".png", ".jpg")):
                        shutil.copy2(p, os.path.join(dest_folder, f))
                        synced_files.append(f)
            elif item not in ("intermediate", "temp", "cache", "work", "audio_work", "audio_work_v2"):
                shutil.copytree(src_item, dst_item, dirs_exist_ok=True)
                synced_files.append(f"{item}/ (folder)")

    return {
        "status": "success",
        "content_id": content_id,
        "destination": dest_folder,
        "synced_files": synced_files
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sync deliverables to Google Drive")
    parser.add_argument("--content-id", required=True, help="Content ID e.g. BPB_DAY_04")
    parser.add_argument("--project", default="block-puzzle-burst", help="Project name")
    parser.add_argument("--source-dir", default=None, help="Explicit source directory")
    args = parser.parse_args()

    try:
        res = sync_to_drive(args.content_id, args.project, args.source_dir)
        print(f"✅ Successfully synced {len(res['synced_files'])} items to Google Drive:")
        print(f"📁 Destination: {res['destination']}")
        for f in res["synced_files"]:
            print(f"   • {f}")
        print("\nGoogle Drive is now syncing these files to your phone in real-time!")
    except Exception as e:
        print(f"❌ Error syncing to Google Drive: {e}")
        sys.exit(1)
