import React from "react";
import { TUTORIAL_COLORS, TUTORIAL_FONTS } from "../../../theme/tutorial_tokens";
import { DatabaseCylinder } from "../isometric/DatabaseCylinder";
import { ServerRack } from "../isometric/ServerRack";
import { CacheBox } from "../isometric/CacheBox";
import { ConnectingLine } from "../../components/ConnectingLine";
import { TravelingDataPacket } from "../../components/TravelingDataPacket";

export interface ClientServerFlowProps {
  startFrame?: number;
  mode?: "read" | "write";
  layout?: "vertical" | "landscape";
}

export const ClientServerFlow: React.FC<ClientServerFlowProps> = ({
  startFrame = 0,
  mode = "read",
  layout = "vertical",
}) => {
  const packetColor = mode === "write" ? TUTORIAL_COLORS.orangeAccent : TUTORIAL_COLORS.cyanPrimary;

  if (layout === "landscape") {
    // 16:9 Landscape Layout (1920x1080 canvas)
    // Left-to-Right Architecture Pipeline:
    // Clients (x:200, y:480) -> Load Balancer (x:500, y:480) -> Servers (x:900, y:300,480,660) -> Cache (x:1300, y:380) -> DB (x:1620, y:480)
    return (
      <svg
        width="1920"
        height="1080"
        viewBox="0 0 1920 1080"
        style={{ position: "absolute", inset: 0, pointerEvents: "none" }}
      >
        {/* 1. Client Outline Icons (Left) */}
        <g transform="translate(180, 480)">
          {[-80, -40, 0, 40, 80].map((cy, i) => (
            <g key={i} transform={`translate(0, ${cy})`}>
              <circle cx="0" cy="-10" r="9" fill="none" stroke={TUTORIAL_COLORS.textSlate} strokeWidth="1.8" />
              <path d="M -12 10 C -12 0, 12 0, 12 10" fill="none" stroke={TUTORIAL_COLORS.textSlate} strokeWidth="1.8" />
            </g>
          ))}
          <text x="0" y="115" textAnchor="middle" fill={TUTORIAL_COLORS.textSlate} fontFamily={TUTORIAL_FONTS.mono} fontSize="15" fontWeight="600">
            Clients
          </text>
        </g>

        {/* 2. Load Balancer */}
        <g transform="translate(480, 480)">
          <polygon
            points="0,-30 65,5 0,40 -65,5"
            fill="rgba(14, 23, 38, 0.9)"
            stroke={TUTORIAL_COLORS.cyanPrimary}
            strokeWidth="2"
            filter={`drop-shadow(0 0 12px ${TUTORIAL_COLORS.cyanGlow})`}
          />
          <circle cx="0" cy="5" r="5" fill={TUTORIAL_COLORS.cyanPrimary} />
          <text x="0" y="65" textAnchor="middle" fill={TUTORIAL_COLORS.textWhite} fontFamily={TUTORIAL_FONTS.mono} fontSize="15" fontWeight="600">
            Load Balancer
          </text>
        </g>

        {/* 3. Wires: Clients -> LB */}
        <ConnectingLine startX={220} startY={480} endX={415} endY={480} startFrame={startFrame + 5} color={TUTORIAL_COLORS.wireActiveCyan} />

        {/* 4. Wires: LB -> 3 Server Racks */}
        <ConnectingLine startX={545} startY={480} endX={850} endY={320} startFrame={startFrame + 12} color={TUTORIAL_COLORS.wireActiveCyan} />
        <ConnectingLine startX={545} startY={480} endX={850} endY={480} startFrame={startFrame + 12} color={TUTORIAL_COLORS.wireActiveCyan} />
        <ConnectingLine startX={545} startY={480} endX={850} endY={640} startFrame={startFrame + 12} color={TUTORIAL_COLORS.wireActiveCyan} />

        {/* 5. Three Server Racks (x: 920) */}
        <ServerRack x={920} y={320} width={65} height={95} slotCount={3} label="API-01" status={mode === "write" ? "writing" : "reading"} startFrame={startFrame + 15} />
        <ServerRack x={920} y={480} width={65} height={95} slotCount={3} label="API-02" status={mode === "write" ? "writing" : "reading"} startFrame={startFrame + 18} />
        <ServerRack x={920} y={640} width={65} height={95} slotCount={3} label="API-03" status={mode === "write" ? "writing" : "reading"} startFrame={startFrame + 21} />

        {/* 6. Wires: Servers -> Cache & DB */}
        <ConnectingLine startX={985} startY={320} endX={1260} endY={380} startFrame={startFrame + 25} color={TUTORIAL_COLORS.wireActiveOrange} />
        <ConnectingLine startX={985} startY={480} endX={1260} endY={380} startFrame={startFrame + 25} color={TUTORIAL_COLORS.wireActiveOrange} />
        <ConnectingLine startX={985} startY={640} endX={1520} endY={480} startFrame={startFrame + 25} color={packetColor} lineStyle="dashed" />

        {/* 7. Cache Box */}
        <CacheBox x={1300} y={380} width={80} height={40} label="Cache (Redis)" status="hit" startFrame={startFrame + 28} />

        {/* 8. Wire: Cache -> Database */}
        <ConnectingLine startX={1340} startY={400} endX={1520} endY={480} startFrame={startFrame + 32} color={packetColor} lineStyle="dashed" />

        {/* 9. Database Cylinder (Right) */}
        <DatabaseCylinder x={1620} y={480} radiusX={85} radiusY={28} height={80} diskCount={3} label="Primary Database" sublabel="PostgreSQL (ACID)" status={mode === "write" ? "write" : "normal"} startFrame={startFrame + 35} pulse={true} />

        {/* 10. Traveling Data Packets */}
        <TravelingDataPacket startX={220} startY={480} endX={415} endY={480} startFrame={startFrame + 10} travelDuration={24} color={TUTORIAL_COLORS.cyanPrimary} />
        <TravelingDataPacket startX={545} startY={480} endX={850} endY={480} startFrame={startFrame + 16} travelDuration={28} color={TUTORIAL_COLORS.cyanPrimary} />
        <TravelingDataPacket startX={985} startY={480} endX={1260} endY={380} startFrame={startFrame + 28} travelDuration={26} color={packetColor} />
        <TravelingDataPacket startX={1340} startY={400} endX={1520} endY={480} startFrame={startFrame + 36} travelDuration={24} color={packetColor} />
      </svg>
    );
  }

  // 9:16 Vertical Canvas (1080x1920)
  const clientY = 560;
  const lbY = 700;
  const serverY = 940;
  const cacheY = 1200;
  const dbY = 1420;

  const serverX1 = 300;
  const serverX2 = 540;
  const serverX3 = 780;

  return (
    <svg
      width="1080"
      height="1920"
      viewBox="0 0 1080 1920"
      style={{ position: "absolute", inset: 0, pointerEvents: "none" }}
    >
      {/* 1. Client Outline Icons */}
      <g transform={`translate(540, ${clientY})`}>
        {[-140, -70, 0, 70, 140].map((cx, i) => (
          <g key={i} transform={`translate(${cx}, 0)`}>
            <circle cx="0" cy="-12" r="10" fill="none" stroke={TUTORIAL_COLORS.textSlate} strokeWidth="1.8" />
            <path
              d="M -14 12 C -14 0, 14 0, 14 12"
              fill="none"
              stroke={TUTORIAL_COLORS.textSlate}
              strokeWidth="1.8"
            />
          </g>
        ))}
      </g>

      {/* 2. Load Balancer Isometric Box */}
      <g transform={`translate(540, ${lbY})`}>
        <polygon
          points="0,-30 65,5 0,40 -65,5"
          fill="rgba(14, 23, 38, 0.9)"
          stroke={TUTORIAL_COLORS.cyanPrimary}
          strokeWidth="2"
          filter={`drop-shadow(0 0 12px ${TUTORIAL_COLORS.cyanGlow})`}
        />
        <circle cx="0" cy="5" r="5" fill={TUTORIAL_COLORS.cyanPrimary} />
        <text
          x="85"
          y="10"
          textAnchor="start"
          fill={TUTORIAL_COLORS.textWhite}
          fontFamily={TUTORIAL_FONTS.mono}
          fontSize="18"
          fontWeight="600"
        >
          Load Balancer
        </text>
      </g>

      {/* 3. Connecting Lines: Clients -> Load Balancer */}
      <ConnectingLine startX={540} startY={clientY + 20} endX={540} endY={lbY - 30} startFrame={startFrame + 5} color={TUTORIAL_COLORS.wireActiveCyan} />

      {/* 4. Connecting Lines: Load Balancer -> 3 Server Racks */}
      <ConnectingLine startX={540} startY={lbY + 40} endX={serverX1} endY={serverY - 40} startFrame={startFrame + 12} color={TUTORIAL_COLORS.wireActiveCyan} />
      <ConnectingLine startX={540} startY={lbY + 40} endX={serverX2} endY={serverY - 40} startFrame={startFrame + 12} color={TUTORIAL_COLORS.wireActiveCyan} />
      <ConnectingLine startX={540} startY={lbY + 40} endX={serverX3} endY={serverY - 40} startFrame={startFrame + 12} color={TUTORIAL_COLORS.wireActiveCyan} />

      {/* 5. Three Server Racks */}
      <ServerRack x={serverX1} y={serverY} width={65} height={110} slotCount={4} label="API-01" status={mode === "write" ? "writing" : "reading"} startFrame={startFrame + 15} />
      <ServerRack x={serverX2} y={serverY} width={65} height={110} slotCount={4} label="API-02" status={mode === "write" ? "writing" : "reading"} startFrame={startFrame + 18} />
      <ServerRack x={serverX3} y={serverY} width={65} height={110} slotCount={4} label="API-03" status={mode === "write" ? "writing" : "reading"} startFrame={startFrame + 21} />

      {/* 6. Connecting Lines: Server Racks -> Cache */}
      <ConnectingLine startX={serverX1} startY={serverY + 125} endX={540} endY={cacheY - 25} startFrame={startFrame + 25} color={TUTORIAL_COLORS.wireActiveOrange} />
      <ConnectingLine startX={serverX2} startY={serverY + 125} endX={540} endY={cacheY - 25} startFrame={startFrame + 25} color={TUTORIAL_COLORS.wireActiveOrange} />
      <ConnectingLine startX={serverX3} startY={serverY + 125} endX={540} endY={cacheY - 25} startFrame={startFrame + 25} color={TUTORIAL_COLORS.wireActiveOrange} />

      {/* 7. Cache Box */}
      <CacheBox x={540} y={cacheY} width={80} height={40} label="Cache (Redis)" status="hit" startFrame={startFrame + 28} />

      {/* 8. Connecting Line: Cache -> Database */}
      <ConnectingLine startX={540} startY={cacheY + 50} endX={540} endY={dbY - 30} startFrame={startFrame + 32} color={packetColor} lineStyle="dashed" />

      {/* 9. Database Cylinder */}
      <DatabaseCylinder x={540} y={dbY} radiusX={90} radiusY={30} height={85} diskCount={3} label="Primary Database" sublabel="PostgreSQL (ACID)" status={mode === "write" ? "write" : "normal"} startFrame={startFrame + 35} pulse={true} />

      {/* 10. Traveling Data Packets */}
      <TravelingDataPacket startX={540} startY={clientY + 20} endX={540} endY={lbY - 30} startFrame={startFrame + 10} travelDuration={24} color={TUTORIAL_COLORS.cyanPrimary} />
      <TravelingDataPacket startX={540} startY={lbY + 40} endX={serverX2} endY={serverY - 40} startFrame={startFrame + 16} travelDuration={28} color={TUTORIAL_COLORS.cyanPrimary} />
      <TravelingDataPacket startX={serverX2} startY={serverY + 125} endX={540} endY={cacheY - 25} startFrame={startFrame + 28} travelDuration={26} color={packetColor} />
      <TravelingDataPacket startX={540} startY={cacheY + 50} endX={540} endY={dbY - 30} startFrame={startFrame + 36} travelDuration={24} color={packetColor} />
    </svg>
  );
};
