# Organic Reach & Measurement Plan (`reach-dec20`)

**Play Store Destination:** https://play.google.com/store/apps/details?id=in.pyapiras.jamaati  
**Campaign Identifier:** `jamaati_reach_dec20_2026`  
**Tracking Window:** 20 Dec 2026 – 3 Jan 2027 (`Asia/Kolkata`)

---

## 1. Organic Reach Mechanics (Facebook Page & Instagram)
- **Slot Pairing Strategy:**
  - **Slot A (`12:30 p.m.` / Fri `11:30 a.m.` IST):** Designed for **saves, shares, and replies** (no heavy download push). Saving a hadith/dua carousel or replying `"Tap"` vs `"Swipe"` signals relevance to Facebook and Instagram discovery feeds and expands non-follower reach.
  - **Slot B (`8:30 p.m.` IST):** Shows the real Android app solving a simple problem within the first **2 seconds**, converting warm non-followers and page followers into store visits.
- **Channel Adaptation Rules:**
  - **Facebook Page:** Supports direct clickable Google Play URLs in post captions, full-sentence conversational Bengali stories, and **selective manual founder reshares** (only on high-trust days such as Day 03, Day 06, Day 08, Day 13, and Day 15) with a brief 1-sentence personal introduction. Community group sharing is manual and strictly limited to groups where religious reminders or Android utility shares are permitted.
  - **Instagram:** Links inside captions are not clickable, so keep captions cleaner and direct install-ready viewers to the **verified campaign bio link** when live, or ask them to **search `Jamaati` on Google Play** (`Google Play-তে Jamaati লিখে খুঁজে নিন`).
- **Publishing Guardrail:** Every post is reviewed and published **manually** by the owner. Never enable auto-publishing.

---

## 2. Google Play Attribution & Link Construction
- **Facebook Install CTAs (Per-Post Encoded `referrer`):**
  Construct every Facebook install link using:
  - `utm_source=facebook`
  - `utm_medium=organic_social`
  - `utm_campaign=jamaati_reach_dec20_2026`
  - `utm_content=<dated_content_id>` (exact ID from `content_calendar.md`, e.g., `dec20-b-first-tap-demo`)

  **Template:**
  ```text
  https://play.google.com/store/apps/details?id=in.pyapiras.jamaati&referrer=utm_source%3Dfacebook%26utm_medium%3Dorganic_social%26utm_campaign%3Djamaati_reach_dec20_2026%26utm_content%3D<dated_content_id>
  ```
- **Instagram Verified Bio Link:**
  ```text
  https://play.google.com/store/apps/details?id=in.pyapiras.jamaati&referrer=utm_source%3Dinstagram%26utm_medium%3Dorganic_social%26utm_campaign%3Djamaati_reach_dec20_2026
  ```
- **Attribution Honesty Rule:**
  - Assign per-post attribution **only** when viewers actually receive a post-specific link (Facebook install posts).
  - Instagram's shared bio link identifies `instagram` source traffic in Play Console, not the individual Reel before the click.
  - Report views, link clicks, store visits, and Play Console acquisitions separately — **never** treat views as installs, and leave unavailable metrics blank (`—`) rather than estimating.

---

## 3. Cadenced Review & Hypothesis Testing
1. **3-Day Check (after Day 05 · Night of Tue 22 Dec 2026):**
   - Compare **Reels vs Reels** and **Static/Carousels vs Static/Carousels** over equal 24h windows.
   - Identify highest non-follower reach hook and highest share/save rate.
2. **7-Day Check (after Day 09 · Night of Sat 26 Dec 2026):**
   - Review `12:30 p.m.` vs `8:30 p.m. IST` against Meta Business Suite / Instagram Insights active-follower hours.
   - Propose **one concrete creative or timing adjustment** for Days 10–14 (e.g., shifting Slot B to `9:00 p.m.` or opening all demos on `Swipe` if `Swipe` outperforms `Tap`).
3. **End-of-December Decision (Night of Thu 31 Dec 2026):**
   - Pick the top-performing December demo hook and creative angle to recut for **Reserve Day 16 (`jan02-b-december-winner-recut`)**.

---

## 4. Reusable 24h / 72h Results Log

| Content ID | Platform (`FB`/`IG`) | Format | Hook | Published Time (IST) | Window (`24h`/`72h`) | Reach | Non-Follower Reach | Views / Plays | Avg Watch Time | Shares | Saves | Comments | Profile Actions | Store Visits / Acquisitions *(if observed)* | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `dec20-a-fatimi-carousel` | FB | Carousel | `৩৩–৩৩–৩৪ কেন?` | | 24h | | — | — | — | | | | | | |
| `dec20-a-fatimi-carousel` | IG | Carousel | `৩৩–৩৩–৩৪ কেন?` | | 24h | | | — | — | | | | | | |
| `dec20-b-first-tap-demo` | FB | Reel | `Tap once. Count +1.` | | 24h | | — | | | | | | | | |
| `dec20-b-first-tap-demo` | IG | Reel | `Tap once. Count +1.` | | 24h | | | | | | | | | | |
| `dec21-a-tap-vs-swipe-poll` | FB | Static | `Tap নাকি Swipe — কোনটা সহজ?` | | 24h | | — | — | — | | | | | | |
| `dec21-a-tap-vs-swipe-poll` | IG | Static | `Tap নাকি Swipe — কোনটা সহজ?` | | 24h | | | — | — | | | | | | |
| `<add subsequent rows>` | | | | | | | | | | | | | | | |
