import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { TUTORIAL_COLORS, TUTORIAL_FONTS, TUTORIAL_SPRINGS } from "../../../theme/tutorial_tokens";
import { ServerRackProps } from "../../types";

export const ServerRack: React.FC<ServerRackProps> = ({
  x,
  y,
  width = 90,
  height = 140,
  slotCount = 5,
  label = "Server",
  status = "idle",
  startFrame = 0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const relFrame = Math.max(0, frame - startFrame);
  const enterScale = spring({
    frame: relFrame,
    fps,
    config: TUTORIAL_SPRINGS.smooth,
  });

  if (frame < startFrame) return null;

  // Isometric geometric constants (30-degree angles)
  const dx = width * 0.866; // cos(30 deg)
  const dy = width * 0.5;   // sin(30 deg)

  let ledColor: string = TUTORIAL_COLORS.cyanPrimary;
  let strokeColor: string = TUTORIAL_COLORS.cyanBorder;
  let glowColor: string = TUTORIAL_COLORS.cyanGlow;

  if (status === "writing") {
    ledColor = TUTORIAL_COLORS.orangeAccent;
    strokeColor = TUTORIAL_COLORS.orangeBorder;
    glowColor = TUTORIAL_COLORS.orangeGlow;
  } else if (status === "failed") {
    ledColor = TUTORIAL_COLORS.redDanger;
    strokeColor = TUTORIAL_COLORS.redDanger;
    glowColor = TUTORIAL_COLORS.redGlow;
  }

  return (
    <g
      transform={`translate(${x}, ${y}) scale(${enterScale})`}
      style={{
        filter: `drop-shadow(0 0 14px ${glowColor})`,
        opacity: Math.min(1, enterScale),
      }}
    >
      {/* 1. Isometric Top Rhombus */}
      <polygon
        points={`
          0,${-dy}
          ${dx},0
          0,${dy}
          ${-dx},0
        `}
        fill={TUTORIAL_COLORS.isoTop}
        stroke={strokeColor}
        strokeWidth="1.8"
      />

      {/* 2. Left Side Wall */}
      <polygon
        points={`
          ${-dx},0
          0,${dy}
          0,${dy + height}
          ${-dx},${height}
        `}
        fill={TUTORIAL_COLORS.isoLeft}
        stroke={strokeColor}
        strokeWidth="1.8"
      />

      {/* 3. Right Front Face (Server Bay Slots) */}
      <polygon
        points={`
          0,${dy}
          ${dx},0
          ${dx},${height}
          0,${dy + height}
        `}
        fill={TUTORIAL_COLORS.isoRight}
        stroke={strokeColor}
        strokeWidth="1.8"
      />

      {/* 4. Horizontal Slot LEDs on Right Face */}
      {Array.from({ length: slotCount }).map((_, i) => {
        const slotStep = height / (slotCount + 1);
        const slotY = dy + (i + 1) * slotStep;
        const ledX1 = dx * 0.2;
        const ledY1 = slotY - dy * 0.2;
        const ledX2 = dx * 0.8;
        const ledY2 = slotY - dy * 0.8;

        // Subtle deterministic LED blink
        const ledBlink = ((relFrame + i * 8) % 40) > 15;

        return (
          <line
            key={i}
            x1={ledX1}
            y1={ledY1}
            x2={ledX2}
            y2={ledY2}
            stroke={ledBlink ? ledColor : TUTORIAL_COLORS.wireMuted}
            strokeWidth="3"
            strokeLinecap="round"
          />
        );
      })}

      {/* 5. Left Face Horizontal Air Vents */}
      {Array.from({ length: slotCount }).map((_, i) => {
        const slotStep = height / (slotCount + 1);
        const slotY = dy + (i + 1) * slotStep;
        const ventX1 = -dx * 0.8;
        const ventY1 = slotY - dy * 0.8;
        const ventX2 = -dx * 0.2;
        const ventY2 = slotY - dy * 0.2;

        return (
          <line
            key={`vent-${i}`}
            x1={ventX1}
            y1={ventY1}
            x2={ventX2}
            y2={ventY2}
            stroke="rgba(0, 242, 254, 0.2)"
            strokeWidth="1.5"
            strokeLinecap="round"
          />
        );
      })}

      {/* Server Label Below */}
      {label && (
        <text
          x="0"
          y={dy + height + 30}
          textAnchor="middle"
          fill={TUTORIAL_COLORS.textWhite}
          fontFamily={TUTORIAL_FONTS.mono}
          fontSize="18"
          fontWeight="600"
          letterSpacing="0.8"
        >
          {label}
        </text>
      )}
    </g>
  );
};
