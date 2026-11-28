import React from "react";
import {
  AbsoluteFill,
  Audio,
  Composition,
  Sequence,
  staticFile,
  useCurrentFrame,
} from "remotion";
import {
  TUTORIAL_COLORS,
  TUTORIAL_FONTS,
  TUTORIAL_CANVAS,
} from "../theme/tutorial_tokens";
import { ChapterItem } from "./types";
import { TutorialHeader } from "./components/TutorialHeader";
import { ChapterNavBar } from "./components/ChapterNavBar";
import { ClientServerFlow } from "./diagrams/flows/ClientServerFlow";
import { ReplicationFlow } from "./diagrams/flows/ReplicationFlow";
import { DatabaseCylinder } from "./diagrams/isometric/DatabaseCylinder";
import { IsometricTable } from "./diagrams/isometric/IsometricTable";
import { DiskPageGrid } from "./diagrams/isometric/DiskPageGrid";
import { ConnectingLine } from "./components/ConnectingLine";
import { TravelingDataPacket } from "./components/TravelingDataPacket";

const TOTAL_FRAMES = 1800; // 60 seconds @ 30 fps
const FPS = 30;

const CHAPTERS: ChapterItem[] = [
  { id: "ch1", title: "1. Architecture", startFrame: 0, durationInFrames: 450 },
  { id: "ch2", title: "2. SQL Tables", startFrame: 450, durationInFrames: 450 },
  { id: "ch3", title: "3. Disk Engine", startFrame: 900, durationInFrames: 450 },
  { id: "ch4", title: "4. Replication", startFrame: 1350, durationInFrames: 450 },
];

/**
 * TutorialDemoContent — Master 60-Second Technical Animation
 */
