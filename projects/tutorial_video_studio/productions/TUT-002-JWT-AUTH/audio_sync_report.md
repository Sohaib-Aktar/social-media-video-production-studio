# Audio Synchronization & Alignment Report

**Production ID:** `TUT-002-JWT-AUTH`  
**Audio File:** `narration_master.wav`  
**Total Audio Duration:** 136.06s (4082 frames @ 30fps)  
**Estimated Script Duration:** 121.25s  
**Duration Scale Factor:** 1.122x  
**Timeline Scale & Anchor Confidence:** **91%** (Heuristic silence snapping; sentence-level fallback)  
**Word-Level Timing Status:** *Estimated via linear interpolation* (Not acoustic phoneme forced alignment)  

---

## 1. Scene-by-Scene Timeline Synchronization

| Scene ID | Title | Est. Duration | Actual Audio Duration | Start Time | End Time | Frame Range |
|---|---|---|---|---|---|---|
| **scene_01** | Why Stateful Sessions Fail at Sc | 19.2s | **23.81s** | 0.00s | 23.81s | 0 → 714 |
| **scene_02** | The Three Pieces of a JSON Web T | 18.0s | **19.88s** | 23.81s | 43.69s | 714 → 1311 |
| **scene_03** | Header & Payload Structure | 20.0s | **24.43s** | 43.69s | 68.12s | 1311 → 2043 |
| **scene_04** | Cryptographic Signing & Login Is | 22.0s | **26.00s** | 68.12s | 94.12s | 2043 → 2824 |
| **scene_05** | Stateless Local Verification Wit | 22.0s | **25.98s** | 94.12s | 120.10s | 2824 → 3603 |
| **scene_06** | Security Architecture & Best Pra | 20.0s | **15.97s** | 120.10s | 136.06s | 3603 → 4082 |

## 2. Acoustic Silence Anchors & Subtitle Metrics

- Detected Silence Intervals: 33 gaps
- Total Subtitle Cues Generated: 16 sentences
- Languages Supported: English (`subtitles.srt`) & Bengali (`subtitles_bn.srt`)
- Subtitle File Paths: `subtitles.json`, `subtitles.srt`, `subtitles_bn.srt`
