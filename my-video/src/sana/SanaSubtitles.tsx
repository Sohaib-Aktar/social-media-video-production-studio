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

export interface SubtitleCue {
  text: string;           // English caption text
  startFrame: number;
  durationInFrames: number;
  emphasis?: string;      // Optional word or phrase to highlight in marigold/terracotta
}

export interface SanaSubtitlesProps {
  cues: SubtitleCue[];
}

/**
 * SanaSubtitles — Animated caption layer for Sana Reels.
 *
 * Enforces:
 * 1. English-only on-screen text rule.
 * 2. Instagram bottom safe-zone clearance (strictly positioned above bottomPadding 340px).
 * 3. High contrast readability against complex video backgrounds.
 */
export const SanaSubtitles: React.FC<SanaSubtitlesProps> = ({ cues }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Find active cue
  const activeCue = cues.find(
    (cue) =>
      frame >= cue.startFrame &&
      frame < cue.startFrame + cue.durationInFrames
  );

  if (!activeCue) {
    return null;
  }

  const relFrame = frame - activeCue.startFrame;

  // Spring entrance
  const enterScale = spring({
    frame: relFrame,
    fps,
    config: SANA_SPRING_PRESETS.badgeSlide,
  });

  // Fade out in last 8 frames
  const exitOpacity = interpolate(
    relFrame,
    [activeCue.durationInFrames - 8, activeCue.durationInFrames],
    [1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  const opacity = Math.min(enterScale, exitOpacity);

  // Parse text for optional emphasis highlighting
  const renderText = () => {
    if (!activeCue.emphasis) {
      return activeCue.text;
    }

    const parts = activeCue.text.split(new RegExp(`(${activeCue.emphasis})`, "gi"));
    return parts.map((part, i) => {
      if (part.toLowerCase() === activeCue.emphasis?.toLowerCase()) {
        return (
          <span
            key={i}
            style={{
              color: SANA_COLORS.marigoldMustard,
              fontWeight: 700,
              textDecoration: "underline",
              textDecorationColor: SANA_COLORS.terracotta,
              textUnderlineOffset: 4,
            }}
          >
            {part}
          </span>
        );
      }
      return <span key={i}>{part}</span>;
    });
  };

  return (
    <div
      style={{
        position: "absolute",
        // Positioned 370px above bottom, well clear of Instagram 340px bottom UI
        bottom: SANA_CANVAS.safeZones.bottomPadding + 30,
        left: SANA_CANVAS.safeZones.leftPadding + 20,
        right: SANA_CANVAS.safeZones.rightPadding + 20,
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        zIndex: 60,
      }}
    >
      <div
        style={{
          opacity,
          transform: `scale(${interpolate(enterScale, [0, 1], [0.94, 1])})`,
          backgroundColor: SANA_COLORS.surfaceDark,
          border: `1px solid ${SANA_COLORS.borderSubtle}`,
          borderRadius: 18,
          padding: "14px 28px",
          backdropFilter: "blur(14px)",
          boxShadow: "0 8px 24px rgba(0,0,0,0.5)",
          textAlign: "center",
          maxWidth: "88%",
        }}
      >
        <p
          style={{
            margin: 0,
            fontFamily: SANA_FONTS.body,
            fontSize: 28,
            fontWeight: 600,
            color: SANA_COLORS.textPrimary,
            lineHeight: 1.35,
            letterSpacing: 0.2,
          }}
        >
          {renderText()}
        </p>
      </div>
    </div>
  );
};
