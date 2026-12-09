"""
test_phase3_asset_intelligence.py — Verification Suite for Phase 3 Asset Intelligence
"""

import os
import sys
import unittest

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
STUDIO_DIR = os.path.dirname(TESTS_DIR)
SCRIPTS_DIR = os.path.join(STUDIO_DIR, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import asset_intelligence as ai
import campaign_manager as cm


class TestPhase3AssetIntelligence(unittest.TestCase):
    def test_01_sqlite_schema_tables_exist(self) -> None:
        cm.init_db()
        conn = cm.get_db_connection()
        tables = {
            r[0]
            for r in conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
        }
        conn.close()
        for expected in ("content_items", "assets", "asset_scenes", "reference_analyses"):
            self.assertIn(expected, tables)

    def test_02_indexed_projects_and_metadata_completeness(self) -> None:
        rows = cm.search_assets()
        self.assertGreater(len(rows), 50)
        projects = {r["project"] for r in rows}
        self.assertIn("block-puzzle-burst", projects)
        self.assertIn("_shared", projects)

        videos = [r for r in rows if r["asset_type"] == "video"]
        self.assertGreater(len(videos), 0)
        for v in videos:
            self.assertGreater(v["width"], 0)
            self.assertGreater(v["height"], 0)
            self.assertGreater(v["duration_seconds"], 0.0)
            self.assertTrue(v["scene_summary"])

    def test_03_scenes_populated_for_videos(self) -> None:
        conn = cm.get_db_connection()
        cnt = conn.execute("SELECT COUNT(*) FROM asset_scenes").fetchone()[0]
        conn.close()
        self.assertGreater(cnt, 0)

    def test_04_search_by_project_type_and_query(self) -> None:
        bpb_videos = cm.search_assets(project="block-puzzle-burst", asset_type="video")
        self.assertGreater(len(bpb_videos), 0)
        audio_hits = cm.search_assets(query="no-copyright", asset_type="audio")
        self.assertGreater(len(audio_hits), 0)

    def test_05_incremental_cache_avoids_rework(self) -> None:
        res = ai.scan_projects(project_filter="expand-ezisales", transcribe_speech=False, force=False)
        self.assertEqual(res["errors"], [])
        self.assertEqual(res["indexed"], 0)
        self.assertGreater(res["cached"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
