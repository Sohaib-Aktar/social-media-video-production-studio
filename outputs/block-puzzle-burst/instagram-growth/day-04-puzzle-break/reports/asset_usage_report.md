# Asset Usage & Provenance Report — BPB_GROWTH_DAY_04

- **Content ID:** `BPB_GROWTH_DAY_04`
- **Project:** Block Puzzle Burst (`Pyapiras Games`)
- **Composition:** `my-video/src/BpbGrowthDay04Reel.tsx` (`id="BpbGrowthDay04Reel"`)
- **Compliance Summary (`ContentAndComplianceQC`):** `cleared=5, review_required=0, blocked=0` (`5/5` media references intact)

## 1. Visual Source Assets

| Catalog ID | Source File | Usage Window (Reel) | Source Slice / Processing | Staging Path (`my-video/public/bpb_day04/`) |
|---|---|---|---|---|
| `IMG_0F938759` | `source_assets/block-puzzle-burst/lifestyle-footage/scene_01_office.jpg` | `0.00s – 4.00s` | Office desk scene still, gentle motion | `day04_01_office.png` |
| `IMG_7011BF83` | `source_assets/block-puzzle-burst/lifestyle-footage/scene_03_home_sofa.jpg` | `4.00s – 8.00s` | Evening sofa scene still matching actor | `day04_02_sofa.png` |
| `IMG_B2DB0D90` | `source_assets/block-puzzle-burst/lifestyle-footage/scene_04_phone_unlock.jpg` | `8.00s – 10.33s` | Cozy smartphone pickup/unlock bridge | `day04_03_phone.png` |
| `VID_2B4C0018_DUP1` | `source_assets/block-puzzle-burst/gameplay/recording_1.mp4` | `10.00s – 26.00s` | Authentic uncut CFR30 slice `t = 135.50s – 151.50s` (extracted `135.50s – 152.00s`, `495 frames @ 30fps`) | `gameplay_day04_cfr30.mp4` |
| `IMG_166FC7E0_DUP1` / `IMG_BA0A1ECA_DUP1` | App icon / Pyapiras Games brand lockup assets | End card (`22.5s – 26.0s`) | Warm branded CTA lockup | Bundled in Remotion assets |

## 2. Audio & SFX Assets

> Note: Raw audio track of `recording_1.mp4` (`135s – 152s`) measures silent (`peak = 0.000`). Authentic `STUDIO_ORIGINAL` Block Puzzle Burst SFX were synchronized to verified frame-level block placement (`13.6–13.9s`, `15.7–16.0s`, `20.2s`) and line-clear events (`14.60s`, `17.50s`), layered under custom-synthesized BGM.

| Catalog ID | File Path | Role | Notes |
|---|---|---|---|
| `AUDIO_BPB_GROWTH_D04` | `source_assets/block-puzzle-burst/music/bgm_growth_day04_puzzlebreak.wav` | Background music | Synthesized via `scripts/generate_bpb_day04_assets.py` (`26.0s`, `48 kHz` stereo) |
| `AUDIO_D1400206` | `sfx_ui_pop.wav` (`my-video/public/bpb_day04/`) | UI / hook accent | Official `STUDIO_ORIGINAL` SFX |
| `AUDIO_92744730` | `sfx_block_place.wav` (`my-video/public/bpb_day04/`) | Block placement clicks | Triggered on observed placements (`13.6–13.9s`, `15.7–16.0s`, `20.2s`) |
| `AUDIO_1C511C81` | `sfx_line_clear.wav` (`my-video/public/bpb_day04/`) | Line clear feedback | Triggered on Clear 1 (`14.60s`, `SCORE 1,694`) |
| `AUDIO_EDA98CD9` | `sfx_combo_burst.wav` (`my-video/public/bpb_day04/`) | Combo burst feedback | Triggered on Clear 2 (`17.50s`, `SCORE 1,788`, `COMBO x3! ON FIRE`) |
