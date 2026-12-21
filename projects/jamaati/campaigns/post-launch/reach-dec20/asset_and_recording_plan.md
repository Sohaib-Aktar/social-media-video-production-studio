# Asset & Recording Plan (`reach-dec20`)

**Purpose:** Map every verified file in `projects/jamaati/`, document the Jira counting-reference check, track reusable pre-rendered inventory, and prioritize only the missing Android captures and optional Google Flow B-roll.

---

## 1. Jira Counting-Process Reference Check
- **Result:** **Pending / Not Found in Repository.**
- Checked `projects/jamaati/` and studio Markdown docs for any Jira counting-process file or specification; none exists in the workspace.
- **Impact:** Do **not** invent Jira-style workflow rules or unverified sequences. All app demos follow the verified **Device Display Guidance** (`start count → uninterrupted tap/swipe/action → updated count → hold`) using real `v1.0.0` Android captures.

---

## 2. Verified Raw Footage & Screenshots (`projects/jamaati/references/`)

| Asset Path | Specs | Verified Content & Safe Timecodes | Campaign Reuse |
|---|---|---|---|
| `projects/jamaati/references/Record_2026-12-11-16-46-11.mp4` | `720×1600`, `54.50s` | `00.00s–06.50s`: `Select Dhikr` menu & `Alhamdulillah`; `06.50s–14.50s`: live `Alhamdulillah` Tap mode increments (`3`, `6`, etc.); `19.50s–28.50s`: `SubhanAllah` counting; `26.00s–34.50s` & `40.00s–48.00s`: `Swipe up to count` (`La ilaha illallah`, Green theme, `0 → 1` at `40.05s–42.80s`). *(Crop `720×1500` at `y=64` to remove Android bars.)* | **Day 03 (B)**, **Day 04 (B)**, **Day 06 (B)**, **Day 11 (B)** |
| `projects/jamaati/references/jamaati_play_store_512.png` | `512×512` PNG | Original Jamaati mosque-clock icon | All carousels, static cards, Reel end cards |
| `projects/jamaati/references/Screenshot_2026-12-06-08-07-00-90_45ab6a73dda2746d186b81d4c52a5f1a.jpg` | Static JPG | `Select Dhikr` / preset screen | **Day 04 (B)**, **Day 14 (A)**, **Day 16 (A)** |
| `projects/jamaati/references/Screenshot_2026-12-06-08-07-22-49_45ab6a73dda2746d186b81d4c52a5f1a.jpg` | Static JPG | `Green` theme (`Allahu Akbar`) | **Day 09 (A)** |
| `projects/jamaati/references/Screenshot_2026-12-06-08-08-20-10_45ab6a73dda2746d186b81d4c52a5f1a.jpg` | Static JPG | `Gold` theme (`Allahu Akbar`) | **Day 09 (A)** |
| `projects/jamaati/references/Screenshot_2026-12-06-08-08-03-63_45ab6a73dda2746d186b81d4c52a5f1a.jpg` | Static JPG | `History` screen (`Today's Total` & `Lifetime by Dhikr`) | **Day 07 (B)**, **Day 14 (A)** |
| `projects/jamaati/references/Screenshot_2026-12-06-08-41-44-99_45ab6a73dda2746d186b81d4c52a5f1a.jpg` | Static JPG | `Settings` screen (`Counter Mode` Tap/Swipe, `Feedback` Vibration/Sound, `Appearance` Theme) | **Day 05 (B)**, **Day 12 (A)**, **Day 16 (A)** |
| `projects/jamaati/references/Screenshot_2026-12-06-08-07-08-23...jpg`, `...12-82...jpg`, `...17-50...jpg`, `...08-23-35...jpg` | Static JPGs | Additional verified `Light` / `Dark` counter & settings views (inspect exact screen per slide during production) | **Day 05 (B)**, **Day 09 (A)**, **Day 16 (A)** |
| `projects/jamaati/references/Screenshot_2026-12-13-10-25-58-08_b5a5c5cb02ca09c784c5d88160e2ec24.jpg` | `1080×2400` JPG | Google Play Store listing *(shows `(Internal Beta)` label; crop `y=120..1820` + erase green recorder bubble if used)* | Optional Store still only if verified public listing is unavailable |
| `projects/jamaati/references/check audio.mp4` | `53.9s` MP4 | External pacing/framing reference (mosque/crowd/prayer mat with burned-in Rajab caption) | **Pacing reference only — never broadcast or reuse its footage/text** |
| `projects/jamaati/references/FLOW_CLIPS/*.mp4` | `720×1280`, `24 fps`, `4.03s` | 7 atmospheric clips (`Water_flowing_to_sand`, `Ocean_waves`, `Baker_kneading_dough`, `Lantern_hanging_in_mosque_courtyard`, `Flatbread_and_lamp`, `Sunlight_streaming_through_mosque`, `Fountain_water_ripples`) — **all have bottom-right Gemini sparkle watermark** | **Day 08 (A)** (`Sunlight` + `Fountain` after OpenCV sparkle removal) |

