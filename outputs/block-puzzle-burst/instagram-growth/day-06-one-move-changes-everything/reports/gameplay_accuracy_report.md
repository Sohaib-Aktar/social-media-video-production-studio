# Gameplay Accuracy Report — BPB_GROWTH_DAY_06

- **Content ID:** `BPB_GROWTH_DAY_06`
- **Project:** Block Puzzle Burst (`Pyapiras Games`)
- **Primary Raw Gameplay Source:** `source_assets/block-puzzle-burst/gameplay/recording_2.mp4` (`VID_157CA54E_DUP1`, original `720×1600`)
- **Extracted Slice:** `t = 41.60s – 58.00s` (`493 frames @ 30fps`, `my-video/public/bpb_day06/gameplay_day06_cfr30.mp4`), used verbatim from `t = 41.60s` (`gp_f=0`) through `t = 57.60s` (`gp_f=480`)

## 1. Critical Move & Payoff Verification

| Reel Time | Segment | Source Timecode | Observed Authentic Board State & Outcome | Integrity Proof |
|---|---|---|---|---|
| `3.00s – 7.00s` (`f=90..210`) | Setup (`"THE BOARD IS ALMOST FULL..."`) | `41.60s – 45.60s` (`gp_f 0..120`) | Continuous `1.0x` play on `SCORE 1,040`: places Yellow `1×3` (`4.63s` / `src 43.23s`) and Green `Z` (`5.97s` / `src 44.57s`), narrowing tray down to a **single remaining Yellow tall-L block** in the left slot | Unaltered real screen recording; middle & right slots naturally show checkmarks |
| `7.00s – 11.00s` (`f=210..330`) | Critical Pause (`"WHAT WOULD YOU DO NEXT?"`) | `45.60s` (`gp_f 120`, saved as `critical_board_45_60s.png`) | Pixel-exact still from `t = 45.60s` (`SCORE 1,040`, lone Yellow tall-L in left tray slot). Subtle golden highlight box rings left tray without obscuring any cells | Matches end frame of Scene 2 and start frame of Scene 4 (`gp_f=120`) pixel-for-pixel |
| `11.00s – 18.00s` (`f=330..540`) | Solution Payoff (`"THAT'S THE MOVE!"`) | `45.60s – 52.60s` (`gp_f 120..330`) | Seamless `1.0x` continuation from `gp_f=120`: picks up the same Yellow tall-L (`11.37s`), places it into `Col 2, Rows 4–7` + `Row 7 Col 3` -> **full Column 2 white clear (`SCORE 1,040 -> 1,120`, `"COOL MOVE!"`)**; fresh tray spawns (`Purple J`, `Purple 1×5`, `Cyan corner`); places `Purple 1×5` down `Col 5` (`14.73s – 14.95s`) -> **Column 5 chain clear (`SCORE 1,120 -> 1,280`, `"COMBO x3! ON FIRE"`)** | Visual inspection of `bpb_day06_preview_sheet.jpg` (`t=11.40s`, `12.90s`, `14.85s`, `16.50s`) confirms zero cuts, zero simulated moves, and authentic score progression |
| `18.00s – 23.00s` (`f=540..690`) | Brand CTA (`"EVERY MOVE COUNTS."`) | `52.60s – 57.60s` (`gp_f 330..480`) | Live rescued `SCORE 1,280` board continues smoothly under soft dark scrim (`rgba(7,15,38,0.70–0.76)`) and branded CTA card | Zero fake screens or fabricated win overlays |

## 2. HUD Safety & Anti-Artifact Audit

- `max_red_hud = 0` across the entire `41.50s – 58.00s` span (zero incoming WhatsApp `"Maa"` call banner).
- Generated footage (`day06_gen_focus.mp4`, `day06_gen_splash.mp4`) is strictly scoped to Scene 1 lifestyle/splash entry (`0.00s – 3.00s`) and never used to depict gameplay moves.
- **Verdict:** **100% AUTHENTIC GAMEPLAY — APPROVED**
