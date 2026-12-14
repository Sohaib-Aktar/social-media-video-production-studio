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
const sec = (s: number) => Math.round(s * FPS);

// Safe-zone layout inside 1080x1920 (clear of top 220px, right 170px, bottom 370px)
const PHONE_FRAME = {
  left: 232, // x = 232..788 -> 292px right clearance (>170px)
  top: 392,  // y = 392..1550 -> clears top editorial pill (y=232..356) & bottom 370px bar
  width: 556,
  height: 1158,
  borderRadius: 38,
};

interface EditorialOverlayPillProps {
  text: string;
  startFrame: number;
  endFrame: number;
  accentGold?: boolean;
}

const EditorialOverlayPill: React.FC<EditorialOverlayPillProps> = ({
  text,
  startFrame,
  endFrame,
  accentGold = false,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const localFrame = frame - startFrame;
  const entrance = spring({
    frame: Math.max(0, localFrame),
    fps,
    config: SPRING_PRESETS.smooth,
  });

  const opacity = interpolate(
    frame,
    [startFrame, startFrame + 10, endFrame - 10, endFrame],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  const translateY = interpolate(entrance, [0, 1], [16, 0]);

  return (
    <div
      style={{
        position: "absolute",
        left: 72,
        right: 170, // Clear of right-hand platform engagement controls
        top: 234,
        display: "flex",
        justifyContent: "center",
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
          padding: "20px 38px",
          borderRadius: 999,
          backgroundColor: JAMAATI_COLORS.forestCard,
          border: `2px solid ${accentGold ? JAMAATI_COLORS.mutedGold : JAMAATI_COLORS.mutedGoldSoft}`,
          boxShadow: `0 12px 34px ${JAMAATI_COLORS.cardShadow}`,
        }}
      >
        <div
          style={{
            width: 12,
            height: 12,
            borderRadius: "50%",
            backgroundColor: JAMAATI_COLORS.mutedGold,
            flexShrink: 0,
          }}
        />
        <span
          style={{
            fontFamily: JAMAATI_FONTS.editorial,
            fontSize: 42,
            fontWeight: 700,
            letterSpacing: "-0.01em",
            color: JAMAATI_COLORS.ivory,
            lineHeight: 1.2,
          }}
        >
          {text}
        </span>
      </div>
    </div>
  );
};

interface AuthenticPhoneStageProps {
  videoFile: string;
  durationFrames: number;
}

const AuthenticPhoneStage: React.FC<AuthenticPhoneStageProps> = ({
  videoFile,
  durationFrames,
}) => {
  const frame = useCurrentFrame();

  // Gentle continuous scale motion keeps static hold segments alive and prevents freeze false-positives
  const breatheScale = interpolate(frame, [0, durationFrames], [1.0, 1.022], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const fadeOut = interpolate(
    frame,
    [durationFrames - 10, durationFrames],
    [1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  return (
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
        opacity: fadeOut,
        transform: `scale(${breatheScale})`,
        transformOrigin: "center center",
        zIndex: 10,
      }}
    >
      <OffthreadVideo
        src={staticFile(videoFile)}
        muted
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
        }}
      />
    </div>
  );
};

export const JamaatiDay01MasterContent: React.FC = () => {
  return (
    <AbsoluteFill>
      <JamaatiForestBackground />

      <Sequence durationInFrames={sec(10)}>
        <AuthenticPhoneStage
          videoFile="jamaati_day01/jamaati_day01_counter_10s.mp4"
          durationFrames={sec(10)}
        />
        <EditorialOverlayPill
          text="Tasbih on your phone"
          startFrame={0}
          endFrame={sec(3)}
        />
        <EditorialOverlayPill
          text="Swipe to count"
          startFrame={sec(3)}
          endFrame={sec(10)}
          accentGold
        />
      </Sequence>

      <Sequence from={sec(10)} durationInFrames={sec(6)}>
        <JamaatiEndCard durationFrames={sec(6)} />
      </Sequence>

      <Audio src={staticFile("jamaati_day01/narration_16s_master.wav")} />
    </AbsoluteFill>
  );
};

// =============================================================================
// 2. SHORT WHATSAPP STATUS CUT (~11s-12s)
// =============================================================================
export type JamaatiWhatsAppProps = {
  totalFrames?: number;
  endCardStartFrame?: number;
  swipeOverlayStartFrame?: number;
};

export const JamaatiDay01WhatsAppContent: React.FC<JamaatiWhatsAppProps> = ({
  endCardStartFrame = 216,
  swipeOverlayStartFrame = 70,
  totalFrames = 360,
}) => {
  const endCardDuration = Math.max(sec(3), totalFrames - endCardStartFrame);
  return (
    <AbsoluteFill>
      <JamaatiForestBackground />

      <Sequence durationInFrames={endCardStartFrame}>
        <AuthenticPhoneStage
          videoFile="jamaati_day01/jamaati_day01_counter_wa.mp4"
          durationFrames={endCardStartFrame}
        />
        <EditorialOverlayPill
          text="Tasbih on your phone"
          startFrame={0}
          endFrame={swipeOverlayStartFrame}
        />
        <EditorialOverlayPill
          text="Swipe to count"
          startFrame={swipeOverlayStartFrame}
          endFrame={endCardStartFrame}
          accentGold
        />
      </Sequence>

      <Sequence from={endCardStartFrame} durationInFrames={endCardDuration}>
        <JamaatiEndCard durationFrames={endCardDuration} />
      </Sequence>

      <Audio src={staticFile("jamaati_day01/narration_wa_short.wav")} />
    </AbsoluteFill>
  );
};

// =============================================================================
// 3. COVER STILL (1080x1920, center 1080x1080 crop safe)
// =============================================================================
export const JamaatiDay01CoverStill: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: JAMAATI_COLORS.forestGreen }}>
      <AbsoluteFill
        style={{
          backgroundImage:
            "radial-gradient(ellipse 80% 55% at 50% 48%, rgba(16, 76, 59, 0.62) 0%, rgba(7, 41, 31, 0) 72%)",
        }}
      />
      {/* Center 1080x1080 safe region (y = 420..1500) */}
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
              src={staticFile("jamaati_day01/jamaati_play_store_512.png")}
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </div>
          <div style={{ textAlign: "left" }}>
            <div
              style={{
                fontFamily: JAMAATI_FONTS.editorial,
                fontSize: 44,
                fontWeight: 800,
                color: JAMAATI_COLORS.ivory,
                lineHeight: 1.1,
              }}
            >
              Jamaati
            </div>
            <div
              style={{
                fontFamily: JAMAATI_FONTS.editorial,
                fontSize: 28,
                fontWeight: 600,
                color: JAMAATI_COLORS.mutedGold,
                marginTop: 6,
              }}
            >
              Tasbih on your phone
            </div>
          </div>
        </div>

        <div
          style={{
            width: 390,
            height: 812,
            borderRadius: 32,
            overflow: "hidden",
            border: `2.5px solid ${JAMAATI_COLORS.mutedGoldSoft}`,
            boxShadow: `0 24px 60px ${JAMAATI_COLORS.cardShadow}`,
          }}
        >
          <Img
            src={staticFile("jamaati_day01/counter_preview_1.png")}
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        </div>

        <div
          style={{
            padding: "14px 36px",
            borderRadius: 999,
            backgroundColor: JAMAATI_COLORS.forestLight,
            border: `2px solid ${JAMAATI_COLORS.mutedGold}`,
          }}
        >
          <span
            style={{
              fontFamily: JAMAATI_FONTS.editorial,
              fontSize: 30,
              fontWeight: 700,
              color: JAMAATI_COLORS.ivory,
            }}
          >
            Swipe to count · Google Play
          </span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// =============================================================================
// COMPOSITION REGISTRATION
// =============================================================================
export const JamaatiPostLaunchDay01Compositions: React.FC = () => (
  <>
    <Composition
      id="JamaatiPostLaunchDay01Reel"
      component={JamaatiDay01MasterContent}
      durationInFrames={sec(16)}
      fps={FPS}
      width={1080}
      height={1920}
    />
    <Composition
      id="JamaatiPostLaunchDay01WhatsApp"
      component={JamaatiDay01WhatsAppContent}
      durationInFrames={360}
      fps={FPS}
      width={1080}
      height={1920}
      defaultProps={{
        totalFrames: 360,
        endCardStartFrame: 216,
        swipeOverlayStartFrame: 70,
      }}
      calculateMetadata={({ props }) => ({
        durationInFrames: typeof props.totalFrames === "number" ? props.totalFrames : 360,
      })}
    />
    <Still
      id="JamaatiPostLaunchDay01Cover"
      component={JamaatiDay01CoverStill}
      width={1080}
      height={1920}
    />
  </>
);
