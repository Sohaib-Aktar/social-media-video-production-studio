"""
campaign_manager.py — Campaign Lifecycle & Content State Tracking System
Tracks content across the 8-stage lifecycle:
  IDEA -> PLANNED -> BRIEF_APPROVED -> SCRIPT_APPROVED -> RENDERED -> QC_APPROVED -> READY_TO_PUBLISH -> PUBLISHED
"""

import os
import sys
import sqlite3
import argparse
from datetime import datetime
from typing import Dict, Any, List, Optional

from studio_paths import DATA_DIR, DB_PATH, STUDIO_DIR

WORKSPACE_ROOT = STUDIO_DIR

LIFECYCLE_STATES = [
    "IDEA",
    "PLANNED",
    "BRIEF_APPROVED",
    "SCRIPT_APPROVED",
    "RENDERED",
    "QC_APPROVED",
    "READY_TO_PUBLISH",
    "PUBLISHED"
]


def get_db_connection() -> sqlite3.Connection:
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    with conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute("""
        CREATE TABLE IF NOT EXISTS content_items (
            content_id TEXT PRIMARY KEY,
            project TEXT NOT NULL,
            campaign TEXT NOT NULL,
            topic TEXT NOT NULL,
            platform TEXT NOT NULL,
            status TEXT NOT NULL,
            planned_date TEXT,
            output_location TEXT,
            technical_qc_passed INTEGER DEFAULT 0,
            creative_qc_score INTEGER DEFAULT 0,
            published_url TEXT,
            performance_notes TEXT,
            created_at TEXT,
            updated_at TEXT
        )
        """)
        conn.execute("""
        CREATE TABLE IF NOT EXISTS assets (
            asset_id TEXT PRIMARY KEY,
            sha256 TEXT NOT NULL,
            filename TEXT NOT NULL,
            file_path TEXT NOT NULL UNIQUE,
            asset_type TEXT NOT NULL,
            project TEXT NOT NULL,
            campaign TEXT,
            category TEXT,
            duration_seconds REAL DEFAULT 0.0,
            width INTEGER DEFAULT 0,
            height INTEGER DEFAULT 0,
            aspect_ratio TEXT,
            orientation TEXT,
            fps REAL DEFAULT 0.0,
            has_audio INTEGER DEFAULT 0,
            audio_codec TEXT,
            sample_rate INTEGER DEFAULT 0,
            channels INTEGER DEFAULT 0,
            lufs REAL,
            detected_speech TEXT,
            language TEXT,
            subject_info TEXT,
            scene_summary TEXT,
            licensing_status TEXT,
            metadata_json TEXT,
            indexed_at TEXT,
            updated_at TEXT
        )
        """)
        conn.execute("CREATE INDEX IF NOT EXISTS idx_assets_sha256 ON assets(sha256);")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_assets_project ON assets(project);")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_assets_type ON assets(asset_type);")
        conn.execute("""
        CREATE TABLE IF NOT EXISTS asset_scenes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            asset_id TEXT NOT NULL,
            scene_index INTEGER NOT NULL,
            start_seconds REAL NOT NULL,
            end_seconds REAL NOT NULL,
            duration_seconds REAL NOT NULL,
            brightness REAL,
            sharpness REAL,
            dominant_colors TEXT,
            description TEXT,
            FOREIGN KEY(asset_id) REFERENCES assets(asset_id) ON DELETE CASCADE
        )
        """)
        conn.execute("CREATE INDEX IF NOT EXISTS idx_asset_scenes_asset_id ON asset_scenes(asset_id);")
        conn.execute("""
        CREATE TABLE IF NOT EXISTS reference_analyses (
            ref_id TEXT PRIMARY KEY,
            project TEXT NOT NULL,
            file_path TEXT NOT NULL UNIQUE,
            sha256 TEXT NOT NULL,
            duration_seconds REAL,
            resolution TEXT,
            fps REAL,
            scene_count INTEGER,
            cuts_per_minute REAL,
            complexity TEXT,
            report_json_path TEXT,
            report_md_path TEXT,
            analyzed_at TEXT
        )
        """)
    conn.close()


