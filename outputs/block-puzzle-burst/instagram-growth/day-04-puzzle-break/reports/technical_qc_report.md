# Technical QC Report — BPB_GROWTH_DAY_04

- **Content ID:** `BPB_GROWTH_DAY_04`
- **Master File:** `outputs/block-puzzle-burst/instagram-growth/day-04-puzzle-break/final/master_reel.mp4`
- **Thumbnail:** `outputs/block-puzzle-burst/instagram-growth/day-04-puzzle-break/thumbnail/cover.png`

## 1. Media & Container Specifications

| Property | Measured Value | Target / Spec | Status |
|---|---|---|---|
| **File Size (MP4)** | `14,123,628 bytes` (`13.47 MB`) | H.264 vertical master | PASS |
| **File Size (Cover PNG)** | `3,004,728 bytes` (rendered `--frame=30`) | `1080 × 1920` PNG | PASS |
| **Resolution / Aspect** | `1080 × 1920` (`9:16`) | `1080 × 1920` (`9:16`) | PASS |
| **Frame Rate** | `30.0 fps` CFR | `30 fps` CFR | PASS |
| **Duration** | `26.00s` video (`780 frames`) / `26.10s` container | `22–27s` | PASS |
| **Video Codec** | `h264` | H.264 | PASS |
| **Audio Stream** | `aac`, `2 ch` stereo @ `48000 Hz` | AAC Stereo 48 kHz | PASS |

## 2. Automated `VisualQC` Results (All 3 Platform Profiles)

| Check | `instagram_reels` | `facebook_reels` | `youtube_shorts` |
|---|---|---|---|
| Black frame duration | `0.00s` (PASS) | `0.00s` (PASS) | `0.00s` (PASS) |
| Freeze events | `0` events (`max_freeze=0.00s`, PASS) | `0` events (`max_freeze=0.00s`, PASS) | `0` events (`max_freeze=0.00s`, PASS) |
| Active sampled frames | `5 / 5` (PASS) | `5 / 5` (PASS) | `5 / 5` (PASS) |
| Visual cut count | `2` (PASS) | `2` (PASS) | `2` (PASS) |
| OCR expected text presence | `5 / 5` overlays (`avg conf=0.992`, PASS) | `5 / 5` overlays (`avg conf=0.992`, PASS) | `5 / 5` overlays (`avg conf=0.992`, PASS) |
| Text clipping / safe zones | `0` clipped boxes, inside bounds (PASS) | `0` clipped boxes, inside bounds (PASS) | `0` clipped boxes, inside bounds (PASS) |
| **Profile Score** | **7 / 7 PASS** | **7 / 7 PASS** | **7 / 7 PASS** |

## 3. Automated `AudioQC` & Loudness Normalization

| Metric | Measured Value | Status |
|---|---|---|
| Integrated Loudness | `-13.6 LUFS` (`LRA=4.5 LU`, `mean=-16.2 dB`) | PASS (EBU R128 normalized) |
| True Peak / Max Vol | `-1.1 dBTP` / `-1.1 dB` | PASS (no clipping) |
| A/V Sync Delta | `0.100s` | PASS |
| Silence / Gap Check | `silence_ratio=0.0%`, `max_gap=0.00s` | PASS |
| Tail Decay | `tail_mean=-54.1 dB` | PASS |
| **AudioQC Overall** | **6 / 6 PASS** | **PASS** |

## 4. Verifier Summary

- `qc_verifier.py`: **PASSED** (`1080×1920`, `26.1s`, `14,123,628 bytes`).
- No intermediate render artifacts (`_tmp_raw_reel.mp4`) remain in the final directory.
