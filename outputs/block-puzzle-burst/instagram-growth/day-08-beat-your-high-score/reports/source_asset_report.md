# Source Asset Report — BPB_GROWTH_DAY_08

- **Content ID:** `BPB_GROWTH_DAY_08`
- **Project:** Block Puzzle Burst (`Pyapiras Games`)
- **Campaign:** Instagram Growth Campaign (`instagram-growth`)
- **Composition:** `my-video/src/BpbGrowthDay08Reel.tsx` (`id="BpbGrowthDay08Reel"`)
- **Provenance Result (`ContentAndComplianceQC`):** `cleared=5, review_required=0, blocked=0` (`5/5` media references verified intact)

## 1. Selected Generated Video Assets (Scene 1 Hook & Portal: `0.00s – 3.00s`)

| Staging File (`my-video/public/bpb_day08/`) | Source Lineage | Source Slice & Processing | Reel Usage | Rationale & Rejected Sections |
|---|---|---|---|---|
| `day08_gen_focus.mp4` (`1080×1920`, `25 frames @ 30fps`, `0.833s`) | `my-video/public/lifestyle_commute_cfr30.mp4` (derived from `Raw_input_files/Corporate_employee_escaping_on_s…_ba00c730_1080p.mp4`) | `t = 7.53s – 8.13s`, interpolated (`setpts=1.5*PTS,minterpolate` 30fps) & cropped (`crop=945:1680:30:0,scale=1080:1920`) | `0.00s – 0.83s` (opening hook) | Energetic phone-lift focus with rear camera only (no fake gameplay); bottom crop eliminates the Gemini sparkle cleanly; **rejected** `4.0–7.45s` (metro signage) & `8.20–10.00s` (blank white screen). |
| `day08_gen_splash.mp4` (`1080×1920`, `66 frames @ 30fps`, `2.20s`) | `my-video/public/lifestyle_splash_cfr30.mp4` | `t = 0.25s – 2.45s`, cropped (`crop=945:1680:30:0,scale=1080:1920`) | `0.83s – 3.00s` (splash reveal + zoom portal `x=646, y=1196`) | Consistent protagonist reveals official dark Block Puzzle Burst splash emblem; bottom crop eliminates Gemini sparkle; zooms & cross-dissolves (`2.53s – 3.00s`) into raw gameplay. |

- **Other Generated Assets Visually Reviewed & Rejected:** `generated_outputs/videos/BlockPuzzleBurst_Original.mp4` (rejected for `"moj"` + Gemini watermarks, simulated non-authentic gameplay, wrong green icon, false `"No Ads"` claim, `"Link in Bio"`), and `Raw_input_files/Sana/*` (creator mismatch + Veo watermark).

## 2. Selected Authentic Raw Gameplay Footage (`2.53s – 23.00s`)

| Catalog ID | Source Raw File | Source Slice & Processing | Reel Usage | Rationale |
|---|---|---|---|---|
| `VID_2B4C0018_DUP1` | `source_assets/block-puzzle-burst/gameplay/recording_1.mp4` (`720×1600`) | Continuous uncut `t = 140.53s – 161.13s` (`20.63s`, `619 frames @ 30fps` CFR30, staged as `gameplay_day08_cfr30.mp4`); stops cleanly `3s` before `164s` Game Over and `7s` before the `168s` ad | `3.0–7.0s` (`src 141–145s`, `1,760->1,920`), `7.0–12.0s` (`src 145–150s`), `12.0–18.0s` (`src 150–156s`, `1,920->2,000`), `18.0–23.0s` (`src 156–161s` CTA underlay) | Highest live score push across all clean raw recordings (`SCORE 1,760 -> 1,920 -> 2,000`), clear `BEST: 18,090` header, zero call banners or third-party ads. |

## 3. Audio, Music & Official Brand Assets

| Asset ID | Source File | Role | License Status |
|---|---|---|---|
| `AUDIO_BPB_GROWTH_D08` | `source_assets/block-puzzle-burst/music/bgm_growth_day08_highscore.wav` (`23.0s`, `48 kHz` stereo, `124 BPM`) | 5-phase motivational score (`generate_bpb_day08_assets.py`) | `VERIFIED_COMMERCIAL_USE` / `STUDIO_ORIGINAL` |
| `AUDIO_D1400206` | `source_assets/block-puzzle-burst/sound-effects/sfx_ui_pop.wav` | Opening hook, scene transitions, tray refills | `STUDIO_ORIGINAL` |
| `AUDIO_92744730` | `source_assets/block-puzzle-burst/sound-effects/sfx_block_place.wav` | Block placements (`4.83s`, `5.83s`, `8.20s`, `9.63s`, `13.40s`, `15.43s`, `16.53s`, `17.53s`) | `STUDIO_ORIGINAL` |
| `AUDIO_1C511C81` | `source_assets/block-puzzle-burst/sound-effects/sfx_line_clear.wav` | Clear #1 (`4.90s`, `1,920`) & Column Clear (`15.50s`, `2,000`) | `STUDIO_ORIGINAL` |
| `AUDIO_EDA98CD9` | `source_assets/block-puzzle-burst/sound-effects/sfx_combo_burst.wav` | `"COMBO x3! ON FIRE"` (`5.00s`) & `"COOL MOVE!"` (`15.63s`) | `STUDIO_ORIGINAL` |
| `IMG_166FC7E0_DUP1` / `IMG_BA0A1ECA_DUP1` | `source_assets/block-puzzle-burst/logos/icon_block_game.png`, `pyapiras_games_icon.png` | Official app & studio logo lockup (Scene 5 CTA card) | Official studio branding |
