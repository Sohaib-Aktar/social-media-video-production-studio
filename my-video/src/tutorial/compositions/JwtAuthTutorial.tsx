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
import { JWT_SUBTITLES } from "../data/jwt_subtitles";

// Diagrams
import { ClientServerFlow } from "../diagrams/flows/ClientServerFlow";
import { JwtTokenFlow } from "../diagrams/flows/JwtTokenFlow";
import { ApiExchangeFlow } from "../diagrams/flows/ApiExchangeFlow";

export interface JwtAuthTutorialProps {
  aspectRatio?: "9:16" | "16:9";
  language?: "en" | "bn";
}

// 5 Chapters definition matching actual audio duration
const CHAPTERS: ChapterItem[] = [
  { id: "chap_01", title: "1. Sessions", startFrame: 0, durationInFrames: 714 },
  { id: "chap_02", title: "2. JWT Anatomy", startFrame: 714, durationInFrames: 1329 },
  { id: "chap_03", title: "3. Token Issuance", startFrame: 2043, durationInFrames: 781 },
  { id: "chap_04", title: "4. Verification", startFrame: 2824, durationInFrames: 779 },
  { id: "chap_05", title: "5. Security", startFrame: 3603, durationInFrames: 479 },
];

export const JwtAuthTutorialContent: React.FC<JwtAuthTutorialProps> = ({
  aspectRatio = "9:16",
  language = "en",
}) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  // Master fade-in / fade-out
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

  // Determine current chapter title for header
  let currentChapter = "The Problem with Sessions";
  if (frame >= 3603) currentChapter = "Security Best Practices";
  else if (frame >= 2824) currentChapter = "Stateless Verification";
  else if (frame >= 2043) currentChapter = "Token Issuance & Login Flow";
  else if (frame >= 714) currentChapter = "Anatomy of a JWT";

  const isVertical = aspectRatio === "9:16";
  const currentLayout = isVertical ? "vertical" : "landscape";

  return (
    <AbsoluteFill
      style={{
        backgroundColor: TUTORIAL_COLORS.background,
        background: TUTORIAL_COLORS.backgroundGradient,
        opacity: masterOpacity,
        overflow: "hidden",
      }}
    >
      {/* ───────────────────────────────────────────────────────────────────
          1. AUDIO TRACKS (Primary Narration + Ducked Background Music)
      ─────────────────────────────────────────────────────────────────── */}
      <Audio
        src={staticFile("jwt_narration.wav")}
        volume={1.0}
      />

      <Audio
        src={staticFile("bgm_bored_lets_play.m4a")}
        loop
        volume={(f) => {
          const startRamp = interpolate(f, [0, 25], [0, 0.14], { extrapolateRight: "clamp" });
          const endRamp = interpolate(f, [durationInFrames - 30, durationInFrames], [0.14, 0], { extrapolateLeft: "clamp" });
          return Math.min(startRamp, endRamp);
        }}
      />

      {/* ───────────────────────────────────────────────────────────────────
          2. PERSISTENT TUTORIAL HEADER
      ─────────────────────────────────────────────────────────────────── */}
      <TutorialHeader
        seriesTag="SYSTEM DESIGN & ARCHITECTURE"
        title={`JWT: ${currentChapter}`}
        accentKeyword="JWT"
        accentColor={TUTORIAL_COLORS.cyanPrimary}
        layout={currentLayout}
      />

      {/* ───────────────────────────────────────────────────────────────────
          3. SCENE SEQUENCES (Dynamic Timeline Matching Aligned Narration)
      ─────────────────────────────────────────────────────────────────── */}
      <div
        style={{
          position: "absolute",
          top: isVertical ? 360 : 130,
          left: 0,
          right: 0,
          bottom: isVertical ? 300 : 110,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        {/* SCENE 1: Problem with Sessions (0 → 714 frames / 23.81s) */}
        <Sequence from={0} durationInFrames={714} name="Scene 1: Problem with Sessions">
          <ClientServerFlow
            mode="write"
            startFrame={0}
            layout={currentLayout}
          />
        </Sequence>

        {/* SCENE 2: The Three Pieces of a JWT (714 → 1311 frames / 19.88s) */}
        <Sequence from={714} durationInFrames={1311 - 714} name="Scene 2: JWT Anatomy Breakdown">
          <JwtTokenFlow
            mode="breakdown"
            highlight="all"
            width={isVertical ? 980 : 1480}
            height={isVertical ? 920 : 600}
          />
        </Sequence>

        {/* SCENE 3: Header & Payload Structure (1311 → 2043 frames / 24.43s) */}
        <Sequence from={1311} durationInFrames={2043 - 1311} name="Scene 3: Decoded JSON Claims">
          <JwtTokenFlow
            mode="decoded_json"
            highlight="payload"
            width={isVertical ? 980 : 1480}
            height={isVertical ? 920 : 600}
          />
        </Sequence>

        {/* SCENE 4: Token Issuance & Login Flow (2043 → 2824 frames / 26.00s) */}
        <Sequence from={2043} durationInFrames={2824 - 2043} name="Scene 4: Login Issuance Flow">
          <ApiExchangeFlow
            step="login_issuance"
            highlightKey={true}
            dbLookupRequired={true}
            width={isVertical ? 980 : 1480}
            height={isVertical ? 920 : 600}
            layout={currentLayout}
          />
        </Sequence>

        {/* SCENE 5: Stateless Local Verification (2824 → 3603 frames / 25.98s) */}
        <Sequence from={2824} durationInFrames={3603 - 2824} name="Scene 5: Stateless Verification">
          <ApiExchangeFlow
            step="stateless_verification"
            highlightKey={true}
            dbLookupRequired={false}
            width={isVertical ? 980 : 1480}
            height={isVertical ? 920 : 600}
            layout={currentLayout}
          />
        </Sequence>

        {/* SCENE 6: Security Best Practices (3603 → 4082 frames / 15.97s) */}
        <Sequence from={3603} durationInFrames={4082 - 3603} name="Scene 6: Security Best Practices">
          <JwtTokenFlow
            mode="security_checklist"
            highlight="security"
            width={isVertical ? 980 : 1480}
            height={isVertical ? 920 : 600}
          />
        </Sequence>
      </div>

      {/* ───────────────────────────────────────────────────────────────────
          4. SYNCHRONIZED SUBTITLES (English / Bengali)
      ─────────────────────────────────────────────────────────────────── */}
      <TutorialSubtitles
        subtitles={JWT_SUBTITLES}
        language={language}
        aspectRatio={aspectRatio}
        fontSize={isVertical ? 32 : 26}
      />

      {/* ───────────────────────────────────────────────────────────────────
          5. BOTTOM CHAPTER TRACKER
      ─────────────────────────────────────────────────────────────────── */}
      <ChapterNavBar
        chapters={CHAPTERS}
        currentFrame={frame}
        seriesWatermark="SYSTEM DESIGN • JWT AUTHENTICATION"
        layout={currentLayout}
      />
    </AbsoluteFill>
  );
};

export const JwtAuthTutorialCompositions: React.FC = () => {
  return (
    <>
      <Composition
        id="JwtAuthTutorialVertical"
        component={() => <JwtAuthTutorialContent aspectRatio="9:16" language="en" />}
        durationInFrames={4082}
        fps={30}
        width={TUTORIAL_CANVAS.vertical.width}
        height={TUTORIAL_CANVAS.vertical.height}
      />
      <Composition
        id="JwtAuthTutorialHorizontal"
        component={() => <JwtAuthTutorialContent aspectRatio="16:9" language="en" />}
        durationInFrames={4082}
        fps={30}
        width={TUTORIAL_CANVAS.landscape.width}
        height={TUTORIAL_CANVAS.landscape.height}
      />
    </>
  );
};
