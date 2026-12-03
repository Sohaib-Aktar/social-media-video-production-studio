import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { TUTORIAL_COLORS, TUTORIAL_FONTS, TUTORIAL_SPRINGS, TUTORIAL_CANVAS } from "../../theme/tutorial_tokens";
import { HeaderProps } from "../types";

export const TutorialHeader: React.FC<HeaderProps> = ({
  seriesTag,
  title,
  accentKeyword,
  accentColor = TUTORIAL_COLORS.orangeAccent,
  startFrame = 0,
  durationInFrames,
  layout = "vertical",
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const relFrame = Math.max(0, frame - startFrame);
  const enterProgress = spring({
    frame: relFrame,
    fps,
    config: TUTORIAL_SPRINGS.smooth,
  });

  if (frame < startFrame) return null;

  const isVertical = layout === "vertical";
  const canvasConfig = isVertical ? TUTORIAL_CANVAS.vertical : TUTORIAL_CANVAS.landscape;

  const topY = canvasConfig.headerY;
  const leftX = canvasConfig.safeZones.leftPadding + 10;

  // Split title if accent keyword is present
  const renderTitle = () => {
    if (!accentKeyword) {
      return title;
    }
    const parts = title.split(new RegExp(`(${accentKeyword})`, "gi"));
    return parts.map((part, idx) => {
      if (part.toLowerCase() === accentKeyword.toLowerCase()) {
        return (
          <span key={idx} style={{ color: accentColor }}>
            {part}
          </span>
        );
      }
      return <span key={idx}>{part}</span>;
    });
  };

  return (
    <div
      style={{
        position: "absolute",
        top: topY,
        left: leftX,
        right: canvasConfig.safeZones.rightPadding + 10,
        opacity: Math.min(1, enterProgress),
        transform: `translateY(${(1 - enterProgress) * -20}px)`,
        display: "flex",
        flexDirection: "column",
        alignItems: "flex-start",
        gap: 8,
        zIndex: 50,
      }}
    >
      {/* 1. Series / Episode Tag */}
      {seriesTag && (
        <div
          style={{
            fontFamily: TUTORIAL_FONTS.mono,
            fontSize: isVertical ? 20 : 16,
            fontWeight: 700,
            letterSpacing: 1.5,
            color: TUTORIAL_COLORS.cyanPrimary,
            textTransform: "uppercase",
          }}
        >
          {seriesTag}
        </div>
      )}

      {/* 2. Primary Headline */}
      <h1
        style={{
          margin: 0,
          fontFamily: TUTORIAL_FONTS.headings,
          fontSize: isVertical ? 44 : 36,
          fontWeight: 800,
          lineHeight: 1.22,
          color: TUTORIAL_COLORS.textWhite,
          letterSpacing: -0.5,
        }}
      >
        {renderTitle()}
      </h1>

      {/* 3. Solid Accent Rule */}
      <div
        style={{
          width: 80,
          height: 4,
          borderRadius: 2,
          backgroundColor: accentColor,
          marginTop: 6,
          boxShadow: `0 0 12px ${accentColor}`,
        }}
      />
    </div>
  );
};
