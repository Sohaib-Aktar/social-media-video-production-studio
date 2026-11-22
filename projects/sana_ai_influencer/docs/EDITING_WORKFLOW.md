# Editing Workflow — From Raw Clips to Final Master

**Standard Operating Procedure for Production, Trimming, Pacing, and Assembly**

---

## 1. Step-by-Step Production SOP

```
[Raw Google Flow Clips Uploaded]
               │
               ▼
   [Step 1: Intake & Audit] ───────── Inspect technical streams, extract frames, verify beauty mark
               │
               ▼
   [Step 2: Timeline Manifest] ────── Define frame-accurate cuts, in/out points, transitions, audio
               │
               ▼
   [Step 3: Remotion Assembly] ────── Implement React composition in `my-video/src/sana/`
               │
               ▼
   [Step 4: Local Render] ─────────── Render 1080x1920 30fps H.264 MP4 via Remotion CLI
               │
               ▼
   [Step 5: Automated QC Pass] ────── Run technical, visual, audio, and character consistency checks
               │
               ▼
   [Step 6: User Review] ──────────── Client reviews video; approves or requests revisions
```

---

## 2. Production Manifest Specification (`manifest.json`)

Every Reel production maintains an immutable `manifest.json` under `projects/sana_ai_influencer/productions/[reel_id]/`:
- `reel_id`: Unique identifier (e.g., `SANA_REEL_001`)
- `version`: `v01`, `v02`, etc.
- `title`: Working title
- `series`: Associated content franchise
- `duration_frames`: Total frame count at 30 fps
- `source_clips`: List of raw clips with in/out timestamps and SHA-256 hashes
- `audio_layers`: BGM track, ambient bed, voiceover (if applicable), volume curves
- `text_overlays`: Titles, captions, timestamps, safe zone positions
- `qc_status`: `PENDING`, `PASSED`, `APPROVED`

---

## 3. Pacing & Transition Philosophy

- **Cut on Action:** Cut when Sana initiates a movement (lifting tea cup, turning head, stepping forward) to keep visual flow natural and invisible.
- **Rhythmic Match:** Edit cut points to align softly with subtle acoustic downbeats or ambient pauses.
- **Organic Transitions:** Prioritize clean straight cuts and subtle cross-dissolves (4–8 frames). Avoid flashy whip pans, glitch wipes, or neon transitions that shatter the indie-film aesthetic.
