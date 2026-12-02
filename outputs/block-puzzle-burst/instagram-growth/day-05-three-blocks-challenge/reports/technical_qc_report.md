# Technical QC Report — BPB_GROWTH_DAY_05

- **Content ID:** `BPB_GROWTH_DAY_05`
- **Master File:** `outputs/block-puzzle-burst/instagram-growth/day-05-three-blocks-challenge/final/master_reel.mp4`
- **Thumbnail:** `outputs/block-puzzle-burst/instagram-growth/day-05-three-blocks-challenge/thumbnail/cover.png`

## 1. Media & Container Specifications

| Property | Measured Value | Target / Spec | Status |
|---|---|---|---|
| **File Size (MP4)** | `6,287,470 bytes` (`6.00 MB`) | H.264 vertical master | PASS |
| **File Size (Cover PNG)** | `726,464 bytes` (rendered `--frame=15`) | `1080 × 1920` PNG | PASS |
| **Resolution / Aspect** | `1080 × 1920` (`9:16`) | `1080 × 1920` (`9:16`) | PASS |
| **Frame Rate** | `30.0 fps` CFR | `30 fps` CFR | PASS |
| **Duration** | `23.00s` video (`690 frames`) / `23.10s` container | `20–25s` | PASS |
| **Video Codec** | `h264` | H.264 | PASS |
| **Audio Stream** | `aac`, `2 ch` stereo @ `48000 Hz` | AAC Stereo 48 kHz | PASS |

## 2. Automated `VisualQC` Results (All 3 Platform Profiles)

| Check | `instagram_reels` | `facebook_reels` | `youtube_shorts` |
|---|---|---|---|
| Black frame duration | `0.00s` (PASS) | `0.00s` (PASS) | `0.00s` (PASS) |
| Freeze events | `0` events (`max_freeze=0.00s`, PASS) | `0` events (`max_freeze=0.00s`, PASS) | `0` events (`max_freeze=0.00s`, PASS) |
| Active sampled frames | `5 / 5` (PASS) | `5 / 5` (PASS) | `5 / 5` (PASS) |
| Visual cut count | `0` (PASS) | `0` (PASS) | `0` (PASS) |
| OCR expected text presence | `6 / 6` overlays (`avg conf=0.993`, PASS) | `6 / 6` overlays (`avg conf=0.993`, PASS) | `6 / 6` overlays (`avg conf=0.993`, PASS) |
| Text clipping / safe zones | `0` clipped boxes, inside bounds (PASS) | `0` clipped boxes, inside bounds (PASS) | `0` clipped boxes, inside bounds (PASS) |
| **Profile Score** | **7 / 7 PASS** | **7 / 7 PASS** | **7 / 7 PASS** |

## 3. Automated `AudioQC` & Loudness Normalization

| Metric | Measured Value | Status |
|---|---|---|
| Integrated Loudness | `-14.7 LUFS` (`LRA=5.8 LU`, `mean=-17.3 dB`) | PASS (EBU R128 normalized) |
| True Peak / Max Vol | `-1.4 dBTP` / `-1.4 dB` | PASS (no clipping) |
| A/V Sync Delta | `0.100s` | PASS |
| Silence / Gap Check | `silence_ratio=0.0%`, `max_gap=0.00s` | PASS |
| Tail Decay | `tail_mean=-53.7 dB` | PASS |
| **AudioQC Overall** | **6 / 6 PASS** | **PASS** |

## 4. Verifier Summary

- `qc_verifier.py`: **PASSED** (`1080×1920`, `23.1s`, `6,287,470 bytes`).
- No intermediate render artifacts (`_tmp_raw_reel.mp4`) remain in the final directory.
