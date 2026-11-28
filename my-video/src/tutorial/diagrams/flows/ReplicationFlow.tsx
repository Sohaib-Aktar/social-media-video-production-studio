import React from "react";
import { TUTORIAL_COLORS, TUTORIAL_FONTS } from "../../../theme/tutorial_tokens";
import { DatabaseCylinder } from "../isometric/DatabaseCylinder";
import { ConnectingLine } from "../../components/ConnectingLine";
import { TravelingDataPacket } from "../../components/TravelingDataPacket";

export interface ReplicationFlowProps {
  startFrame?: number;
  syncLag?: boolean;
}

export const ReplicationFlow: React.FC<ReplicationFlowProps> = ({
  startFrame = 0,
  syncLag = false,
}) => {
  const appY = 620;
  const leaderY = 880;
  const followerY = 1320;
  const fX1 = 330;
  const fX2 = 750;

  return (
    <svg
      width="1080"
      height="1920"
      viewBox="0 0 1080 1920"
      style={{ position: "absolute", inset: 0, pointerEvents: "none" }}
    >
      {/* 1. App Server Client Node at Top */}
      <g transform={`translate(540, ${appY})`}>
        <rect
          x="-70"
          y="-22"
          width="140"
          height="44"
          rx="12"
          fill={TUTORIAL_COLORS.surfaceCard}
          stroke={TUTORIAL_COLORS.cyanBorder}
          strokeWidth="2"
        />
        <text
          x="0"
          y="6"
          textAnchor="middle"
          fill={TUTORIAL_COLORS.textWhite}
          fontFamily={TUTORIAL_FONTS.mono}
          fontSize="18"
          fontWeight="700"
        >
          Backend App
        </text>
      </g>

      {/* 2. Write Traffic: App -> Leader (High Energy Orange) */}
      <ConnectingLine
        startX={540}
        startY={appY + 22}
        endX={540}
        endY={leaderY - 35}
        startFrame={startFrame + 5}
        color={TUTORIAL_COLORS.orangeAccent}
      />
      <text
        x="565"
        y={appY + 95}
        fill={TUTORIAL_COLORS.orangeAccent}
        fontFamily={TUTORIAL_FONTS.mono}
        fontSize="16"
        fontWeight="700"
      >
        write (Leader)
      </text>

      {/* 3. Primary Leader Database */}
      <DatabaseCylinder
        x={540}
        y={leaderY}
        radiusX={85}
        radiusY={30}
        height={85}
        diskCount={3}
        label="Primary Leader"
        sublabel="Read & Write Master"
        status="write"
        startFrame={startFrame + 10}
        pulse={true}
      />

      {/* 4. Asynchronous Replication Streams to Followers */}
      <ConnectingLine
        startX={540}
        startY={leaderY + 110}
        endX={fX1}
        endY={followerY - 30}
        startFrame={startFrame + 18}
        color={TUTORIAL_COLORS.cyanPrimary}
        lineStyle="dashed"
      />
      <ConnectingLine
        startX={540}
        startY={leaderY + 110}
        endX={fX2}
        endY={followerY - 30}
        startFrame={startFrame + 18}
        color={TUTORIAL_COLORS.cyanPrimary}
        lineStyle="dashed"
      />

      <text
        x="540"
        y={leaderY + 175}
        textAnchor="middle"
        fill={TUTORIAL_COLORS.cyanSecondary}
        fontFamily={TUTORIAL_FONTS.mono}
        fontSize="15"
        letterSpacing="1"
      >
        Async Replication Stream (WAL)
      </text>

      {/* 5. Follower Replicas */}
      <DatabaseCylinder
        x={fX1}
        y={followerY}
        radiusX={75}
        radiusY={26}
        height={75}
        diskCount={3}
        label="Replica 01"
        sublabel="Read-Only Follower"
        status="replica"
        startFrame={startFrame + 22}
      />
      <DatabaseCylinder
        x={fX2}
        y={followerY}
        radiusX={75}
        radiusY={26}
        height={75}
        diskCount={3}
        label="Replica 02"
        sublabel="Read-Only Follower"
        status="replica"
        startFrame={startFrame + 24}
      />

      {/* 6. Read Traffic: Followers -> App */}
      <ConnectingLine
        startX={fX1 - 25}
        startY={followerY - 15}
        endX={480}
        endY={appY + 22}
        startFrame={startFrame + 28}
        color={TUTORIAL_COLORS.wireActiveCyan}
        curve="arc"
      />
      <text
        x="330"
        y={appY + 180}
        fill={TUTORIAL_COLORS.cyanSecondary}
        fontFamily={TUTORIAL_FONTS.mono}
        fontSize="15"
      >
        read query
      </text>

      {/* 7. Traveling Packets */}
      <TravelingDataPacket
        startX={540}
        startY={appY + 22}
        endX={540}
        endY={leaderY - 35}
        startFrame={startFrame + 8}
        travelDuration={24}
        color={TUTORIAL_COLORS.orangeAccent}
      />
      <TravelingDataPacket
        startX={540}
        startY={leaderY + 110}
        endX={fX1}
        endY={followerY - 30}
        startFrame={startFrame + 20}
        travelDuration={30}
        color={TUTORIAL_COLORS.cyanPrimary}
      />
      <TravelingDataPacket
        startX={540}
        startY={leaderY + 110}
        endX={fX2}
        endY={followerY - 30}
        startFrame={startFrame + 22}
        travelDuration={30}
        color={TUTORIAL_COLORS.cyanPrimary}
      />
    </svg>
  );
};
