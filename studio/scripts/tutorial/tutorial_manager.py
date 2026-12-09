"""
tutorial_manager.py — Automation & Management CLI for Tutorial Video Studio
Project: AI-Powered Tutorial Video Production Studio
Studio: Social Media Video Production Studio
"""

import os
import sys
import json
import argparse
import subprocess
from datetime import datetime
from typing import Dict, Any

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TUTORIAL_PROJECT_ROOT = os.path.join(WORKSPACE_ROOT, "projects", "tutorial_video_studio")
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from media_engine import inspect_media, get_ffmpeg_cmd, get_ffprobe_cmd
except ImportError:
    inspect_media = None
    get_ffmpeg_cmd = lambda: "ffmpeg"
    get_ffprobe_cmd = lambda: "ffprobe"


def get_bin_paths():
    ff = get_ffmpeg_cmd()
    ff_bin = ff[0] if isinstance(ff, (list, tuple)) else str(ff)
    fp = get_ffprobe_cmd()
    fp_bin = fp[0] if isinstance(fp, (list, tuple)) else str(fp)
    return ff_bin, fp_bin


def check_status() -> Dict[str, Any]:
    """Inspects the complete Tutorial Video Studio project environment."""
    config_path = os.path.join(TUTORIAL_PROJECT_ROOT, "project_config.json")
    if not os.path.exists(config_path):
        print(f"Error: Config not found at {config_path}")
        return {"status": "NOT_FOUND"}

    with open(config_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    directories = ["knowledge", "templates", "productions", "docs", "exports"]
    dir_status = {}
    for d in directories:
        p = os.path.join(TUTORIAL_PROJECT_ROOT, d)
        dir_status[d] = {
            "exists": os.path.exists(p),
            "count": len(os.listdir(p)) if os.path.exists(p) else 0,
        }

    # Remotion components count
    remotion_dir = os.path.join(WORKSPACE_ROOT, "studio", "remotion", "src", "tutorial")
    comp_count = 0
    if os.path.exists(remotion_dir):
        for root, _, files in os.walk(remotion_dir):
            comp_count += len([f for f in files if f.endswith(".tsx")])

    print("\n" + "=" * 65)
    print("  AI-POWERED TUTORIAL VIDEO PRODUCTION STUDIO — STATUS")
    print("=" * 65)
    print(f"  Project Name:     {cfg.get('project_name')}")
    print(f"  Version:          {cfg.get('version')}")
    print(f"  Theme:            {cfg.get('visual_design', {}).get('theme')}")
    print(f"  Primary BG:       {cfg.get('visual_design', {}).get('primary_background')}")
    print(f"  Supported Ratios: {', '.join(cfg.get('deliverable_standards', {}).get('supported_aspect_ratios', []))}")
    print(f"  Remotion Engine:  {comp_count} TSX components active in my-video/src/tutorial")
    print("-" * 65)
    print("  Directory Health:")
    for d, info in dir_status.items():
        state = "OK" if info["exists"] else "MISSING"
        print(f"    - {d:15} : {state} ({info['count']} items)")
    print("=" * 65 + "\n")

    return {"config": cfg, "directories": dir_status, "components": comp_count}


def generate_contact_sheet(video_path: str, output_image_path: str, num_frames: int = 12) -> str:
    """Generates an annotated contact sheet from a rendered tutorial video."""
    ffmpeg_bin, ffprobe_bin = get_bin_paths()

    cmd_dur = [
        ffprobe_bin, "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        video_path
    ]
    res_dur = subprocess.run(cmd_dur, capture_output=True, text=True, check=True)
    duration = float(res_dur.stdout.strip())

    interval = duration / (num_frames + 1)
    timestamps = [interval * (i + 1) for i in range(num_frames)]

    output_dir = os.path.dirname(os.path.abspath(output_image_path))
    os.makedirs(output_dir, exist_ok=True)
    temp_dir = os.path.join(output_dir, "temp_frames")
    os.makedirs(temp_dir, exist_ok=True)

    extracted_frames = []
    for idx, ts in enumerate(timestamps):
        frame_out = os.path.join(temp_dir, f"frame_{idx:02d}.jpg")
        cmd_extract = [
            ffmpeg_bin, "-y", "-ss", f"{ts:.2f}",
            "-i", video_path, "-vframes", "1",
            "-q:v", "2", frame_out
        ]
        subprocess.run(cmd_extract, capture_output=True, check=True)
        if os.path.exists(frame_out):
            extracted_frames.append(frame_out)

    if not extracted_frames:
        raise RuntimeError("Failed to extract frames for contact sheet.")

    # Tile into grid using PIL
    from PIL import Image, ImageDraw

    loaded_images = [Image.open(f) for f in extracted_frames]
    fw, fh = loaded_images[0].size

    cols = 4
    rows = (len(loaded_images) + cols - 1) // cols

    pad = 8
    target_fw = 360
    target_fh = int(fh * (target_fw / fw))

    total_w = cols * target_fw + (cols + 1) * pad
    total_h = rows * target_fh + (rows + 1) * pad + 60

    grid = Image.new("RGB", (total_w, total_h), color=(8, 13, 26))
    draw = ImageDraw.Draw(grid)

    draw.text((pad + 10, 16), f"TUTORIAL STUDIO — CONTACT SHEET ({len(loaded_images)} FRAMES)", fill=(0, 242, 254))

    for idx, (img, ts) in enumerate(zip(loaded_images, timestamps)):
        r = idx // cols
        c = idx % cols
        x = pad + c * (target_fw + pad)
        y = 60 + pad + r * (target_fh + pad)

        resized = img.resize((target_fw, target_fh), Image.Resampling.LANCZOS)
        grid.paste(resized, (x, y))

        ts_text = f"{int(ts // 60):02d}:{int(ts % 60):02d}s"
        draw.rectangle([x + 6, y + 6, x + 70, y + 26], fill=(8, 13, 26))
        draw.text((x + 12, y + 9), ts_text, fill=(255, 255, 255))

    grid.save(output_image_path, quality=92)
    for img in loaded_images:
        img.close()

    for f in extracted_frames:
        try:
            os.remove(f)
        except OSError:
            pass
    try:
        os.rmdir(temp_dir)
    except OSError:
        pass

    print(f"[OK] Contact sheet generated: {output_image_path}")
    return output_image_path


def main():
    parser = argparse.ArgumentParser(description="Tutorial Video Studio CLI Manager")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("status", help="Check studio environment status")

    p_cs = subparsers.add_parser("contact-sheet", help="Generate contact sheet")
    p_cs.add_argument("video", help="Path to video")
    p_cs.add_argument("--output", default="tutorial_contact_sheet.jpg")
    p_cs.add_argument("--frames", type=int, default=12)

    args = parser.parse_args()

    if args.command == "status" or not args.command:
        check_status()
    elif args.command == "contact-sheet":
        generate_contact_sheet(args.video, args.output, num_frames=args.frames)


if __name__ == "__main__":
    main()

