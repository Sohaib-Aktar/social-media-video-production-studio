# Technical Quality Control Report — BPB_GROWTH_DAY_01

**Content ID:** `BPB_GROWTH_DAY_01`  
**Target File:** [`final/instagram_reel.mp4`](file:///c:/Users/Dell/Downloads/video%20gen/outputs/block-puzzle-burst/instagram-growth/day-01-can-you-solve-this/final/instagram_reel.mp4)  
**Preset Profile:** `config/platform_presets/instagram_reel.json` & `instagram_reels` safe zones  
**Evaluation Date:** 2026-12-01  
**Overall Technical Status:** ✅ **PASSED (All Checks Green)**

---

## 1. Stream & Container Specifications (`inspect_media` / `qc_verifier.py`)

| Parameter | Required Spec | Measured Output | Status |
|---|---|---|---|
| Resolution & Canvas | `1080 × 1920` (9:16) | `1080 × 1920` (9:16 SAR 1:1) | ✅ **PASS** |
| Frame Rate | `30 fps` | `30.0 fps` (`nb_frames = 690`) | ✅ **PASS** |
| Duration | `20.0s – 25.0s` (Preset `3.0s – 90.0s`) | `23.00s` video / `23.10s` container | ✅ **PASS** |
| Video Codec | `h264` (`libx264`, High profile) | `h264` (High, `1784 kbps`, `yuvj420p`) | ✅ **PASS** |
| Audio Codec & Format | `aac`, stereo, `48000 Hz` | `aac` (2 ch, `48000 Hz`, `194 kbps`) | ✅ **PASS** |
| File Size | Compact social delivery | `5.85 MB` (`6,139,348 bytes`) | ✅ **PASS** |
| Faststart / Playback Integrity | `-movflags +faststart`, 0 decode errors | Decodes cleanly | ✅ **PASS** |

---

## 2. Visual Signal, OCR & Safe-Zone Verification (`visual_qc.py`)

| Check Name | Expected | Measured Actual | Status |
|---|---|---|---|
| `unexpected_black_frames` | `<= 0.80s` (`blackdetect=d=0.4:pix_th=0.05`) | `max_black = 0.00s` | ✅ **PASS** |
| `freeze_frame_detection` | `< 3.5s` (`freezedetect=n=0.002:d=2.0`) | `max_freeze = 0.00s` (`0` events) | ✅ **PASS** |
| `multi_frame_blank_check` | `0` blank/solid frames | `5/5` sampled scene checkpoints active | ✅ **PASS** |
| `ocr_expected_text_presence` | All 5 manifest scene overlays readable | `5/5` verified (avg confidence `0.984`) | ✅ **PASS** |
| `ocr_text_edge_clipping` | Zero edge-clipped text boxes | `0` clipped boxes | ✅ **PASS** |
| `ocr_safe_zone_placement` | All overlay text inside `instagram_reels` safe bounds (`x: 60..930, y: 220..1580`) | All detected overlay text within safe bounds | ✅ **PASS** |

---

## 3. Acoustic & Loudness Verification (`audio_qc.py`)

| Check Name | Expected | Measured Actual | Status |
|---|---|---|---|
| `audio_stream_presence` | Valid stereo AAC stream | `aac 2ch @ 48000Hz` | ✅ **PASS** |
| `audio_video_sync` | A/V duration delta `<= 0.35s` | `delta = 0.100s` (`v=23.0s, a=23.1s`) | ✅ **PASS** |
| `audio_clipping_and_true_peak` | True peak `<= -1.0 dBTP`, zero clipping | `max_vol = -1.3 dB`, `true_peak = -1.3 dBTP` | ✅ **PASS** |
| `integrated_loudness_ebur128` | `-14.0 LUFS ± 5.0 LU` | `-14.7 LUFS` (`LRA = 3.0 LU`, `mean = -17.3 dB`) | ✅ **PASS** |
| `silence_and_audio_gaps` | No gap `>= 2.5s`, silence `< 75%` | `silence_ratio = 0.0%`, `max_gap = 0.00s` | ✅ **PASS** |
| `audio_ending_fade_check` | Smooth non-abrupt ending fade | `tail_mean = -50.5 dB` | ✅ **PASS** |

---

## 4. Defect Caught & Remediated During QC

During the initial render inspection (`bpb_day01_preview_sheet.jpg`), Remotion's `<Freeze frame={2184}>` over the 60fps `gameplay.mp4` rendered an earlier board state (`SCORE 0`) than `<OffthreadVideo startFrom={2184} />` (`SCORE 480`, `t = 72.80s`). Scenes 1–3 were switched to render the lossless extracted frame [`challenge_board_72_80s.png`](file:///c:/Users/Dell/Downloads/video%20gen/my-video/public/bpb_day01/challenge_board_72_80s.png) captured directly from `gameplay.mp4` at `t = 72.80s`, guaranteeing 100% pixel-exact continuity into Scene 4, followed by full re-render and re-verification.
