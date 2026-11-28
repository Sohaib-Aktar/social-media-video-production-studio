# TUTORIAL VIDEO STUDIO — VISUAL STYLE GUIDE & ANIMATION STANDARDS

**Document Version:** 1.0.0  
**Authority:** Motion Graphics Lead & Remotion Specialist  
**Target Environments:** Remotion 4.0.543 / React 19 / Modern SVG

---

## 1. Color Palette & Lighting Hierarchy

All tutorial animations adhere to an exact dark-mode technical palette:

### Foundations
- `background`: `#080D1A` (Primary Deep Obsidian Navy)
- `backgroundGradient`: `radial-gradient(ellipse at 50% 30%, #0F1B2F 0%, #080D1A 85%)`
- `surface`: `#0E1726` (Floating container / panel surface)
- `surfaceGlass`: `rgba(14, 23, 38, 0.85)` (Frosted backdrop with 16px blur)
- `surfaceCard`: `#131F37` (Active component base)

### Accent Colors
- `cyanPrimary`: `#00F2FE` (Active system component, read path, chapter focus)
- `cyanGlow`: `rgba(0, 242, 254, 0.45)`
- `orangeAccent`: `#FF6B35` (Write operations, mutations, locking, bottlenecks)
- `orangeGlow`: `rgba(255, 107, 53, 0.45)`
- `greenSuccess`: `#10B981` (Commit success, healthy heartbeat, cache hit)
- `redDanger`: `#EF4444` (Failover, node failure, split-brain alert, cache miss)

### Lines, Wires & Grids
- `wireNormal`: `rgba(148, 163, 184, 0.35)`
- `wireActiveCyan`: `#00F2FE`
- `wireActiveOrange`: `#FF6B35`
- `gridLines`: `rgba(0, 242, 254, 0.12)`

### Typography
- `textWhite`: `#FFFFFF` (Primary active headlines, node titles)
- `textSlate`: `#94A3B8` (Descriptions, secondary properties)
- `textDim`: `#64748B` (Muted chapter labels, inactive states)

---

## 2. Layout, Safe Zones & Responsive Grid

### Vertical Layout (9:16 — 1080×1920)
- **Top Safe Zone (`y = 0 – 220px`):** Reserved for platform UI in social reels.
- **Header Section (`y = 220 – 440px`):** Series tag (`y = 260px`), Main topic title (`y = 310px`), Cyan underline accent (`y = 380px`).
- **Active Diagram Canvas (`y = 440 – 1640px`):** 1200px vertical workspace centered at `x = 540px`.
- **Bottom Navigation Section (`y = 1680 – 1860px`):** Chapter progress bar (`y = 1750px`), Episode watermark (`y = 1820px`).
- **Bottom Safe Zone (`y = 1860 – 1920px`):** Reserved.

### Landscape Layout (16:9 — 1920×1080)
- **Top Header (`y = 60 – 160px`):** Series tag and title aligned top-left.
- **Active Diagram Canvas (`x = 80 – 1440px`, `y = 180 – 940px`):** Wide multi-tier system diagrams.
- **Sidebar / Inspection Panel (`x = 1480 – 1840px`, `y = 180 – 940px`):** Real-time code snippet, terminal log, or query execution window.
- **Bottom Chapter Navigation (`y = 960 – 1040px`):** Horizontal multi-chapter tracker.

---

## 3. Deterministic Animation Standards

All animations are strictly **deterministic and frame-driven**:
- **Zero `Math.random()`:** Random visual behavior is prohibited to ensure 100% reproducible frame rendering across restarts and render nodes.
- **Spring Physics:** Remotion's `spring({ frame, fps, config })` governs all physical entrances:
  - `snappyEntry`: `{ damping: 14, stiffness: 140, mass: 0.8 }` (Pills, badges, packets)
  - `smoothFlow`: `{ damping: 20, stiffness: 90, mass: 1.1 }` (Diagram cards, cylinders)
- **Path Tracing (Connecting Lines):**
  - Animated using SVG `strokeDasharray` and `strokeDashoffset`.
  - Progress calculated via `interpolate(frame, [start, end], [totalLength, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })`.
- **Traveling Data Packets:**
  - Packets loop deterministically using modulo math: `const cycleProgress = ((frame - startFrame) % cycleDuration) / cycleDuration`.
  - Smooth coordinate interpolation along the line vector $(x_1, y_1) \to (x_2, y_2)$.
