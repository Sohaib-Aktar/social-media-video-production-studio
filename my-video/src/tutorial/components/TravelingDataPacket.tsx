import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { TUTORIAL_COLORS } from "../../theme/tutorial_tokens";
import { TravelingPacketProps } from "../types";

export const TravelingDataPacket: React.FC<TravelingPacketProps> = ({
  startX,
  startY,
  endX,
  endY,
  startFrame,
  travelDuration = 30, // 1.0 second per cycle
  color = TUTORIAL_COLORS.cyanPrimary,
  size = 6,
  pulseGlow = true,
  curve = "straight",
}) => {
  const frame = useCurrentFrame();

  if (frame < startFrame) return null;

  const relFrame = frame - startFrame;
  const cycleProgress = (relFrame % travelDuration) / travelDuration;

  // Interpolate position along the path
  let currentX = startX;
  let currentY = startY;

  if (curve === "straight") {
    currentX = interpolate(cycleProgress, [0, 1], [startX, endX]);
    currentY = interpolate(cycleProgress, [0, 1], [startY, endY]);
  } else if (curve === "orthogonal") {
    const midY = (startY + endY) / 2;
    if (cycleProgress < 0.33) {
      const p = cycleProgress / 0.33;
      currentX = startX;
      currentY = interpolate(p, [0, 1], [startY, midY]);
    } else if (cycleProgress < 0.66) {
      const p = (cycleProgress - 0.33) / 0.33;
      currentX = interpolate(p, [0, 1], [startX, endX]);
      currentY = midY;
    } else {
      const p = (cycleProgress - 0.66) / 0.34;
      currentX = endX;
      currentY = interpolate(p, [0, 1], [midY, endY]);
    }
  } else {
    // Arc interpolation (quadratic bezier formula)
    const midX = (startX + endX) / 2;
    const midY = (startY + endY) / 2 - 25;
    const t = cycleProgress;
    currentX = (1 - t) * (1 - t) * startX + 2 * (1 - t) * t * midX + t * t * endX;
    currentY = (1 - t) * (1 - t) * startY + 2 * (1 - t) * t * midY + t * t * endY;
  }

  // Fade in at start, fade out at end of cycle
  const opacity = interpolate(cycleProgress, [0, 0.1, 0.85, 1], [0, 1, 1, 0]);

  return (
    <g transform={`translate(${currentX}, ${currentY})`} opacity={opacity}>
      {/* Outer Pulse Halo */}
      {pulseGlow && (
        <circle
          cx="0"
          cy="0"
          r={size * 2}
          fill={color}
          opacity={0.3}
          filter={`drop-shadow(0 0 10px ${color})`}
        />
      )}

      {/* Bright Core Packet */}
      <circle
        cx="0"
        cy="0"
        r={size}
        fill={color}
        filter={`drop-shadow(0 0 6px ${color})`}
      />

      {/* White Center Highlight */}
      <circle cx="0" cy="0" r={size * 0.45} fill="#FFFFFF" />
    </g>
  );
};
