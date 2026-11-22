# Sana — AI Influencer Creative & Video Production Studio

**Project Title:** Sana — AI Influencer  
**Project Slug:** `sana_ai_influencer`  
**Studio:** Social Media Video Production Studio  
**Primary Platform:** Instagram (`@sana.kolkata`)  
**Core Objective:** Creative direction, video generation planning, footage intake, Remotion editing, quality control, and growth management for fictional 24-year-old Bengali female AI influencer **Sana Mukherjee**.

---

## 1. Quick Navigation & Repository Map

```
projects/sana_ai_influencer/
├── README.md                      <── This master overview document
├── project_config.json            <── Studio machine configuration
├── PROJECT_PROFILE.md             <── Official project profile
│
├── knowledge/                     <── Permanent Character & Creative Canon
│   ├── SANA_CHARACTER_BIBLE.md    <── Permanent facial anatomy & beauty-mark rules
│   ├── BRAND_IDENTITY.md          <── Brand positioning, values & aesthetic philosophy
│   ├── PERSONALITY_AND_TONE.md    <── Voice, wit, demeanor & language guidelines
│   ├── CONTENT_STRATEGY.md        <── 4 pillars, retention curves & loop mechanics
│   ├── AUDIENCE_PROFILE.md        <── Demographics, psychographics & viewer segments
│   ├── VISUAL_STYLE_GUIDE.md      <── 9:16 cinematography, lighting & color palettes
│   ├── CONTINUITY_RULES.md        <── Left-cheek beauty mark & multi-shot locks
│   ├── INSTAGRAM_GROWTH_STRATEGY.md <── 10k in 30 days roadmap & metric tracking
│   └── CONTENT_SERIES.md          <── 5 recurring franchise concepts
│
├── docs/                          <── Operational & Technical Manuals
│   ├── GOOGLE_FLOW_PROMPT_GUIDE.md <── Multi-layer prompt engineering standards
│   ├── FOOTAGE_INTAKE_GUIDE.md    <── Raw clip audit, checksums & contact sheets
│   ├── REMOTION_ARCHITECTURE.md   <── TypeScript Remotion video components & safe zones
│   ├── EDITING_WORKFLOW.md        <── In/out trimming, pacing, sound design & assembly
│   ├── CONTINUITY_GUIDE.md        <── Character, wardrobe, and scene invariance checks
│   ├── AUDIO_AND_MUSIC_GUIDE.md   <── -16 LUFS standards, ambient beds & licensing
│   ├── QUALITY_CONTROL_GUIDE.md   <── 5-dimensional pre-delivery QC checklist
│   ├── REVISION_WORKFLOW.md       <── Non-destructive versioning & feedback iteration
│   └── PROJECT_OPERATIONS_GUIDE.md <── Complete step-by-step studio user manual
│
├── references/                    <── Visual references (character, outfits, locations)
├── source_assets/                 <── Project-level source media
├── productions/                   <── Individual Reel production workspaces (`[reel_id]/...`)
├── templates/                     <── Production templates
├── exports/                       <── Export delivery records
└── analytics/                     <── Instagram engagement & growth performance logs
```

---

## 2. Permanent Character Canon Summary

- **Name:** Sana Mukherjee (24 years old, Kolkata, West Bengal)
- **Face:** Softly oval face, warm almond-shaped brown eyes, naturally full eyebrows, long dark espresso wavy hair, fair warm-neutral complexion with natural skin texture.
- **Permanent Beauty Mark:** Small, flat dark-brown mole on her **LEFT CHEEK**, directly below the outer corner of her left eye. In direct frontal shots, this appears on the **VIEWER'S RIGHT**. Never mirrored, moved, or filtered out.
- **Personality:** Thoughtful, warm, independent, observant, slightly playful with dry Bengali wit.
- **Aesthetic:** College Street books, roadside clay-cup chai, handloom sarees, linen shirts, monsoon rain, vintage trams, nostalgic indie cinema.

---

## 3. How to Work With Sana

### Stage 1: Idea Generation
Ask: *"Give me 5 Reel ideas for Sana."*  
Antigravity provides concepts, hooks, storylines, and formats. No prompts or video generation are triggered until you approve an idea.

### Stage 2: Production Package
Approve an idea: *"Let's produce Idea #2."*  
Antigravity prepares the complete production package: shot breakdown, separate Google Flow prompts for every shot, Remotion editing plan, captions, and hashtags.

### Stage 3: Footage Intake & Editing
Upload the raw Google Flow MP4s into `source_assets/sana_ai_influencer/flow_raw/`.  
Antigravity audits the clips, extracts contact sheets, checks continuity, implements the Remotion composition in `my-video/src/sana/`, and renders the master 1080×1920 30fps Reel.

### Stage 4: Quality Control & Publishing
Antigravity runs full automated QC (Character, Video, Audio, Creative, Delivery). You review the video and approve it. Once approved, it syncs directly to Google Drive (`G:\My Drive\Vids\generated\SANA_[REEL_ID]\`) for instant posting from your phone.
