import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { TUTORIAL_COLORS, TUTORIAL_FONTS, TUTORIAL_SPRINGS } from "../../../theme/tutorial_tokens";
import { IsometricTableProps } from "../../types";

export const IsometricTable: React.FC<IsometricTableProps> = ({
  x,
  y,
  title,
  columns,
  rows,
  activeRowIndex,
  startFrame = 0,
  badge,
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

  // Isometric plane dimensions
  const colCount = Math.max(1, columns.length);
  const rowCount = 3;
  const cellWidth = 42;
  const cellHeight = 26;

  const totalW = colCount * cellWidth;
  const totalH = rowCount * cellHeight;

  // 30 degree projection constants
  const cos30 = 0.866;
  const sin30 = 0.5;

  // Convert (col, row) to isometric 2D (px, py)
  const toIso = (cx: number, cy: number) => {
    const px = (cx - cy) * cos30;
    const py = (cx + cy) * sin30;
    return { px, py };
  };

  const depth = 22; // Table 3D thickness

  // Corners of top plane
  const p0 = toIso(-totalW / 2, -totalH / 2);
  const p1 = toIso(totalW / 2, -totalH / 2);
  const p2 = toIso(totalW / 2, totalH / 2);
  const p3 = toIso(-totalW / 2, totalH / 2);

  return (
    <g
      transform={`translate(${x}, ${y}) scale(${enterScale})`}
      style={{
        filter: `drop-shadow(0 0 16px ${TUTORIAL_COLORS.cyanGlow})`,
        opacity: Math.min(1, enterScale),
      }}
    >
      {/* 1. Title Pill Badge Above Table */}
      <g transform="translate(0, -50)">
        <rect
          x="-55"
          y="-16"
          width="110"
          height="32"
          rx="16"
          fill={TUTORIAL_COLORS.surfacePill}
          stroke={TUTORIAL_COLORS.cyanBorder}
          strokeWidth="1.5"
        />
        <text
          x="0"
          y="6"
          textAnchor="middle"
          fill={TUTORIAL_COLORS.cyanPrimary}
          fontFamily={TUTORIAL_FONTS.mono}
          fontSize="18"
          fontWeight="700"
          letterSpacing="0.8"
        >
          {title}
        </text>
      </g>

      {/* 2. Left Thickness Wall */}
      <polygon
        points={`
          ${p3.px},${p3.py}
          ${p2.px},${p2.py}
          ${p2.px},${p2.py + depth}
          ${p3.px},${p3.py + depth}
        `}
        fill={TUTORIAL_COLORS.isoLeft}
        stroke={TUTORIAL_COLORS.cyanBorder}
        strokeWidth="1.5"
      />

      {/* 3. Right Thickness Wall */}
      <polygon
        points={`
          ${p3.px},${p3.py}
          ${p0.px},${p0.py}
          ${p0.px},${p0.py + depth}
          ${p3.px},${p3.py + depth}
        `}
        fill={TUTORIAL_COLORS.isoRight}
        stroke={TUTORIAL_COLORS.cyanBorder}
        strokeWidth="1.5"
      />

      {/* 4. Top Grid Face (Relational Table Plane) */}
      <polygon
        points={`
          ${p0.px},${p0.py}
          ${p1.px},${p1.py}
          ${p2.px},${p2.py}
          ${p3.px},${p3.py}
        `}
        fill={TUTORIAL_COLORS.isoTop}
        stroke={TUTORIAL_COLORS.cyanPrimary}
        strokeWidth="2"
      />

      {/* 5. Internal Grid Lines */}
      {/* Column Dividers */}
      {Array.from({ length: colCount - 1 }).map((_, c) => {
        const cx = -totalW / 2 + (c + 1) * cellWidth;
        const start = toIso(cx, -totalH / 2);
        const end = toIso(cx, totalH / 2);
        return (
          <line
            key={`col-${c}`}
            x1={start.px}
            y1={start.py}
            x2={end.px}
            y2={end.py}
            stroke={TUTORIAL_COLORS.gridLines}
            strokeWidth="1.5"
          />
        );
      })}

      {/* Row Dividers */}
      {Array.from({ length: rowCount - 1 }).map((_, r) => {
        const cy = -totalH / 2 + (r + 1) * cellHeight;
        const start = toIso(-totalW / 2, cy);
        const end = toIso(totalW / 2, cy);
        const isHighlight = activeRowIndex === r;

        return (
          <line
            key={`row-${r}`}
            x1={start.px}
            y1={start.py}
            x2={end.px}
            y2={end.py}
            stroke={isHighlight ? TUTORIAL_COLORS.orangeAccent : TUTORIAL_COLORS.gridLines}
            strokeWidth={isHighlight ? "2.5" : "1.5"}
          />
        );
      })}

      {/* 6. Columns Schema Legend Below Table */}
      <g transform={`translate(0, ${p2.py + depth + 32})`}>
        <text
          x="0"
          y="0"
          textAnchor="middle"
          fill={TUTORIAL_COLORS.cyanSecondary}
          fontFamily={TUTORIAL_FONTS.mono}
          fontSize="17"
          fontWeight="500"
          letterSpacing="1"
        >
          {columns.map((col) => col.name).join("  ·  ")}
        </text>
      </g>
    </g>
  );
};
