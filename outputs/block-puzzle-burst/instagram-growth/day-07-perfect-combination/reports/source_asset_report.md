# Source Asset Report — BPB_GROWTH_DAY_07

- **Content ID:** `BPB_GROWTH_DAY_07`
- **Project:** Block Puzzle Burst (`Pyapiras Games`)
- **Campaign:** Instagram Growth Campaign (`instagram-growth`)
- **Composition:** `my-video/src/BpbGrowthDay07Reel.tsx` (`id="BpbGrowthDay07Reel"`)
- **Provenance Result (`ContentAndComplianceQC`):** `cleared=5, review_required=0, blocked=0` (`5/5` media references verified intact)

## 1. Selected Generated Video Assets (Combined in Scene 1: `0.00s – 3.00s`)

| Staging File (`my-video/public/bpb_day07/`) | Source Lineage | Source Slice & Processing | Reel Usage | Rationale & Rejected Sections |
|---|---|---|---|---|
| `day07_gen_satisfaction.mp4` (`1080×1920`, `33 frames @ 30fps`, `1.10s`) | `my-video/public/lifestyle_commute_cfr30.mp4` (derived from `Raw_input_files/Corporate_employee_escaping_on_s…_ba00c730_1080p.mp4`) | `t = 2.75s – 3.35s`, interpolated (`setpts=2.0*PTS,minterpolate` 30fps) & cropped (`crop=945:1680:30:0,scale=1080:1920`) | `0.00s – 1.07s` (opening hook) | Shows protagonist leaning back with a genuine relaxed smile; crop eliminates the bottom-right Gemini sparkle cleanly; **rejected** `4.0–7.45s` (metro wall signage) & `8.20–10.00s` (blank white screen). |
| `day07_gen_splash.mp4` (`1080×1920`, `59 frames @ 30fps`, `1.97s`) | `my-video/public/lifestyle_splash_cfr30.mp4` | `t = 0.65s – 2.60s`, cropped (`crop=945:1680:30:0,scale=1080:1920`) | `1.07s – 3.00s` (splash reveal + zoom portal `x=646, y=1196`) | Same actor reveals authentic dark Block Puzzle Burst splash emblem; crop eliminates bottom-right Gemini sparkle; zooms & cross-dissolves (`2.53s – 3.00s`) into genuine gameplay. |

- **Other Generated Assets Visually Reviewed & Rejected:**
  - `generated_outputs/videos/BlockPuzzleBurst_Original.mp4`: Rejected (contains `"moj"` + Gemini watermarks, simulated non-authentic UI, wrong green jigsaw icon, unverified `"No Ads"` claim, and burned-in `"Link in Bio"`).
  - `Raw_input_files/Sana/*`: Rejected (unrelated creator persona + Veo watermark).

## 2. Selected Authentic Raw Gameplay Footage (`2.53s – 23.00s`)

| Catalog ID | Source Raw File | Source Slice & Processing | Reel Usage | Rationale |
|---|---|---|---|---|
| `VID_157CA54E_DUP1` | `source_assets/block-puzzle-burst/gameplay/recording_2.mp4` (`720×1600`) | Continuous uncut `t = 23.63s – 44.23s` (`20.60s`, `618 frames @ 30fps` CFR30, staged as `gameplay_day07_cfr30.mp4`, `max_red_hud=0`); used continuously across `gp_f = 0..614` (`src 23.63s – 44.10s`) | `3.0–7.0s` setup (`src 24.10–28.10s`), `7.0–12.0s` combo chain (`src 28.10–33.10s`), `12.0–18.0s` payoff (`src 33.10–39.10s`), `18.0–23.0s` CTA underlay (`src 39.10–44.10s`) | Zero incoming call overlay (`< 63.8s`); contains a real 3-bar combination tray (`Purple 1×4` -> `Cyan 1×2` -> `Purple 1×3`) clearing 3 consecutive lines (`SCORE 480 -> 960`, `COMBO x4! ON FIRE`) followed by Row Clear #4 (`SCORE 1,040`). |

- **Other Raw Footage Reviewed:** `recording_1.mp4` (`t = 83.5s–93.5s`, `164s+` Game Over), `recording_2.mp4` (`t = 63.8s+` WhatsApp `"Maa"` call banner rejected), and `recording_3.mp4` (reserved for airplane mode workflow).

## 3. Audio, Music & Official Brand Assets

| Asset ID | Source File | Role | License Status |
|---|---|---|---|
| `AUDIO_BPB_GROWTH_D07` | `source_assets/block-puzzle-burst/music/bgm_growth_day07_perfectcombo.wav` (`23.0s`, `48 kHz` stereo) | 5-phase curiosity-to-payoff BGM (`generate_bpb_day07_assets.py`) | `VERIFIED_COMMERCIAL_USE` / `STUDIO_ORIGINAL` |
| `AUDIO_D1400206` | `source_assets/block-puzzle-burst/sound-effects/sfx_ui_pop.wav` | Opening hook, tray spawn, & piece pickups | `STUDIO_ORIGINAL` |
| `AUDIO_92744730` | `source_assets/block-puzzle-burst/sound-effects/sfx_block_place.wav` | Block placements (`6.43s`, `8.63s`, `11.03s`, `12.20s`, `14.83s`, `15.83s`) | `STUDIO_ORIGINAL` |
| `AUDIO_1C511C81` | `source_assets/block-puzzle-burst/sound-effects/sfx_line_clear.wav` | Row clears (`3.80s`, `8.70s`, `11.10s`, `12.27s`, `15.90s`) | `STUDIO_ORIGINAL` |
| `AUDIO_EDA98CD9` | `source_assets/block-puzzle-burst/sound-effects/sfx_combo_burst.wav` | `Combo x2` (`8.83s`), `COMBO x3` (`11.23s`), `COMBO x4` (`12.37s`), `COOL MOVE` (`16.03s`) | `STUDIO_ORIGINAL` |
| `IMG_166FC7E0_DUP1` / `IMG_BA0A1ECA_DUP1` | `source_assets/block-puzzle-burst/logos/icon_block_game.png`, `pyapiras_games_icon.png` | Official app & studio logo lockup (Scene 5 CTA card) | Official studio branding |
