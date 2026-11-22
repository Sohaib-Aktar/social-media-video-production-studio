# SANA — ASSET INVENTORY & PROCESSING AUDIT REPORT

**Project:** SANA — AI INFLUENCER  
**Date:** 2026-11-20  
**Status:** Ingested, Indexed, and Verified  
**Storage Root:** `source_assets/sana_ai_influencer/` and `projects/sana_ai_influencer/references/`

---

## 1. Original Uploaded Assets Inventory

| # | Filename | Media Type | File Size | Dimensions / Duration | SHA-256 Checksum | Processing Status |
|---|---|---|---|---|---|---|
| **1** | `Woman_wearing_saree_portrait_13798ce2_2K.jpg` | Image (JPEG) | 597,724 B (583.7 KB) | 2048×2048 (1:1 Square) | `77c807e5d155238704c06795c12cd262f517e0e105f69fdd23c27b455b389ea5` | **PROCESSED** — Authoritative Ground Truth Character Image |
| **2** | `Elegant_Portrait_in_an_Embroidered_7c5a0d1a.jpg` | Image (JPEG) | 481,795 B (470.5 KB) | 941×1672 (~9:16 Portrait) | `be4e62c7b128232622a2999f7173768867c46eddf28f5f15b67e83bdbfe284ff` | **PROCESSED** — Full-Body & Contemporary Styling Reference |
| **3** | `sana_insta.jpg` | Image (JPEG) | 462,558 B (451.7 KB) | 1080×2296 (Mobile UI) | `527d6a04585bce0c07beb2dc6ae58813bccb1e8ca7b81379b8a48456ffa7a6df` | **PROCESSED** — Live Instagram Profile & Feed Brand Reference |
| **4** | `Woman_drinking_coffee_in_café_21c4c93f_1080p.mp4` | Video (MP4) | 6,070,702 B (5.79 MB) | 1080×1920 (9:16) @ 24fps, 7.93s | `6eb320023e43d8159e0658693ce9af5e9e28c0ee2894fda1576ec8c9ad9bfd95` | **PROCESSED** — 8 Reference Frames Extracted + Contact Sheet |
| **5** | `Woman_walking_on_festive_street_693472a8_1080p.mp4` | Video (MP4) | 5,993,264 B (5.71 MB) | 1920×1080 (16:9) @ 24fps, 10.00s | `9ea78f30e69123c52a0a38feae6a1c8430fc184089c25dafc050720a273b7541` | **PROCESSED** — 8 Reference Frames Extracted + Contact Sheet |

---

## 2. Extracted Reference Frames & Analytical Crops

### A. Contact Sheets (Tiled Grids for Fast Multi-Frame Auditing)
- `contact_sheet_coffee_cafe.jpg`: 8-frame 4×2 grid across 0.5s–7.5s timestamps of cafe footage.
  - Location: `projects/sana_ai_influencer/references/approved_examples/contact_sheets/contact_sheet_coffee_cafe.jpg`
- `contact_sheet_festive_street.jpg`: 8-frame 4×2 grid across 0.8s–9.4s timestamps of walking footage.
  - Location: `projects/sana_ai_influencer/references/approved_examples/contact_sheets/contact_sheet_festive_street.jpg`

### B. Facial & Anatomical Reference Crops
- `face_crop_official_saree_2K.jpg`: High-resolution facial crop from ground truth 2K portrait detailing left-cheek mole, amber eyes, and red bindi.
- `face_crop_official_kurti.jpg`: Facial crop from standing portrait confirming identical facial geometry and mole position in casual kurti attire.
- `face_crop_festive_street_09.4s.jpg`: Frame crop at $t = 9.4\text{s}$ verifying live video continuity, bindi, radiant authentic smile, and left-cheek beauty mark.
- `coffee_upper_body.jpg`: Upper-body crop from cafe video at $t = 6.5\text{s}$ verifying 3/4 profile, right cheek freckles, and jhumka earrings.

### C. Curated Visual Categories
- **Expressions:**
  - `expression_radiant_smile_festive.jpg` ($t = 9.4\text{s}$ festive street)
  - `expression_contemplative_window_gaze.jpg` ($t = 1.5\text{s}$ cafe)
  - `expression_serene_content_cafe.jpg` ($t = 6.5\text{s}$ cafe)
- **Poses & Movements:**
  - `movement_walking_festive_street.jpg` ($t = 4.5\text{s}$ festive street)
  - `pose_seated_coffee_sipping.jpg` ($t = 5.5\text{s}$ cafe)
  - `pose_standing_relaxed_kurti.jpg` (official standing portrait)
- **Outfits:**
  - `outfit_01_bengali_handloom_saree_maroon.jpg` (Handloom saree with maroon border)
  - `outfit_02_chikankari_kurti_denim.jpg` (Ivory embroidered kurti with blue denim)
  - `outfit_03_khadi_kurta_cafe.jpg` (Beige khadi kurta with maroon piping)
- **Locations & Environments:**
  - `env_01_kolkata_festive_residential_street.jpg` (Heritage residential street with marigolds and fairy lights)
  - `env_02_kolkata_urban_cafe_window.jpg` (Warm cafe interior with floor-to-ceiling street window)

---

## 3. Metadata Index File
All assets and categories are fully indexed with absolute and relative paths, file sizes, and SHA-256 hashes in:
[reference_index.json](file:///c:/Users/Dell/Downloads/video%20gen/projects/sana_ai_influencer/references/reference_index.json)
