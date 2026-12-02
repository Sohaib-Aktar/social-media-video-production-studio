# Technical Quality Control Report — BPB_GROWTH_DAY_10

**Content ID:** `BPB_GROWTH_DAY_10`  
**Master Deliverable:** `outputs/block-puzzle-burst/instagram-growth/day-10-prove-your-skills/final/master_reel.mp4`  
**Cover Thumbnail:** `outputs/block-puzzle-burst/instagram-growth/day-10-prove-your-skills/thumbnail/cover.png` (`--frame=46`)

---

## 1. Media Container & Stream Specifications (`ffprobe`)
- **Resolution & Aspect Ratio:** `1080x1920` (`9:16`, `SAR 1:1`)
- **Frame Rate:** `30.0 fps` constant frame rate (`r_frame_rate=30/1`, `avg_frame_rate=30/1`, `810` frames)
- **Video Stream:** `h264` (`avc1`, High profile, `yuvj420p`, `27.000s`, `2,974,785 bps`)
- **Audio Stream:** `aac` (`mp4a`, stereo `2ch`, `48000 Hz`, `27.100s`, `195,375 bps`, `av_sync_delta_sec=0.1s`)
- **File Size:** `10,732,781` bytes (`~10.24 MB`)

---

## 2. Multi-Platform Visual QC (`VisualQC`)

| Platform Profile | Checks Passed | `max_freeze_sec` | `max_black_sec` | Overlays & Safe Zones | Status |
|---|---|---|---|---|---|
| `instagram_reels` | `7 / 7` | `0.0s` (`0` events) | `0.0s` | `9/9` OCR (`conf=1.0`), `0` clipped boxes | **PASS** |
| `facebook_reels` | `7 / 7` | `0.0s` (`0` events) | `0.0s` | `9/9` OCR (`conf=1.0`), `0` clipped boxes | **PASS** |
| `youtube_shorts` | `7 / 7` | `0.0s` (`0` events) | `0.0s` | `9/9` OCR (`conf=1.0`), `0` clipped boxes | **PASS** |

## 3. Audio Loudness & Integrity (`AudioQC` — `6 / 6 PASS`)
- **Normalization Target Applied:** EBU R128 `loudnorm=I=-14:TP=-1.5:LRA=11`
- **Measured Integrated Loudness:** `-14.2 LUFS`
- **Loudness Range (LRA):** `6.2 LU`
- **True Peak:** `-1.3 dBTP` (`0` clipping)
- **Mean / Max Volume:** `-16.7 dB` / `-1.3 dB`
- **Tail Volume / Silence Gaps:** `-60.1 dB`, `0.0` silence ratio, `0` unintended silence gaps

## 4. Studio Automated Verifier (`qc_verifier.py`)
- Preset: `instagram_reels` -> **PASSED** (`Resolution 1080x1920`, `Duration 27.10s`, `H.264`, `AAC stereo`, zero decode errors, English-only text).
