"""
cleanup_production.py — Non-Destructive Storage Audit & Dry-Run Cleanup Planner
Project: AI-Powered Tutorial Video Production Studio
Studio: Social Media Video Production Studio

SAFETY ARCHITECTURE:
- Strictly READ-ONLY and NON-DESTRUCTIVE by design.
- Defaults to --dry-run mode.
- Classifies production files into:
    Group 1: SAFE_TO_REGENERATE (Temporary frames, normalized audio copies, SAPI5 intermediates)
    Group 2: ARCHIVE_CANDIDATES (Large rendered MP4 deliverables, historical revisions)
    Group 3: PRESERVE_PERMANENTLY (Scripts, storyboards, manifests, subtitles, raw user uploads, QC reports)
- Computes SHA-256 hashes and exact byte sizes before reporting.
- Destructive deletion is disabled pending explicit CTO/User authorization.
"""

import os
import sys
import json
import hashlib
import argparse
from datetime import datetime
from typing import Dict, Any, List

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TUTORIAL_ROOT = os.path.join(WORKSPACE_ROOT, "projects", "tutorial_video_studio")
PRODUCTIONS_DIR = os.path.join(TUTORIAL_ROOT, "productions")
OUTPUTS_DIR = os.path.join(WORKSPACE_ROOT, "projects", "tutorial_video_studio", "outputs", "productions")


def compute_sha256(filepath: str) -> str:
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        while True:
            chunk = f.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def classify_production_file(rel_path: str) -> Dict[str, str]:
    """Classifies a file path by lifecycle role and cleanup safety."""
    norm = rel_path.replace("\\", "/")
    bname = os.path.basename(norm)

    # Protected source records & user uploads (NEVER delete)
    if bname in (
        "script.json", "script.md", "storyboard.md", "manifest.json",
        "alignment.json", "subtitles.json", "subtitles.srt", "subtitles_bn.srt",
        "audio_sync_report.md", "audio_metadata.json", "package_manifest.json",
        "publishing_package.json", "qc_report.md", "qc_report_16x9.md",
        "batch_summary_report.md"
    ) or bname.startswith("uploaded_elevenlabs_"):
        return {
            "group": "GROUP_3_PRESERVE_PERMANENTLY",
            "action": "KEEP_PROTECTED",
            "reason": "Essential production source record, QC audit, or original user-uploaded narration."
        }

    # Group 1: Reproducible intermediates
    if "/inspection_frames/" in norm or "/temp_frames/" in norm:
        return {
            "group": "GROUP_1_SAFE_TO_REGENERATE",
            "action": "DRY_RUN_CANDIDATE",
            "reason": "Ephemeral extracted video inspection frame (reproducible via FFmpeg)."
        }
    if "/audio/processed/" in norm and bname.endswith(".wav"):
        return {
            "group": "GROUP_1_SAFE_TO_REGENERATE",
            "action": "DRY_RUN_CANDIDATE",
            "reason": "Normalized 48kHz PCM WAV copy (reproducible from audio/raw via audio_importer.py)."
        }
    if bname in ("synthesized_master_narration.wav", "uploaded_synthesized_master_narration.wav", "silence_pad.wav", "concat_list.txt") or bname.startswith("temp_scene_"):
        return {
            "group": "GROUP_1_SAFE_TO_REGENERATE",
            "action": "DRY_RUN_CANDIDATE",
            "reason": "Offline Windows SAPI5 TTS fallback intermediate (reproducible from script.json)."
        }
    if "_contact_sheet" in bname:
        return {
            "group": "GROUP_1_SAFE_TO_REGENERATE",
            "action": "DRY_RUN_CANDIDATE",
            "reason": "Diagnostic 16-frame contact sheet grid (reproducible from rendered MP4 via tutorial_manager.py)."
        }

    # Group 2: Final binary deliverables / archive candidates
    if bname.endswith((".mp4", ".jpg", ".png")):
        return {
            "group": "GROUP_2_ARCHIVE_CANDIDATES",
            "action": "KEEP_OR_ARCHIVE_EXTERNALLY",
            "reason": "Approved final media deliverable or thumbnail (preserve locally or archive to external storage)."
        }

    return {
        "group": "GROUP_3_PRESERVE_PERMANENTLY",
        "action": "KEEP_PROTECTED",
        "reason": "Default safety allowlist preservation."
    }


def audit_production(production_id: str) -> Dict[str, Any]:
    target_dirs = [
        os.path.join(PRODUCTIONS_DIR, production_id),
        os.path.join(OUTPUTS_DIR, production_id)
    ]

    records = []
    totals = {
        "GROUP_1_SAFE_TO_REGENERATE": 0,
        "GROUP_2_ARCHIVE_CANDIDATES": 0,
        "GROUP_3_PRESERVE_PERMANENTLY": 0
    }

    for d in target_dirs:
        if not os.path.exists(d):
            continue
        for dp, _, filenames in os.walk(d):
            for f in sorted(filenames):
                fp = os.path.join(dp, f)
                rel = os.path.relpath(fp, WORKSPACE_ROOT).replace("\\", "/")
                sz = os.path.getsize(fp)
                sha = compute_sha256(fp)
                c = classify_production_file(rel)
                totals[c["group"]] += sz
                records.append({
                    "path": rel,
                    "size_bytes": sz,
                    "size_mb": round(sz / (1024 * 1024), 4),
                    "sha256": sha,
                    **c
                })

    print("\n" + "=" * 80)
    print(f"DRY-RUN STORAGE & LIFECYCLE AUDIT — PRODUCTION: {production_id}")
    print("=" * 80)
    print(f"Timestamp : {datetime.now().isoformat()}")
    print(f"Mode      : DRY-RUN ONLY (Zero files modified or deleted)")
    print("-" * 80)
    for grp, b in totals.items():
        print(f"  {grp:32} : {b / (1024 * 1024):8.2f} MB ({b:,} bytes)")
    print("-" * 80)

    print("\n[GROUP 1 — SAFE TO REGENERATE (WOULD BE CLEANED IN APPROVED RUN)]")
    g1 = [r for r in records if r["group"] == "GROUP_1_SAFE_TO_REGENERATE"]
    if not g1:
        print("  (None)")
    for r in g1:
        print(f"  - {r['path']} ({r['size_mb']:.3f} MB | sha256:{r['sha256'][:12]}...)")
        print(f"    Reason: {r['reason']}")

    print("\n[GROUP 2 — ARCHIVE CANDIDATES (FINAL DELIVERABLES — PRESERVED)]")
    for r in [r for r in records if r["group"] == "GROUP_2_ARCHIVE_CANDIDATES"]:
        print(f"  - {r['path']} ({r['size_mb']:.3f} MB | sha256:{r['sha256'][:12]}...)")

    print("\n[GROUP 3 — PERMANENTLY PROTECTED SOURCE & METADATA FILES]")
    for r in [r for r in records if r["group"] == "GROUP_3_PRESERVE_PERMANENTLY"]:
        print(f"  - {r['path']} ({r['size_mb']:.4f} MB)")
    print("=" * 80 + "\n")

    return {"production_id": production_id, "totals_bytes": totals, "files": records}


def main():
    parser = argparse.ArgumentParser(description="Safe Non-Destructive Production Cleanup Planner")
    parser.add_argument("--production", required=True, help="Production ID (e.g. TUT-002-JWT-AUTH)")
    parser.add_argument("--dry-run", action="store_true", default=True, help="Run non-destructive dry-run report (default)")
    args = parser.parse_args()

    audit_production(args.production)


if __name__ == "__main__":
    main()
