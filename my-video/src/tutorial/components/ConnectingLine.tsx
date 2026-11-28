import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { TUTORIAL_COLORS } from "../../theme/tutorial_tokens";
import { ConnectingLineProps } from "../types";

export const ConnectingLine: React.FC<ConnectingLineProps> = ({
  startX,
  startY,
  endX,
  endY,
  startFrame = 0,
  drawDuration = 25,
  lineStyle = "solid",
  color = TUTORIAL_COLORS.wireMuted,
  arrow = true,
  curve = "straight",
}) => {
  const frame = useCurrentFrame();

  if (frame < startFrame) return null;

  const relFrame = frame - startFrame;
  const progress = interpolate(relFrame, [0, drawDuration], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Generate SVG Path
  let d = "";
  let approxLength = 0;

  if (curve === "straight") {
    d = `M ${startX} ${startY} L ${endX} ${endY}`;
    approxLength = Math.hypot(endX - startX, endY - startY);
  } else if (curve === "orthogonal") {
    const midY = (startY + endY) / 2;
    d = `M ${startX} ${startY} V ${midY} H ${endX} V ${endY}`;
    approxLength = Math.abs(midY - startY) + Math.abs(endX - startX) + Math.abs(endY - midY);
  } else {
    // Gentle arc
    const midX = (startX + endX) / 2;
    const midY = (startY + endY) / 2 - 25;
    d = `M ${startX} ${startY} Q ${midX} ${midY} ${endX} ${endY}`;
    approxLength = Math.hypot(endX - startX, endY - startY) * 1.1;
  }

  const dashoffset = approxLength * (1 - progress);

  return (
    <g>
      {/* Background glow path when active */}
      {color !== TUTORIAL_COLORS.wireMuted && (
        <path
          d={d}
          fill="none"
          stroke={color}
          strokeWidth="4"
          strokeOpacity={0.25}
          strokeDasharray={approxLength}
          strokeDashoffset={dashoffset}
        />
      )}

      {/* Main Path */}
      <path
        d={d}
        fill="none"
        stroke={color}
        strokeWidth="2"
        strokeDasharray={lineStyle === "dashed" ? "6,6" : approxLength}
        strokeDashoffset={lineStyle === "dashed" ? 0 : dashoffset}
        strokeLinecap="round"
      />

      {/* Source & Destination Anchor Nodes */}
      <circle
        cx={startX}
        cy={startY}
        r="4"
        fill={color}
        opacity={Math.min(1, progress * 2)}
      />
      <circle
        cx={endX}
        cy={endY}
        r="4"
        fill={color}
        opacity={progress >= 1 ? 1 : 0}
      />
    </g>
  );
};
