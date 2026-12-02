# Technical QC Report — BPB_GROWTH_DAY_09

- **Content ID:** `BPB_GROWTH_DAY_09`
- **Master Video:** `outputs/block-puzzle-burst/instagram-growth/day-09-favourite-break/final/master_reel.mp4`
- **Cover Thumbnail:** `outputs/block-puzzle-burst/instagram-growth/day-09-favourite-break/thumbnail/cover.png`

## 1. Container & Stream Specifications

| Property | Measured Value | Target / Spec | Status |
|---|---|---|---|
| **File Size (MP4)** | `15,244,410 bytes` (`14.54 MB`) | Single master H.264 MP4 | PASS |
| **File Size (Cover PNG)** | `1,659,131 bytes` (rendered `--frame=268`) | `1080 × 1920` PNG | PASS |
| **Resolution / Aspect** | `1080 × 1920` (`9:16`) | `1080 × 1920` (`9:16`) | PASS |
| **Frame Rate** | `30.0 fps` CFR | `30 fps` CFR | PASS |
| **Duration** | `23.00s` video (`690 frames`) / `23.10s` container | `20–25s` target | PASS |
| **Video Codec** | `h264` | H.264 | PASS |
| **Audio Stream** | `aac`, `2 ch` stereo @ `48000 Hz` | AAC Stereo 48 kHz | PASS |

## 2. Automated `VisualQC` Results (All 3 Platform Profiles)

| Check | `instagram_reels` | `facebook_reels` | `youtube_shorts` |
|---|---|---|---|
| Unexpected black frames | `max_black=0.00s` (PASS) | `max_black=0.00s` (PASS) | `max_black=0.00s` (PASS) |
| Freeze frame detection | `max_freeze=0.00s` (`0` events, PASS) | `max_freeze=0.00s` (`0` events, PASS) | `max_freeze=0.00s` (`0` events, PASS) |
| Multi-frame active content | `5 / 5` frames active (PASS) | `5 / 5` frames active (PASS) | `5 / 5` frames active (PASS) |
| Scene timeline structure | `2` clean lifestyle/portal cuts (PASS) | `2` clean lifestyle/portal cuts (PASS) | `2` clean lifestyle/portal cuts (PASS) |
| OCR expected text presence | `6 / 6` overlays (`avg conf=0.993`, PASS) | `6 / 6` overlays (`avg conf=0.993`, PASS) | `6 / 6` overlays (`avg conf=0.993`, PASS) |
| Text edge clipping | `0` clipped boxes (PASS) | `0` clipped boxes (PASS) | `0` clipped boxes (PASS) |
| Safe-zone placement | Within bounds (PASS) | Within bounds (PASS) | Within bounds (PASS) |
| **Profile Score** | **7 / 7 PASS (`0` issues)** | **7 / 7 PASS (`0` issues)** | **7 / 7 PASS (`0` issues)** |

## 3. Automated `AudioQC` & Loudness Normalization

| Check / Metric | Measured Value | Status |
|---|---|---|
| Audio stream presence | `aac 2ch @ 48000Hz` | PASS |
| Audio/video sync | `delta=0.100s` | PASS |
| True peak & max volume | `max_vol=-1.4 dB`, `true_peak=-1.4 dBTP` | PASS |
| Integrated loudness (EBU R128) | `-14.1 LUFS` (`LRA=2.6 LU`, `mean=-16.2 dB`) | PASS |
| Silence & audio gaps | `silence_ratio=0.0%`, `max_gap=0.00s` | PASS |
| Ending tail decay | `tail_mean=-91.0 dB` | PASS |
| **AudioQC Total** | **6 / 6 PASS (`0` issues)** | **PASS** |

## 4. Studio Verifier Summary

- `qc_verifier.py` (`--project block-puzzle-burst --preset instagram_reels`): **PASSED** (`rc=0`).
- Zero temporary render or QC artifacts remain on disk.
