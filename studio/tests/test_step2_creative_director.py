import os
import sys
import tempfile
import unittest

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
STUDIO_DIR = os.path.dirname(TESTS_DIR)
SCRIPTS_DIR = os.path.join(STUDIO_DIR, "scripts")
REPO_ROOT = os.path.dirname(STUDIO_DIR)

if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import creative_director


class TestStep2CreativeDirector(unittest.TestCase):
    def test_01_natural_language_brief_parsing(self):
        brief = creative_director.parse_production_brief(
            "Create a 20-second vertical Instagram Reel for Block Puzzle Burst showing offline gameplay."
        )
        self.assertEqual(brief["project"], "block-puzzle-burst")
        self.assertEqual(brief["platform"], "instagram_reels")
        self.assertEqual(brief["aspect_ratio"], "9:16")
        self.assertEqual(brief["expected_duration_seconds"], 20.0)
        self.assertTrue(brief["restrictions"]["english_only_on_screen"])

    def test_02_structured_brief_and_aspect_ratio_16x9(self):
        brief = creative_director.parse_production_brief({
            "project": "tutorial_video_studio",
            "platform": "youtube_standard",
            "expected_duration_seconds": 45,
            "language": "bn",
            "cta": "Subscribe",
        })
        self.assertEqual(brief["aspect_ratio"], "16:9")
        self.assertEqual(brief["resolution"], "1920x1080")
        self.assertEqual(brief["language"], "bn")

    def test_03_asset_discovery_traceability_and_ready_plan(self):
        with tempfile.TemporaryDirectory(prefix="cd_ready_") as tmpdir:
            plan = creative_director.create_production_plan(
                "Create a 15s vertical Instagram Reel for Block Puzzle Burst showing offline gameplay.",
                output_dir=tmpdir,
                register_in_db=False,
            )
            self.assertEqual(plan["validation"]["status"], "READY")
            self.assertTrue(plan["validation"]["render_allowed"])
            self.assertGreaterEqual(len(plan["selected_assets"]), 1)
            for asset in plan["selected_assets"]:
                self.assertTrue(os.path.isfile(os.path.join(REPO_ROOT, asset["file_path"])))
            self.assertTrue(os.path.isfile(plan["plan_file_path"]))

    def test_04_scene_timeline_consistency_and_duration_match(self):
        with tempfile.TemporaryDirectory(prefix="cd_time_") as tmpdir:
            plan = creative_director.create_production_plan(
                {"project": "block-puzzle-burst", "expected_duration_seconds": 18.0},
                output_dir=tmpdir,
                register_in_db=False,
            )
            scenes = plan["scene_timeline"]
            self.assertEqual(len(scenes), 3)
            self.assertAlmostEqual(sum(s["duration_seconds"] for s in scenes), 18.0, places=2)
            self.assertEqual(scenes[0]["start_seconds"], 0.0)
            self.assertAlmostEqual(scenes[1]["start_seconds"], scenes[0]["end_seconds"], places=2)
            self.assertAlmostEqual(scenes[2]["start_seconds"], scenes[1]["end_seconds"], places=2)

    def test_05_narration_and_captions_separated_and_bpb_english_only(self):
        with tempfile.TemporaryDirectory(prefix="cd_sep_") as tmpdir:
            plan = creative_director.create_production_plan(
                {"project": "block-puzzle-burst", "language": "bn"},
                output_dir=tmpdir,
                register_in_db=False,
            )
            self.assertIn("narration", plan)
            self.assertIn("captions", plan)
            for sc in plan["scene_timeline"]:
                self.assertIn("on_screen_text", sc)
                self.assertIn("narration", sc)
                self.assertFalse(any("\u0980" <= ch <= "\u09ff" for ch in sc["on_screen_text"]))

    def test_06_missing_assets_and_needs_user_input_state(self):
        with tempfile.TemporaryDirectory(prefix="cd_missing_") as tmpdir:
            plan = creative_director.create_production_plan(
                {"project": "nonexistent-new-project", "expected_duration_seconds": 15},
                output_dir=tmpdir,
                register_in_db=False,
            )
            self.assertEqual(plan["validation"]["status"], "NEEDS_USER_INPUT")
            self.assertFalse(plan["validation"]["render_allowed"])
            self.assertGreaterEqual(len(plan["missing_assets"]["must_be_supplied_by_user"]), 1)

    def test_07_missing_remotion_composition_detected(self):
        with tempfile.TemporaryDirectory(prefix="cd_comp_") as tmpdir:
            plan = creative_director.create_production_plan(
                {"project": "block-puzzle-burst", "requested_composition": "DoesNotExistComp"},
                output_dir=tmpdir,
                register_in_db=False,
            )
            self.assertFalse(plan["remotion"]["composition_exists"])
            self.assertEqual(len(plan["remotion"]["proposed_new_components"]), 1)
            self.assertEqual(plan["validation"]["status"], "NEEDS_USER_INPUT")
            self.assertFalse(plan["validation"]["render_allowed"])

    def test_08_blocked_state_prevents_render_on_invalid_plan(self):
        with tempfile.TemporaryDirectory(prefix="cd_blk_") as tmpdir:
            plan = creative_director.create_production_plan(
                {"project": "block-puzzle-burst", "aspect_ratio": "4:3", "expected_duration_seconds": -5},
                output_dir=tmpdir,
                register_in_db=False,
            )
            self.assertEqual(plan["validation"]["status"], "BLOCKED")
            self.assertFalse(plan["validation"]["render_allowed"])
            self.assertGreaterEqual(len(plan["validation"]["errors"]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
