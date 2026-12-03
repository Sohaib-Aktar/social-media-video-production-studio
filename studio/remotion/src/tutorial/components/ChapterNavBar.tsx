import React from "react";
import { TUTORIAL_COLORS, TUTORIAL_FONTS, TUTORIAL_CANVAS } from "../../theme/tutorial_tokens";
import { ChapterNavProps } from "../types";

export const ChapterNavBar: React.FC<ChapterNavProps> = ({
  chapters,
  currentFrame,
  seriesWatermark,
  layout = "vertical",
}) => {
  const isVertical = layout === "vertical";
  const canvasConfig = isVertical ? TUTORIAL_CANVAS.vertical : TUTORIAL_CANVAS.landscape;

  const navY = canvasConfig.chapterNavY;
  const leftX = canvasConfig.safeZones.leftPadding + 10;
  const rightX = canvasConfig.safeZones.rightPadding + 10;

  // Determine active chapter based on currentFrame
  const activeChapter = chapters.find(
    (ch) =>
      currentFrame >= ch.startFrame &&
      currentFrame < ch.startFrame + ch.durationInFrames
  ) || chapters[0];

  return (
    <div
      style={{
        position: "absolute",
        top: navY,
        left: leftX,
        right: rightX,
        display: "flex",
        flexDirection: "column",
        gap: 12,
        zIndex: 50,
      }}
    >
      {/* 1. Multi-Segment Chapter Tabs */}
      <div
        style={{
          display: "flex",
          width: "100%",
          gap: 12,
          alignItems: "flex-end",
        }}
      >
        {chapters.map((ch) => {
          const isActive = ch.id === activeChapter?.id;

          return (
            <div
              key={ch.id}
              style={{
                flex: 1,
                display: "flex",
                flexDirection: "column",
                gap: 8,
              }}
            >
              {/* Top Accent Indicator Bar */}
              <div
                style={{
                  height: isActive ? 4 : 2,
                  borderRadius: 2,
                  backgroundColor: isActive
                    ? TUTORIAL_COLORS.cyanPrimary
                    : "rgba(148, 163, 184, 0.2)",
                  boxShadow: isActive ? `0 0 10px ${TUTORIAL_COLORS.cyanGlow}` : "none",
                  transition: "all 0.3s ease",
                }}
              />

              {/* Chapter Title */}
              <div
                style={{
                  fontFamily: TUTORIAL_FONTS.mono,
                  fontSize: isVertical ? 15 : 13,
                  fontWeight: isActive ? 700 : 500,
                  color: isActive ? TUTORIAL_COLORS.textWhite : TUTORIAL_COLORS.textDim,
                  textAlign: "center",
                  whiteSpace: "nowrap",
                  overflow: "hidden",
                  textOverflow: "ellipsis",
                }}
              >
                {ch.title}
              </div>
            </div>
          );
        })}
      </div>

      {/* 2. Watermark / Episode Metadata */}
      {seriesWatermark && (
        <div
          style={{
            alignSelf: "flex-end",
            fontFamily: TUTORIAL_FONTS.mono,
            fontSize: isVertical ? 13 : 11,
            color: TUTORIAL_COLORS.textDim,
            letterSpacing: 1,
            textTransform: "uppercase",
            marginTop: 4,
          }}
        >
          {seriesWatermark}
        </div>
      )}
    </div>
  );
};
