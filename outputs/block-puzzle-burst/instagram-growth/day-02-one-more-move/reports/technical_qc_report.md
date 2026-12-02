# Technical Quality Control Report — BPB_GROWTH_DAY_02

**Content ID:** `BPB_GROWTH_DAY_02`  
**Master Deliverable:** [`final/instagram_master_reel.mp4`](file:///c:/Users/Dell/Downloads/video%20gen/outputs/block-puzzle-burst/instagram-growth/day-02-one-more-move/final/instagram_master_reel.mp4)  
**Preset & Profiles Tested:** `instagram_reel` (`qc_verifier.py`) + `instagram_reels`, `facebook_reels`, `youtube_shorts` (`visual_qc.py` / `audio_qc.py`)  
**Evaluation Date:** 2026-12-01  
**Overall Technical Status:** ✅ **PASSED (All Automated Checks Green)**

---

## 1. Stream & Container Specifications (`inspect_media` / `qc_verifier.py`)

| Parameter | Required Spec | Measured Result | Status |
|---|---|---|---|
| **Resolution & Aspect Ratio** | `1080 × 1920` (`9:16` vertical) | `1080 × 1920` (`9:16` DAR) | ✅ **PASS** |
| **Frame Rate** | `30.0 fps` | `30.0 fps` (`690` frames) | ✅ **PASS** |
| **Duration** | `20.0s – 25.0s` | `23.00s` video / `23.10s` container | ✅ **PASS** |
| **Video Codec & Pixel Format** | `h264` (`avc1`), progressive | `h264` (High, `yuvj420p`) | ✅ **PASS** |
| **Audio Codec & Sample Rate** | `aac`, stereo, `48000 Hz` | `aac`, `2 ch` stereo @ `48000 Hz` | ✅ **PASS** |
| **File Size** | Master single MP4 | `11.43 MB` (`11,989,500 bytes`) | ✅ **PASS** |
| **Playback Integrity** | Zero decode errors, `+faststart` | Decodes cleanly (`qc_verifier.py` rawvideo check) | ✅ **PASS** |

---

## 2. Multi-Platform Visual, OCR & Safe-Zone Checks (`visual_qc.py`)

Evaluated independently against `instagram_reels`, `facebook_reels`, and `youtube_shorts` safe-zone profiles (`config/production/safe_zones.json`):

| Check Name | Expected | Measured Result | `instagram_reels` | `facebook_reels` | `youtube_shorts` |
|---|---|---|---|---|---|
| `unexpected_black_frames` | `<= 0.80s` (`blackdetect=d=0.4:pix_th=0.05`) | `max_black = 0.00s` (`0` events) | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |
| `freeze_frame_detection` | `< 3.5s` (`freezedetect=n=0.002:d=2.0`) | `max_freeze = 0.00s` (`0` events) | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |
| `multi_frame_blank_check` | `0` blank/solid frames | `5/5` sampled checkpoints active | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |
| `scene_timeline_structure` | Valid cuts & timeline transitions | `5` checkpoints, `3` hard cuts (`3.0s, 13.0s, 14.3s`) + smooth dissolves | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |
| `ocr_expected_text_presence` | All 5 manifest overlays readable | `5/5` verified (avg confidence `0.992`) | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |
| `ocr_text_edge_clipping` | Zero edge-clipped text boxes | `0` clipped boxes | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |
| `ocr_safe_zone_placement` | Text inside configured safe bounds | All `28` OCR lines within safe bounds | ✅ **PASS** | ✅ **PASS** | ✅ **PASS** |

### Windows OCR Verification Highlights (`Windows.Media.Ocr.OcrEngine`)
- **Scene 1 (`1.5s`):** `"You said just one round..."` / `"remember?"` (`y = 277..358`, conf `0.96`)
- **Scene 2 (`5.0s`):** `"Just one quick game."` (`x = 223, y = 257, w = 379, h = 60`, conf `1.00`)
- **Scene 3 (`10.0s`):** `"One move..."` (`x = 393, y = 255, w = 193, h = 22`, conf `1.00`) + real gameplay HUD (`STREAK`, `SCORE 160`, `BEST: 18,090`)
- **Scene 4 (`16.0s`):** `"Okay... just ONE more!"` (`x = 306, y = 253, w = 366, h = 31`, conf `1.00`) + real gameplay HUD (`SCORE 240`, `COOL MOVE!`)
- **Scene 5 (`21.1s`):** `"READY FOR ONE MORE MOVE?"` (`x = 102, y = 863, w = 781`), `"PLAY BLOCK PUZZLE BURST"` (`x = 245, y = 962`), `"Play Block Puzzle Burst!"` (`x = 296, y = 1070`), `"PYAPIRAS GAMES"` (`x = 376, y = 1160`), zero `"Link in bio"` detected.

---

## 3. Acoustic & Loudness Checks (`audio_qc.py`)

| Check Name | Expected | Measured Result | Status |
|---|---|---|---|
| `audio_stream_presence` | Valid AAC stereo stream | `aac 2ch @ 48000Hz` | ✅ **PASS** |
| `audio_video_sync` | A/V delta `<= 0.35s` | `delta = 0.100s` (`v = 23.00s, a = 23.10s`) | ✅ **PASS** |
| `audio_clipping_and_true_peak` | True peak `<= 0.0 dBTP` | `max_vol = -1.1 dB`, `true_peak = -1.1 dBTP` | ✅ **PASS** |
| `integrated_loudness_ebur128` | `-14.0 LUFS ± 5.0 LU` | `-14.2 LUFS` (`LRA = 3.3 LU`, `mean = -16.7 dB`) | ✅ **PASS** |
| `silence_and_audio_gaps` | Ratio `< 75%`, gap `< 4.5s` | `silence_ratio = 0.0%`, `max_gap = 0.00s` | ✅ **PASS** |
| `audio_ending_fade_check` | Smooth non-abrupt fade | `tail_mean = -51.0 dB` | ✅ **PASS** |

---

## 4. Content, Knowledge & Licensing Checks (`content_qc.py`)

- `project_knowledge_availability`: **PASS** (Loaded 5 `block-puzzle-burst` docs)
- `brand_isolation_compliance`: **PASS** (Zero foreign branding)
- `bpb_english_only_onscreen_policy`: **PASS**
- `marketing_claims_verification`: **PASS**
- `cta_presence_check`: **PASS**
- `source_media_provenance`: **PASS** (`5` catalog media references intact)
- `audio_documentary_licensing`: **PASS** (`cleared = 5, review_required = 0, blocked = 0`)
