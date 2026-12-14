# Social Media Video Production Studio — Architecture, Tools & Workflow Report

> **Purpose of this document:** This report documents how the **Social Media Video Production Studio** (`d:\GitHub\Pyapiras-reels`) works, how projects are established, how project-specific videos are created, and the exact tools, plugins, libraries, and rules used. You can share this report with ChatGPT (or any AI assistant) so it understands the studio's architecture and can write accurate, high-leverage prompts for this workspace.

---

## 1. Studio Overview & Core Philosophy

The **Social Media Video Production Studio** is a multi-project, automated video production, multi-platform export, and quality-control (QC) studio designed for **Instagram Reels**, **Facebook Reels**, **YouTube Shorts**, and **YouTube Longform**.

### Core Principles & Permanent Rules
1. **English On-Screen Text Only:** All on-screen text, hooks, and overlays must be in English. Regional languages (e.g., Bengali `BN`, Hindi `HI`) belong in caption files (`captions/instagram.txt`) only.
2. **Authentic Footage Only:** Never fabricate gameplay, UI screens, or product features. Always use real recorded footage/assets.
3. **FFmpeg First, Remotion for Motion Graphics:** Use FFmpeg for ordinary trims, scaling, and encoding; use **Remotion** (React + TypeScript) for programmatic motion graphics, animated overlays, and compositions.
4. **Never Overwrite Approved Finals:** Approved renders are immutable. New iterations must use `_v2`, `_v3`, etc.
5. **Manual Approval Gate:** Never auto-publish. All outputs are rendered for manual review and accompanied by QC reports.

---

## 2. Tech Stack, Tools & Installed Plugins/Skills

### A. Video Rendering & Motion Graphics (Node.js / TypeScript)
Located in `studio/remotion/`:
- **Remotion (`4.0.543`)** & **`@remotion/cli` (`4.0.543`)**: Programmatic video rendering engine using React (`19.3.1`) and TypeScript (`5.9.3`).
- **Remotion ESLint Config (`@remotion/eslint-config-flat` `4.0.543`)**, **ESLint (`10.12.0`)**, **Prettier (`3.8.1`)**.
- **Remotion Studio (`npm run dev`)**: Live interactive browser preview for scrubbing timelines, testing props, and inspecting compositions.

### B. Python Automation, AI & Media Processing Pipeline
Configured in `pyproject.toml` (Python `>=3.14,<3.15`):
- **Faster-Whisper (`1.2.1`)**: Local speech-to-text transcription and word-level timestamps for captions and voice sync.
- **ElevenLabs (`2.81.0`)**: AI voiceover generation (used in scripts like `generate_bpb_day01_audio.py`..`day10`).
- **PyLoudnorm (`0.2.0`)**: Broadcast-standard LUFS loudness normalization for audio mixing and QC.
- **OpenCV (`opencv-python-headless` `5.1.0.95`)** & **Pillow (`>=13.0.0`)**: Frame extraction, visual analysis, and image processing.
- **PySceneDetect (`scenedetect` `0.7.3`)**: Automated scene/cut detection in raw gameplay or screen recordings.
- **ImageIO-FFmpeg (`>=0.8.1`)**, **NumPy (`>=2.4.2`)**, **python-dotenv (`1.2.4`)**, **psutil (`>=7.2.2`)**.
- **System CLI Tools**: `ffmpeg` & `ffprobe` (wrapped by `studio/scripts/inspect_footage.py` and `studio/renderers/ffmpeg/`).

### C. Agent Skills & Plugins Available in This Workspace
The AI agent operating in this workspace has access to:
- **Remotion Skill Suite** (`.agents/skills/remotion-*`):
  - `remotion-best-practices`, `remotion-create`, `remotion-markup`, `remotion-captions`, `remotion-multimedia`, `remotion-interactivity`, `remotion-studio`, `remotion-render`, `remotion-docs`, `remotion-maps`, `remotion-saas`, `remotion-upgrade`, `remotion-license`.
- **Image Generation Subagent (`image-generator`)**: Powered by Nano Banana for generating or editing custom visual assets/posters.
- **Browser Subagent (`browser`)**: Chrome DevTools-driven browser automation for inspecting web apps or Remotion Studio.
- **Research Subagent (`research`)**: Read-only codebase/web research.

---

## 3. Repository & Directory Structure

```text
d:\GitHub\Pyapiras-reels\
├── package.json                         # Root npm scripts (dev, build, lint, render:*, inspect)
├── pyproject.toml                       # Python 3.14 dependencies & type-checker paths
├── MASTER_SOCIAL_VIDEO_STUDIO_PROMPT.md # Global studio rules
├── MASTER_REEL_RULES.md                 # Block Puzzle Burst permanent campaign rules
├── README.md                            # Quick-start & overview
│
├── studio/                              # Shared studio engine & tooling
│   ├── config/
│   │   ├── studio_settings/             # Global defaults (English-only, codec, naming)
│   │   ├── platform_presets/            # instagram_reel, facebook_reel, youtube_short, youtube_longform
│   │   ├── manifests/                   # Studio manifests
│   │   └── production/                  # Production configs
│   ├── remotion/                        # Remotion project (package.json, src/Root.tsx, *.tsx)
│   ├── scripts/                         # 50+ Python & PowerShell automation scripts
│   ├── renderers/                       # FFmpeg batch scripts & Remotion docs
│   ├── templates/                       # Video script & prompt templates
│   ├── docs/                            # Architecture documentation (architecture.md)
│   └── tests/                           # Studio test suites
│
└── projects/                            # Isolated per-project workspaces
    ├── _template/                       # Blueprint for establishing new projects
    ├── block-puzzle-burst/              # 30-day Instagram launch campaign
    ├── expand-ezisales/                 # Field sales automation product tutorials
    ├── jamaati/                         # Jamaati project workspace
    ├── sana_ai_influencer/              # Sana AI Influencer reels
    └── tutorial_video_studio/           # Studio tutorial videos
```

