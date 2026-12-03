/**
 * Design Tokens & Visual Standards for SANA — AI Influencer
 * Project: Sana Mukherjee (@sana.kolkata)
 * Aesthetic: Warm, cinematic, literary Calcutta heritage, handloom elegance.
 */

export const SANA_COLORS = {
  // Foundations
  background: "#120E0D",       // Deep Ink / Rich Espresso Charcoal
  surfaceDark: "rgba(18, 14, 13, 0.88)",
  surfaceGlass: "rgba(28, 22, 20, 0.72)",
  surfaceLinen: "rgba(248, 246, 240, 0.94)",

  // Brand Accents — Warm Heritage
  terracotta: "#B84A39",       // Bankura Brick / Terracotta
  terracottaDark: "#8F3527",
  terracottaGlow: "rgba(184, 74, 57, 0.45)",
  marigoldMustard: "#E5A823",  // Kolkata Genda Phool / Marigold Mustard
  marigoldGlow: "rgba(229, 168, 35, 0.40)",
  chaiAmber: "#D97706",        // Clay-cup Cha Warmth

  // Soft Secondary
  vintageLinen: "#F8F6F0",     // Handloom Cotton / Off-White
  warmCream: "#FFF9F0",
  hooghlyMist: "#A8B2B8",      // Soft river dawn grey

  // Typography
  textPrimary: "#F8F6F0",      // High-contrast clean off-white
  textCharcoal: "#120E0D",     // For bright linen pills
  textMuted: "rgba(248, 246, 240, 0.75)",
  textDim: "rgba(248, 246, 240, 0.45)",

  // Borders & Dividers
  borderGold: "rgba(229, 168, 35, 0.35)",
  borderTerracotta: "rgba(184, 74, 57, 0.30)",
  borderSubtle: "rgba(248, 246, 240, 0.12)",
} as const;

export const SANA_FONTS = {
  // Editorial Serif for Titles & Series Headers
  editorial: "'Playfair Display', 'Cinzel', 'Georgia', 'Times New Roman', serif",
  // Clean Sans-Serif for Subtitles, Captions & Badges (English Only)
  body: "'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif",
  // Metadata & Timestamp
  mono: "'JetBrains Mono', 'Menlo', 'Courier New', monospace",
} as const;

export const SANA_SPRING_PRESETS = {
  // Fluid, non-bouncy editorial easing for lifestyle Reels
  smooth: {
    damping: 18,
    stiffness: 100,
    mass: 1.0,
  },
  // Gentle floating motion for titles and series tags
  gentleFloat: {
    damping: 22,
    stiffness: 85,
    mass: 1.1,
  },
  // Snappy yet elegant badge slide
  badgeSlide: {
    damping: 16,
    stiffness: 130,
    mass: 0.9,
  },
} as const;

export const SANA_CANVAS = {
  width: 1080,
  height: 1920,
  fps: 30,
  aspectRatio: "9:16",
  // Instagram Reel Safe Zones (in pixels on a 1080x1920 canvas)
  safeZones: {
    topPadding: 220,     // Clear profile bar and audio attribution
    bottomPadding: 340,  // Clear caption tray, engagement icons, and audio ticker
    leftPadding: 60,
    rightPadding: 120,   // Clear like/comment/share icons
    contentMinY: 220,
    contentMaxY: 1580,
  },
} as const;

export const SANA_IDENTITY = {
  name: "Sana Mukherjee",
  displayName: "Sana",
  liveHandle: "@sana4.934",
  editorialHandle: "@sana.kolkata",
  handle: "@sana4.934", // Ground truth handle from Instagram screenshot
  bioLine1: "Bengali soul - little everyday stories 🌿",
  bioLine2: "Music, places & a little humour",
  tagline: "Kolkata • Stories • Handloom",
  location: "Kolkata, West Bengal",
  age: 24,
  // Permanent Anatomical Canon
  beautyMark: {
    location: "Left cheek (1.5cm below outer corner of left eye)",
    viewerOrientationInFrontalShots: "Viewer's RIGHT",
    mirroringAllowed: false,
  },
  bindi: {
    traditionalAttire: "Small crimson circular bindi centered on forehead",
    casualAttire: "Bare forehead (no bindi)",
  },
} as const;
