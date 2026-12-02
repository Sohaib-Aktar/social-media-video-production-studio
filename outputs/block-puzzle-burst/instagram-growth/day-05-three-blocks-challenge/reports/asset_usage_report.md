# Asset Usage & Provenance Report — BPB_GROWTH_DAY_05

- **Content ID:** `BPB_GROWTH_DAY_05`
- **Project:** Block Puzzle Burst (`Pyapiras Games`)
- **Composition:** `my-video/src/BpbGrowthDay05Reel.tsx` (`id="BpbGrowthDay05Reel"`)
- **Compliance Summary (`ContentAndComplianceQC`):** `cleared=5, review_required=0, blocked=0` (`5/5` media references intact)

## 1. Visual Source Assets

| Catalog ID | Source File | Usage Window (Reel) | Source Slice / Processing | Staging Path (`my-video/public/bpb_day05/`) |
|---|---|---|---|---|
| `VID_157CA54E_DUP1` | `source_assets/block-puzzle-burst/gameplay/recording_2.mp4` | `0.00s – 11.00s` (pause) & `11.00s – 23.00s` (solution) | Extracted `t = 21.60s – 34.00s` (`372 frames @ 30fps`, `max_red_hud=164`, zero call banner); frame 0 saved as `challenge_board_21_60s.png` (`SCORE 240`, Purple `1×3`, Red `L-corner`, Red `1×1`); `11.0–23.0s` plays `t = 21.60s – 33.60s` uncut at `1.0x` | `challenge_board_21_60s.png`, `gameplay_day05_cfr30.mp4` |
| `IMG_166FC7E0_DUP1` / `IMG_BA0A1ECA_DUP1` | App icon / Pyapiras Games brand lockup assets | End card (`19.0s – 23.0s`) | Branded CTA lockup (`"PLAY BLOCK PUZZLE BURST"`) | Bundled in Remotion assets |

## 2. Audio & SFX Assets

> Note: Raw audio track of `recording_2.mp4` (`21.6s – 34.0s`) measures silent (`peak = 0.000`). Authentic `STUDIO_ORIGINAL` Block Puzzle Burst SFX were synchronized to frame-level solution moves (`12.80s` Clear 1 `SCORE 251`, `14.30s` Combo Clear 2 `SCORE 327`, `17.50s` Piece 3 `SCORE 480`), layered with custom 4-phase suspense BGM.

| Catalog ID | File Path | Role | Notes |
|---|---|---|---|
| `AUDIO_BPB_GROWTH_D05` | `source_assets/block-puzzle-burst/music/bgm_growth_day05_threeblocks.wav` | Background music | Synthesized via `scripts/generate_bpb_day05_assets.py` (`23.0s`, `48 kHz` stereo) |
| `AUDIO_D1400206` | `sfx_ui_pop.wav` (`my-video/public/bpb_day05/`) | Opening hook / countdown cues | Official `STUDIO_ORIGINAL` SFX |
| `AUDIO_92744730` | `sfx_block_place.wav` (`my-video/public/bpb_day05/`) | Block placements | Official `STUDIO_ORIGINAL` SFX |
| `AUDIO_1C511C81` | `sfx_line_clear.wav` (`my-video/public/bpb_day05/`) | Row Clear 1 (`12.80s`) | Official `STUDIO_ORIGINAL` SFX |
| `AUDIO_EDA98CD9` | `sfx_combo_burst.wav` (`my-video/public/bpb_day05/`) | Combo Clear 2 (`14.30s`) | Official `STUDIO_ORIGINAL` SFX |