export const TutorialDemoContent: React.FC = () => {
  const frame = useCurrentFrame();

  return (
    <AbsoluteFill
      style={{
        backgroundColor: TUTORIAL_COLORS.background,
        color: TUTORIAL_COLORS.textWhite,
        fontFamily: TUTORIAL_FONTS.headings,
        overflow: "hidden",
      }}
    >
      {/* 1. Acoustic Track (Tech Ambient Audio Bus @ -16 LUFS Target) */}
      <Audio
        src={staticFile("bgm_bored_lets_play.m4a")}
        volume={0.14}
        startFrom={0}
        endAt={TOTAL_FRAMES}
      />

      {/* 2. Deep Obsidian Radial Background Gradient */}
      <AbsoluteFill
        style={{
          background: TUTORIAL_COLORS.backgroundGradient,
        }}
      />

      {/* 3. Global Technical Grid Lines Overlay (Subtle) */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          backgroundImage:
            "linear-gradient(rgba(0, 242, 254, 0.03) 1px, transparent 1px), linear-gradient(90deg, rgba(0, 242, 254, 0.03) 1px, transparent 1px)",
          backgroundSize: "60px 60px",
          pointerEvents: "none",
        }}
      />

      {/* ─────────────────────────────────────────────────────────────────────────────
          CHAPTER 1: SYSTEM ARCHITECTURE & CLIENT-SERVER FLOW (0s – 15s / Frames 0–450)
      ───────────────────────────────────────────────────────────────────────────── */}
      <Sequence from={0} durationInFrames={450} name="Chapter 1: Architecture">
        <TutorialHeader
          seriesTag="SYSTEM DESIGN • EPISODE 1"
          title="Tier-1 Architecture & Client Flow"
          accentKeyword="Architecture"
          accentColor={TUTORIAL_COLORS.cyanPrimary}
          startFrame={0}
        />
        <ClientServerFlow startFrame={5} mode="read" />
      </Sequence>

      {/* ─────────────────────────────────────────────────────────────────────────────
          CHAPTER 2: RELATIONAL SQL TABLES & STORAGE (15s – 30s / Frames 450–900)
      ───────────────────────────────────────────────────────────────────────────── */}
      <Sequence from={450} durationInFrames={450} name="Chapter 2: SQL Tables">
        <TutorialHeader
          seriesTag="PART 2 • STORAGE INTERNALS"
          title="Tables, Keys & Query Paths"
          accentKeyword="Query Paths"
          accentColor={TUTORIAL_COLORS.orangeAccent}
          startFrame={0}
        />

        <svg
          width="1080"
          height="1920"
          viewBox="0 0 1080 1920"
          style={{ position: "absolute", inset: 0, pointerEvents: "none" }}
        >
          {/* Top Database Cylinder */}
          <DatabaseCylinder
            x={540}
            y={660}
            radiusX={85}
            radiusY={30}
            height={75}
            diskCount={3}
            label="SQL Database"
            sublabel="PostgreSQL / MySQL"
            status="normal"
            startFrame={5}
            pulse={true}
          />

          {/* Diagonal Connectors from DB to Tables */}
          <ConnectingLine startX={480} startY={780} endX={320} endY={980} startFrame={15} color={TUTORIAL_COLORS.wireActiveCyan} />
          <ConnectingLine startX={600} startY={780} endX={760} endY={980} startFrame={15} color={TUTORIAL_COLORS.wireActiveCyan} />

          {/* Table 1: users */}
          <IsometricTable
            x={320}
            y={1060}
            title="users"
            columns={[{ name: "id", isPrimary: true }, { name: "name" }, { name: "email" }]}
            activeRowIndex={1}
            startFrame={20}
          />

          {/* Table 2: orders */}
          <IsometricTable
            x={760}
            y={1060}
            title="orders"
            columns={[{ name: "id", isPrimary: true }, { name: "user_id" }, { name: "total" }]}
            activeRowIndex={1}
            startFrame={24}
          />

          {/* Foreign Key Relation Line between users and orders */}
          <ConnectingLine
            startX={440}
            startY={1060}
            endX={640}
            endY={1060}
            startFrame={32}
            color={TUTORIAL_COLORS.orangeAccent}
            lineStyle="dashed"
          />

          {/* Relation Label Pill */}
          <g transform="translate(540, 1060)">
            <rect
              x="-60"
              y="-15"
              width="120"
              height="30"
              rx="15"
              fill={TUTORIAL_COLORS.surfaceCard}
              stroke={TUTORIAL_COLORS.orangeBorder}
              strokeWidth="1.5"
            />
            <text
              x="0"
              y="5"
              textAnchor="middle"
              fill={TUTORIAL_COLORS.orangeAccent}
              fontFamily={TUTORIAL_FONTS.mono}
              fontSize="14"
              fontWeight="700"
            >
              FK JOIN
            </text>
          </g>

          {/* Packets streaming between DB and Tables */}
          <TravelingDataPacket startX={480} startY={780} endX={320} endY={980} startFrame={18} travelDuration={25} color={TUTORIAL_COLORS.cyanPrimary} />
          <TravelingDataPacket startX={600} startY={780} endX={760} endY={980} startFrame={22} travelDuration={25} color={TUTORIAL_COLORS.cyanPrimary} />
          <TravelingDataPacket startX={440} startY={1060} endX={640} endY={1060} startFrame={34} travelDuration={28} color={TUTORIAL_COLORS.orangeAccent} />
        </svg>
      </Sequence>

      {/* ─────────────────────────────────────────────────────────────────────────────
          CHAPTER 3: B-TREE & DISK PAGE MUTATIONS (30s – 45s / Frames 900–1350)
      ───────────────────────────────────────────────────────────────────────────── */}
      <Sequence from={900} durationInFrames={450} name="Chapter 3: Disk Engine">
        <TutorialHeader
          seriesTag="PART 3 • DISK STORAGE ENGINE"
          title="B-Tree In-Place Mutation Penalty"
          accentKeyword="Mutation"
          accentColor={TUTORIAL_COLORS.orangeAccent}
          startFrame={0}
        />

        <svg
          width="1080"
          height="1920"
          viewBox="0 0 1080 1920"
          style={{ position: "absolute", inset: 0, pointerEvents: "none" }}
        >
          {/* Central 4x4 Disk Page Matrix */}
          <DiskPageGrid
            x={540}
            y={880}
            gridSize={4}
            activePageIndex={6}
            label="Random 4KB Page Updates"
            metricText="Random I/O Bottleneck"
            startFrame={10}
            mode="random_io"
          />

          {/* Write-Ahead Log (WAL) Sequential Buffer at Bottom */}
          <g transform="translate(540, 1340)">
            <rect
              x="-240"
              y="-30"
              width="480"
              height="60"
              rx="12"
              fill={TUTORIAL_COLORS.surfaceCard}
              stroke={TUTORIAL_COLORS.cyanBorder}
              strokeWidth="2"
              filter={`drop-shadow(0 0 14px ${TUTORIAL_COLORS.cyanGlow})`}
            />
            <text
              x="0"
              y="7"
              textAnchor="middle"
              fill={TUTORIAL_COLORS.cyanPrimary}
              fontFamily={TUTORIAL_FONTS.mono}
              fontSize="20"
              fontWeight="700"
              letterSpacing="1"
            >
              Sequential Append: Write-Ahead Log (WAL)
            </text>
          </g>

          {/* Sequential Arrow to WAL */}
          <ConnectingLine startX={540} startY={1080} endX={540} endY={1310} startFrame={25} color={TUTORIAL_COLORS.cyanPrimary} />
          <TravelingDataPacket startX={540} startY={1080} endX={540} endY={1310} startFrame={28} travelDuration={22} color={TUTORIAL_COLORS.cyanPrimary} />
        </svg>
      </Sequence>

      {/* ─────────────────────────────────────────────────────────────────────────────
          CHAPTER 4: DATABASE REPLICATION & FAILOVER (45s – 60s / Frames 1350–1800)
      ───────────────────────────────────────────────────────────────────────────── */}
      <Sequence from={1350} durationInFrames={450} name="Chapter 4: Replication">
        <TutorialHeader
          seriesTag="PART 4 • DISTRIBUTED SYSTEMS"
          title="Leader-Follower Replication & Failover"
          accentKeyword="Failover"
          accentColor={TUTORIAL_COLORS.orangeAccent}
          startFrame={0}
        />
        <ReplicationFlow startFrame={5} />
      </Sequence>

      {/* ─────────────────────────────────────────────────────────────────────────────
          BOTTOM CHAPTER NAVIGATION BAR (Persistent across all 60 seconds)
      ───────────────────────────────────────────────────────────────────────────── */}
      <ChapterNavBar
        chapters={CHAPTERS}
        currentFrame={frame}
        seriesWatermark="AI TUTORIAL PRODUCTION STUDIO • SYSTEM DESIGN"
        layout="vertical"
      />
    </AbsoluteFill>
  );
};

export const TutorialDemo60s: React.FC = () => {
  return (
    <Composition
      id="TutorialDemo60s"
      component={TutorialDemoContent}
      durationInFrames={TOTAL_FRAMES}
      fps={FPS}
      width={TUTORIAL_CANVAS.vertical.width}   // 1080
      height={TUTORIAL_CANVAS.vertical.height} // 1920
    />
  );
};