---

## 3. Existing Pre-Rendered Inventory (Awaiting Manual Review — None Marked Published)

| Existing Path | What It Contains | Reusable For | Action Before Posting |
|---|---|---|---|
| `outputs/post-launch/dec19-pm-fatimi-carousel/` | 5 PNG slides (`01-cover.png`–`05-source.png`) + `captions.txt` | **Day 03 (A)** (`dec20-a-fatimi-carousel`) | Verify 1080×1350 fit & Bukhari 5361 wording; refresh captions if needed |
| `outputs/post-launch/day-01/` | 16s Swipe Reel (`instagram_reel.mp4`), 12s WA cut, cover, QC | Reference / **Day 06 (B)** fallback | Needs 3 deliberate swipes if building fresh Day 06 (B) |
| `outputs/post-launch/day-02/` | `day-02_feed_post.png` (`4:5`) + `day-02_whatsapp_status.png` (`9:16`) | **Day 06 (A)** companion image if needed | Optional visual companion to Bengali text post |
| `outputs/post-launch/day-03/` | `v1` & `v2` 42.45s Tasbih-e-Fatimi Reel + `22.78s` WA cut + covers + QC | **Source archive** (only if owner swaps Day 03 B to story cut) | Day 03 (B) here prioritizes a `<15s` product-first tap demo |
| `outputs/post-launch/day-08/` | 14s *Alhamdulillah × 3* voice-only Reel + cover + QC (`32/35 PASS`) | **Day 05 (A)** (`dec22-a-alhamdulillah-3x`) | Reuse directly after human audio review & `reach-dec20` captions |
| `outputs/post-launch/dec20-evening-select-dhikr/` | `facebook-instagram-reel.mp4` (silent) & `facebook-instagram-reel-v2.mp4` (narrated) + `voiceover-bengali.wav` + `cover.jpg` | **Day 04 (B)** (`dec21-b-picker-one-tap`) | Inspect `v2` audio sync & 2s opening before reusing |

---

## 4. Priority Android Screen-Recording Requests (Only for Confirmed Gaps)

### Priority 1 (Covers Days 04 B, 06 B, 07 B, 14 B in One Take)
Record **one clean `9:16` Android screen capture** (silent notifications, `Green` or `Dark` theme, no floating recorder bubble):
1. Open **`Select Dhikr`** → pick **`Alhamdulillah`** → pause `1s`.
2. Perform **3 deliberate taps** (`1s` pause between taps so every count change holds clearly).
3. Open `Settings → Counter Mode → Swipe` → return to counter → pause `1s`.
4. Perform **3 deliberate upward swipes** (`1s` pause after each increment).
5. Tap top-right **`History`** icon → hold `3s` showing **`Today's Total`** and **`Lifetime by Dhikr`**.

### Priority 2 (Covers Days 09 B & 10 B)
- **Theme Switch Clip (`~8s`):** Counter (`Green`) → `Settings → Appearance → Theme → Gold` → return to counter → **1 visible tap/swipe**.
- **Undo Clip (`~7s`):** Counter on `5` → tap once to `6` → pause `1s` → tap **`Undo`** → hold on `5` for `2s`.

### Priority 3 (Covers Days 12 B & 13 B)
- **Sound/Vibration Clip (`~8s`, mic/internal audio on):** `Settings → Feedback` → toggle **Sound ON** → return to counter → **1 tap** capturing genuine app click if supported.
- **Onboarding Clip (`~8s`):** Android home screen tap on Jamaati icon → app opens on counter → **1 tap** incrementing count.

---

## 5. Optional Google Flow Atmospheric B-Roll Prompts (`9:16`, Zero UI / Zero Text)
*(Use ONLY for non-UI atmospheric scenes like Jumu'ah Day 08 A; never represent AI video as real app UI.)*
- **Already Available (`FLOW_CLIPS/`):** `Sunlight_streaming_through_mosqu…_af66c735.mp4` and `Fountain_water_ripples_in_courtyard_8ea493eb.mp4` — run OpenCV bottom-right watermark removal before use on **Day 08 (A)**.
- **Optional Backup Prompt (if re-generating Jumu'ah B-roll):**
  `Vertical 9:16 cinematic golden late-Asr sunlight streaming through carved stone mosque arches onto quiet limestone tiles, gentle swaying olive tree shadows, slow forward camera drift, forest-green shadows and warm gold highlights, no people, no faces, no text, no logos.`
