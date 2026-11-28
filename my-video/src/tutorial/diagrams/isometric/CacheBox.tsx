import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { TUTORIAL_COLORS, TUTORIAL_FONTS, TUTORIAL_SPRINGS } from "../../../theme/tutorial_tokens";
import { CacheBoxProps } from "../../types";

export const CacheBox: React.FC<CacheBoxProps> = ({
  x,
  y,
  width = 110,
  height = 50,
  label = "Cache",
  status = "idle",
  startFrame = 0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const relFrame = Math.max(0, frame - startFrame);
  const enterScale = spring({
    frame: relFrame,
    fps,
    config: TUTORIAL_SPRINGS.snappy,
  });

  if (frame < startFrame) return null;

  const dx = width * 0.866;
  const dy = width * 0.5;

  let strokeColor: string = TUTORIAL_COLORS.orangeAccent;
  let glowColor: string = TUTORIAL_COLORS.orangeGlow;
  let boltColor: string = TUTORIAL_COLORS.orangeSecondary;

  if (status === "hit") {
    strokeColor = TUTORIAL_COLORS.greenSuccess;
    glowColor = TUTORIAL_COLORS.greenGlow;
    boltColor = TUTORIAL_COLORS.greenSuccess;
  } else if (status === "miss") {
    strokeColor = TUTORIAL_COLORS.redDanger;
    glowColor = TUTORIAL_COLORS.redGlow;
    boltColor = TUTORIAL_COLORS.redDanger;
  }

  return (
    <g
      transform={`translate(${x}, ${y}) scale(${enterScale})`}
      style={{
        filter: `drop-shadow(0 0 16px ${glowColor})`,
        opacity: Math.min(1, enterScale),
      }}
    >
      {/* 1. Top Rhombus Face */}
      <polygon
        points={`
          0,${-dy}
          ${dx},0
          0,${dy}
          ${-dx},0
        `}
        fill="rgba(255, 107, 53, 0.12)"
        stroke={strokeColor}
        strokeWidth="2"
      />

      {/* 2. Left Wall */}
      <polygon
        points={`
          ${-dx},0
          0,${dy}
          0,${dy + height}
          ${-dx},${height}
        `}
        fill="rgba(15, 27, 47, 0.85)"
        stroke={strokeColor}
        strokeWidth="2"
      />

      {/* 3. Right Wall */}
      <polygon
        points={`
          0,${dy}
          ${dx},0
          ${dx},${height}
          0,${dy + height}
        `}
        fill="rgba(11, 20, 36, 0.92)"
        stroke={strokeColor}
        strokeWidth="2"
      />

      {/* 4. Glowing Centered Lightning Bolt Glyph on Top Face */}
      <g transform="translate(0, 0) scale(1.1)">
        <polygon
          points="-4,-14 6,-14 -1,-2 8,-2 -6,14 -1,2 -7,2"
          fill={boltColor}
          filter={`drop-shadow(0 0 8px ${glowColor})`}
        />
      </g>

      {/* 5. Label */}
      {label && (
        <text
          x={dx + 24}
          y={dy / 2 + height / 2 + 5}
          textAnchor="start"
          fill={TUTORIAL_COLORS.textWhite}
          fontFamily={TUTORIAL_FONTS.mono}
          fontSize="20"
          fontWeight="600"
          letterSpacing="1"
        >
          {label}
        </text>
      )}
    </g>
  );
};
