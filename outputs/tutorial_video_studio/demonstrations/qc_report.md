# Quality Control (QC) Report — TUT-001-DEMO-60S

**Content ID:** `TUT-001-DEMO-60S`  
**Project:** `tutorial_video_studio`  
**Preset Evaluated:** `software_tutorial_vertical`  
**File:** `tutorial_60s_demo.mp4` (9.44 MB)  
**Date:** 2026-11-22 10:44:13  

## 1. Automated Verification Checks

| Check | Expected Spec | Actual Result | Status |
|---|---|---|---|
| **Resolution & Canvas** | 1080x1920 | 1080x1920 | ✅ PASS |
| **Duration Constraints** | 15.0s - 90.0s | 60.01s | ✅ PASS |
| **Video Codec** | H.264 (avc1) | h264 | ✅ PASS |
| **Audio Stream** | AAC stereo | aac (2ch) | ✅ PASS |
| **Playback Integrity** | Zero decode errors | Decodes cleanly | ✅ PASS |
| **Project Profile Validation** | Verified profile for tutorial_video_studio | Profile verified | ✅ PASS |
| **On-Screen Text Policy** | English only on-screen | Standard English verified | ✅ PASS |

## 2. Visual & Audio Inspection Notes
- Video stream: 1080x1920 @ 30.0 fps, yuvj420p
- Audio stream: aac @ 48000 Hz, 2 channels
- Safe zone compliance: Checked against preset margins

## 3. Final QC Disposition
### ✅ QC STATUS: PASSED (Approved for human review)
Deliverable strictly meets technical and brand constraints.
