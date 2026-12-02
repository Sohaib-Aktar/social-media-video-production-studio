# Source Asset Report — BPB_GROWTH_DAY_06

- **Content ID:** `BPB_GROWTH_DAY_06`
- **Project:** Block Puzzle Burst (`Pyapiras Games`)
- **Campaign:** Instagram Growth Campaign (`instagram-growth`)
- **Composition:** `my-video/src/BpbGrowthDay06Reel.tsx` (`id="BpbGrowthDay06Reel"`)
- **Provenance Result (`ContentAndComplianceQC`):** `cleared=5, review_required=0, blocked=0` (`5/5` media references verified intact)

## 1. Selected Generated Video Assets (Combined in Scene 1: `0.00s – 3.00s`)

| Staging File (`my-video/public/bpb_day06/`) | Source Lineage | Source Slice & Processing | Reel Usage | Rationale & Rejected Sections |
|---|---|---|---|---|
| `day06_gen_focus.mp4` (`1080×1920`, `25 frames @ 30fps`, `0.833s`) | `my-video/public/lifestyle_commute_cfr30.mp4` (derived from `Raw_input_files/Corporate_employee_escaping_on_s…_ba00c730_1080p.mp4`) | `t = 7.53s – 8.13s`, interpolated (`minterpolate` 30fps) & cropped (`crop=945:1680:30:0,scale=1080:1920`) | `0.00s – 0.83s` (opening hook) | Shows same commuter raising & focusing on phone cleanly with rear camera only; crop removes bottom-right Gemini sparkle; **rejected** `4.0–7.45s` (metro sign text) & `8.20–10.00s` (blank white phone screen). |
| `day06_gen_splash.mp4` (`1080×1920`, `66 frames @ 30fps`, `2.20s`) | `my-video/public/lifestyle_splash_cfr30.mp4` | `t = 0.25s – 2.45s`, cropped (`crop=945:1680:30:0,scale=1080:1920`) | `0.83s – 3.00s` (splash reveal + camera zoom portal `x=646, y=1196`) | Same actor reveals authentic dark Block Puzzle Burst splash emblem; crop removes bottom-right Gemini sparkle cleanly; zooms & cross-dissolves (`2.53s – 3.00s`) into real gameplay. |

- **Other Generated Clips Reviewed & Rejected:** `Raw_input_files/Sana/*` rejected for brand/creator mismatch and Veo watermark; `scene_01_office.jpg` / `scene_03_home_sofa.jpg` skipped in favor of continuous motion generated metro clips fitting the high-urgency `"ONE MOVE..."` hook.

## 2. Selected Authentic Raw Gameplay Footage (Scenes 2–5: `3.00s – 23.00s`)

| Catalog ID | Source Raw File | Source Slice & Processing | Reel Usage | Rationale |
|---|---|---|---|---|
| `VID_157CA54E_DUP1` | `source_assets/block-puzzle-burst/gameplay/recording_2.mp4` (`720×1600`) | `t = 41.60s – 58.00s` (`493 frames @ 30fps` CFR30, staged as `gameplay_day06_cfr30.mp4`, `max_red_hud=0`); frame 120 extracted as `critical_board_45_60s.png` (`t = 45.60s`) | `3.00s – 7.00s` (`t=41.60–45.60s` setup), `7.00s – 11.00s` (`t=45.60s` pause), `11.00s – 18.00s` (`t=45.60–52.60s` payoff), `18.00s – 23.00s` (`t=52.60–57.60s` CTA underlay) | Clean HUD (zero `63.8s+` incoming call banner), unused in Days 1–5, authentic lone-piece clutch clear chain (`SCORE 1,040 -> 1,120 -> 1,280`). |

- **Other Raw Footage Reviewed & Rejected:** `recording_1.mp4` `t = 164s+` rejected (Game Over & slot ad); `recording_2.mp4` `t = 63.8s–198s` rejected due to persistent top `"Maa"` call overlay; `recording_3.mp4` reserved/better suited for early-board airplane mode demo.

## 3. Audio, Music & Official Brand Assets

| Asset ID | Source File | Role | License Status |
|---|---|---|---|
| `AUDIO_BPB_GROWTH_D06` | `source_assets/block-puzzle-burst/music/bgm_growth_day06_onemove.wav` (`23.0s`, `48 kHz` stereo) | 5-phase suspense-to-payoff BGM (`generate_bpb_day06_assets.py`) | `VERIFIED_COMMERCIAL_USE` / `STUDIO_ORIGINAL` |
| `AUDIO_D1400206` | `source_assets/block-puzzle-burst/sound-effects/sfx_ui_pop.wav` | Hook / transition / piece pickup accents | `STUDIO_ORIGINAL` |
| `AUDIO_92744730` | `source_assets/block-puzzle-burst/sound-effects/sfx_block_place.wav` | Piece drop impacts (`4.63s`, `5.97s`, `12.83s`, `14.73s`, `16.97s`) | `STUDIO_ORIGINAL` |
| `AUDIO_1C511C81` | `source_assets/block-puzzle-burst/sound-effects/sfx_line_clear.wav` | Column 2 clear (`12.90s`) & Column 5 clear (`14.80s`) | `STUDIO_ORIGINAL` |
| `AUDIO_EDA98CD9` | `source_assets/block-puzzle-burst/sound-effects/sfx_combo_burst.wav` | `"COOL MOVE!"` (`13.03s`) & `"COMBO x3! ON FIRE"` (`14.93s`) | `STUDIO_ORIGINAL` |
| `IMG_166FC7E0_DUP1` / `IMG_BA0A1ECA_DUP1` | `source_assets/block-puzzle-burst/logos/icon_block_game.png`, `pyapiras_games_icon.png` | Official app & studio logo lockup (Scene 5 CTA card) | Official studio branding |
