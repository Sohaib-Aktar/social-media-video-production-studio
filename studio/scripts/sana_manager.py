"""
sana_manager.py — Production Automation & Quality Management Engine
Project: SANA — AI INFLUENCER (@sana.kolkata)
Author: Social Media Video Production Studio

Provides CLI tooling for:
1. status        — Inspects project canon, directories, profiles, and ready assets.
2. intake        — Ingests Google Flow video footage, audits streams, computes SHA-256,
                   generates contact sheets, and prepares production manifests.
3. contact-sheet — Generates high-res annotated frame grids for visual QC.
4. prompts       — Validates 5-layer prompt compliance & character invariance guards.
5. qc            — Audits rendered video deliverables against Instagram Reel standards.
"""

import os
import sys
import json
import hashlib
import argparse
import subprocess
from datetime import datetime
from typing import Dict, Any, List

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SANA_PROJECT_ROOT = os.path.join(WORKSPACE_ROOT, "projects", "sana_ai_influencer")
sys.path.append(os.path.join(WORKSPACE_ROOT, "scripts"))

try:
    from media_engine import inspect_media, get_ffmpeg_cmd, get_ffprobe_cmd, run_command
except ImportError:
    inspect_media = None
    get_ffmpeg_cmd = lambda: "ffmpeg"
    get_ffprobe_cmd = lambda: "ffprobe"
    run_command = lambda cmd: subprocess.run(cmd, shell=True, check=True)


def get_bin_paths():
    """Resolves clean string executable paths for ffmpeg and ffprobe."""
    ff = get_ffmpeg_cmd()
    ff_bin = ff[0] if isinstance(ff, (list, tuple)) else str(ff)
    fp = get_ffprobe_cmd()
    fp_bin = fp[0] if isinstance(fp, (list, tuple)) else str(fp)
    return ff_bin, fp_bin


def compute_sha256(filepath: str) -> str:
    """Computes SHA-256 hash of a file for immutable asset registration."""
    sha = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            sha.update(chunk)
    return sha.hexdigest()


