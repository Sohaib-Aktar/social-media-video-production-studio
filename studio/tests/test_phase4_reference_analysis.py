import json
import os
import subprocess
import sys
import tempfile
import unittest

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
STUDIO_DIR = os.path.dirname(TESTS_DIR)
SCRIPTS_DIR = os.path.join(STUDIO_DIR, "scripts")
REPO_ROOT = os.path.dirname(STUDIO_DIR)

if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import campaign_manager
import reference_analyzer
from media_engine import get_ffmpeg_cmd


class TestPhase4ReferenceAnalysis(unittest.TestCase):
    def test_01_sqlite_table_and_indexed_tutorial_refs(self):
        campaign_manager.init_db()
        rows = campaign_manager.list_reference_analyses("tutorial_video_studio")
        self.assertGreaterEqual(len(rows), 5, "Expected at least 5 indexed tutorial reference videos")
        filenames = {os.path.basename(r["file_path"]) for r in rows}
        for expected in ("ref1.mp4", "ref2.mp4", "ref3.mp4", "ref4.mp4", "tutorial_example.mp4"):
            self.assertIn(expected, filenames)

    def test_02_report_separates_observations_from_assumptions(self):
        rows = campaign_manager.list_reference_analyses("tutorial_video_studio")
        sample = rows[0]
        json_abs = os.path.join(REPO_ROOT, sample["report_json_path"])
        md_abs = os.path.join(REPO_ROOT, sample["report_md_path"])
        self.assertTrue(os.path.isfile(json_abs))
        self.assertTrue(os.path.isfile(md_abs))

        with open(json_abs, "r", encoding="utf-8") as f:
            rep = json.load(f)

        self.assertIn("observations", rep)
        self.assertIn("assumptions", rep)
        obs = rep["observations"]
        asm = rep["assumptions"]

        for key in ("media", "editing_pace", "scenes", "narration_structure", "music_and_sound_design"):
            self.assertIn(key, obs)
        for key in (
            "typography_and_caption_style",
            "animation_and_vfx",
            "camera_and_composition",
            "estimated_production_complexity",
            "recommended_remotion_components",
        ):
            self.assertIn(key, asm)
        self.assertGreaterEqual(len(asm["recommended_remotion_components"]), 1)

        with open(md_abs, "r", encoding="utf-8") as f:
            md_text = f.read()
        self.assertIn("## Observed Metrics", md_text)
        self.assertIn("## Inferred Assumptions", md_text)
        self.assertIn("cannot be determined from visual evidence alone", md_text)

    def test_03_synthetic_two_scene_reference_analysis(self):
        with tempfile.TemporaryDirectory(prefix="ref_test_") as tmpdir:
            vid_path = os.path.join(tmpdir, "synthetic_ref.mp4")
            cmd = get_ffmpeg_cmd() + [
                "-y", "-v", "error",
                "-f", "lavfi", "-i", "color=c=0x101820:s=640x360:d=2:r=30",
                "-f", "lavfi", "-i", "color=c=0xf0f4f8:s=640x360:d=2:r=30",
                "-f", "lavfi", "-i", "sine=frequency=440:duration=4",
                "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
                "-map", "[v]", "-map", "2:a",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
                vid_path,
            ]
            subprocess.run(cmd, check=True)

            rep = reference_analyzer.analyze_reference_video(
                vid_path, project="tutorial_video_studio", transcribe=False, force=True
            )
            try:
                obs = rep["observations"]
                self.assertEqual(obs["media"]["resolution"], "640x360")
                self.assertAlmostEqual(obs["media"]["duration_seconds"], 4.0, delta=0.4)
                self.assertGreaterEqual(obs["editing_pace"]["scene_count"], 2)
                self.assertIsNotNone(obs["music_and_sound_design"]["integrated_lufs"])
                self.assertIn(rep["assumptions"]["estimated_production_complexity"]["tier"], ("LOW", "MEDIUM", "HIGH"))
            finally:
                # Clean up synthetic test artifacts and DB row
                for p_rel in (rep.get("report_json_path"), rep.get("report_md_path")):
                    if p_rel:
                        p_abs = os.path.join(REPO_ROOT, p_rel)
                        if os.path.isfile(p_abs):
                            os.remove(p_abs)
                conn = campaign_manager.get_db_connection()
                with conn:
                    conn.execute("DELETE FROM reference_analyses WHERE ref_id = ?", (rep["ref_id"],))
                conn.close()

    def test_04_incremental_cache_hit(self):
        ref1 = os.path.join(REPO_ROOT, "projects", "tutorial_video_studio", "reference", "ref1.mp4")
        rep1 = reference_analyzer.analyze_reference_video(ref1, project="tutorial_video_studio", transcribe=False, force=False)
        rep2 = reference_analyzer.analyze_reference_video(ref1, project="tutorial_video_studio", transcribe=False, force=False)
        self.assertEqual(rep1["ref_id"], rep2["ref_id"])
        self.assertEqual(rep1["observations"]["sha256"], rep2["observations"]["sha256"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
