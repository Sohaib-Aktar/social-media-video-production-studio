import React from "react";
import { TUTORIAL_COLORS, TUTORIAL_FONTS } from "../../../theme/tutorial_tokens";
import { DatabaseCylinder } from "../isometric/DatabaseCylinder";
import { ConnectingLine } from "../../components/ConnectingLine";
import { TravelingDataPacket } from "../../components/TravelingDataPacket";

export interface FailoverFlowProps {
  startFrame?: number;
}

export const FailoverFlow: React.FC<FailoverFlowProps> = ({
  startFrame = 0,
}) => {
  const oldLeaderY = 760;
  const newLeaderY = 1240;
  const followerY = 1240;
  const fX1 = 330;
  const fX2 = 750;

  return (
    <svg
      width="1080"
      height="1920"
      viewBox="0 0 1080 1920"
      style={{ position: "absolute", inset: 0, pointerEvents: "none" }}
    >
      {/* 1. Failed Leader DB (Red Dashed) */}
      <DatabaseCylinder
        x={540}
        y={oldLeaderY}
        radiusX={80}
        radiusY={28}
        height={80}
        diskCount={3}
        label="Old Leader (Offline)"
        sublabel="Heartbeat Timeout"
        status="failed"
        startFrame={startFrame + 5}
      />

      {/* 2. Failover Alert Badge */}
      <g transform="translate(540, 940)">
        <rect
          x="-90"
          y="-18"
          width="180"
          height="36"
          rx="18"
          fill="rgba(239, 68, 68, 0.2)"
          stroke={TUTORIAL_COLORS.redDanger}
          strokeWidth="1.8"
          filter={`drop-shadow(0 0 10px ${TUTORIAL_COLORS.redGlow})`}
        />
        <text
          x="0"
          y="6"
          textAnchor="middle"
          fill={TUTORIAL_COLORS.redDanger}
          fontFamily={TUTORIAL_FONTS.mono}
          fontSize="16"
          fontWeight="700"
          letterSpacing="1"
        >
          FAILOVER TRIGGERED
        </text>
      </g>

      {/* 3. Promotion Election Line to Follower 01 */}
      <ConnectingLine
        startX={540}
        startY={oldLeaderY + 95}
        endX={fX1}
        endY={newLeaderY - 30}
        startFrame={startFrame + 15}
        color={TUTORIAL_COLORS.orangeAccent}
        lineStyle="dashed"
      />

      {/* 4. Follower 01 Promoted to New Leader */}
      <DatabaseCylinder
        x={fX1}
        y={newLeaderY}
        radiusX={85}
        radiusY={30}
        height={85}
        diskCount={3}
        label="Promoted Leader"
        sublabel="New Write Master"
        status="write"
        startFrame={startFrame + 18}
        pulse={true}
      />

      {/* 5. Follower 02 Re-pointed to New Leader */}
      <ConnectingLine
        startX={fX1 + 85}
        startY={newLeaderY}
        endX={fX2 - 85}
        endY={followerY}
        startFrame={startFrame + 24}
        color={TUTORIAL_COLORS.cyanPrimary}
        lineStyle="dashed"
      />

      <DatabaseCylinder
        x={fX2}
        y={followerY}
        radiusX={75}
        radiusY={26}
        height={75}
        diskCount={3}
        label="Replica 02"
        sublabel="Synced to New Leader"
        status="replica"
        startFrame={startFrame + 20}
      />

      {/* 6. Network Partition Warning / Split-Brain Alert */}
      <g transform="translate(540, 1500)">
        <rect
          x="-180"
          y="-25"
          width="360"
          height="50"
          rx="12"
          fill={TUTORIAL_COLORS.surfaceGlass}
          stroke={TUTORIAL_COLORS.orangeBorder}
          strokeWidth="1.5"
        />
        <text
          x="0"
          y="6"
          textAnchor="middle"
          fill={TUTORIAL_COLORS.orangeSecondary}
          fontFamily={TUTORIAL_FONTS.mono}
          fontSize="16"
          fontWeight="600"
        >
          Quorum Check: Prevents Split-Brain
        </text>
      </g>

      {/* 7. Traveling Packets */}
      <TravelingDataPacket
        startX={fX1 + 85}
        startY={newLeaderY}
        endX={fX2 - 85}
        endY={followerY}
        startFrame={startFrame + 26}
        travelDuration={28}
        color={TUTORIAL_COLORS.cyanPrimary}
      />
    </svg>
  );
};
