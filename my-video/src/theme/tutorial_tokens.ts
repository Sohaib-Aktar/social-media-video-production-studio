/**
 * Design Tokens & Visual Standards for AI-Powered Tutorial Video Studio
 * Aesthetic: Dark navy, electric cyan, high-energy orange, isometric 3D.
 */

export const TUTORIAL_COLORS = {
  // Foundations
  background: "#080D1A",
  backgroundDeep: "#050811",
  backgroundGradient: "radial-gradient(ellipse at 50% 30%, #0F1B2F 0%, #080D1A 85%)",
  surface: "#0E1726",
  surfaceCard: "#131F37",
  surfaceGlass: "rgba(14, 23, 38, 0.88)",
  surfacePill: "rgba(15, 23, 42, 0.90)",

  // Brand Accents
  cyanPrimary: "#00F2FE",
  cyanSecondary: "#05D5E8",
  cyanMuted: "#0284C7",
  cyanGlow: "rgba(0, 242, 254, 0.40)",
  cyanBorder: "rgba(0, 242, 254, 0.35)",

  orangeAccent: "#FF6B35",
  orangeSecondary: "#FFAA00",
  orangeGlow: "rgba(255, 107, 53, 0.45)",
  orangeBorder: "rgba(255, 107, 53, 0.40)",

  greenSuccess: "#10B981",
  greenGlow: "rgba(16, 185, 129, 0.40)",

  redDanger: "#EF4444",
  redGlow: "rgba(239, 68, 68, 0.45)",

  // Isometric Shading Tones
  isoTop: "#1A2A47",
  isoLeft: "#131F37",
  isoRight: "#0F182B",
  isoDiskPlatter: "#1E293B",
  isoDiskRim: "#334155",

  // Wires, Paths & Grid Lines
  wireMuted: "rgba(148, 163, 184, 0.30)",
  wireActiveCyan: "#00F2FE",
  wireActiveOrange: "#FF6B35",
  gridLines: "rgba(0, 242, 254, 0.10)",

  // Typography
  textWhite: "#FFFFFF",
  textOffWhite: "#F8FAFC",
  textSlate: "#94A3B8",
  textDim: "#64748B",
  textDark: "#080D1A",
} as const;

export const TUTORIAL_FONTS = {
  headings: "'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif",
  mono: "'JetBrains Mono', 'Fira Code', 'Menlo', 'Courier New', monospace",
  bengali: "'Noto Sans Bengali', 'Hind Siliguri', 'Inter', sans-serif",
} as const;

export const TUTORIAL_SPRINGS = {
  // Snappy spring for data packets, pills, and highlight triggers
  snappy: {
    damping: 14,
    stiffness: 150,
    mass: 0.8,
  },
  // Smooth physical easing for large isometric diagrams and server chassis
  smooth: {
    damping: 20,
    stiffness: 95,
    mass: 1.1,
  },
  // High-energy celebration / commit pulse
  pulse: {
    damping: 12,
    stiffness: 180,
    mass: 0.7,
  },
} as const;

export const TUTORIAL_CANVAS = {
  vertical: {
    width: 1080,
    height: 1920,
    aspectRatio: "9:16",
    safeZones: {
      topPadding: 220,
      bottomPadding: 320,
      leftPadding: 60,
      rightPadding: 60,
      contentMinY: 220,
      contentMaxY: 1600,
    },
    headerY: 250,
    chapterNavY: 1740,
    watermarkY: 1840,
  },
  landscape: {
    width: 1920,
    height: 1080,
    aspectRatio: "16:9",
    safeZones: {
      topPadding: 60,
      bottomPadding: 100,
      leftPadding: 80,
      rightPadding: 80,
      contentMinY: 80,
      contentMaxY: 980,
    },
    headerY: 80,
    chapterNavY: 980,
    watermarkY: 1020,
  },
} as const;
