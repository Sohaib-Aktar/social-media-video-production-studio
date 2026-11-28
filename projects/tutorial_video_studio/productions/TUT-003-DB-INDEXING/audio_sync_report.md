# Audio Synchronization & Alignment Report

**Production ID:** `TUT-003-DB-INDEXING`  
**Audio File:** `narration_master.wav`  
**Total Audio Duration:** 117.50s (3525 frames @ 30fps)  
**Estimated Script Duration:** 95.41s  
**Duration Scale Factor:** 1.232x  
**Timeline Scale & Anchor Confidence:** **88%** (Heuristic silence snapping; sentence-level fallback)  
**Word-Level Timing Status:** *Estimated via linear interpolation* (Not acoustic phoneme forced alignment)  

---

## 1. Scene-by-Scene Timeline Synchronization

| Scene ID | Title | Est. Duration | Actual Audio Duration | Start Time | End Time | Frame Range |
|---|---|---|---|---|---|---|
| **scene_01** | Why Unindexed Queries Cripple Da | 21.4s | **27.23s** | 0.00s | 27.23s | 0 → 817 |
| **scene_02** | Anatomy of a Balanced Search Tre | 21.0s | **25.52s** | 27.23s | 52.75s | 817 → 1582 |
| **scene_03** | O(log N) Traversal Path to Disk  | 19.7s | **24.31s** | 52.75s | 77.06s | 1582 → 2312 |
| **scene_04** | Range Scans vs Instant Point Loo | 16.7s | **21.39s** | 77.06s | 98.45s | 2312 → 2954 |
| **scene_05** | Indexing Best Practices & Write  | 16.7s | **19.05s** | 98.45s | 117.50s | 2954 → 3525 |

## 2. Acoustic Silence Anchors & Subtitle Metrics

- Detected Silence Intervals: 36 gaps
- Total Subtitle Cues Generated: 13 sentences
- Languages Supported: English (`subtitles.srt`) & Bengali (`subtitles_bn.srt`)
- Subtitle File Paths: `subtitles.json`, `subtitles.srt`, `subtitles_bn.srt`
