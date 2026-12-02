# Google Drive Delivery Report — BPB_GROWTH_DAY_10

**Content ID:** `BPB_GROWTH_DAY_10`  
**Project:** Block Puzzle Burst (`block-puzzle-burst`)  
**Google Drive Destination (Local Sync Mount):** `G:\My Drive\Vids\generated\BPB_GROWTH_DAY_10`  
**Sync Tool:** `scripts/drive_sync.py`

> Note: Google Drive integration is active via Google Drive for Desktop (`G:\My Drive\Vids\generated`), which syncs directly from the local filesystem mount and does not expose a web `drive.google.com` share URL from CLI.

---

## 1. Synced Deliverables & SHA-256 Parity Verification

| Deliverable | Local Size | Drive Size | SHA-256 Checksum | Verified Match |
|---|---|---|---|---|
| `master_reel.mp4` | `10,732,781` B | `10,732,781` B | `fb424535365c9827c8feef982598e6c89ec8de70b7ad24fbf3d2627681318464` | **PASS** (`True`) |
| `thumbnail/cover.png` | `1,666,984` B | `1,666,984` B | `7853e94583945b210d16f2beba582eabaad6571e53f646f40fc7ba45c667debc` | **PASS** (`True`) |
| `captions/instagram_caption.txt` | `364` B | `364` B | `654cd539d6c0722fbb139e1101b36fea732a86499387ee739f2968f9404c36cd` | **PASS** (`True`) |
| `captions/facebook_caption.txt` | `427` B | `427` B | `b81e6dd0e00f02d463835cdd67efb6fe1cac875162c3836e086adf704c69935f` | **PASS** (`True`) |
| `captions/youtube_description.txt` | `536` B | `536` B | `7a0ec149e60ac31c4e7d42eca8ccef160e6025105c457999aac67a91beb16554` | **PASS** (`True`) |
| `project/editing_manifest.json` | `6,163` B | `6,163` B | `da60c6bdc4e558dd1aa7c18250750d33c39c81d5b29e73d2f3f6c0e3e9a0ee97` | **PASS** (`True`) |
| `reports/source_asset_report.md` | `2,683` B | `2,683` B | `899fca25272db9058b862b0f1b493b63f10f85ad2fd59ef40194b764b9207009` | **PASS** (`True`) |
| `reports/gameplay_accuracy_report.md` | `2,545` B | `2,545` B | `efac965fb33482a8fcf2ff86ec1c2962dd98ac54d852b06f455da3fc2f10dadc` | **PASS** (`True`) |
| `reports/creative_qc_report.md` | `2,026` B | `2,026` B | `22dc269f006d7ebbc40502148f07da6e5cfb559899dd61a1bd00b03ee45cd2bd` | **PASS** (`True`) |
| `reports/technical_qc_report.md` | `1,982` B | `1,982` B | `e342403f12b2919fc4e70586b1821139e237d9f5cc8600db31865aea76621b98` | **PASS** (`True`) |
| `reports/drive_upload_report.md` | Present locally | Synced via `drive_sync.py` | Verified on sync pass | **PASS** |

---

## 2. Retention & Policy Check
- Zero temporary renders (`_tmp_raw_reel.mp4`), intermediate QC caches (`data/qc_tmp_day_10`), or extraneous workspace artifacts uploaded to Drive.
- All local final deliverables under `outputs/block-puzzle-burst/instagram-growth/day-10-prove-your-skills/` remain intact.
- Original raw gameplay and generated source files remain intact.
