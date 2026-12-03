# Social Media Video Production Studio

Multi-project video production, multi-platform export, and automated QC studio for Instagram Reels, Facebook Reels, YouTube Shorts, and YouTube longform.

## Quick start

### Preview in Remotion Studio
```
npm run dev
```

### Render a specific composition
```
npm --prefix studio/remotion exec remotion -- render src/index.ts SolveItReel ../../projects/block-puzzle-burst/outputs/30-day-challenge/solve-it-reel/final/instagram_reel.mp4
```

### Inspect a source video
```
python studio/scripts/inspect_footage.py projects/block-puzzle-burst/raw_input/gameplay/recording_1.mp4
```

## Studio structure

| Folder | Purpose |
|---|---|
| `studio/remotion/` | Remotion renderer (Node.js, `node_modules/`, `src/`) |
| `studio/scripts/` | Utility scripts (ffprobe, batch QC, Drive sync) |
| `studio/config/` | Platform presets and global defaults |
| `studio/templates/` | Video script & prompt templates |
| `studio/renderers/` | FFmpeg scripts and Remotion documentation |
| `studio/docs/` | Architecture docs |
| `projects/<name>/` | Per-project workspace (`raw_input/`, `reference/`, `outputs/`) |

## Active projects
- **Block Puzzle Burst** — 30-day Instagram launch campaign (`projects/block-puzzle-burst/`)
- **Expand eziSales** — Field sales automation product tutorials (`projects/expand-ezisales/`)

## Key rules (always follow)
1. **English on-screen text only.** BN/HI go in caption files only.
2. **Authentic gameplay only.** Never fabricate screens or gameplay.
3. **Never auto-publish.** All files require manual review.
4. **Never overwrite approved finals.** Use `_v2`, `_v3` suffixes.
5. **FFmpeg first** for ordinary edits; Remotion for motion graphics.

## Full architecture
See [`docs/architecture.md`](docs/architecture.md).

## GitHub
Repository: https://github.com/Sohaib-Aktar/social-media-video-production-studio  
Branch: `main`
