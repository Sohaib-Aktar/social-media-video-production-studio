/**
 * Design Tokens & Safe-Zone Constants for Jamaati Reels & Posts
 * Brand Identity: Forest Green (#07291F), Warm Ivory (#FFF1D9), Muted Gold (#D8AB58)
 */

export const JAMAATI_COLORS = {
  forestGreen: "#07291F",
  forestLight: "#0B3529",
  forestCard: "rgba(11, 53, 41, 0.92)",
  ivory: "#FFF1D9",
  ivorySoft: "rgba(255, 241, 217, 0.88)",
  mutedGold: "#D8AB58",
  mutedGoldSoft: "rgba(216, 171, 88, 0.38)",
  cardShadow: "rgba(0, 0, 0, 0.52)",
} as const;

export const JAMAATI_FONTS = {
  editorial:
    "'Poppins', 'Inter', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif",
} as const;

export const JAMAATI_SAFE_ZONE = {
  top: 225,
  bottom: 380,
  left: 72,
  right: 170,
} as const;
