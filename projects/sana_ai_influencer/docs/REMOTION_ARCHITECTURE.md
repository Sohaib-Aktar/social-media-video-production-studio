# Remotion Architecture — Sana Video Editing System

**Modular TypeScript & React Architecture for Sana Reel Compositions**

---

## 1. Architecture Overview

The Remotion editing system for Sana resides inside the studio's shared Remotion project (`my-video/`), leveraging existing high-performance rendering infrastructure while maintaining isolated, dedicated components:

```
my-video/
├── src/
│   ├── theme/
│   │   ├── tokens.ts              (Block Puzzle theme)
│   │   └── sana_tokens.ts         (SANA DEDICATED DESIGN SYSTEM)
│   │
│   ├── sana/
│   │   ├── SanaVideoLayer.tsx     (Cinematic OffthreadVideo wrapper with color grading)
│   │   ├── SanaTitleBanner.tsx    (Editorial typography titles with safe-zone clamping)
│   │   ├── SanaSubtitles.tsx      (Dynamic animated dialogue / quote captions)
│   │   ├── SanaOutroCard.tsx      (Signature branded ending with Instagram CTA)
│   │   ├── SanaFoundationTestReel.tsx (Verified technical foundation test composition)
│   │   └── index.ts               (Component exports)
│   │
│   └── Root.tsx                   (Central composition registry)
```

---

## 2. Core Remotion Principles

1. **Native Video Rendering:** Video clips are loaded via `OffthreadVideo` or `<Video>` wrapped inside `SanaVideoLayer`, ensuring frame-accurate playback and GPU-accelerated decoding.
2. **Safe Zone Compliance:** All visual overlays (titles, subtitles, badges) strictly enforce Instagram Reels safe margins:
   - Top Margin: $\ge 220\text{px}$ (avoids top handle & audio pill)
   - Bottom Margin: $\ge 280\text{px}$ (avoids account handle, audio bar, and caption area)
   - Lateral Margins: $\ge 64\text{px}$ (avoids right-side like/share/comment icons)
3. **Smooth Physics-Based Springs:** Motion graphics and text elements use subtle, damped Remotion spring physics (`damping: 18, stiffness: 100`) to evoke cinematic elegance rather than jarring bouncy popups.
4. **Independent Compositions:** Each Reel is registered as an independent `<Composition>` in `Root.tsx`, allowing isolated, fast rendering without affecting other studio projects.
