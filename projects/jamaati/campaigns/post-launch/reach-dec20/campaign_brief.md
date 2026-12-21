# Campaign Brief — Jamaati Post-Launch Reach (`reach-dec20`)

**Project:** Jamaati (`in.pyapiras.jamaati`) — Pyapiras Technology  
**Play Store URL:** https://play.google.com/store/apps/details?id=in.pyapiras.jamaati  
**Campaign Slug:** `jamaati_reach_dec20_2026`  
**Window:** **Sun 20 Dec – Thu 31 Dec 2026** (12 Main Days · 24 Creatives) + **Fri 1 Jan – Sun 3 Jan 2027** (3 Reserve Days · 6 Creatives)

---

## 1. Audience & Product Positioning
- **Primary Audience:** Bengali-speaking Android users (West Bengal, India and global Bengali diaspora) who want a calm, ad-light, distraction-free way to keep track of daily dhikr and share trustworthy Islamic reminders with family and friends.
- **Verified Product Truth (`v1.0.0`):**
  - Digital **Tasbih Counter** with circular progress ring, live **Today** and **Lifetime** counters, **Undo**, and **Reset**.
  - **Counter Modes:** `Tap to count` and `Swipe up to count` (`Settings → Counter Mode`).
  - **Select Dhikr Presets:** `SubhanAllah`, `Alhamdulillah`, `Allahu Akbar`, `La ilaha illallah`, `Astaghfirullah`, `SubhanAllahi wa bihamdihi`.
  - **History Screen:** `Today's Total` (*All dhikr combined*) and `Lifetime by Dhikr` breakdown.
  - **Feedback & Themes:** `Vibration` and `Sound` toggles; `Light`, `Dark`, `Green` (`#07291F`), and `Gold` themes.
- **Unverified / Do Not Claim:** Prayer Times, Mosque Clock sync, cloud backup, user accounts, a built-in Durood preset, or a default `34` target in-app (`Allahu Akbar` defaults to `33` in the inspected build; teach `33–33–34` only in sourced editorial context).

---

## 2. Two-Slot Daily Messaging Architecture
1. **Slot A (`12:30 p.m. IST`, or `11:30 a.m. IST` on Fri 25 Dec) — Earn Reach, Saves, Shares, or Replies:**
   - Lead with relatable Bengali Islamic content: verified hadith/ayah reflections, gentle dhikr reminders, or honest community questions (`Tap vs Swipe?`, `One improvement you want?`).
   - Keep app mentions subtle or absent when pure community value drives stronger sharing.
2. **Slot B (`8:30 p.m. IST`) — Show Real Android Utility:**
   - Open on the real counter or key gesture within **2 seconds**.
   - Show an uninterrupted `starting count → actual tap/swipe/action → updated count` flow and hold the updated screen cleanly.

---

## 3. Visual, Device Display & Language Direction
- **Palette:** Deep Forest Green `#07291F` (radial `#0E3F31` / `#0B3529`), Warm Ivory `#FFF1D9`, Muted Gold `#D8AB58`.
- **Brand Mark:** Original Jamaati mosque-clock logo (`projects/jamaati/references/jamaati_play_store_512.png`).
- **Safe Zones (`1080×1920` Vertical):** Keep text, UI callouts, and key counter controls clear of `top >= 220px`, `right >= 170px`, and `bottom >= 360px` (`studio/config/production/safe_zones.json` + `PROJECT_PROFILE.md`).
- **Device Display Rules:**
  - Preserve original app numerals, Arabic script, controls, and aspect ratio inside a clean vertical viewport (`720×1500` crop removing Android status/navigation bars).
  - Never redraw UI numbers or simulate taps with fake frames.
  - Keep callout pills outside the active counter ring and tap zone.
- **Language Policy:**
  - **Reels:** Concise **English** designed on-screen overlays (per `MASTER_SOCIAL_VIDEO_STUDIO_PROMPT.md`) + conversational West Bengal **Bengali** voiceover + separate Bengali captions.
  - **Static Feed Cards & Carousels (`1080×1350` `4:5`) & Bengali Text Posts:** Approved Bengali-first poster style (`Kalpurush` / `Nirmala UI`) or concise English cards where noted in the individual brief.

---

## 4. Audio Direction
- **Voiceover:** Warm, conversational West Bengal Bengali read (ElevenLabs `eleven_v3` or reviewed human recording). Verify pronunciation of *“জিকির”*, *“তসবিহ”*, *“জামাতি”*, and *“গুগল প্লে”*.
- **Dhikr Recitation (`Alhamdulillah × 3`):** Voice-only mix, exact copy: `“আলহামদুলিল্লাহ। আলহামদুলিল্লাহ। আলহামদুলিল্লাহ।”` with natural breathing pauses.
- **App Demos:** Either restrained owned/cleared ambient pad (`<= -28 dB` under voice) or genuine captured tap/click audio when cleanly recorded.

---

## 5. CTA & Channel Roles
- **Single Primary CTA per Creative:** Pick **one** of `Save`, `Share`, `Comment`, or `Install`.
- **Facebook Page (Primary Reach + Attributed Install Channel):** Hosts full Reels, `4:5` carousels, and Bengali text posts; carries tracked Google Play URL with encoded `referrer` on install creatives.
- **Founder Profile:** Selective manual reshares of high-value Facebook Page posts with a sincere one-sentence personal note.
- **Instagram Profile (Primary Discovery + Save/Share Channel):** Hosts tailored Reels and `4:5` carousels; points install CTAs to the verified campaign bio link (`utm_source=instagram`) when live, or `"Search Jamaati on Google Play"` as fallback.
- **WhatsApp Status (Optional Manual Amplification):** Reuses short `<30s` Reel cuts or `9:16` companion stills for organic family sharing.
