import json
import os
import subprocess
import sys
import tempfile
import unittest

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
STUDIO_DIR = os.path.dirname(TESTS_DIR)
SCRIPTS_DIR = os.path.join(STUDIO_DIR, "scripts")

if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import creative_qc
import qc_verifier
from media_engine import get_ffmpeg_cmd
from qc_orchestrator import QCOrchestrator


class TestPhase5QCUpgrade(unittest.TestCase):
    def test_01_technical_qc_passes_clean_video_and_valid_srt(self):
        with tempfile.TemporaryDirectory(prefix="p5_qc_ok_") as tmpdir:
            vid = os.path.join(tmpdir, "clean_vertical.mp4")
            srt = os.path.join(tmpdir, "captions.srt")
            report = os.path.join(tmpdir, "qc_report.md")

            cmd = get_ffmpeg_cmd() + [
                "-y", "-v", "error",
                "-f", "lavfi", "-i", "testsrc2=size=1080x1920:rate=30:duration=4",
                "-f", "lavfi", "-i", "sine=frequency=440:duration=4",
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                "-shortest", vid,
            ]
            subprocess.run(cmd, check=True)

            with open(srt, "w", encoding="utf-8") as f:
                f.write(
                    "1\n00:00:00,200 --> 00:00:01,800\nClean caption one.\n\n"
                    "2\n00:00:02,000 --> 00:00:03,700\nClean caption two.\n"
                )

            res = qc_verifier.verify_content(
                video_path=vid,
                project_slug="block-puzzle-burst",
                preset_name="instagram_reel",
                output_report_path=report,
                content_id="p5-clean-test",
                srt_path=srt,
            )
            self.assertTrue(res["passed"], f"Expected clean QC pass, got checks: {res['checks']}")
            self.assertTrue(os.path.isfile(report))
            by_name = {c["name"]: c["status"] for c in res["checks"]}
            for expected_check in (
                "Resolution & Canvas",
                "Aspect Ratio",
                "Frame Rate (FPS)",
                "Corrupted Frames / Decode",
                "Black / White / Blank Screens",
                "Unexpected Rendering Gaps",
                "Audio Clipping",
                "Loudness Consistency",
                "Caption Timing",
            ):
                self.assertEqual(by_name[expected_check], "PASS")

    def test_02_technical_qc_catches_blank_white_bad_ar_and_bad_srt(self):
        with tempfile.TemporaryDirectory(prefix="p5_qc_bad_") as tmpdir:
            vid = os.path.join(tmpdir, "bad_white.mp4")
            srt = os.path.join(tmpdir, "bad.srt")
            report = os.path.join(tmpdir, "qc_report.md")

            cmd = get_ffmpeg_cmd() + [
                "-y", "-v", "error",
                "-f", "lavfi", "-i", "color=c=white:s=640x360:d=4:r=24",
                "-f", "lavfi", "-i", "sine=frequency=440:duration=4",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", vid,
            ]
            subprocess.run(cmd, check=True)

            with open(srt, "w", encoding="utf-8") as f:
                f.write(
                    "1\n00:00:00,500 --> 00:00:02,500\nFirst line.\n\n"
                    "2\n00:00:02,000 --> 00:00:06,000\nOverlapping and out of bounds.\n"
                )

            res = qc_verifier.verify_content(
                video_path=vid,
                project_slug="block-puzzle-burst",
                preset_name="instagram_reel",
                output_report_path=report,
                content_id="p5-bad-test",
                srt_path=srt,
            )
            self.assertFalse(res["passed"])
            by_name = {c["name"]: c["status"] for c in res["checks"]}
            self.assertEqual(by_name["Resolution & Canvas"], "FAIL")
            self.assertEqual(by_name["Aspect Ratio"], "FAIL")
            self.assertEqual(by_name["Black / White / Blank Screens"], "FAIL")
            self.assertEqual(by_name["Caption Timing"], "FAIL")

    def test_03_creative_qc_separated_and_checks_readability_and_branding(self):
        with tempfile.TemporaryDirectory(prefix="p5_cqc_") as tmpdir:
            pkg_ok = os.path.join(tmpdir, "pkg_ok")
            os.makedirs(os.path.join(pkg_ok, "final"), exist_ok=True)
            os.makedirs(os.path.join(pkg_ok, "captions"), exist_ok=True)
            with open(os.path.join(pkg_ok, "brief.md"), "w", encoding="utf-8") as f:
                f.write("# Brief\nHook and CTA.")
            with open(os.path.join(pkg_ok, "captions", "instagram.txt"), "w", encoding="utf-8") as f:
                f.write("Play offline! #BlockPuzzle")
            vid_ok = os.path.join(pkg_ok, "final", "out.mp4")
            subprocess.run(
                get_ffmpeg_cmd() + [
                    "-y", "-v", "error",
                    "-f", "lavfi", "-i", "testsrc2=size=360x640:rate=30:duration=2",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", vid_ok,
                ],
                check=True,
            )

            res_ok = creative_qc.evaluate_creative_quality(pkg_ok, "block-puzzle-burst", require_branding=True)
            self.assertTrue(res_ok["passed"])
            self.assertTrue(res_ok["human_approval_required"])
            self.assertFalse(res_ok["publish_ready"])
            self.assertTrue(res_ok["creative_checks"]["readability"]["readable"])

            # Low-contrast flat package without branding
            pkg_bad = os.path.join(tmpdir, "pkg_bad")
            os.makedirs(os.path.join(pkg_bad, "final"), exist_ok=True)
            vid_bad = os.path.join(pkg_bad, "final", "flat.mp4")
            subprocess.run(
                get_ffmpeg_cmd() + [
                    "-y", "-v", "error",
                    "-f", "lavfi", "-i", "color=c=gray:s=360x640:r=30:duration=2",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", vid_bad,
                ],
                check=True,
            )
            res_bad = creative_qc.evaluate_creative_quality(pkg_bad, "unknown-project", require_branding=True)
            self.assertFalse(res_bad["passed"])
            self.assertFalse(res_bad["creative_checks"]["readability"]["readable"])
            self.assertLess(res_bad["total_score"], res_ok["total_score"])

    def test_04_human_approval_gate_mandatory(self):
        orch = QCOrchestrator()
        fake_job_id = "qc_test_p5_gate"
        qc_jobs_dir = os.path.join(STUDIO_DIR, "data", "qc_jobs")
        os.makedirs(qc_jobs_dir, exist_ok=True)
        job_path = os.path.join(qc_jobs_dir, f"{fake_job_id}.json")
        with open(job_path, "w", encoding="utf-8") as f:
            json.dump({
                "qc_job_id": fake_job_id,
                "content_id": "test-gate",
                "project_id": "block-puzzle-burst",
                "overall_result": "FAIL",
            }, f)
        try:
            with self.assertRaises(PermissionError):
                orch.record_human_decision(fake_job_id, reviewer="QA Lead", decision="APPROVE", reason="Try bypass")
        finally:
            if os.path.isfile(job_path):
                os.remove(job_path)


if __name__ == "__main__":
    unittest.main(verbosity=2)
