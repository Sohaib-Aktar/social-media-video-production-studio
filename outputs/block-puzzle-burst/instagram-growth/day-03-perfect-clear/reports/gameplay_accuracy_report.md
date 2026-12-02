# Gameplay Accuracy & Provenance Report — BPB_GROWTH_DAY_03

**Content ID:** `BPB_GROWTH_DAY_03`  
**Project:** `block-puzzle-burst` (`Pyapiras Games`)  
**Source Asset:** `VID_2B4C0018_DUP1` ([`source_assets/block-puzzle-burst/gameplay/recording_1.mp4`](file:///c:/Users/Dell/Downloads/video%20gen/source_assets/block-puzzle-burst/gameplay/recording_1.mp4))  
**Selected Source Segment:** **`t = 111.15s – 127.55s`** (extracted via constant-30fps slice `gameplay_day03_cfr30.mp4`, unused in Day 1 `72.80s–84.80s` and Day 2 `30.20s–47.00s`)

---

## 1. Authenticity Verification

| Criterion | Verification Method | Result |
|---|---|---|
| **Original Gameplay Only** | Direct CFR30 slice of Android recording (`recording_1.mp4`) | ✅ Verified (`100%` genuine gameplay) |
| **No Fabricated Boards / Pieces / Scores** | Frame-by-frame score continuity (`1,280 -> 1,287 -> 1,360 -> 1,367 -> 1,440 -> 1,451 -> 1,680`) inspected in `bpb_day03_preview_sheet.jpg` | ✅ Verified |
| **No Altered Colors or Game UI** | `720×1600` native portrait viewport (`1.0x` playback speed, original block colors & clearing particles preserved) | ✅ Verified |
| **Single Continuous Gameplay Sequence** | Opening `board_111_15s.png` (`0.0–1.6s`) transitions at exact frame 0 into continuous uncut playback (`1.6–18.0s`) | ✅ Verified (zero stitched false sequences) |
| **Clean HUD (Privacy & Brand Audit)** | Rejected earlier `recording_2.mp4` (`136.20s`) candidate after visual inspection caught a `"Maa"` call overlay; `recording_1.mp4` (`111.15s–127.55s`) has zero calls/notifications | ✅ Verified |

---

## 2. Synchronized Gameplay & Audio Event Log

*Measured directly at `10 fps` on the staged CFR30 slice (`reel_t = 1.60s + clip_t`):*

| Reel Time (`frame`) | Source Time (`recording_1.mp4`) | Verified Gameplay Event | Audio Synchronization |
|---|---|---|---|
| `0.00s – 1.60s` (`0..48`) | `111.15s` (frame 0) | Opening high-score `1,280` board (`WAIT FOR IT… THIS CLEAR IS SO SATISFYING!`) | Hook musical cue + `sfx_ui_pop.wav` (`0.07s`) |
| `1.70s -> 2.90s` (`51..87`) | `111.25s -> 112.45s` | Warmup move & horizontal row clear (`SCORE 1,280 -> 1,287`) | `sfx_ui_pop.wav` (`1.70s`), `sfx_block_place.wav` (`1.80s`), `sfx_line_clear.wav` (`2.90s`) |
| `3.60s -> 7.50s` (`108..225`) | `113.15s -> 117.05s` | Scene 2 `"JUST ONE MORE MOVE…"` setup placements (`SCORE -> 1,360`) | `sfx_ui_pop.wav` (`3.60s, 7.10s`), `sfx_block_place.wav` (`4.80s, 7.50s`) + rising anticipation ticks |
| **`8.00s`** (`240`) | **`117.55s`** | **Hero Clear #1** (`bright_px = 2488`, full-row clear `SCORE 1,360 -> 1,367`) under `"THAT'S SO SATISFYING!"` | `sfx_block_place.wav` (`7.93s`), `sfx_line_clear.wav` (`8.00s`), `sfx_combo_burst.wav` (`8.13s`) + C-major payoff bloom |
| **`12.70s`** (`381`) | **`122.25s`** | **Hero Combo Clear #2** (`bright_px = 2383`, horizontal clear -> `SCORE 1,451`) | `sfx_ui_pop.wav` (`8.80s`), `sfx_block_place.wav` (`10.40s, 12.63s`), `sfx_line_clear.wav` (`12.70s`), `sfx_combo_burst.wav` (`12.83s`) |
| `14.00s – 18.00s` (`420..540`) | `123.55s -> 127.55s` | Continuing live combo gameplay (`SCORE 1,680`, `COMBO x3! ON FIRE`) behind `"PLAY BLOCK PUZZLE BURST!"` | `sfx_ui_pop.wav` (`14.13s`) + upbeat branded musical cadence (`14–18s`) |

> **Audio Note:** As confirmed via studio acoustic scan, the raw MP4 microphone/system track in `recording_1.mp4` (`111s–128s`) is silent (`peak = 0.000`), so authentic audio feedback is delivered via the studio's official Block Puzzle Burst gameplay SFX catalog (`AUDIO_D1400206`, `AUDIO_92744730`, `AUDIO_1C511C81`, `AUDIO_EDA98CD9`, all `STUDIO_ORIGINAL`) locked strictly to verified frame-accurate gameplay timestamps alongside [`bgm_growth_day03_perfectclear.wav`](file:///c:/Users/Dell/Downloads/video%20gen/source_assets/block-puzzle-burst/music/bgm_growth_day03_perfectclear.wav) (`AUDIO_BPB_GROWTH_D03`).