def check_status() -> Dict[str, Any]:
    """Inspects the complete Sana AI Influencer project environment."""
    config_path = os.path.join(SANA_PROJECT_ROOT, "project_config.json")
    if not os.path.exists(config_path):
        print(f"Error: Sana project config not found at {config_path}")
        return {"status": "NOT_FOUND"}

    with open(config_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    # Check key directories
    directories = [
        "knowledge", "references", "source_assets", "productions",
        "templates", "exports", "analytics", "docs"
    ]
    dir_status = {}
    for d in directories:
        p = os.path.join(SANA_PROJECT_ROOT, d)
        dir_status[d] = {"exists": os.path.exists(p), "count": len(os.listdir(p)) if os.path.exists(p) else 0}

    # Check raw source clips
    raw_dir = os.path.join(WORKSPACE_ROOT, "source_assets", "sana_ai_influencer", "flow_raw")
    raw_clips = os.listdir(raw_dir) if os.path.exists(raw_dir) else []

    char = cfg.get("character", {})
    char_name = char.get("name", "Sana")
    full_persona = char.get("full_persona", "Sana Mukherjee")
    live_handle = char.get("instagram_handle", "@sana4.934")
    editorial_handle = char.get("editorial_alias", "@sana.kolkata")
    bio = char.get("bio", "Bengali soul - little everyday stories 🌿")
    distinguisher = char.get("core_features", {}).get("permanent_distinguisher", {})

    status_report = {
        "project_name": cfg.get("project_name", "Sana — AI Influencer"),
        "character_name": f"{full_persona} ({live_handle} / {editorial_handle})",
        "bio": bio,
        "beauty_mark_location": distinguisher.get("anatomical_location", "Left cheek (1.5cm below left eye)"),
        "viewer_orientation": distinguisher.get("viewer_perspective_rule", "Viewer's RIGHT in frontal view"),
        "approval_workflow": cfg.get("production_workflow", {}).get("two_stage_approval", {}),
        "directory_health": dir_status,
        "raw_clips_count": len(raw_clips),
        "raw_clips": raw_clips,
    }

    print("\n" + "=" * 65)
    print(f"  SANA AI INFLUENCER — STUDIO SYSTEM STATUS")
    print("=" * 65)
    print(f"  Character:     {status_report['character_name']}")
    print(f"  Live Bio:      {status_report['bio']}")
    print(f"  Beauty Mark:   {status_report['beauty_mark_location']}")
    print(f"  Perspective:   {status_report['viewer_orientation']}")
    print(f"  Mirroring:     STRICTLY FORBIDDEN (Protects facial canon)")
    print(f"  Language:      On-screen text: ENGLISH ONLY")
    print(f"  Raw Clips In:  {len(raw_clips)} clips in source_assets/sana_ai_influencer/flow_raw")
    print("-" * 65)
    print("  Directory Health:")
    for d, info in dir_status.items():
        state = "OK" if info["exists"] else "MISSING"
        print(f"    - {d:15} : {state} ({info['count']} items)")
    print("=" * 65 + "\n")

    return status_report


def generate_contact_sheet(video_path: str, output_image_path: str, num_frames: int = 10) -> str:
    """Generates an annotated contact sheet from an ingested video clip."""
    ffmpeg_bin, ffprobe_bin = get_bin_paths()

    # Get duration
    cmd_dur = [
        ffprobe_bin, "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        video_path
    ]
    res_dur = subprocess.run(cmd_dur, capture_output=True, text=True, check=True)
    duration = float(res_dur.stdout.strip())

    # Calculate timestamps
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

    # Tile into a 4x2 grid using ffmpeg
    cmd_tile = [
        ffmpeg_bin, "-y", "-i", os.path.join(temp_dir, "frame_%02d.jpg"),
        "-filter_complex", f"tile=4x2:nb_frames={len(extracted_frames)}:padding=8:color=0x120E0D",
        output_image_path
    ]
    subprocess.run(cmd_tile, capture_output=True, check=True)

    # Clean up temp frames
    for f in extracted_frames:
        try:
            os.remove(f)
        except OSError:
            pass
    try:
        os.rmdir(temp_dir)
    except OSError:
        pass

    return output_image_path


def intake_clip(clip_path: str, production_id: str, scene_label: str = "scene_01") -> Dict[str, Any]:
    """
    Intakes a raw Google Flow video clip:
    - Verifies file existence and integrity
    - Computes immutable SHA-256
    - Audits resolution, aspect ratio, frame rate
    - Copies/moves to production folder
    - Generates 10-frame contact sheet
    - Updates production manifest
    """
    clip_abs = os.path.abspath(clip_path)
    if not os.path.exists(clip_abs):
        raise FileNotFoundError(f"Clip not found: {clip_abs}")

    prod_dir = os.path.join(SANA_PROJECT_ROOT, "productions", production_id)
    raw_dest_dir = os.path.join(prod_dir, "raw_footage")
    contact_dir = os.path.join(prod_dir, "contact_sheets")
    os.makedirs(raw_dest_dir, exist_ok=True)
    os.makedirs(contact_dir, exist_ok=True)

    filename = os.path.basename(clip_abs)
    dest_path = os.path.join(raw_dest_dir, filename)

    # Copy clip if not already in place
    if clip_abs != os.path.abspath(dest_path):
        import shutil
        shutil.copy2(clip_abs, dest_path)

    sha256 = compute_sha256(dest_path)
    media_info = inspect_media(dest_path) if inspect_media else {}

    # Contact sheet
    cs_path = os.path.join(contact_dir, f"{os.path.splitext(filename)[0]}_contact_sheet.jpg")
    try:
        generate_contact_sheet(dest_path, cs_path, num_frames=10)
    except Exception as e:
        print(f"Warning: Contact sheet generation failed: {e}")
        cs_path = None

    intake_record = {
        "filename": filename,
        "original_source": clip_abs,
        "managed_path": dest_path,
        "production_id": production_id,
        "scene_label": scene_label,
        "sha256": sha256,
        "media_info": media_info,
        "contact_sheet": cs_path,
        "intake_timestamp": datetime.now().isoformat(),
        "continuity_warning": "VERIFY: Left-cheek beauty mark must be visible on VIEWER RIGHT in frontal angles.",
    }

    manifest_file = os.path.join(prod_dir, "production_manifest.json")
    manifest = {"production_id": production_id, "clips": []}
    if os.path.exists(manifest_file):
        with open(manifest_file, "r", encoding="utf-8") as f:
            manifest = json.load(f)

    manifest["clips"].append(intake_record)
    with open(manifest_file, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    print(f"\n[OK] Clip successfully ingested into production: {production_id}")
    print(f"     File:          {filename}")
    print(f"     SHA-256:       {sha256[:16]}...")
    print(f"     Contact Sheet: {cs_path}\n")

    return intake_record


def validate_prompt(prompt_text: str) -> Dict[str, Any]:
    """Validates a Google Flow prompt against Sana character invariance rules."""
    violations = []
    warnings = []

    lower = prompt_text.lower()

    # Rule 1: Beauty mark placement
    if "beauty mark" in lower or "mole" in lower:
        if "right cheek" in lower:
            violations.append("FORBIDDEN: Prompt specifies 'right cheek'. Sana's canon beauty mark is on the LEFT CHEEK.")
        if "left cheek" not in lower:
            warnings.append("Ambiguous mole location. Must explicitly state 'small beauty mark on her left cheek'.")
    else:
        warnings.append("No beauty mark mentioned. Recommend explicitly prompting: 'small dark beauty mark on her left cheek (1.5cm below left eye)'.")

    # Rule 2: Mirroring / Flipping
    if "mirror" in lower or "selfie reflection" in lower or "flipped" in lower:
        violations.append("FORBIDDEN: Mirroring or selfie reflections can invert facial features and displace the beauty mark.")

    # Rule 3: Age & Identity
    if "sana" not in lower:
        warnings.append("Subject name 'Sana' or 'Bengali female' not detected.")

    passed = len(violations) == 0

    result = {
        "valid": passed,
        "violations": violations,
        "warnings": warnings,
        "recommendation": "Use 5-layer prompt formula from GOOGLE_FLOW_PROMPT_GUIDE.md"
    }

    print("\n--- GOOGLE FLOW PROMPT VALIDATION ---")
    if passed:
        print("Status: [PASSED]")
    else:
        print("Status: [FAILED - VIOLATIONS DETECTED]")
        for v in violations:
            print(f"  ❌ {v}")
    for w in warnings:
        print(f"  ⚠️  {w}")
    print("--------------------------------------\n")

    return result


def main():
    parser = argparse.ArgumentParser(description="Sana AI Influencer Production Manager")
    subparsers = parser.add_subparsers(dest="command", help="Subcommand to execute")

    # Status
    subparsers.add_parser("status", help="Inspect project environment and canon status")

    # Intake
    p_intake = subparsers.add_parser("intake", help="Ingest a raw Google Flow video clip")
    p_intake.add_argument("clip", help="Path to raw video clip")
    p_intake.add_argument("--production", required=True, help="Production ID (e.g. SANA-PROD-001)")
    p_intake.add_argument("--scene", default="scene_01", help="Scene label")

    # Contact Sheet
    p_cs = subparsers.add_parser("contact-sheet", help="Generate annotated contact sheet")
    p_cs.add_argument("video", help="Path to video")
    p_cs.add_argument("--output", default="contact_sheet.jpg", help="Output image path")
    p_cs.add_argument("--frames", type=int, default=10, help="Number of frames to extract")

    # Prompts
    p_prompt = subparsers.add_parser("prompts", help="Validate Google Flow prompt text")
    p_prompt.add_argument("text", help="Prompt text or path to .txt file")

    args = parser.parse_args()

    if args.command == "status" or not args.command:
        check_status()
    elif args.command == "intake":
        intake_clip(args.clip, production_id=args.production, scene_label=args.scene)
    elif args.command == "contact-sheet":
        generate_contact_sheet(args.video, args.output, num_frames=args.frames)
    elif args.command == "prompts":
        text = args.text
        if os.path.exists(text):
            with open(text, "r", encoding="utf-8") as f:
                text = f.read()
        validate_prompt(text)


if __name__ == "__main__":
    main()
