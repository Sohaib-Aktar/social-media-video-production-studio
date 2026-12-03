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
import { CACHE_STRATEGIES_SUBTITLES } from "../data/cache_strategies_subtitles";

// Diagrams
import { DatabaseCylinder } from "../diagrams/isometric/DatabaseCylinder";
import { CacheBox } from "../diagrams/isometric/CacheBox";
import { ClientServerFlow } from "../diagrams/flows/ClientServerFlow";

export interface CacheStrategiesTutorialProps {
  aspectRatio?: "9:16" | "16:9";
  language?: "en" | "bn";
}

const CHAPTERS: ChapterItem[] = [
  { id: "chap_01", title: "1. DB Overload", startFrame: 0, durationInFrames: 492 },
  { id: "chap_02", title: "2. Cache-Aside", startFrame: 492, durationInFrames: 748 },
  { id: "chap_03", title: "3. Write-Through", startFrame: 1239, durationInFrames: 673 },
  { id: "chap_04", title: "4. Invalidation & TTL", startFrame: 1913, durationInFrames: 573 },
  { id: "chap_05", title: "5. Production Setup", startFrame: 2486, durationInFrames: 580 },
];

export const CacheStrategiesTutorialContent: React.FC<CacheStrategiesTutorialProps> = ({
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

  let currentChapter = "The Database Overload Problem";
  if (frame >= 2486) currentChapter = "Production Distributed Caching Architecture";
  else if (frame >= 1913) currentChapter = "Cache Invalidation & TTL Policies";
  else if (frame >= 1239) currentChapter = "Write-Through vs Write-Back Strategies";
  else if (frame >= 492) currentChapter = "Cache-Aside (Lazy Loading) Architecture";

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
        src={staticFile("cache_strategies_narration.wav")}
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
        seriesTag="DISTRIBUTED SYSTEMS & PERFORMANCE"
        title={`CACHING: ${currentChapter}`}
        accentKeyword="CACHING"
        accentColor={TUTORIAL_COLORS.orangeAccent}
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
        {/* SCENE 1: Database Overload Problem (0 -> 492) */}
        <Sequence from={0} durationInFrames={492}>
          <svg
            width={isVertical ? 1080 : 1920}
            height={isVertical ? 1320 : 860}
            viewBox={`0 0 ${isVertical ? 1080 : 1920} ${isVertical ? 1320 : 860}`}
            style={{ width: "100%", height: "100%" }}
          >
            <DatabaseCylinder
              x={centerX}
              y={isVertical ? 640 : 440}
              radiusX={isVertical ? 180 : 220}
              radiusY={isVertical ? 64 : 76}
              height={isVertical ? 220 : 260}
              diskCount={4}
              label="Primary Database"
              sublabel="Connection Limit Reached • Disk I/O 100%"
              status="failed"
              pulse={true}
              startFrame={0}
            />
          </svg>
        </Sequence>

        {/* SCENE 2: Cache-Aside Architecture (492 -> 1239) */}
        <Sequence from={492} durationInFrames={748}>
          <svg
            width={isVertical ? 1080 : 1920}
            height={isVertical ? 1320 : 860}
            viewBox={`0 0 ${isVertical ? 1080 : 1920} ${isVertical ? 1320 : 860}`}
            style={{ width: "100%", height: "100%" }}
          >
            <CacheBox
              x={isVertical ? centerX : centerX - 260}
              y={isVertical ? 480 : 440}
              width={160}
              height={80}
              label="Redis Cache (Hit: <1ms)"
              status="hit"
              startFrame={492}
            />
            <DatabaseCylinder
              x={isVertical ? centerX : centerX + 260}
              y={isVertical ? 860 : 440}
              radiusX={130}
              radiusY={48}
              height={140}
              diskCount={3}
              label="Primary Database"
              sublabel="Protected on Cache Hits"
              status="normal"
              startFrame={492}
            />
          </svg>
        </Sequence>

        {/* SCENE 3: Write-Through & Write-Back (1239 -> 1913) */}
        <Sequence from={1239} durationInFrames={673}>
          <ClientServerFlow
            mode="write"
            startFrame={1239}
            layout={currentLayout}
          />
        </Sequence>

        {/* SCENE 4: Invalidation & TTL (1913 -> 2486) */}
        <Sequence from={1913} durationInFrames={573}>
          <svg
            width={isVertical ? 1080 : 1920}
            height={isVertical ? 1320 : 860}
            viewBox={`0 0 ${isVertical ? 1080 : 1920} ${isVertical ? 1320 : 860}`}
            style={{ width: "100%", height: "100%" }}
          >
            <CacheBox
              x={centerX}
              y={isVertical ? 600 : 420}
              width={180}
              height={90}
              label="TTL Expiration & LRU Eviction"
              status="miss"
              startFrame={1913}
            />
          </svg>
        </Sequence>

        {/* SCENE 5: Production Caching Architecture (2486 -> 3066) */}
        <Sequence from={2486} durationInFrames={580}>
          <ClientServerFlow
            mode="read"
            startFrame={2486}
            layout={currentLayout}
          />
        </Sequence>
      </div>

      {/* 4. SUBTITLES */}
      <TutorialSubtitles
        subtitles={CACHE_STRATEGIES_SUBTITLES}
        language={language}
        aspectRatio={aspectRatio}
        fontSize={isVertical ? 32 : 26}
      />

      {/* 5. CHAPTER TRACKER */}
      <ChapterNavBar
        chapters={CHAPTERS}
        currentFrame={frame}
        seriesWatermark="SYSTEM DESIGN • DISTRIBUTED CACHING"
        layout={currentLayout}
      />
    </AbsoluteFill>
  );
};

export const CacheStrategiesTutorialCompositions: React.FC = () => {
  return (
    <>
      <Composition
        id="CacheStrategiesTutorialVertical"
        component={() => <CacheStrategiesTutorialContent aspectRatio="9:16" language="en" />}
        durationInFrames={3066}
        fps={30}
        width={TUTORIAL_CANVAS.vertical.width}
        height={TUTORIAL_CANVAS.vertical.height}
      />
      <Composition
        id="CacheStrategiesTutorialHorizontal"
        component={() => <CacheStrategiesTutorialContent aspectRatio="16:9" language="en" />}
        durationInFrames={3066}
        fps={30}
        width={TUTORIAL_CANVAS.landscape.width}
        height={TUTORIAL_CANVAS.landscape.height}
      />
    </>
  );
};
