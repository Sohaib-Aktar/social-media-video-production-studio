import React from "react";
import {
  AbsoluteFill,
  Audio,
  Composition,
  interpolate,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { TUTORIAL_COLORS, TUTORIAL_CANVAS } from "../../theme/tutorial_tokens";
import { TutorialHeader } from "../components/TutorialHeader";
import { ChapterNavBar } from "../components/ChapterNavBar";
import { TutorialSubtitles } from "../components/TutorialSubtitles";
import { ChapterItem } from "../types";
import { DB_INDEXING_SUBTITLES } from "../data/db_indexing_subtitles";

// Diagrams
import { IsometricTable } from "../diagrams/isometric/IsometricTable";
import { DiskPageGrid } from "../diagrams/isometric/DiskPageGrid";
import { DatabaseCylinder } from "../diagrams/isometric/DatabaseCylinder";

export interface DbIndexingTutorialProps {
  aspectRatio?: "9:16" | "16:9";
  language?: "en" | "bn";
}

const CHAPTERS: ChapterItem[] = [
  { id: "chap_01", title: "1. Table Scan", startFrame: 0, durationInFrames: 817 },
  { id: "chap_02", title: "2. B-Tree Tree", startFrame: 817, durationInFrames: 766 },
  { id: "chap_03", title: "3. Traversal", startFrame: 1582, durationInFrames: 729 },
  { id: "chap_04", title: "4. B-Tree vs Hash", startFrame: 2312, durationInFrames: 642 },
  { id: "chap_05", title: "5. Best Practices", startFrame: 2954, durationInFrames: 571 },
];

export const DbIndexingTutorialContent: React.FC<DbIndexingTutorialProps> = ({
  aspectRatio = "9:16",
  language = "en",
}) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const fadeIn = interpolate(frame, [0, 15], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const fadeOut = interpolate(
    frame,
    [durationInFrames - 20, durationInFrames],
    [1, 0],
    {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    }
  );
  const masterOpacity = fadeIn * fadeOut;

  let currentChapter = "Why Unindexed Queries Cripple Databases";
  if (frame >= 2954) currentChapter = "Indexing Best Practices & Write Overhead";
  else if (frame >= 2312) currentChapter = "Range Scans vs Instant Point Lookups";
  else if (frame >= 1582) currentChapter = "O(log N) Traversal Path to Disk Pages";
  else if (frame >= 817) currentChapter = "Anatomy of a Balanced Search Tree";

  const isVertical = aspectRatio === "9:16";
  const currentLayout = isVertical ? "vertical" : "landscape";
  const centerX = isVertical ? 540 : 960;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: TUTORIAL_COLORS.background,
        background: TUTORIAL_COLORS.backgroundGradient,
        opacity: masterOpacity,
        overflow: "hidden",
      }}
    >
      {/* 1. AUDIO TRACKS */}
      <Audio
        src={staticFile("db_indexing_narration.wav")}
        volume={1.0}
      />
      <Audio
        src={staticFile("bgm_bored_lets_play.m4a")}
        loop
        volume={(f) => {
          const startRamp = interpolate(f, [0, 25], [0, 0.12], { extrapolateRight: "clamp" });
          const endRamp = interpolate(f, [durationInFrames - 30, durationInFrames], [0.12, 0], { extrapolateLeft: "clamp" });
          return Math.min(startRamp, endRamp);
        }}
      />

      {/* 2. HEADER */}
      <TutorialHeader
        seriesTag="DATABASE INTERNALS & PERFORMANCE"
        title={`INDEXING: ${currentChapter}`}
        accentKeyword="INDEXING"
        accentColor={TUTORIAL_COLORS.cyanPrimary}
        layout={currentLayout}
      />

      {/* 3. DIAGRAM CANVAS */}
      <div
        style={{
          position: "absolute",
          top: isVertical ? 320 : 120,
          left: 0,
          right: 0,
          bottom: isVertical ? 280 : 100,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        <svg
          width={isVertical ? 1080 : 1920}
          height={isVertical ? 1320 : 860}
          viewBox={`0 0 ${isVertical ? 1080 : 1920} ${isVertical ? 1320 : 860}`}
          style={{ width: "100%", height: "100%" }}
        >
          {/* SCENE 1: Full Table Scan (0 -> 817) */}
          <Sequence from={0} durationInFrames={817}>
            <IsometricTable
              x={centerX}
              y={isVertical ? 620 : 420}
              title="users (Unindexed Table)"
              columns={[
                { name: "id", isPrimary: true },
                { name: "name" },
                { name: "email" },
                { name: "created_at" },
              ]}
              rows={[
                ["1", "Alice", "alice@db.io", "2024-01-01"],
                ["2", "Bob", "bob@db.io", "2024-01-02"],
                ["3", "Charlie", "charlie@db.io", "2024-01-03"],
              ]}
              activeRowIndex={1}
              badge="O(N) SEQUENTIAL DISK SCAN"
              startFrame={0}
            />
          </Sequence>

          {/* SCENE 2: B-Tree Architecture (817 -> 1582) */}
          <Sequence from={817} durationInFrames={766}>
            <DiskPageGrid
              x={centerX}
              y={isVertical ? 600 : 400}
              gridSize={4}
              activePageIndex={5}
              label="B-Tree Balanced Node Hierarchy"
              metricText="Root -> Internal Nodes -> Sorted Leaf Pages"
              mode="sequential_wal"
              startFrame={817}
            />
          </Sequence>

          {/* SCENE 3: Traversal O(log N) (1582 -> 2312) */}
          <Sequence from={1582} durationInFrames={729}>
            <DiskPageGrid
              x={centerX}
              y={isVertical ? 600 : 400}
              gridSize={4}
              activePageIndex={10}
              label="O(log N) Direct Traversal Path"
              metricText="Direct Leaf Disk Page Hit (3-4 I/O Reads)"
              mode="random_io"
              startFrame={1582}
            />
          </Sequence>

          {/* SCENE 4: B-Tree vs Hash (2312 -> 2954) */}
          <Sequence from={2312} durationInFrames={642}>
            <IsometricTable
              x={centerX}
              y={isVertical ? 620 : 420}
              title="B-Tree vs Hash Index"
              columns={[
                { name: "Index Type", isPrimary: true },
                { name: "Point Query" },
                { name: "Range Query" },
                { name: "Order By" },
              ]}
              rows={[
                ["Hash", "O(1) Instant", "NOT Supported ❌", "NOT Supported ❌"],
                ["B-Tree", "O(log N) Fast", "Supported (Sorted) ✅", "Supported ✅"],
              ]}
              activeRowIndex={1}
              badge="RANGE & ORDER COMPARISON"
              startFrame={2312}
            />
          </Sequence>

          {/* SCENE 5: Write Overhead & Best Practices (2954 -> 3525) */}
          <Sequence from={2954} durationInFrames={571}>
            <DatabaseCylinder
              x={centerX}
              y={isVertical ? 640 : 440}
              radiusX={isVertical ? 180 : 220}
              radiusY={isVertical ? 64 : 76}
              height={isVertical ? 220 : 260}
              diskCount={4}
              label="Database Storage Engine"
              sublabel="Write Penalty & Page Splits on Mutation"
              status="write"
              pulse={true}
              startFrame={2954}
            />
          </Sequence>
        </svg>
      </div>

      {/* 4. SUBTITLES */}
      <TutorialSubtitles
        subtitles={DB_INDEXING_SUBTITLES}
        language={language}
        aspectRatio={aspectRatio}
        fontSize={isVertical ? 32 : 26}
      />

      {/* 5. CHAPTER TRACKER */}
      <ChapterNavBar
        chapters={CHAPTERS}
        currentFrame={frame}
        seriesWatermark="SYSTEM DESIGN • DATABASE INDEXING"
        layout={currentLayout}
      />
    </AbsoluteFill>
  );
};

export const DbIndexingTutorialCompositions: React.FC = () => {
  return (
    <>
      <Composition
        id="DbIndexingTutorialVertical"
        component={() => <DbIndexingTutorialContent aspectRatio="9:16" language="en" />}
        durationInFrames={3525}
        fps={30}
        width={TUTORIAL_CANVAS.vertical.width}
        height={TUTORIAL_CANVAS.vertical.height}
      />
      <Composition
        id="DbIndexingTutorialHorizontal"
        component={() => <DbIndexingTutorialContent aspectRatio="16:9" language="en" />}
        durationInFrames={3525}
        fps={30}
        width={TUTORIAL_CANVAS.landscape.width}
        height={TUTORIAL_CANVAS.landscape.height}
      />
    </>
  );
};
