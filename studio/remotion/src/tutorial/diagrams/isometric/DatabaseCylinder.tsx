import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { TUTORIAL_COLORS, TUTORIAL_FONTS, TUTORIAL_SPRINGS } from "../../../theme/tutorial_tokens";
import { DatabaseCylinderProps } from "../../types";

export const DatabaseCylinder: React.FC<DatabaseCylinderProps> = ({
  x,
  y,
  radiusX = 90,
  radiusY = 32,
  height = 90,
  diskCount = 3,
  label = "Database",
  sublabel,
  status = "normal",
  startFrame = 0,
  pulse = false,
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

  // Status Colors
  let strokeColor: string = TUTORIAL_COLORS.cyanPrimary;
  let glowColor: string = TUTORIAL_COLORS.cyanGlow;
  let fillColor: string = TUTORIAL_COLORS.isoLeft;
  let topColor: string = TUTORIAL_COLORS.isoTop;

  if (status === "write") {
    strokeColor = TUTORIAL_COLORS.orangeAccent;
    glowColor = TUTORIAL_COLORS.orangeGlow;
    topColor = "#2D1A15";
  } else if (status === "failed") {
    strokeColor = TUTORIAL_COLORS.redDanger;
    glowColor = TUTORIAL_COLORS.redGlow;
    topColor = "#2A1015";
  } else if (status === "replica") {
    strokeColor = TUTORIAL_COLORS.cyanSecondary;
    glowColor = "rgba(5, 213, 232, 0.25)";
  }

  // Deterministic pulse (periodic glow breathing)
  const pulseFactor = pulse ? 1 + 0.08 * Math.sin((relFrame * 6 * Math.PI) / fps) : 1;
  const currentRx = radiusX * pulseFactor;
  const currentRy = radiusY * pulseFactor;

  const diskHeight = height / diskCount;

  return (
    <g
      transform={`translate(${x}, ${y}) scale(${enterScale})`}
      style={{
        filter: `drop-shadow(0 0 16px ${glowColor})`,
        opacity: Math.min(1, enterScale),
      }}
    >
      {/* Stacked Disk Platters from bottom to top */}
      {Array.from({ length: diskCount }).map((_, i) => {
        const diskY = i * diskHeight;
        const isTop = i === 0;

        return (
          <g key={i} transform={`translate(0, ${diskY})`}>
            {/* Cylinder Body Wall */}
            <path
              d={`
                M ${-currentRx} 0
                A ${currentRx} ${currentRy} 0 0 0 ${currentRx} 0
                L ${currentRx} ${diskHeight}
                A ${currentRx} ${currentRy} 0 0 1 ${-currentRx} ${diskHeight}
                Z
              `}
              fill={fillColor}
              stroke={strokeColor}
              strokeWidth="2"
              strokeDasharray={status === "failed" ? "6,4" : "none"}
            />

            {/* Disk Divider Ring */}
            <ellipse
              cx="0"
              cy={diskHeight}
              rx={currentRx}
              ry={currentRy}
              fill="none"
              stroke={strokeColor}
              strokeWidth="1.5"
              strokeDasharray={status === "failed" ? "6,4" : "none"}
              opacity={0.8}
            />

            {/* Top Cap (rendered only on the topmost disk) */}
            {isTop && (
              <ellipse
                cx="0"
                cy="0"
                rx={currentRx}
                ry={currentRy}
                fill={topColor}
                stroke={strokeColor}
                strokeWidth="2.5"
                strokeDasharray={status === "failed" ? "6,4" : "none"}
              />
            )}
          </g>
        );
      })}

      {/* Primary Label */}
      {label && (
        <text
          x="0"
          y={height + currentRy + 32}
          textAnchor="middle"
          fill={TUTORIAL_COLORS.textWhite}
          fontFamily={TUTORIAL_FONTS.mono}
          fontSize="22"
          fontWeight="600"
          letterSpacing="1"
        >
          {label}
        </text>
      )}

      {/* Sublabel / Tag */}
      {sublabel && (
        <text
          x="0"
          y={height + currentRy + 58}
          textAnchor="middle"
          fill={status === "write" ? TUTORIAL_COLORS.orangeSecondary : TUTORIAL_COLORS.cyanSecondary}
          fontFamily={TUTORIAL_FONTS.mono}
          fontSize="16"
          letterSpacing="1"
        >
          {sublabel}
        </text>
      )}
    </g>
  );
};
