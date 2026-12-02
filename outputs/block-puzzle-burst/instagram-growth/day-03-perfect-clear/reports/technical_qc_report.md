# Technical Quality Control Report — BPB_GROWTH_DAY_03

**Content ID:** `BPB_GROWTH_DAY_03`  
**Master Deliverable:** [`final/master_reel.mp4`](file:///c:/Users/Dell/Downloads/video%20gen/outputs/block-puzzle-burst/instagram-growth/day-03-perfect-clear/final/master_reel.mp4)  
**Profiles Evaluated:** `instagram_reel` (`qc_verifier.py`) + `instagram_reels`, `facebook_reels`, `youtube_shorts` (`visual_qc.py`, `audio_qc.py`, `content_qc.py`)  
**Evaluation Date:** 2026-12-01  
**Overall Technical Status:** ✅ **PASSED (All Automated Checks Green)**

---

## 1. Stream & Container Specifications (`inspect_media` / `qc_verifier.py`)

| Parameter | Required Spec | Measured Result | Status |
|---|---|---|---|
| **Resolution & Aspect Ratio** | `1080 × 1920` (`9:16` vertical) | `1080 × 1920` (`9:16` DAR) | ✅ **PASS** |
| **Frame Rate** | `30.0 fps` | `30.0 fps` (`540` frames) | ✅ **PASS** |
| **Duration** | `15.0s – 20.0s` | `18.00s` video / `18.10s` container | ✅ **PASS** |
| **Video Codec & Pixel Format** | `h264` (`avc1`), progressive | `h264` (High, `yuvj420p`) | ✅ **PASS** |
| **Audio Codec & Sample Rate** | `aac`, stereo, `48000 Hz` | `aac`, `2 ch` stereo @ `48000 Hz` | ✅ **PASS** |
| **File Size** | Compact single master MP4 | `3.72 MB` (`3,905,130 bytes`) | ✅ **PASS** |
| **Playback Integrity** | Zero decode errors, `+faststart` | Decodes cleanly | ✅ **PASS** |

---

## 2. Multi-Platform Visual, OCR & Safe-Zone Checks (`visual_qc.py`)

| Check Name | Measured Result | `instagram_reels` | `facebook_reels` | `youtube_shorts` |
|---|---|---|---|---|
| `unexpected_black_frames` | `max_black = 0.00s` | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |
| `freeze_frame_detection` | `max_freeze = 0.00s` (`0` events) | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |
| `multi_frame_blank_check` | `4/4` sampled scene frames active | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |
| `ocr_expected_text_presence` | `5/5` overlays verified (avg conf `0.984`) | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |
| `ocr_text_edge_clipping` | `0` clipped boxes | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |
| `ocr_safe_zone_placement` | All `30` OCR lines within safe bounds | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |

---

## 3. Acoustic & Loudness Checks (`audio_qc.py`)

| Check Name | Expected | Measured Result | Status |
|---|---|---|---|
| `audio_stream_presence` | Valid stereo AAC stream | `aac 2ch @ 48000Hz` | ✅ **PASS** |
| `audio_video_sync` | A/V delta `<= 0.35s` | `delta = 0.100s` (`v = 18.00s, a = 18.10s`) | ✅ **PASS** |
| `audio_clipping_and_true_peak` | True peak `<= 0.0 dBTP` | `max_vol = -1.4 dB`, `true_peak = -1.4 dBTP` | ✅ **PASS** |
| `integrated_loudness_ebur128` | `-14.0 LUFS ± 5.0 LU` | `-15.5 LUFS` (`LRA = 4.6 LU`, `mean = -18.3 dB`) | ✅ **PASS** |
| `silence_and_audio_gaps` | Ratio `< 75%`, gap `< 4.5s` | `silence_ratio = 0.0%`, `max_gap = 0.00s` | ✅ **PASS** |
| `audio_ending_fade_check` | Smooth non-abrupt fade | `tail_mean = -54.1 dB` | ✅ **PASS** |

---

## 4. Defect Caught & Remediated During Visual QC

During initial visual inspection of `bpb_day03_preview_sheet.jpg` rendered from `recording_2.mp4` (`136.20s–152.70s`), an active Android/WhatsApp call banner (`"Maa"`, call timer `01:11–01:26`, speaker & red hang-up buttons) appeared over the top HUD (`STREAK`/`SCORE`). The initial candidate render was rejected before delivery and rebuilt cleanly using [`recording_1.mp4`](file:///c:/Users/Dell/Downloads/video%20gen/source_assets/block-puzzle-burst/gameplay/recording_1.mp4) (`t = 111.15s – 127.65s`), which displays a completely unobstructed game HUD (`STREAK 1`, `SCORE 1,280 -> 1,680`, `BEST: 18,090`) and re-passed all automated and visual checks.
