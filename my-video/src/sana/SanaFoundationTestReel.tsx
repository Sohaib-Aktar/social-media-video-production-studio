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
  SANA_COLORS,
  SANA_FONTS,
  SANA_CANVAS,
  SANA_IDENTITY,
} from "../theme/sana_tokens";
import { SanaTitleBanner } from "./SanaTitleBanner";
import { SanaSubtitles, SubtitleCue } from "./SanaSubtitles";
import { SanaOutroCard } from "./SanaOutroCard";

const TEST_TOTAL_FRAMES = 150; // 5.0 seconds at 30fps
const TEST_FPS = 30;

const TEST_CUES: SubtitleCue[] = [
  {
    text: "Technical test: Verifying 9:16 Instagram Reel safe zones.",
    startFrame: 15,
    durationInFrames: 50,
    emphasis: "Instagram Reel",
  },
  {
    text: "Remotion environment, typography, and color tokens validated.",
    startFrame: 68,
    durationInFrames: 45,
    emphasis: "validated",
  },
];

/**
 * SanaFoundationTestReelContent — Visual Test Component
 *
 * NOTE: This is explicitly a TECHNICAL TEST COMPOSITION to verify the Remotion
 * rendering engine, safe-zone layouts, typography tokens, and audio bus.
 * It is NOT an actual Sana Reel (no fabricated footage).
 */
