# Source Asset Report — BPB_GROWTH_DAY_09

- **Content ID:** `BPB_GROWTH_DAY_09`
- **Project:** Block Puzzle Burst (`Pyapiras Games`)
- **Campaign:** Instagram Growth Campaign (`instagram-growth`)
- **Composition:** `my-video/src/BpbGrowthDay09Reel.tsx` (`id="BpbGrowthDay09Reel"`)
- **Provenance Result (`ContentAndComplianceQC`):** `cleared=5, review_required=0, blocked=0` (`5/5` media references verified intact)

## 1. Selected Generated Lifestyle & Portal Assets (`0.00s – 10.87s`)

| Staging File (`my-video/public/bpb_day09/`) | Source Lineage | Source Slice & Processing | Reel Usage | Rationale & Rejected Sections |
|---|---|---|---|---|
| `day09_gen_office.mp4` (`1080×1920`, `96 frames @ 30fps`, `3.20s`) | `my-video/public/lifestyle_commute_cfr30.mp4` (from `Raw_input_files/Corporate_employee_escaping_on_s…_ba00c730_1080p.mp4`) | `t = 0.00s – 3.20s`, cropped (`crop=945:1680:30:0,scale=1080:1920`) | `0.00s – 3.00s` (office wrap-up breather) | Shows same protagonist finishing laptop work & exhaling for a break; bottom crop removes Gemini sparkle cleanly. |
| `day09_gen_commute.mp4` (`1080×1920`, `122 frames @ 30fps`, `4.07s`) | `my-video/public/lifestyle_commute_cfr30.mp4` | `t = 3.55s – 7.60s`, cropped (`crop=864:1536:0:80,scale=1080:1920`) | `3.00s – 7.00s` (evening commute break) | Left/top crop eliminates 100% of far-right metro wall sign AND bottom-right Gemini sparkle while keeping natural pocket reach at `6.8s`. |
| `day09_gen_phone.mp4` (`1080×1920`, `36 frames @ 30fps`, `1.20s`) | `my-video/public/lifestyle_commute_cfr30.mp4` | `t = 7.53s – 8.13s`, interpolated (`minterpolate` 30fps) & cropped (`945:1680:30:0`) | `7.00s – 8.20s` (phone pickup & focus) | Rear camera view only (zero fake game UI or blank white screen); **rejected** `8.20s–10.00s` (blank white screen). |
| `day09_gen_splash.mp4` (`1080×1920`, `80 frames @ 30fps`, `2.67s`) | `my-video/public/lifestyle_splash_cfr30.mp4` | `t = 0.00s – 2.67s`, cropped (`crop=945:1680:30:0,scale=1080:1920`) | `8.20s – 10.87s` (splash reveal + zoom portal `x=646, y=1196`) | Same smiling protagonist reveals official dark Block Puzzle Burst splash emblem; smoothly zooms into real gameplay. |

- **Rejected Assets:** `Raw_input_files/Sana/*` (creator mismatch + Veo watermark), `BlockPuzzleBurst_Original.mp4` (watermarks + simulated UI), and `scene_01_office.jpg`–`scene_04_phone_unlock.jpg` (different sweater actor — excluded to maintain single-character continuity).

## 2. Selected Authentic Raw Gameplay Footage (`10.47s – 23.00s`)

| Catalog ID | Source Raw File | Source Slice & Processing | Reel Usage | Rationale |
|---|---|---|---|---|
| `VID_2B4C0018_DUP1` | `source_assets/block-puzzle-burst/gameplay/recording_1.mp4` (`720×1600`) | Continuous uncut `t = 83.33s – 96.33s` (`391 frames @ 30fps`, staged as `gameplay_day09_cfr30.mp4`); unused in Days 1–8 | `11.00s – 18.00s` (`src 83.80–90.80s`) & `18.00s – 23.00s` (`src 90.80–95.80s` CTA underlay) | Relaxed mid-game flow (`SCORE 1,040 -> 1,120 -> 1,200`) with fresh 3-piece tray (`11.03s`) and two clean `"COOL MOVE!"` row clears (`13.60s`, `17.97s`). |

## 3. Audio, Music & Official Brand Assets

| Asset ID | Source File | Role | License Status |
|---|---|---|---|
| `AUDIO_BPB_GROWTH_D09` | `source_assets/block-puzzle-burst/music/bgm_growth_day09_favbreak.wav` (`23.0s`, `48 kHz` stereo, `114 BPM`) | Warm lifestyle-to-playful 5-phase BGM (`generate_bpb_day09_assets.py`) | `VERIFIED_COMMERCIAL_USE` / `STUDIO_ORIGINAL` |
| `AUDIO_D1400206` | `source_assets/block-puzzle-burst/sound-effects/sfx_ui_pop.wav` | Scene transitions, phone reveal, tray refill | `STUDIO_ORIGINAL` |
| `AUDIO_92744730` | `source_assets/block-puzzle-burst/sound-effects/sfx_block_place.wav` | Placements (`13.50s`, `15.73s`, `17.87s`) | `STUDIO_ORIGINAL` |
| `AUDIO_1C511C81` | `source_assets/block-puzzle-burst/sound-effects/sfx_line_clear.wav` | Row Clears (`13.60s` `1,120` & `17.97s` `1,200`) | `STUDIO_ORIGINAL` |
| `AUDIO_EDA98CD9` | `source_assets/block-puzzle-burst/sound-effects/sfx_combo_burst.wav` | `"COOL MOVE!"` accents (`13.73s`, `18.07s`) | `STUDIO_ORIGINAL` |
| `IMG_166FC7E0_DUP1` / `IMG_BA0A1ECA_DUP1` | `source_assets/block-puzzle-burst/logos/icon_block_game.png`, `pyapiras_games_icon.png` | Official app & studio logo lockup (Scene 5 CTA card) | Official studio branding |
