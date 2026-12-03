import React from "react";
import {
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import {
  SANA_COLORS,
  SANA_FONTS,
  SANA_SPRING_PRESETS,
  SANA_IDENTITY,
} from "../theme/sana_tokens";

export interface SanaOutroCardProps {
  startFrame: number;
  durationInFrames?: number;
  customCallToAction?: string;
}

/**
 * SanaOutroCard — Editorial end card for Sana AI Influencer Reels.
 *
 * Features:
 * - Brand handle @sana.kolkata
 * - Tagline "Kolkata • Stories • Handloom"
 * - Terracotta / Marigold accent detailing
 * - Centered layout with full safe zone clearance
 */
export const SanaOutroCard: React.FC<SanaOutroCardProps> = ({
  startFrame,
  durationInFrames = 60, // 2 seconds
  customCallToAction = "Follow for daily stories",
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const relFrame = frame - startFrame;
  if (relFrame < 0) {
    return null;
  }

  const enterProgress = spring({
    frame: relFrame,
    fps,
    config: SANA_SPRING_PRESETS.smooth,
  });

  const cardOpacity = interpolate(enterProgress, [0, 1], [0, 1]);
  const cardScale = interpolate(enterProgress, [0, 1], [0.92, 1]);

  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        backgroundColor: "rgba(18, 14, 13, 0.85)",
        backdropFilter: "blur(20px)",
        display: "flex",
        flexDirection: "column",
        justifyContent: "center",
        alignItems: "center",
        zIndex: 100,
        opacity: cardOpacity,
      }}
    >
      <div
        style={{
          transform: `scale(${cardScale})`,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: 20,
          padding: "40px 48px",
          backgroundColor: SANA_COLORS.surfaceDark,
          border: `1px solid ${SANA_COLORS.borderGold}`,
          borderRadius: 24,
          boxShadow: "0 20px 50px rgba(0,0,0,0.6)",
          maxWidth: 720,
          textAlign: "center",
        }}
      >
        {/* Decorative Heritage Motif */}
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: 12,
          }}
        >
          <div
            style={{
              width: 32,
              height: 2,
              backgroundColor: SANA_COLORS.terracotta,
            }}
          />
          <div
            style={{
              width: 10,
              height: 10,
              transform: "rotate(45deg)",
              backgroundColor: SANA_COLORS.marigoldMustard,
            }}
          />
          <div
            style={{
              width: 32,
              height: 2,
              backgroundColor: SANA_COLORS.terracotta,
            }}
          />
        </div>

        {/* Name */}
        <h2
          style={{
            margin: 0,
            fontFamily: SANA_FONTS.editorial,
            fontSize: 48,
            fontWeight: 700,
            color: SANA_COLORS.textPrimary,
            letterSpacing: -0.5,
          }}
        >
          {SANA_IDENTITY.name}
        </h2>

        {/* Handle Pill */}
        <div
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: 8,
            padding: "8px 20px",
            backgroundColor: SANA_COLORS.surfaceGlass,
            border: `1px solid ${SANA_COLORS.borderTerracotta}`,
            borderRadius: 30,
          }}
        >
          <span
            style={{
              fontFamily: SANA_FONTS.body,
              fontSize: 24,
              fontWeight: 600,
              color: SANA_COLORS.marigoldMustard,
              letterSpacing: 0.5,
            }}
          >
            {SANA_IDENTITY.handle}
          </span>
        </div>

        {/* Tagline */}
        <p
          style={{
            margin: "4px 0 0 0",
            fontFamily: SANA_FONTS.body,
            fontSize: 20,
            fontWeight: 400,
            color: SANA_COLORS.textMuted,
            letterSpacing: 1.5,
            textTransform: "uppercase",
          }}
        >
          {SANA_IDENTITY.tagline}
        </p>

        {/* Call to action */}
        <div
          style={{
            marginTop: 12,
            paddingTop: 16,
            borderTop: `1px solid ${SANA_COLORS.borderSubtle}`,
            width: "100%",
          }}
        >
          <span
            style={{
              fontFamily: SANA_FONTS.body,
              fontSize: 18,
              fontWeight: 500,
              color: SANA_COLORS.vintageLinen,
              opacity: 0.85,
            }}
          >
            {customCallToAction}
          </span>
        </div>
      </div>
    </div>
  );
};
