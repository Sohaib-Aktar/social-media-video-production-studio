# Audio Synchronization & Alignment Report

**Production ID:** `TUT-004-CACHE-STRATEGIES`  
**Audio File:** `narration_master.wav`  
**Total Audio Duration:** 102.21s (3066 frames @ 30fps)  
**Estimated Script Duration:** 78.67s  
**Duration Scale Factor:** 1.299x  
**Timeline Scale & Anchor Confidence:** **86%** (Heuristic silence snapping; sentence-level fallback)  
**Word-Level Timing Status:** *Estimated via linear interpolation* (Not acoustic phoneme forced alignment)  

---

## 1. Scene-by-Scene Timeline Synchronization

| Scene ID | Title | Est. Duration | Actual Audio Duration | Start Time | End Time | Frame Range |
|---|---|---|---|---|---|---|
| **scene_01** | The Database Overload Problem | 13.2s | **16.39s** | 0.00s | 16.39s | 0 → 492 |
| **scene_02** | Cache-Aside (Lazy Loading) Archi | 20.1s | **24.92s** | 16.39s | 41.31s | 492 → 1239 |
| **scene_03** | Write-Through vs Write-Back Stra | 15.8s | **22.45s** | 41.31s | 63.76s | 1239 → 1913 |
| **scene_04** | Cache Invalidation & TTL Evictio | 14.1s | **19.10s** | 63.76s | 82.86s | 1913 → 2486 |
| **scene_05** | Production Distributed Caching S | 15.4s | **19.35s** | 82.86s | 102.21s | 2486 → 3066 |

## 2. Acoustic Silence Anchors & Subtitle Metrics

- Detected Silence Intervals: 24 gaps
- Total Subtitle Cues Generated: 12 sentences
- Languages Supported: English (`subtitles.srt`) & Bengali (`subtitles_bn.srt`)
- Subtitle File Paths: `subtitles.json`, `subtitles.srt`, `subtitles_bn.srt`