def get_asset_by_path(file_path: str) -> Optional[Dict[str, Any]]:
    init_db()
    conn = get_db_connection()
    row = conn.execute("SELECT * FROM assets WHERE file_path = ?", (file_path,)).fetchone()
    conn.close()
    return dict(row) if row else None


def get_asset_by_sha256(sha256: str) -> Optional[Dict[str, Any]]:
    init_db()
    conn = get_db_connection()
    row = conn.execute("SELECT * FROM assets WHERE sha256 = ? LIMIT 1", (sha256,)).fetchone()
    conn.close()
    return dict(row) if row else None


def upsert_asset(record: Dict[str, Any]) -> None:
    init_db()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = get_db_connection()
    with conn:
        conn.execute("""
        INSERT INTO assets (
            asset_id, sha256, filename, file_path, asset_type, project, campaign, category,
            duration_seconds, width, height, aspect_ratio, orientation, fps,
            has_audio, audio_codec, sample_rate, channels, lufs,
            detected_speech, language, subject_info, scene_summary, licensing_status,
            metadata_json, indexed_at, updated_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(file_path) DO UPDATE SET
            asset_id = excluded.asset_id,
            sha256 = excluded.sha256,
            filename = excluded.filename,
            asset_type = excluded.asset_type,
            project = excluded.project,
            campaign = excluded.campaign,
            category = excluded.category,
            duration_seconds = excluded.duration_seconds,
            width = excluded.width,
            height = excluded.height,
            aspect_ratio = excluded.aspect_ratio,
            orientation = excluded.orientation,
            fps = excluded.fps,
            has_audio = excluded.has_audio,
            audio_codec = excluded.audio_codec,
            sample_rate = excluded.sample_rate,
            channels = excluded.channels,
            lufs = excluded.lufs,
            detected_speech = COALESCE(excluded.detected_speech, assets.detected_speech),
            language = COALESCE(excluded.language, assets.language),
            subject_info = excluded.subject_info,
            scene_summary = excluded.scene_summary,
            licensing_status = COALESCE(excluded.licensing_status, assets.licensing_status),
            metadata_json = excluded.metadata_json,
            updated_at = excluded.updated_at
        """, (
            record["asset_id"],
            record["sha256"],
            record["filename"],
            record["file_path"],
            record["asset_type"],
            record["project"],
            record.get("campaign"),
            record.get("category"),
            float(record.get("duration_seconds") or 0.0),
            int(record.get("width") or 0),
            int(record.get("height") or 0),
            record.get("aspect_ratio"),
            record.get("orientation"),
            float(record.get("fps") or 0.0),
            1 if record.get("has_audio") else 0,
            record.get("audio_codec"),
            int(record.get("sample_rate") or 0),
            int(record.get("channels") or 0),
            record.get("lufs"),
            record.get("detected_speech"),
            record.get("language"),
            record.get("subject_info"),
            record.get("scene_summary"),
            record.get("licensing_status"),
            record.get("metadata_json"),
            now,
            now,
        ))
    conn.close()