export const SanaFoundationTestReelContent: React.FC = () => {
  const frame = useCurrentFrame();

  return (
    <AbsoluteFill
      style={{
        backgroundColor: SANA_COLORS.background,
        color: SANA_COLORS.textPrimary,
        fontFamily: SANA_FONTS.body,
        overflow: "hidden",
      }}
    >
      {/* 1. Acoustic Test Bus (low level ambient verification) */}
      <Audio
        src={staticFile("bgm_bored_lets_play.m4a")}
        volume={0.18}
        startFrom={0}
        endAt={TEST_TOTAL_FRAMES}
      />

      {/* 2. Calibration Gradient Background (Warm Heritage Palette) */}
      <AbsoluteFill
        style={{
          background: `radial-gradient(circle at 50% 35%, #251815 0%, #150E0D 55%, ${SANA_COLORS.background} 100%)`,
        }}
      />

      {/* 3. Instagram Safe Zone Visualizer Guide (Diagnostic Layer) */}
      <div
        style={{
          position: "absolute",
          top: SANA_CANVAS.safeZones.topPadding,
          bottom: SANA_CANVAS.safeZones.bottomPadding,
          left: SANA_CANVAS.safeZones.leftPadding,
          right: SANA_CANVAS.safeZones.rightPadding,
          border: `1px dashed ${SANA_COLORS.borderGold}`,
          borderRadius: 20,
          pointerEvents: "none",
          zIndex: 10,
        }}
      >
        <div
          style={{
            position: "absolute",
            top: 10,
            right: 14,
            fontSize: 14,
            fontFamily: SANA_FONTS.mono,
            color: SANA_COLORS.marigoldMustard,
            opacity: 0.6,
          }}
        >
          IG SAFE ZONE BOUNDARY
        </div>
      </div>

      {/* 4. Technical Test Header Watermark */}
      <div
        style={{
          position: "absolute",
          top: 80,
          left: 0,
          right: 0,
          textAlign: "center",
          zIndex: 40,
        }}
      >
        <span
          style={{
            display: "inline-block",
            padding: "8px 24px",
            backgroundColor: "rgba(184, 74, 57, 0.25)",
            border: `1px solid ${SANA_COLORS.terracotta}`,
            borderRadius: 30,
            fontFamily: SANA_FONTS.mono,
            fontSize: 15,
            letterSpacing: 2,
            color: SANA_COLORS.vintageLinen,
            textTransform: "uppercase",
          }}
        >
          [TECHNICAL TEST COMPOSITION — SANA ARCHITECTURE]
        </span>
      </div>

      {/* 5. Center Information Matrix */}
      <div
        style={{
          position: "absolute",
          top: "42%",
          left: "50%",
          transform: "translate(-50%, -50%)",
          width: 860,
          padding: "36px 40px",
          backgroundColor: SANA_COLORS.surfaceDark,
          border: `1px solid ${SANA_COLORS.borderGold}`,
          borderRadius: 24,
          backdropFilter: "blur(18px)",
          boxShadow: "0 25px 60px rgba(0,0,0,0.6)",
          zIndex: 30,
        }}
      >
        <div
          style={{
            fontFamily: SANA_FONTS.mono,
            fontSize: 16,
            color: SANA_COLORS.marigoldMustard,
            letterSpacing: 2,
            textTransform: "uppercase",
            marginBottom: 12,
          }}
        >
          System Verification Status • Frame {frame}/{TEST_TOTAL_FRAMES}
        </div>

        <h2
          style={{
            margin: "0 0 16px 0",
            fontFamily: SANA_FONTS.editorial,
            fontSize: 38,
            fontWeight: 700,
            color: SANA_COLORS.textPrimary,
            lineHeight: 1.25,
          }}
        >
          {SANA_IDENTITY.name} ({SANA_IDENTITY.handle})
        </h2>

        <div
          style={{
            display: "grid",
            gridTemplateColumns: "1fr 1fr",
            gap: 16,
            fontFamily: SANA_FONTS.mono,
            fontSize: 14,
            color: SANA_COLORS.textMuted,
          }}
        >
          <div
            style={{
              padding: 12,
              backgroundColor: SANA_COLORS.surfaceGlass,
              borderRadius: 10,
              border: `1px solid ${SANA_COLORS.borderSubtle}`,
            }}
          >
            <strong style={{ color: SANA_COLORS.marigoldMustard }}>Canvas:</strong> 1080×1920 (9:16)
          </div>
          <div
            style={{
              padding: 12,
              backgroundColor: SANA_COLORS.surfaceGlass,
              borderRadius: 10,
              border: `1px solid ${SANA_COLORS.borderSubtle}`,
            }}
          >
            <strong style={{ color: SANA_COLORS.marigoldMustard }}>Target FPS:</strong> 30.00 CFR
          </div>
          <div
            style={{
              padding: 12,
              backgroundColor: SANA_COLORS.surfaceGlass,
              borderRadius: 10,
              border: `1px solid ${SANA_COLORS.borderSubtle}`,
            }}
          >
            <strong style={{ color: SANA_COLORS.marigoldMustard }}>Beauty Mark:</strong> Left Cheek (Viewer Right)
          </div>
          <div
            style={{
              padding: 12,
              backgroundColor: SANA_COLORS.surfaceGlass,
              borderRadius: 10,
              border: `1px solid ${SANA_COLORS.borderSubtle}`,
            }}
          >
            <strong style={{ color: SANA_COLORS.marigoldMustard }}>On-Screen Text:</strong> English Only
          </div>
        </div>
      </div>

      {/* 6. Title Banner Component Test (Frames 10 to 110) */}
      <Sequence from={10} durationInFrames={100}>
        <SanaTitleBanner
          seriesName="CALCUTTA IN A TEACUP"
          title="Architecture Ready"
          subtitle="Waiting for authentic Google Flow video upload"
          startFrame={0}
          durationInFrames={95}
        />
      </Sequence>

      {/* 7. Subtitles Component Test (Frames 15 to 115) */}
      <Sequence from={0} durationInFrames={115}>
        <SanaSubtitles cues={TEST_CUES} />
      </Sequence>

      {/* 8. Outro Card Component Test (Frames 110 to 150) */}
      <Sequence from={110} durationInFrames={40}>
        <SanaOutroCard
          startFrame={0}
          durationInFrames={40}
          customCallToAction="Awaiting Google Flow footage intake"
        />
      </Sequence>
    </AbsoluteFill>
  );
};

export const SanaFoundationTestReel: React.FC = () => {
  return (
    <Composition
      id="SanaFoundationTestReel"
      component={SanaFoundationTestReelContent}
      durationInFrames={TEST_TOTAL_FRAMES}
      fps={TEST_FPS}
      width={SANA_CANVAS.width}
      height={SANA_CANVAS.height}
    />
  );
};
