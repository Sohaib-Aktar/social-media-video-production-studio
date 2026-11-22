# Footage Intake Guide — Asset Ingestion, Inspection & Cataloguing

**Protocol for Ingesting Raw Google Flow Videos into Antigravity Studio**

---

## 1. Upload Protocol

1. User generates raw video clips in Google Flow.
2. User uploads raw MP4 files into:  
   `source_assets/sana_ai_influencer/flow_raw/` (or directly into `projects/sana_ai_influencer/productions/[reel_id]/raw_clips/`).
3. Filename convention:  
   `sana_[reel_id]_[shot_number]_[description].mp4`  
   *(e.g., `sana_reel001_shot01_tea_sip.mp4`, `sana_reel001_shot02_rain_look.mp4`)*

---

## 2. Automated Inspection & Verification Pipeline

When raw clips are received, Antigravity executes the following inspection pipeline:

```
[Raw MP4 Ingestion]
        │
        ├─► Technical Stream Audit (FFprobe: duration, resolution, CFR/VFR, codec)
        ├─► SHA-256 Checksum Registration (Immutable source tracking)
        ├─► Frame Extraction (fps=4 contact sheet sampling)
        ├─► Character Continuity Inspection (Beauty mark check, eye shape, skin texture)
        ├─► Motion & Defect Evaluation (Hand warping, facial glitches, unnatural twitching)
        └─► Trimming & Timeline Recommendation (Best usable timestamps marked)
```

### Technical Intake Checklist:
- **Aspect Ratio:** Confirm vertical 9:16 (1080×1920 or native portrait). If non-standard, calculate non-destructive framing.
- **Frame Rate:** Verify constant frame rate (CFR). If variable frame rate (VFR), convert to CFR 30fps using FFmpeg before Remotion import.
- **Visual Artifact Scan:** Detect warped fingers, shifting facial features, or missing beauty marks.

---

## 3. Storage & Immutability Rules

- Original raw Google Flow uploads are **read-only and immutable**.
- They are never directly modified, trimmed in place, or overwritten.
- All trimmed and normalized clips are stored as intermediate assets under `my-video/public/sana/` or versioned production working directories.
