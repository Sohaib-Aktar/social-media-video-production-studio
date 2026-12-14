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
const TOTAL_FRAMES = 1273; // 42.433s from day03_timing.json
const BEAT2_START = 105;   // 3.50s — story + app play begins
const BEAT3_START = 888;   // 29.60s — Swipe/Settings + Night Themes
const BEAT4_START = 1139;  // 37.96s — Jamaati Google Play End Card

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
          }}
        >
          {subtitle}
        </div>
      ) : null}
    </div>
  );
};

const HOOK_ITEMS = [
  { count: "33", label: "SubhanAllah", enterFrame: 10 },
  { count: "33", label: "Alhamdulillah", enterFrame: 30 },
  { count: "34", label: "Allahu Akbar", enterFrame: 50 },
];

const HookStage: React.FC<{ durationFrames: number }> = ({ durationFrames }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const headerSpring = spring({
    frame,
    fps,
    config: SPRING_PRESETS.smooth,
  });

  const fadeOut = interpolate(
    frame,
    [durationFrames - 12, durationFrames],
    [1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  const gentleDrift = interpolate(frame, [0, durationFrames], [1.0, 1.028], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        left: 72,
        right: 170,
        top: 310,
        bottom: 410,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        gap: 34,
        opacity: fadeOut,
        transform: `scale(${gentleDrift})`,
      }}
    >
      <div
        style={{
          padding: "10px 26px",
          borderRadius: 999,
          border: `1.5px solid ${JAMAATI_COLORS.mutedGoldSoft}`,
          backgroundColor: JAMAATI_COLORS.forestCard,
          fontFamily: JAMAATI_FONTS.editorial,
          fontSize: 22,
          fontWeight: 700,
          letterSpacing: "0.14em",
          color: JAMAATI_COLORS.mutedGold,
          opacity: headerSpring,
        }}
      >
        TASBIH-E-FATIMI
      </div>

      <div
        style={{
          fontFamily: JAMAATI_FONTS.editorial,
          fontSize: 74,
          fontWeight: 800,
          lineHeight: 1.12,
          color: JAMAATI_COLORS.ivory,
          textAlign: "center",
          transform: `translateY(${interpolate(headerSpring, [0, 1], [18, 0])}px)`,
        }}
      >
        Why 33, 33, 34?
      </div>

      <div
        style={{
          display: "flex",
          flexDirection: "column",
          gap: 20,
          width: "100%",
          maxWidth: 620,
          marginTop: 8,
        }}
      >
        {HOOK_ITEMS.map((item) => {
          const itemSpring = spring({
            frame: Math.max(0, frame - item.enterFrame),
            fps,
            config: SPRING_PRESETS.smooth,
          });
          return (
            <div
              key={item.label}
              style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "space-between",
                padding: "22px 34px",
                borderRadius: 24,
                backgroundColor: JAMAATI_COLORS.forestCard,
                border: `2px solid ${JAMAATI_COLORS.mutedGoldSoft}`,
                boxShadow: `0 14px 36px ${JAMAATI_COLORS.cardShadow}`,
                opacity: itemSpring,
                transform: `translateY(${interpolate(itemSpring, [0, 1], [18, 0])}px)`,
              }}
            >
              <span
                style={{
                  fontFamily: JAMAATI_FONTS.editorial,
                  fontSize: 38,
                  fontWeight: 700,
                  color: JAMAATI_COLORS.ivory,
                }}
              >
                {item.label}
              </span>
              <span
                style={{
                  fontFamily: JAMAATI_FONTS.editorial,
                  fontSize: 42,
                  fontWeight: 800,
                  color: JAMAATI_COLORS.mutedGold,
                }}
              >
                {item.count}×
              </span>
            </div>
          );
        })}
      </div>
    </div>
  );
};

const StoryAppStage: React.FC<{ durationFrames: number }> = ({ durationFrames }) => {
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

const FeaturesNightStage: React.FC<{ durationFrames: number }> = ({ durationFrames }) => {
  const frame = useCurrentFrame();

  const stageOpacity = interpolate(
    frame,
    [0, 12, durationFrames - 12, durationFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  const breatheScale = interpolate(frame, [0, durationFrames], [1.0, 1.024], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const clipOpacity = interpolate(frame, [138, 152], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const greenOpacity = interpolate(frame, [138, 152, 194, 206], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const goldOpacity = interpolate(frame, [194, 206], [0, 1], {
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
        <div style={{ position: "absolute", inset: 0, opacity: clipOpacity }}>
          <OffthreadVideo
            src={staticFile("jamaati_day03/clip_features_swipe_settings.mp4")}
            muted
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        </div>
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

export const JamaatiDay03ReelContent: React.FC = () => {
  return (
    <AbsoluteFill>
      <JamaatiForestBackground />

      <Sequence durationInFrames={BEAT2_START}>
        <HookStage durationFrames={BEAT2_START} />
      </Sequence>

      <Sequence from={BEAT2_START} durationInFrames={BEAT3_START - BEAT2_START}>
        <StoryAppStage durationFrames={BEAT3_START - BEAT2_START} />
      </Sequence>

      <Sequence from={BEAT3_START} durationInFrames={BEAT4_START - BEAT3_START}>
        <FeaturesNightStage durationFrames={BEAT4_START - BEAT3_START} />
      </Sequence>

      <Sequence from={BEAT4_START} durationInFrames={TOTAL_FRAMES - BEAT4_START}>
        <JamaatiEndCard
          durationFrames={TOTAL_FRAMES - BEAT4_START}
          logoFile="jamaati_day03/jamaati_play_store_512.png"
          dissolveFrames={14}
        />
      </Sequence>

      <Audio src={staticFile("jamaati_day03/narration_day03_master.wav")} />
    </AbsoluteFill>
  );
};

// =============================================================================
// COVER STILL (1080x1920, center 1080x1080 crop safe)
// =============================================================================
export const JamaatiDay03CoverStill: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: JAMAATI_COLORS.forestGreen }}>
      <AbsoluteFill
        style={{
          backgroundImage:
            "radial-gradient(ellipse 80% 55% at 50% 48%, rgba(16, 76, 59, 0.62) 0%, rgba(7, 41, 31, 0) 72%)",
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

export const JamaatiPostLaunchDay03Compositions: React.FC = () => {
  return (
    <>
      <Composition
        id="JamaatiPostLaunchDay03Reel"
        component={JamaatiDay03ReelContent}
        durationInFrames={TOTAL_FRAMES}
        fps={FPS}
        width={1080}
        height={1920}
      />
      <Still
        id="JamaatiPostLaunchDay03Cover"
        component={JamaatiDay03CoverStill}
        width={1080}
        height={1920}
      />
    </>
  );
};