---

## 4. How Projects Are Established

Every brand, game, app, or product lives in its own isolated folder under `projects/<project-name>/`, modeled after `projects/_template/`:

1. **Copy `projects/_template/`** to `projects/<project-name>/`.
2. **Define `PROJECT_PROFILE.md`** (from `PROJECT_PROFILE.template.md`):
   - Brand/product identity, target audience, visual identity (colors, fonts), tone of voice, and factual constraints (what is real vs. forbidden).
3. **Create Campaign Structure (`campaigns/<campaign-name>/`)**:
   - `campaign_brief.md`: Strategy, KPIs, platform targets.
   - `content_calendar.md`: Multi-day posting schedule.
   - `briefs/<content-id>.md`: Individual video creative briefs (topic, hook, duration, required shots, caption, special editing instructions).
4. **Organize Assets & Outputs**:
   - `raw_input/`: Unedited screen recordings, gameplay, voiceovers, and reference media.
   - `reference/`: Brand assets, logos, style guides.
   - `outputs/<campaign>/<content-id>/`: Contains `brief.md`, `captions/instagram.txt`, `final/instagram_reel.mp4`, and `qc_report.md`.

---

## 5. How a Project-Wise Video Is Created (End-to-End Workflow)

When creating a new video for a specific project, the studio follows a structured 8-step pipeline:

1. **Read Rules & Brief:**
   - Load `MASTER_SOCIAL_VIDEO_STUDIO_PROMPT.md` (and `MASTER_REEL_RULES.md` if applicable), `projects/<name>/PROJECT_PROFILE.md`, and the specific `briefs/<content-id>.md`.
2. **Footage Inspection & Scene Analysis:**
   - Run `python studio/scripts/inspect_footage.py <video_path>` (or `footage_analyzer.py` / `scenedetect`) to get exact resolution, FPS, duration, codec, and best gameplay/UI moments.
3. **Audio & Voiceover Preparation:**
   - Generate voiceovers via ElevenLabs (`audio_engine.py` / project-specific `generate_*_audio.py`) or process recorded audio.
   - Transcribe/sync timestamps with `faster-whisper` (`voice_sync_engine.py`).
   - Mix and normalize loudness to platform standards using `pyloudnorm` (`audio_mixer.py`).
4. **Timeline & Composition Design (Remotion or FFmpeg):**
   - **Ordinary edits:** Trim/scale/concat via FFmpeg (`studio/renderers/ffmpeg/`).
   - **Motion graphics / Reels:** Create or update a React/TypeScript composition in `studio/remotion/src/` (e.g., `BpbGrowthDay01Reel.tsx`, `SanaRainBooksBedReel`) and register it in `studio/remotion/src/Root.tsx`.
   - Reuse shared components (`studio/remotion/src/components/`, `shared/`, `theme/`).
5. **Preview & Iterate:**
   - Run `npm run dev` to preview in Remotion Studio, or `npm run lint` (`eslint src && tsc`) to verify TypeScript/Remotion compliance.
6. **Render Final Output:**
   - Execute `npm --prefix studio/remotion exec remotion -- render src/index.ts <CompositionId> <output_path>` (or a root `package.json` script like `npm run render:day2`).
7. **Multi-Platform Export & Reframing (Optional):**
   - Use `multi_platform_exporter.py` / `platform_adapter.py` / `reframing_engine.py` with presets in `studio/config/platform_presets/` (e.g., `1080x1920` for Reels/Shorts, `1920x1080` for YouTube).
8. **Automated Quality Control (QC):**
   - Run `qc_orchestrator.py`, `visual_qc.py`, `audio_qc.py`, `content_qc.py`, and `export_validator.py` to generate `qc_report.md` and verify resolution, duration, loudness, and rule compliance before manual review.

---

## 6. How to Write Effective Prompts for This Studio (Guide for ChatGPT)

When asking ChatGPT to draft a prompt for this agent, include the following details so the agent can execute immediately without guessing:

1. **Target Project & Campaign:** e.g., `projects/block-puzzle-burst/` (`30-day-challenge`) or `projects/sana_ai_influencer/`.
2. **Content ID & Brief Path:** Reference the exact brief or ask the agent to create one (e.g., `briefs/day-11.md`).
3. **Raw Input Files:** Specify the exact path(s) in `raw_input/` to inspect with `inspect_footage.py`.
4. **Target Platform & Preset:** e.g., Instagram Reel (`1080x1920`, H.264, ≤90s).
5. **Rendering Engine Choice:** Specify whether it should be a **Remotion composition** (name the `.tsx` file and `CompositionId` in `Root.tsx`) or an **FFmpeg** edit.
6. **Audio/Caption Requirements:** Mention if ElevenLabs voiceover, `faster-whisper` synced captions, or `EN + BN + HI` caption files are needed.
7. **Verification:** Ask the agent to run `npm run lint`, render the MP4 to `outputs/.../final/`, and run QC checks.