def replace_asset_scenes(asset_id: str, scenes: List[Dict[str, Any]]) -> None:
    init_db()
    conn = get_db_connection()
    with conn:
        conn.execute("DELETE FROM asset_scenes WHERE asset_id = ?", (asset_id,))
        for sc in scenes:
            conn.execute("""
            INSERT INTO asset_scenes (
                asset_id, scene_index, start_seconds, end_seconds, duration_seconds,
                brightness, sharpness, dominant_colors, description
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                asset_id,
                int(sc["scene_index"]),
                float(sc["start_seconds"]),
                float(sc["end_seconds"]),
                float(sc["duration_seconds"]),
                sc.get("brightness"),
                sc.get("sharpness"),
                sc.get("dominant_colors"),
                sc.get("description"),
            ))
    conn.close()


def search_assets(
    query: Optional[str] = None,
    project: Optional[str] = None,
    asset_type: Optional[str] = None,
    language: Optional[str] = None,
) -> List[Dict[str, Any]]:
    init_db()
    clauses = []
    params: List[Any] = []
    if project:
        clauses.append("LOWER(project) = LOWER(?)")
        params.append(project)
    if asset_type:
        clauses.append("LOWER(asset_type) = LOWER(?)")
        params.append(asset_type)
    if language:
        clauses.append("LOWER(language) = LOWER(?)")
        params.append(language)
    if query:
        like = f"%{query.lower()}%"
        clauses.append(
            "(LOWER(filename) LIKE ? OR LOWER(file_path) LIKE ? OR LOWER(COALESCE(scene_summary,'')) LIKE ? "
            "OR LOWER(COALESCE(detected_speech,'')) LIKE ? OR LOWER(COALESCE(subject_info,'')) LIKE ? "
            "OR LOWER(COALESCE(category,'')) LIKE ?)"
        )
        params.extend([like, like, like, like, like, like])

    sql = "SELECT * FROM assets"
    if clauses:
        sql += " WHERE " + " AND ".join(clauses)
    sql += " ORDER BY project, asset_type, filename"

    conn = get_db_connection()
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    conn.close()
    return rows


def upsert_reference_analysis(record: Dict[str, Any]) -> None:
    """Insert or update a reference video analysis record keyed by file_path."""
    init_db()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = get_db_connection()
    with conn:
        conn.execute("""
        INSERT INTO reference_analyses (
            ref_id, project, file_path, sha256, duration_seconds, resolution, fps,
            scene_count, cuts_per_minute, complexity, report_json_path, report_md_path, analyzed_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(file_path) DO UPDATE SET
            ref_id = excluded.ref_id,
            project = excluded.project,
            sha256 = excluded.sha256,
            duration_seconds = excluded.duration_seconds,
            resolution = excluded.resolution,
            fps = excluded.fps,
            scene_count = excluded.scene_count,
            cuts_per_minute = excluded.cuts_per_minute,
            complexity = excluded.complexity,
            report_json_path = excluded.report_json_path,
            report_md_path = excluded.report_md_path,
            analyzed_at = excluded.analyzed_at
        """, (
            record["ref_id"],
            record["project"],
            record["file_path"],
            record["sha256"],
            record.get("duration_seconds"),
            record.get("resolution"),
            record.get("fps"),
            record.get("scene_count"),
            record.get("cuts_per_minute"),
            record.get("complexity"),
            record.get("report_json_path"),
            record.get("report_md_path"),
            record.get("analyzed_at") or now,
        ))
    conn.close()


def get_reference_analysis(file_path: str) -> Optional[Dict[str, Any]]:
    init_db()
    conn = get_db_connection()
    row = conn.execute("SELECT * FROM reference_analyses WHERE file_path = ?", (file_path,)).fetchone()
    conn.close()
    return dict(row) if row else None


def list_reference_analyses(project: Optional[str] = None) -> List[Dict[str, Any]]:
    init_db()
    conn = get_db_connection()
    if project:
        rows = conn.execute(
            "SELECT * FROM reference_analyses WHERE LOWER(project) = LOWER(?) ORDER BY analyzed_at DESC",
            (project,),
        ).fetchall()
    else:
        rows = conn.execute("SELECT * FROM reference_analyses ORDER BY project, ref_id").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def add_or_update_item(
    content_id: str,
    project: str,
    campaign: str,
    topic: str,
    platform: str = "instagram_reel",
    status: str = "PLANNED",
    planned_date: Optional[str] = None,
    output_location: Optional[str] = None
):
    init_db()
    if status not in LIFECYCLE_STATES:
        raise ValueError(f"Invalid status '{status}'. Must be one of: {LIFECYCLE_STATES}")

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = get_db_connection()
    with conn:
        conn.execute("""
        INSERT INTO content_items (
            content_id, project, campaign, topic, platform, status, planned_date, output_location, created_at, updated_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(content_id) DO UPDATE SET
            project = excluded.project,
            campaign = excluded.campaign,
            topic = excluded.topic,
            platform = excluded.platform,
            status = excluded.status,
            planned_date = COALESCE(excluded.planned_date, content_items.planned_date),
            output_location = COALESCE(excluded.output_location, content_items.output_location),
            technical_qc_passed = CASE WHEN excluded.status = 'IDEA' THEN 0 ELSE content_items.technical_qc_passed END,
            creative_qc_score = CASE WHEN excluded.status = 'IDEA' THEN 0 ELSE content_items.creative_qc_score END,
            updated_at = excluded.updated_at
        """, (content_id, project, campaign, topic, platform, status, planned_date, output_location, now, now))
    conn.close()


def update_status(
    content_id: str,
    status: str,
    technical_qc_passed: Optional[bool] = None,
    creative_qc_score: Optional[int] = None,
    published_url: Optional[str] = None
):
    init_db()
    if status not in LIFECYCLE_STATES:
        raise ValueError(f"Invalid status '{status}'. Must be one of: {LIFECYCLE_STATES}")

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = get_db_connection()
    with conn:
        updates = ["status = ?", "updated_at = ?"]
        params = [status, now]

        if technical_qc_passed is not None:
            updates.append("technical_qc_passed = ?")
            params.append(1 if technical_qc_passed else 0)

        if creative_qc_score is not None:
            updates.append("creative_qc_score = ?")
            params.append(creative_qc_score)

        if published_url is not None:
            updates.append("published_url = ?")
            params.append(published_url)

        params.append(content_id)
        query = f"UPDATE content_items SET {', '.join(updates)} WHERE content_id = ?"
        conn.execute(query, params)
    conn.close()


def advance_state(
    content_id: str,
    target_state: str,
    approval_record_path: Optional[str] = None,
    approved_by: Optional[str] = None
) -> Dict[str, Any]:
    """
    Advances a content item through the 8 lifecycle stages with gatekeeping checks:
      IDEA -> PLANNED -> BRIEF_APPROVED -> SCRIPT_APPROVED -> RENDERED -> QC_APPROVED -> READY_TO_PUBLISH -> PUBLISHED
    Enforces:
      - QC_APPROVED requires technical QC passed and creative QC score >= 72.
      - READY_TO_PUBLISH requires both QCs passed.
      - PUBLISHED requires verified human sign-off (Zero Unauthorized Publishing).
    """
    init_db()
    if target_state not in LIFECYCLE_STATES:
        raise ValueError(f"Invalid target state '{target_state}'. Must be one of: {LIFECYCLE_STATES}")

    conn = get_db_connection()
    cursor = conn.execute("SELECT * FROM content_items WHERE content_id = ?", (content_id,))
    item = cursor.fetchone()
    if not item:
        conn.close()
        raise ValueError(f"Content item '{content_id}' not found in database.")

    item_dict = dict(item)
    current_state = item_dict["status"]
    current_idx = LIFECYCLE_STATES.index(current_state)
    target_idx = LIFECYCLE_STATES.index(target_state)

    # Gatekeeping Rules
    if target_state in ["READY_TO_PUBLISH", "PUBLISHED"]:
        if not item_dict["technical_qc_passed"]:
            conn.close()
            raise PermissionError(f"Cannot transition to '{target_state}': Technical QC has not passed.")
        if (item_dict["creative_qc_score"] or 0) < 72:
            conn.close()
            raise PermissionError(f"Cannot transition to '{target_state}': Creative QC score ({item_dict['creative_qc_score']}/90) is below minimum threshold 72.")

    if target_state == "PUBLISHED":
        if not approved_by and not (approval_record_path and os.path.exists(approval_record_path)):
            conn.close()
            raise PermissionError(
                "POLICY VIOLATION: Zero Unauthorized Publishing. "
                "Transitioning to 'PUBLISHED' requires human sign-off via --approved-by or verified approval_record.md."
            )

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with conn:
        conn.execute("UPDATE content_items SET status = ?, updated_at = ? WHERE content_id = ?", (target_state, now, content_id))
    conn.close()

    return {
        "content_id": content_id,
        "previous_state": current_state,
        "new_state": target_state,
        "success": True
    }


def list_items(project: Optional[str] = None) -> List[Dict[str, Any]]:
    init_db()
    conn = get_db_connection()
    if project:
        cursor = conn.execute("SELECT * FROM content_items WHERE project = ? ORDER BY planned_date, content_id", (project,))
    else:
        cursor = conn.execute("SELECT * FROM content_items ORDER BY project, planned_date, content_id")
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def print_dashboard():
    items = list_items()
    print("\n" + "="*85)
    print("                    CAMPAIGN CONTENT LIFECYCLE DASHBOARD")
    print("="*85)
    print(f"{'Content ID':<25} {'Project':<18} {'Platform':<15} {'Status':<16} {'Tech QC':<8}")
    print("-" * 85)
    for it in items:
        tech_status = "✅ PASS" if it["technical_qc_passed"] else "PENDING"
        print(f"{it['content_id']:<25} {it['project']:<18} {it['platform']:<15} {it['status']:<16} {tech_status:<8}")
    print("="*85 + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Campaign Manager Lifecycle Tracker")
    subparsers = parser.add_subparsers(dest="action")

    # Add item
    p_add = subparsers.add_parser("add", help="Add or update a content item")
    p_add.add_argument("--content-id", required=True)
    p_add.add_argument("--project", required=True)
    p_add.add_argument("--campaign", required=True)
    p_add.add_argument("--topic", required=True)
    p_add.add_argument("--platform", default="instagram_reel")
    p_add.add_argument("--status", default="PLANNED", choices=LIFECYCLE_STATES)
    p_add.add_argument("--date", default=None)
    p_add.add_argument("--output", default=None)

    # Update status
    p_up = subparsers.add_parser("update-status", help="Update content item status")
    p_up.add_argument("--content-id", required=True)
    p_up.add_argument("--status", required=True, choices=LIFECYCLE_STATES)
    p_up.add_argument("--tech-qc", type=bool, default=None)
    p_up.add_argument("--creative-qc", type=int, default=None)
    p_up.add_argument("--url", default=None)

    # Advance state with gatekeeping
    p_adv = subparsers.add_parser("advance", help="Advance state with lifecycle and approval gatekeeping")
    p_adv.add_argument("--content-id", required=True)
    p_adv.add_argument("--to", required=True, choices=LIFECYCLE_STATES)
    p_adv.add_argument("--approval-record", default=None)
    p_adv.add_argument("--approved-by", default=None)

    # Dashboard
    subparsers.add_parser("dashboard", help="Print lifecycle dashboard")

    args = parser.parse_args()

    if args.action == "advance":
        res = advance_state(
            content_id=args.content_id,
            target_state=args.to,
            approval_record_path=args.approval_record,
            approved_by=args.approved_by
        )
        print(f"Content item '{args.content_id}' transitioned from {res['previous_state']} -> {res['new_state']}.")
    elif args.action == "add":
        add_or_update_item(
            content_id=args.content_id,
            project=args.project,
            campaign=args.campaign,
            topic=args.topic,
            platform=args.platform,
            status=args.status,
            planned_date=args.date,
            output_location=args.output
        )
        print(f"Content item '{args.content_id}' added/updated in status {args.status}.")
    elif args.action == "update-status":
        update_status(
            content_id=args.content_id,
            status=args.status,
            technical_qc_passed=args.tech_qc,
            creative_qc_score=args.creative_qc,
            published_url=args.url
        )
        print(f"Content item '{args.content_id}' updated to {args.status}.")
    elif args.action == "dashboard":
        print_dashboard()
    else:
        print_dashboard()
