import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { TUTORIAL_COLORS, TUTORIAL_FONTS, TUTORIAL_SPRINGS } from "../../../theme/tutorial_tokens";
import { DiskPageGridProps } from "../../types";

export const DiskPageGrid: React.FC<DiskPageGridProps> = ({
  x,
  y,
  gridSize = 4,
  activePageIndex = 6,
  label = "Disk Storage Engine",
  metricText = "Random I/O Bottleneck",
  startFrame = 0,
  mode = "random_io",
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

  const tileSize = 32;
  const tileSpacing = 10;
  const cos30 = 0.866;
  const sin30 = 0.5;

  const toIso = (gx: number, gy: number) => {
    const px = (gx - gy) * cos30;
    const py = (gx + gy) * sin30;
    return { px, py };
  };

  const totalTiles = gridSize * gridSize;

  return (
    <g
      transform={`translate(${x}, ${y}) scale(${enterScale})`}
      style={{
        filter: `drop-shadow(0 0 16px ${TUTORIAL_COLORS.orangeGlow})`,
        opacity: Math.min(1, enterScale),
      }}
    >
      {/* Isometric Grid of Disk Pages */}
      {Array.from({ length: totalTiles }).map((_, idx) => {
        const col = idx % gridSize;
        const row = Math.floor(idx / gridSize);

        const gx = (col - (gridSize - 1) / 2) * (tileSize + tileSpacing);
        const gy = (row - (gridSize - 1) / 2) * (tileSize + tileSpacing);

        const center = toIso(gx, gy);

        const isActive = idx === activePageIndex || (mode === "random_io" && (idx === 3 || idx === 10));
        const p0 = toIso(gx - tileSize / 2, gy - tileSize / 2);
        const p1 = toIso(gx + tileSize / 2, gy - tileSize / 2);
        const p2 = toIso(gx + tileSize / 2, gy + tileSize / 2);
        const p3 = toIso(gx - tileSize / 2, gy + tileSize / 2);

        // Flash mutation on active page
        const isDirty = isActive && ((relFrame + idx * 5) % 30 < 18);
        const fillColor = isDirty
          ? "rgba(255, 107, 53, 0.45)"
          : isActive
          ? "rgba(255, 107, 53, 0.2)"
          : "rgba(14, 23, 38, 0.75)";
        const strokeColor = isActive ? TUTORIAL_COLORS.orangeAccent : TUTORIAL_COLORS.cyanBorder;

        return (
          <g key={idx}>
            <polygon
              points={`
                ${p0.px},${p0.py}
                ${p1.px},${p1.py}
                ${p2.px},${p2.py}
                ${p3.px},${p3.py}
              `}
              fill={fillColor}
              stroke={strokeColor}
              strokeWidth={isActive ? "2.2" : "1.2"}
            />
            {isActive && (
              <circle
                cx={center.px}
                cy={center.py}
                r="3"
                fill={TUTORIAL_COLORS.orangeSecondary}
                filter="drop-shadow(0 0 6px #FFAA00)"
              />
            )}
          </g>
        );
      })}

      {/* Metric Badge Below Grid */}
      {metricText && (
        <g transform="translate(0, 95)">
          <rect
            x="-110"
            y="-18"
            width="220"
            height="36"
            rx="18"
            fill="rgba(255, 107, 53, 0.15)"
            stroke={TUTORIAL_COLORS.orangeBorder}
            strokeWidth="1.5"
          />
          <text
            x="0"
            y="6"
            textAnchor="middle"
            fill={TUTORIAL_COLORS.orangeAccent}
            fontFamily={TUTORIAL_FONTS.mono}
            fontSize="16"
            fontWeight="700"
            letterSpacing="0.8"
          >
            {metricText}
          </text>
        </g>
      )}

      {/* Main Label */}
      {label && (
        <text
          x="0"
          y="135"
          textAnchor="middle"
          fill={TUTORIAL_COLORS.textWhite}
          fontFamily={TUTORIAL_FONTS.mono}
          fontSize="18"
          fontWeight="600"
          letterSpacing="1"
        >
          {label}
        </text>
      )}
    </g>
  );
};
