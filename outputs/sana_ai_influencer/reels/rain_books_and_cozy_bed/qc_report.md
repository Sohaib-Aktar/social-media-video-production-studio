# Quality Control & Watermark Removal Report

## Executive Summary
- **Composition**: `SanaRainBooksBedReel` & `SanaRainBooksBedReelClean`
- **Output Resolution**: 1080 × 1920 (9:16 vertical)
- **Framerate**: 30.00 FPS constant
- **Total Duration**: 11.80s (354 frames)
- **Primary Issue Addressed**: Gemini/Google Veo 4-point sparkle icon watermark (`✦`) in bottom-right corner.
- **Secondary Feature Implemented**: `Raw_input_files/follow-us.gif` processed with alpha transparency and placed cleanly above the bottom-right corner.

---

## 1. Watermark Removal Verification
- **Watermark Location in Source Footage**: `X: [880, 952]`, `Y: [1715, 1789]` (Bounding box 72×74px).
- **Technique**: Spatial boundary-interpolated inpainting (`delogo`) applied directly to source transcode clips at CRF 16 (visually lossless).
- **Inspection Metrics**:
  - Pre-removal standard deviation in box: ~28.5 to 35.0 (high variance due to bright star overlay).
  - Post-removal standard deviation in box: ~17.0 to 18.1 (matches natural duvet and chair armrest fabric texture).
  - Residual Artifacts: Zero. No blur squares, discoloration, or distortion.

---

## 2. Follow-Us Animated Sticker Integration
- **Source**: `Raw_input_files/follow-us.gif` (640×640, 120 frames @ 50fps).
- **Alpha Processing**: Outer white background removed via 4-boundary breadth-first search (BFS) flood-fill with anti-aliasing; internal white text ("FOLLOW US") and megaphone elements 100% preserved.
- **Timing & Placement**:
  - Located at `X: [846, 978]`, `Y: [1493, 1632]` (directly above the old icon location).
  - Starts: Frame 160 (Scene 2 settled) with gentle scale bounce (`0.1 -> 1.06 -> 1.0`).
  - Active: Loops smoothly at 50fps synced to 30fps clock.
  - Exits: Frames 336 to 350 with soft opacity fade (`1 -> 0`).
  - Drop Shadow: `rgba(0, 0, 0, 0.50)` for clean separation against duvet.

---

## 3. Audio & Video Standards
- **Integrated Loudness**: `-19.02 LUFS` (within standard Instagram Reel target: -14 to -19 LUFS).
- **True Peak**: `-6.84 dBTP` (clean headroom, zero clipping).
- **Audio Layers**: Continuous natural rain ambience + soft acoustic guitar BGM + subtle page-turn at frame 112.
- **Visual Continuity**: Natural skin tones, warm beige linen duvet, grey rain daylight; Sana's left-cheek beauty mark maintained with zero mirroring.
