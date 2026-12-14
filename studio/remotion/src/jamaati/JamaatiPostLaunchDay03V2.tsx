import React from "react";
import {
  AbsoluteFill,
  Audio,
  Composition,
  Img,
  interpolate,
  OffthreadVideo,
  Sequence,
  spring,
  staticFile,
  Still,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { SPRING_PRESETS } from "../theme/tokens";
import { JAMAATI_COLORS, JAMAATI_FONTS } from "../theme/jamaati_tokens";
import { JamaatiEndCard, JamaatiForestBackground } from "./JamaatiShared";

const FPS = 30;
const TOTAL_FRAMES = 1273; // 42.433s synced to narration_day03_master.wav
const BEAT2A_START = 298;  // 9.93s  — stone hand-mill close-up
const BEAT2B_START = 495;  // 16.50s — real Jamaati SubhanAllah/Alhamdulillah counting
const BEAT3A_START = 888;  // 29.60s — 3D bedside nightstand with tracked live Jamaati UI
const BEAT3B_START = 1032; // 34.40s — authentic Green & Gold night themes
const BEAT4A_START = 1139; // 37.97s — 3D bedside phone pushing into real Play Store page
const BEAT4B_START = 1214; // 40.47s — Jamaati Google Play End Card

// Safe-zone layout inside 1080x1920 (clear of top 220px, right 170px, bottom 370px)
const PHONE_FRAME = {
  left: 232,
  top: 392,
  width: 556,
  height: 1158,
  borderRadius: 38,
};

interface EditorialPillProps {
  title: string;
  subtitle?: string;
  durationFrames: number;
  accentGold?: boolean;
}

const EditorialPill: React.FC<EditorialPillProps> = ({
  title,
  subtitle,
  durationFrames,
  accentGold = false,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const entrance = spring({
    frame,
    fps,
    config: SPRING_PRESETS.smooth,
  });

  const opacity = interpolate(
    frame,
    [0, 12, durationFrames - 12, durationFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  const translateY = interpolate(entrance, [0, 1], [16, 0]);

  return (
    <div
      style={{
        position: "absolute",
        left: 72,
        right: 170,
        top: 226,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: 12,
        opacity,
        transform: `translateY(${translateY}px)`,
        zIndex: 30,
      }}
    >
      <div
        style={{
          display: "inline-flex",
          alignItems: "center",
          gap: 14,
          padding: "16px 34px",
          borderRadius: 999,
          backgroundColor: JAMAATI_COLORS.forestCard,
          border: `2px solid ${accentGold ? JAMAATI_COLORS.mutedGold : JAMAATI_COLORS.mutedGoldSoft}`,
          boxShadow: `0 12px 34px ${JAMAATI_COLORS.cardShadow}`,
        }}
      >
        <div
          style={{
            width: 11,
            height: 11,
            borderRadius: "50%",
            backgroundColor: JAMAATI_COLORS.mutedGold,
            flexShrink: 0,
          }}
        />
        <span
          style={{
            fontFamily: JAMAATI_FONTS.editorial,
            fontSize: 36,
            fontWeight: 700,
            letterSpacing: "-0.01em",
            color: JAMAATI_COLORS.ivory,
            lineHeight: 1.2,
          }}
        >
          {title}
        </span>
      </div>
      {subtitle ? (
        <div
          style={{
            fontFamily: JAMAATI_FONTS.editorial,
            fontSize: 24,
            fontWeight: 600,
            letterSpacing: "0.02em",
            color: JAMAATI_COLORS.mutedGold,
            textAlign: "center",
            textShadow: `0 2px 12px ${JAMAATI_COLORS.cardShadow}`,
          }}
        >
          {subtitle}
        </div>
      ) : null}
    </div>
  );
};

const TopForestVignette: React.FC = () => (
  <div
    style={{
      position: "absolute",
      top: 0,
      left: 0,
      right: 0,
      height: 460,
      background:
        "linear-gradient(180deg, rgba(7, 41, 31, 0.82) 0%, rgba(7, 41, 31, 0.36) 60%, rgba(7, 41, 31, 0) 100%)",
      zIndex: 15,
      pointerEvents: "none",
    }}
  />
);

interface FullBleedPlateProps {
  videoFile: string;
  durationFrames: number;
  scaleEnd?: number;
}

const FullBleedPlate: React.FC<FullBleedPlateProps> = ({
  videoFile,
  durationFrames,
  scaleEnd = 1.02,
}) => {
  const frame = useCurrentFrame();

  const opacity = interpolate(
    frame,
    [0, 10, durationFrames - 10, durationFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  const scale = interpolate(frame, [0, durationFrames], [1.0, scaleEnd], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ opacity, backgroundColor: JAMAATI_COLORS.forestGreen }}>
      <OffthreadVideo
        src={staticFile(videoFile)}
        muted
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale})`,
          transformOrigin: "center center",
        }}
      />
      <TopForestVignette />
    </AbsoluteFill>
  );
};

const Beat1OpeningStage: React.FC<{ durationFrames: number }> = ({ durationFrames }) => {
  const frame = useCurrentFrame();

  const fadeOut = interpolate(
    frame,
    [durationFrames - 10, durationFrames],
    [1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  return (
    <AbsoluteFill style={{ opacity: fadeOut, backgroundColor: JAMAATI_COLORS.forestGreen }}>
      <OffthreadVideo
        src={staticFile("jamaati_day03_v2/gemini_opening_story_10s.mp4")}
        muted
        style={{ width: "100%", height: "100%", objectFit: "cover" }}
      />
      <TopForestVignette />
      <EditorialPill
        title="Why 33, 33, 34?"
        subtitle="The Story of Tasbih-e-Fatimi"
        durationFrames={150}
      />
    </AbsoluteFill>
  );
};

const Beat2BStoryAppStage: React.FC<{ durationFrames: number }> = ({ durationFrames }) => {
  const frame = useCurrentFrame();

  const opacity = interpolate(
    frame,
    [0, 12, durationFrames - 12, durationFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  const breatheScale = interpolate(frame, [0, durationFrames], [1.0, 1.024], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill>
      <EditorialPill
        title="The Story of Tasbih-e-Fatimi"
        subtitle="Sahih al-Bukhari 5361 · Sahih Muslim 2727"
        durationFrames={durationFrames}
      />
      <div
        style={{
          position: "absolute",
          left: PHONE_FRAME.left,
          top: PHONE_FRAME.top,
          width: PHONE_FRAME.width,
          height: PHONE_FRAME.height,
          borderRadius: PHONE_FRAME.borderRadius,
          overflow: "hidden",
          border: `2.5px solid ${JAMAATI_COLORS.mutedGoldSoft}`,
          boxShadow: `0 24px 64px ${JAMAATI_COLORS.cardShadow}`,
          backgroundColor: JAMAATI_COLORS.forestGreen,
          opacity,
          transform: `scale(${breatheScale})`,
          transformOrigin: "center center",
          zIndex: 10,
        }}
      >
        <OffthreadVideo
          src={staticFile("jamaati_day03/clip_story_dhikr_play.mp4")}
          muted
          style={{ width: "100%", height: "100%", objectFit: "cover" }}
        />
      </div>
    </AbsoluteFill>
  );
};

const Beat3BNightThemesStage: React.FC<{ durationFrames: number }> = ({ durationFrames }) => {
  const frame = useCurrentFrame();

  const stageOpacity = interpolate(
    frame,
    [0, 10, durationFrames - 10, durationFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  const breatheScale = interpolate(frame, [0, durationFrames], [1.0, 1.025], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const greenOpacity = interpolate(frame, [0, 44, 56], [1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const goldOpacity = interpolate(frame, [44, 56], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill>
      <EditorialPill
        title="Swipe or Tap · Night Themes"
        subtitle="Light · Dark · Green · Gold"
        durationFrames={durationFrames}
        accentGold
      />
      <div
        style={{
          position: "absolute",
          left: PHONE_FRAME.left,
          top: PHONE_FRAME.top,
          width: PHONE_FRAME.width,
          height: PHONE_FRAME.height,
          borderRadius: PHONE_FRAME.borderRadius,
          overflow: "hidden",
          border: `2.5px solid ${JAMAATI_COLORS.mutedGold}`,
          boxShadow: `0 24px 64px ${JAMAATI_COLORS.cardShadow}`,
          backgroundColor: JAMAATI_COLORS.forestGreen,
          opacity: stageOpacity,
          transform: `scale(${breatheScale})`,
          transformOrigin: "center center",
          zIndex: 10,
        }}
      >
        <Img
          src={staticFile("jamaati_day03/theme_green_allahuakbar.png")}
          style={{
            position: "absolute",
            inset: 0,
            width: "100%",
            height: "100%",
            objectFit: "cover",
            opacity: greenOpacity,
          }}
        />
        <Img
          src={staticFile("jamaati_day03/theme_gold_allahuakbar.png")}
          style={{
            position: "absolute",
            inset: 0,
            width: "100%",
            height: "100%",
            objectFit: "cover",
            opacity: goldOpacity,
          }}
        />
      </div>
    </AbsoluteFill>
  );
};

export const JamaatiDay03V2ReelContent: React.FC = () => {
  return (
    <AbsoluteFill>
      <JamaatiForestBackground />

      <Sequence durationInFrames={BEAT2A_START}>
        <Beat1OpeningStage durationFrames={BEAT2A_START} />
      </Sequence>

      <Sequence from={BEAT2A_START} durationInFrames={BEAT2B_START - BEAT2A_START}>
        <FullBleedPlate
          videoFile="jamaati_day03_v2/gemini_handmill_closeup_7s.mp4"
          durationFrames={BEAT2B_START - BEAT2A_START}
          scaleEnd={1.03}
        />
        <EditorialPill
          title="A Gift Better Than a Helper"
          subtitle="Sahih al-Bukhari 5361 · Sahih Muslim 2727"
          durationFrames={BEAT2B_START - BEAT2A_START}
        />
      </Sequence>

      <Sequence from={BEAT2B_START} durationInFrames={BEAT3A_START - BEAT2B_START}>
        <Beat2BStoryAppStage durationFrames={BEAT3A_START - BEAT2B_START} />
      </Sequence>

      <Sequence from={BEAT3A_START} durationInFrames={BEAT3B_START - BEAT3A_START}>
        <FullBleedPlate
          videoFile="jamaati_day03_v2/gemini_bedside_live_app.mp4"
          durationFrames={BEAT3B_START - BEAT3A_START}
          scaleEnd={1.015}
        />
        <EditorialPill
          title="Swipe or Tap · Night Themes"
          subtitle="Light · Dark · Green · Gold"
          durationFrames={BEAT3B_START - BEAT3A_START}
          accentGold
        />
      </Sequence>

      <Sequence from={BEAT3B_START} durationInFrames={BEAT4A_START - BEAT3B_START}>
        <Beat3BNightThemesStage durationFrames={BEAT4A_START - BEAT3B_START} />
      </Sequence>

      <Sequence from={BEAT4A_START} durationInFrames={BEAT4B_START - BEAT4A_START}>
        <FullBleedPlate
          videoFile="jamaati_day03_v2/gemini_bedside_playstore.mp4"
          durationFrames={BEAT4B_START - BEAT4A_START}
          scaleEnd={1.015}
        />
        <EditorialPill
          title="Find it on Google Play"
          durationFrames={BEAT4B_START - BEAT4A_START}
          accentGold
        />
      </Sequence>

      <Sequence from={BEAT4B_START} durationInFrames={TOTAL_FRAMES - BEAT4B_START}>
        <JamaatiEndCard
          durationFrames={TOTAL_FRAMES - BEAT4B_START}
          logoFile="jamaati_day03/jamaati_play_store_512.png"
          dissolveFrames={10}
        />
      </Sequence>

      <Audio src={staticFile("jamaati_day03/narration_day03_master.wav")} />
    </AbsoluteFill>
  );
};

// =============================================================================
// COVER STILL v2 (1080x1920, center 1080x1080 crop safe)
// =============================================================================
export const JamaatiDay03V2CoverStill: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: JAMAATI_COLORS.forestGreen }}>
      <Img
        src={staticFile("jamaati_day03_v2/historic_room_still.png")}
        style={{
          position: "absolute",
          inset: 0,
          width: "100%",
          height: "100%",
          objectFit: "cover",
        }}
      />
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse 85% 65% at 50% 48%, rgba(7, 41, 31, 0.72) 0%, rgba(7, 41, 31, 0.88) 100%)",
        }}
      />
      <div
        style={{
          position: "absolute",
          left: 90,
          right: 90,
          top: 430,
          bottom: 430,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "space-between",
          textAlign: "center",
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 22 }}>
          <div
            style={{
              width: 96,
              height: 96,
              borderRadius: 24,
              overflow: "hidden",
              border: `2px solid ${JAMAATI_COLORS.mutedGold}`,
              boxShadow: `0 12px 30px ${JAMAATI_COLORS.cardShadow}`,
            }}
          >
            <Img
              src={staticFile("jamaati_day03/jamaati_play_store_512.png")}
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </div>
          <span
            style={{
              fontFamily: JAMAATI_FONTS.editorial,
              fontSize: 44,
              fontWeight: 700,
              color: JAMAATI_COLORS.ivory,
              letterSpacing: "-0.01em",
            }}
          >
            Jamaati
          </span>
        </div>

        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            gap: 24,
          }}
        >
          <div
            style={{
              fontFamily: JAMAATI_FONTS.editorial,
              fontSize: 82,
              fontWeight: 800,
              lineHeight: 1.08,
              color: JAMAATI_COLORS.ivory,
              letterSpacing: "-0.02em",
            }}
          >
            Why 33, 33, 34?
          </div>
          <div
            style={{
              fontFamily: JAMAATI_FONTS.editorial,
              fontSize: 42,
              fontWeight: 700,
              color: JAMAATI_COLORS.mutedGold,
            }}
          >
            The Story of Tasbih-e-Fatimi
          </div>
        </div>

        <div
          style={{
            padding: "16px 36px",
            borderRadius: 999,
            border: `2px solid ${JAMAATI_COLORS.mutedGoldSoft}`,
            backgroundColor: JAMAATI_COLORS.forestCard,
            fontFamily: JAMAATI_FONTS.editorial,
            fontSize: 28,
            fontWeight: 600,
            color: JAMAATI_COLORS.ivory,
          }}
        >
          Sahih al-Bukhari 5361 · Muslim 2727
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const JamaatiPostLaunchDay03V2Compositions: React.FC = () => {
  return (
    <>
      <Composition
        id="JamaatiPostLaunchDay03V2Reel"
        component={JamaatiDay03V2ReelContent}
        durationInFrames={TOTAL_FRAMES}
        fps={FPS}
        width={1080}
        height={1920}
      />
      <Still
        id="JamaatiPostLaunchDay03V2Cover"
        component={JamaatiDay03V2CoverStill}
        width={1080}
        height={1920}
      />
    </>
  );
};
