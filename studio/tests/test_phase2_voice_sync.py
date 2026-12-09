"""
test_phase2_voice_sync.py — Independent English & Bengali Speech-to-Video Sync Tests (Phase 2)
"""

import json
import os
import re
import shutil
import sys
import tempfile
import unittest

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
STUDIO_DIR = os.path.dirname(TESTS_DIR)
REPO_ROOT = os.path.dirname(STUDIO_DIR)
SCRIPTS_DIR = os.path.join(STUDIO_DIR, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import voice_sync_engine as vse


class TestPhase2VoiceSync(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp_root = tempfile.mkdtemp(prefix="p2_vsync_")
        cls.en_sample = os.path.join(
            REPO_ROOT, "projects", "tutorial_video_studio", "raw_input", "elevenlabs_jwt_narration_sample.mp3"
        )
        cls.bn_sample = os.path.join(
            REPO_ROOT, "projects", "tutorial_video_studio", "reference", "ref1.mp4"
        )

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls.tmp_root, ignore_errors=True)

    def test_01_chars_to_word_timings_english_and_bengali(self) -> None:
        text_en = "Hello studio"
        chars = list(text_en)
        starts = [round(i * 0.1, 2) for i in range(len(chars))]
        ends = [round(i * 0.1 + 0.08, 2) for i in range(len(chars))]
        words_en = vse.chars_to_word_timings(chars, starts, ends, fps=30)
        self.assertEqual([w["word"] for w in words_en], ["Hello", "studio"])
        self.assertEqual(words_en[0]["start"], 0.0)
        self.assertEqual(words_en[1]["end"], 1.18)

        text_bn = "নফস ব্যাখ্যা"
        chars_bn = list(text_bn)
        starts_bn = [round(i * 0.1, 2) for i in range(len(chars_bn))]
        ends_bn = [round(i * 0.1 + 0.09, 2) for i in range(len(chars_bn))]
        words_bn = vse.chars_to_word_timings(chars_bn, starts_bn, ends_bn, fps=30)
        self.assertEqual([w["word"] for w in words_bn], ["নফস", "ব্যাখ্যা"])
        self.assertTrue(all(w["start"] <= w["end"] for w in words_bn))

    def test_02_english_asr_transcribe_and_align(self) -> None:
        self.assertTrue(os.path.exists(self.en_sample), f"Missing EN sample: {self.en_sample}")
        out_dir = os.path.join(self.tmp_root, "en_asr")
        res = vse.transcribe_and_align(
            media_path=self.en_sample,
            output_dir=out_dir,
            language="en",
            model_size="base",
            fps=30,
            max_seconds=12.0,
        )
        m = res["manifest"]
        self.assertEqual(m["language"], "en")
        self.assertGreater(m["word_count"], 5)
        self.assertGreater(m["caption_count"], 0)
        self.assertTrue(os.path.exists(res["paths"]["timing_manifest"]))
        self.assertTrue(os.path.exists(res["paths"]["captions_srt"]))

        prev_start = 0.0
        for w in m["words"]:
            self.assertLessEqual(w["start"], w["end"])
            self.assertGreaterEqual(w["start"], prev_start - 0.05)
            self.assertGreaterEqual(w["confidence"], 0.0)
            self.assertLessEqual(w["confidence"], 1.0)
            prev_start = w["start"]

        avg_conf = sum(w["confidence"] for w in m["words"]) / len(m["words"])
        print(
            f"\n[EN ASR] words={m['word_count']}, captions={m['caption_count']}, "
            f"avg_conf={avg_conf:.3f}, low_conf={len(m['low_confidence_words'])}, "
            f"text={m['original_text'][:90]!r}"
        )

    def test_03_bengali_asr_transcribe_and_honesty_flag(self) -> None:
        self.assertTrue(os.path.exists(self.bn_sample), f"Missing BN sample: {self.bn_sample}")
        out_dir = os.path.join(self.tmp_root, "bn_asr")
        res = vse.transcribe_and_align(
            media_path=self.bn_sample,
            output_dir=out_dir,
            language="bn",
            fps=30,
            max_seconds=12.0,
            provider="auto",
        )
        m = res["manifest"]
        self.assertEqual(m["language"], "bn")
        self.assertGreater(m["word_count"], 5)
        self.assertFalse(m["forced_alignment_verified"])
        self.assertTrue(m["review_required"])
        self.assertTrue(re.search(r"[\u0980-\u09FF]", m["original_text"]))

        for w in m["words"]:
            self.assertLessEqual(w["start"], w["end"])
            self.assertGreaterEqual(w["confidence"], 0.0)
            self.assertLessEqual(w["confidence"], 1.0)

        avg_conf = sum(w["confidence"] for w in m["words"]) / len(m["words"])
        print(
            f"\n[BN ASR] source={m['alignment_source']}, words={m['word_count']}, captions={m['caption_count']}, "
            f"avg_conf={avg_conf:.3f}, low_conf={len(m['low_confidence_words'])}, "
            f"forced_alignment_verified={m['forced_alignment_verified']}, "
            f"text={m['original_text'][:90]!r}"
        )

    def test_04_manual_alignment_override(self) -> None:
        out_dir = os.path.join(self.tmp_root, "override_case")
        os.makedirs(out_dir, exist_ok=True)
        manifest = {
            "schema_version": "2.0",
            "fps": 30,
            "language": "bn",
            "alignment_source": "faster_whisper_word_timestamps",
            "forced_alignment_verified": False,
            "review_required": True,
            "review_notes": [],
            "audio_file": "dummy.wav",
            "duration_seconds": 3.0,
            "duration_frames": 90,
            "original_text": "নপস ব্যাখ্যা",
            "words": [
                {"index": 0, "word": "নপস", "start": 0.2, "end": 0.8, "start_frame": 6, "end_frame": 24, "confidence": 0.41},
                {"index": 1, "word": "ব্যাখ্যা", "start": 0.9, "end": 1.6, "start_frame": 27, "end_frame": 48, "confidence": 0.88},
            ],
            "captions": [],
            "scenes": [],
            "low_confidence_words": [],
        }
        m_path = os.path.join(out_dir, "timing_manifest.json")
        o_path = os.path.join(out_dir, "alignment_override.json")
        with open(m_path, "w", encoding="utf-8") as fh:
            json.dump(manifest, fh, ensure_ascii=False, indent=2)
        with open(o_path, "w", encoding="utf-8") as fh:
            json.dump(
                {"word_overrides": [{"index": 0, "word": "নফস", "start": 0.25, "end": 0.85}]},
                fh,
                ensure_ascii=False,
                indent=2,
            )

        res = vse.apply_alignment_override(m_path, o_path)
        updated = res["manifest"]
        self.assertEqual(updated["alignment_source"], "manual_override")
        self.assertEqual(updated["words"][0]["word"], "নফস")
        self.assertEqual(updated["words"][0]["start_frame"], 8)
        self.assertTrue(updated["forced_alignment_verified"])
        self.assertFalse(updated["review_required"])
        with open(res["paths"]["captions_srt"], "r", encoding="utf-8") as fh:
            srt_content = fh.read()
        self.assertIn("নফস ব্যাখ্যা", srt_content)

    def test_05_bengali_offline_fallback_honesty(self) -> None:
        out_dir = os.path.join(self.tmp_root, "bn_offline_asr")
        res = vse.transcribe_and_align(
            media_path=self.bn_sample,
            output_dir=out_dir,
            language="bn",
            model_size="small",
            fps=30,
            max_seconds=6.0,
            provider="faster-whisper",
        )
        m = res["manifest"]
        self.assertEqual(m["alignment_source"], "faster_whisper_word_timestamps")
        self.assertEqual(m["language"], "bn")
        self.assertFalse(m["forced_alignment_verified"])
        self.assertTrue(m["review_required"])
        self.assertTrue(len(m["review_notes"]) > 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
