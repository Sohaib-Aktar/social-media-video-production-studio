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
  SANA_CANVAS,
} from "../theme/sana_tokens";

export interface SanaTitleBannerProps {
  seriesName?: string;     // e.g. "CALCUTTA IN A TEACUP", "CHAPTERS & COFFEE"
  title: string;          // Primary hook (English only)
  subtitle?: string;       // Secondary contextual line (English only)
  startFrame?: number;
  durationInFrames?: number;
}

/**
 * SanaTitleBanner — Elegant editorial header banner for Sana Reels.
 *
 * Placed securely within Instagram Safe Zone:
 * Starts below topPadding (220px) to clear IG profile/search UI.
 */
export const SanaTitleBanner: React.FC<SanaTitleBannerProps> = ({
  seriesName,
  title,
  subtitle,
  startFrame = 0,
  durationInFrames = 90, // 3 seconds standard
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const relFrame = frame - startFrame;
  if (relFrame < 0 || relFrame > durationInFrames) {
    return null;
  }

  // Smooth entrance spring
  const enterProgress = spring({
    frame: relFrame,
    fps,
    config: SANA_SPRING_PRESETS.smooth,
  });

  // Smooth exit fade in the last 15 frames
  const exitProgress = interpolate(
    relFrame,
    [durationInFrames - 15, durationInFrames],
    [1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  const opacity = enterProgress * exitProgress;
  const translateY = interpolate(enterProgress, [0, 1], [-25, 0]);

  return (
    <div
      style={{
        position: "absolute",
        top: SANA_CANVAS.safeZones.topPadding + 20, // 240px from top (well clear of IG header)
        left: SANA_CANVAS.safeZones.leftPadding,
        right: SANA_CANVAS.safeZones.rightPadding,
        opacity,
        transform: `translateY(${translateY}px)`,
        display: "flex",
        flexDirection: "column",
        alignItems: "flex-start",
        gap: 10,
        zIndex: 50,
      }}
    >
      {/* Series Pill Badge */}
      {seriesName && (
        <div
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: 8,
            padding: "6px 16px",
            backgroundColor: SANA_COLORS.surfaceGlass,
            border: `1px solid ${SANA_COLORS.borderGold}`,
            borderRadius: 24,
            backdropFilter: "blur(12px)",
          }}
        >
          <div
            style={{
              width: 8,
              height: 8,
              borderRadius: "50%",
              backgroundColor: SANA_COLORS.marigoldMustard,
              boxShadow: `0 0 10px ${SANA_COLORS.marigoldGlow}`,
            }}
          />
          <span
            style={{
              fontFamily: SANA_FONTS.body,
              fontSize: 18,
              fontWeight: 600,
              letterSpacing: 2.5,
              textTransform: "uppercase",
              color: SANA_COLORS.marigoldMustard,
            }}
          >
            {seriesName}
          </span>
        </div>
      )}

      {/* Main Editorial Title Card */}
      <div
        style={{
          backgroundColor: SANA_COLORS.surfaceDark,
          borderLeft: `4px solid ${SANA_COLORS.terracotta}`,
          borderRadius: "0 16px 16px 0",
          padding: "16px 24px",
          backdropFilter: "blur(16px)",
          boxShadow: "0 10px 30px rgba(0,0,0,0.45)",
          maxWidth: "92%",
        }}
      >
        <h1
          style={{
            margin: 0,
            fontFamily: SANA_FONTS.editorial,
            fontSize: 44,
            fontWeight: 700,
            lineHeight: 1.22,
            color: SANA_COLORS.textPrimary,
            letterSpacing: -0.5,
          }}
        >
          {title}
        </h1>

        {subtitle && (
          <p
            style={{
              margin: "8px 0 0 0",
              fontFamily: SANA_FONTS.body,
              fontSize: 22,
              fontWeight: 400,
              color: SANA_COLORS.textMuted,
              lineHeight: 1.35,
            }}
          >
            {subtitle}
          </p>
        )}
      </div>
    </div>
  );
};
