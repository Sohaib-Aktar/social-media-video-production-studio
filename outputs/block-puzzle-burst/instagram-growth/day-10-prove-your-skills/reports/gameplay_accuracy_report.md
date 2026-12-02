# Gameplay Accuracy Report — BPB_GROWTH_DAY_10

**Content ID:** `BPB_GROWTH_DAY_10`  
**Raw Recording Used:** `source_assets/block-puzzle-burst/gameplay/recording_1.mp4` (`VID_2B4C0018_DUP1`)  
**Continuous Unbroken Source Window:** `64.53s - 89.23s` (`24.70s` @ `30.0 fps` CFR, `1.0x` playback speed)  

---

## 1. Frame-Verified Authentic Progression (`1.0x` Continuous Stream)

From reel frame `f = 76` (`t = 2.533s`, cross-dissolving seamlessly from the official app splash portal at `f = 90` / `3.00s`) through reel frame `f = 810` (`27.00s`), the gameplay viewport renders one single continuous, unbroken segment of `recording_1.mp4` (`64.53s -> 89.00s`):

| Reel Window | Overlay Copy | Raw Source Timestamp | Verified Score / In-Game State Observed |
|---|---|---|---|
| `3.0s - 7.0s` (`f=90..210`) | `LOOK CAREFULLY...` | `65.00s - 69.00s` | `SCORE 480`, `BEST: 18,090`, dense mid-game board, block placement @ `reel_f = 182` (`src 68.06s`) |
| `7.0s - 12.0s` (`f=210..360`) | `EVERY MOVE COUNTS.` | `69.00s - 74.00s` | Strategic piece placements leading up to multi-line setup (`SCORE 480`) |
| `12.0s - 19.0s` (`f=360..570`) | `CAN YOU HANDLE THE CHALLENGE?` | `74.00s - 81.00s` | **Clear #1** @ `f=379` (`12.63s`, `src 74.63s`): `"GREAT MOVE! 2 LINES"` (`480 -> 640`, Combo x2)<br>**Clear #2** @ `f=443` (`14.77s`, `src 76.76s`): `"COMBO x3! ON FIRE"` (`640 -> 800`)<br>Setup placement @ `f=508`<br>**Clear #3** @ `f=549` (`18.30s`, `src 80.30s`): `"COOL MOVE!"` (`800 -> 880`) |
| `19.0s - 23.0s` (`f=570..690`) | `CHALLENGE YOUR FRIEND!` + `WHO'S THE BETTER PLAYER?` | `81.00s - 85.00s` | **Clear #4** @ `f=598` (`19.93s`, `src 81.93s`): `"COMBO x3! ON FIRE"` (`880 -> 1,040`) |
| `23.0s - 27.0s` (`f=690..810`) | `READY FOR YOUR NEXT PUZZLE?` / `PLAY BLOCK PUZZLE BURST` | `85.00s - 89.00s` | Live gameplay continues underneath dimmed branded card (`1,040 -> 1,120`) |

---

## 2. Mandatory Accuracy Compliance Checklist
- **No fabricated boards or moves:** Every cell state, piece tray, clear flash, banner (`GREAT MOVE! 2 LINES`, `COMBO x3! ON FIRE`, `COOL MOVE!`), and score (`480 -> 640 -> 800 -> 880 -> 1,040 -> 1,120`) comes directly from `recording_1.mp4`.
- **Original UI preserved:** Board geometry, colors, `SCORE` / `BEST: 18,090` header, and 3-piece tray remain unobstructed by top pills (`top: 222`) and lower-gap badge (`top: 1118`).
- **SFX frame synchronization:** Placement, line-clear, and combo-burst audio cues were aligned to frame-diff telemetry spikes (`reel_f = 182, 379, 443, 508, 549, 578, 598, 660`).
