# Project Operations Guide — End-to-End Operating Manual

**Comprehensive Manual for Running the Sana AI Influencer Production System**

---

## 1. Operating Rhythm & The Two-Stage Approval Workflow

```
[User Request: "Give me 5 Reel ideas"]
                 │
                 ▼
     [STAGE 1: IDEAS ONLY] ──────────── Antigravity provides 5 concepts (Hooks, Story, Category)
                 │
      (User Approves Idea #2)
                 │
                 ▼
 [STAGE 2: PRODUCTION PACKAGE] ──────── Antigravity generates:
                                        • Shot-by-shot breakdown
                                        • Google Flow prompts (Separate per shot)
                                        • Remotion editing plan
                                        • Caption, hashtags, music recommendation
                 │
     (User Generates in Google Flow)
                 │
                 ▼
     [FOOTAGE UPLOAD & INTAKE] ──────── User uploads raw MP4s to studio
                 │
                 ▼
       [AUTOMATED INSPECTION] ───────── Antigravity inspects clips, generates contact sheets,
                                        verifies beauty mark & character continuity
                 │
                 ▼
       [REMOTION EDIT & RENDER] ─────── Antigravity assembles Remotion composition,
                                        applies sound design & safe-zone typography,
                                        renders 1080x1920 30fps MP4
                 │
                 ▼
        [QC PASS & DELIVER] ─────────── Automated QC report generated; video presented for review
                 │
     (User Approves / Requests Edits)
                 │
                 ▼
      [DRIVE SYNC & PUBLISH] ────────── Export synced to Google Drive (`G:\My Drive\Vids\generated`)
                                        Ready for mobile Instagram publishing
```

---

## 2. Directory Layout & Key Locations

- **Character Canon & Strategy:** `projects/sana_ai_influencer/knowledge/`
- **Technical Guides:** `projects/sana_ai_influencer/docs/`
- **Active Reel Productions:** `projects/sana_ai_influencer/productions/[reel_id]/`
- **Raw Google Flow Uploads:** `source_assets/sana_ai_influencer/flow_raw/`
- **Remotion Video Components:** `my-video/src/sana/`
- **Final Master Videos:** `outputs/sana_ai_influencer/reels/`
- **Google Drive Mobile Sync:** `G:\My Drive\Vids\generated\SANA_[REEL_ID]\`
