# Daily Production Playbook (`reach-dec20`)

**Use this playbook in a new Antigravity chat when producing any day or slot from `reach-dec20`.**  
*Note: Do not execute production steps during planning-only runs.*

---

## 1. Day & Date Resolution Rules
- **Command `Create Day 03` or `Create 20 December 2026`:** Resolves to **`briefs/day-03.md`** and produces **both** creatives (`dec20-a-fatimi-carousel` + `dec20-b-first-tap-demo`).
- **Command `Create Day 03 Slot B`:** Resolves to **`briefs/day-03.md`** and produces **only** Slot B (`dec20-b-first-tap-demo`).
- **Command `Create Day <NN>` / `Create <Date>`:** Maps to `briefs/day-<NN>.md` using `content_calendar.md`.
- **Important:** Original studio briefs (`projects/jamaati/campaigns/post-launch/briefs/day-01.md`–`day-08.md`) are **source references only**. Never overwrite their outputs; write `reach-dec20` renders under `projects/jamaati/outputs/post-launch/reach-dec20/<content_id>/`.

---

## 2. Device Display & Editing Pipeline
1. **Inspect Real Assets First:**
   - Run `d:\GitHub\Pyapiras-reels\.venv\Scripts\python.exe studio/scripts/inspect_footage.py <file>` or `media_engine.inspect_media()` to verify exact timestamps before trimming.
   - Check `asset_and_recording_plan.md` to see if an existing verified render (e.g., `day-08`, `dec19-pm-fatimi-carousel`, `dec20-evening-select-dhikr`) already satisfies the slot.
2. **Product-Led Reel Framing (`1080×1920`, `30 fps`):**
   - Open on the real counter or key gesture within **`<= 2.0s`**.
   - Keep `starting count → tap/swipe → updated count` in one uninterrupted shot and hold the result clearly.
   - Crop `Record_2026-12-11-16-46-11.mp4` (`720×1600`) to `720×1500` (`y=64`) to remove Android status/navigation bars while preserving original numerals, Arabic script, and controls.
   - Place English callout pills inside the safe zone (`top >= 220px`, `right >= 170px`, `bottom >= 360px`) and completely outside the counter ring.
3. **Tools:**
   - **FFmpeg:** Clean trims, lossless remux (`-c:v copy -c:a aac -b:a 160k -ar 48000 -ac 2 -movflags +faststart`), `-14 LUFS` normalization.
   - **Remotion (`studio/remotion/`):** Motion graphics, `JamaatiForestBackground` / `JamaatiEndCard` (`JamaatiShared.tsx`), `4:5` static/carousel PNG stills. Run `tsc.cmd --noEmit` and `eslint.cmd` after every TSX edit.
   - **Hyperframes:** Use only if configured and specifically needed.
   - **ElevenLabs (`eleven_v3`):** Generate warm West Bengal Bengali voiceovers when narration is required; verify pronunciation of *“জিকির”*, *“তসবিহ”*, *“জামাতি”*, and *“গুগল প্লে”* by listening to the exported audio directly.

---

## 3. Deliverables & Immutability
Inside `projects/jamaati/outputs/post-launch/reach-dec20/<content_id>/`:
- **For Reels:**
  - `final/instagram_reel.mp4` (`1080×1920`, `30 fps`, H.264 `yuv420p`, AAC `48000 Hz` stereo, `+faststart`, shared master for FB & IG Reels)
  - `final/cover.jpg` (`1080×1920` with `1080×1080` center-crop safe typography)
  - `captions.txt` (Tailored Bengali Facebook Page caption with encoded Play Store referrer URL + tailored Bengali Instagram caption)
  - `qc_report.md`
- **For Static Cards / Carousels:**
  - `01-cover.png` … (`1080×1350`, `4:5` portrait for Facebook Page & Instagram Feed)
  - `captions.txt` + `qc_report.md`
- **Immutability:** Never overwrite approved renders. Use `_v2`, `_v3` suffixes for revisions.

---

## 4. Mandatory Quality Control (QC) Checklist
Before marking any item `READY_FOR_MANUAL_REVIEW`:
1. Run `multi_platform_exporter.py` + `qc_orchestrator.py run-export-pack` (writing scratch artifacts to the conversation scratch folder). Confirm **`0 FAIL` / `0 BLOCKED`**.
2. Inspect rendered opening, gesture/count change, and end card visually (plus `cover.jpg` or all `4:5` carousel PNGs).
3. Listen to the final exported MP4 audio end-to-end (when narrated) for pronunciation, pacing, clipping, and clean end-card tail.
4. Verify religious source references, Arabic diacritics, Bengali spelling, and encoded Facebook Play Store `utm_content=<content_id>` URLs.
5. Report exact file paths and any remaining footage/verification gaps. **Never auto-publish.**

---

## 5. Paste-Ready Production Prompt (For a New Antigravity Chat)

```text
Work in d:\GitHub\Pyapiras-reels\projects\jamaati\campaigns\post-launch\reach-dec20\.
Read README.md, campaign_brief.md, content_calendar.md, asset_and_recording_plan.md, daily_production_playbook.md, and the matching brief under briefs/ for: Create Day <NN> (or Create <Date>, e.g., Create Day 03 Slot B).

Produce only the requested day/slot using real Jamaati screen captures, verified screenshots, FFmpeg, Remotion (reusing JamaatiShared.tsx), and ElevenLabs (when voiceover is required). Deliver clean files under projects/jamaati/outputs/post-launch/reach-dec20/<content_id>/, run TypeScript/ESLint and studio QC, inspect rendered frames and final audio directly, verify encoded Facebook Play Store UTM links, and return exact deliverable paths and review status. Leave everything ready for manual publishing; do not publish automatically.
```
