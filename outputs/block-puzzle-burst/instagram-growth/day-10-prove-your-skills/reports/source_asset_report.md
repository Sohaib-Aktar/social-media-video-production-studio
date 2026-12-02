# Source Asset Report — BPB_GROWTH_DAY_10

**Project:** Block Puzzle Burst (`block-puzzle-burst`)  
**Studio:** Pyapiras Games  
**Campaign:** Instagram Growth Campaign — 30-Day Daily Reel Campaign (Day 10 First Milestone)  
**Content ID:** `BPB_GROWTH_DAY_10`  
**Concept:** Think You're Good at Block Puzzles?

---

## 1. Inspected & Selected Video Sources

| Source Role | Source File | Selection / Timestamp Range | Processing / Crop Lineage |
|---|---|---|---|
| **Generated Opening Hook (Phone Pickup)** | `my-video/public/lifestyle_commute_cfr30.mp4` | `7.53s - 8.13s` (`0.60s`) | Optical flow slow-down (`setpts=1.5*PTS`, `minterpolate` 30fps -> `0.833s` / `25 frames`), cropped `945x1680:30:0` to remove watermark edge, scaled `1080x1920` -> `bpb_day10/day10_gen_focus.mp4` |
| **Generated Official Splash Reveal** | `my-video/public/lifestyle_splash_cfr30.mp4` | `0.25s - 2.45s` (`2.20s`, `66 frames`) | Cropped `945x1680:30:0` to remove corner watermark, scaled `1080x1920` -> `bpb_day10/day10_gen_splash.mp4` (official Block Puzzle Burst logo centered at `(646, 1196)`) |
| **Authentic Raw Gameplay Cascade** | `source_assets/block-puzzle-burst/gameplay/recording_1.mp4` (`VID_2B4C0018_DUP1`) | `64.53s - 89.23s` (`24.70s`, `741 frames` @ `30.0 fps`) | Continuous 1.0x CFR30 extraction (`fps=30`, `-crf 16`, `-an`) -> `bpb_day10/gameplay_day10_cfr30.mp4`. No UI alteration, no simulated blocks, no speed distortion. |

### Rejected Source Clips
- `BlockPuzzleBurst_Original.mp4`: rejected due to third-party watermarks (`moj` + Gemini sparkle), simulated interface, incorrect icon, and banned claims (`No Ads`, `Link in Bio`).
- `Raw_input_files/Sana/*`: rejected due to character isolation (`block-puzzle-burst` only) and Veo watermark.
- `lifestyle_commute_cfr30.mp4` (`8.20s - 10.00s`): rejected due to blank white screen.

---

## 2. Branding Assets Used
- `source_assets/block-puzzle-burst/logos/icon_block_game.png` (official game icon)
- `source_assets/block-puzzle-burst/logos/pyapiras_games_icon.png` (official studio emblem)

---

## 3. Licensed Studio Audio Assets
- **BGM:** `source_assets/block-puzzle-burst/music/bgm_growth_day10_milestone.wav` (`AUDIO_BPB_GROWTH_D10`, `27.0s`, `48 kHz` stereo PCM, `126 BPM` 6-phase milestone composition, `VERIFIED_COMMERCIAL_USE` / `STUDIO_ORIGINAL`).
- **SFX:**
  - `sfx_ui_pop.wav` (`AUDIO_D1400206`)
  - `sfx_block_place.wav` (`AUDIO_92744730`)
  - `sfx_line_clear.wav` (`AUDIO_1C511C81`)
  - `sfx_combo_burst.wav` (`AUDIO_EDA98CD9`)

All 6 media provenance references and all 5 audio documentary licensing records verified (`cleared=5`, `review_required=0`, `blocked=0`). Original source files remain untouched.
