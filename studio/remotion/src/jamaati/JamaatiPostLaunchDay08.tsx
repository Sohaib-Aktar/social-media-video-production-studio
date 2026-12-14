import React from "react";
import {
  AbsoluteFill,
  Audio,
  Composition,
  Img,
  interpolate,
  Sequence,
  staticFile,
  Still,
  useCurrentFrame,
} from "remotion";
import { JAMAATI_COLORS, JAMAATI_FONTS } from "../theme/jamaati_tokens";
import { JamaatiEndCard, JamaatiForestBackground } from "./JamaatiShared";

const FPS = 30;

// Exact voice-driven timing from ElevenLabs (`eleven_v3`, voice `nPczCjzI2devNBz1zQrb`)
const DAY08_TIMING = {
  totalFrames: 420, // 14.00s
  rep1Frame: 30,    // 1.000s
  rep2Frame: 145,   // 4.825s
  rep3Frame: 262,   // 8.750s
  endCardFrame: 313, // 10.445s
  dissolveFrames: 14, // 0.45s soft dissolve -> complete end card visible for final 3.105s
};

const OpeningDhikrPrompt: React.FC = () => {
  const frame = useCurrentFrame();

  const opacity = interpolate(
    frame,
    [0, 12, DAY08_TIMING.rep1Frame - 6, DAY08_TIMING.rep1Frame + 6],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  const y = interpolate(frame, [0, 14], [12, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        left: 72,
        right: 170,
        top: 240,
        bottom: 380,
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        textAlign: "center",
        opacity,
        transform: `translateY(${y}px)`,
        zIndex: 20,
      }}
    >
      <div
        style={{
          fontFamily: JAMAATI_FONTS.editorial,
          fontSize: 54,
          fontWeight: 600,
          color: JAMAATI_COLORS.ivory,
          letterSpacing: "-0.01em",
          lineHeight: 1.35,
          textShadow: "0 4px 24px rgba(0,0,0,0.42)",
        }}
      >
        Take a moment for dhikr
      </div>
    </div>
  );
};

const AlhamdulillahWordStage: React.FC = () => {
  const frame = useCurrentFrame();
  const { rep1Frame, rep2Frame, rep3Frame, endCardFrame, dissolveFrames } = DAY08_TIMING;

  // Soft fade-in at Rep 1, soft dissolve-out as End Card arrives
  const wordOpacity = interpolate(
    frame,
    [rep1Frame - 2, rep1Frame + 14, endCardFrame, endCardFrame + dissolveFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  // Imperceptible calm scale drift keeps pixels alive without jarring motion
  const wordScale = interpolate(frame, [rep1Frame, endCardFrame], [0.99, 1.015], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Subtle muted-gold accent beneath "Alhamdulillah" briefly brightens on Rep 2 & Rep 3
  const pulse2 = interpolate(
    frame,
    [rep2Frame - 2, rep2Frame + 8, rep2Frame + 38],
    [0, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );
  const pulse3 = interpolate(
    frame,
    [rep3Frame - 2, rep3Frame + 8, rep3Frame + 38],
    [0, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );
  const accentPulse = Math.max(pulse2, pulse3);

  const accentOpacity = 0.42 + accentPulse * 0.58;
  const accentWidth = 116 + accentPulse * 54;
  const accentGlow = 6 + accentPulse * 18;

  return (
    <div
      style={{
        position: "absolute",
        left: 72,
        right: 170, // Clear of right engagement rail & bottom controls
        top: 240,
        bottom: 380,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        textAlign: "center",
        opacity: wordOpacity,
        transform: `scale(${wordScale})`,
        zIndex: 25,
      }}
    >
      <div
        style={{
          fontFamily: JAMAATI_FONTS.editorial,
          fontSize: 88,
          fontWeight: 700,
          color: JAMAATI_COLORS.ivory,
          letterSpacing: "-0.02em",
          lineHeight: 1.15,
          textShadow: "0 6px 28px rgba(0, 0, 0, 0.48)",
        }}
      >
        Alhamdulillah
      </div>

      <div
        style={{
          marginTop: 28,
          width: accentWidth,
          height: 3.5,
          borderRadius: 999,
          backgroundColor: JAMAATI_COLORS.mutedGold,
          opacity: accentOpacity,
          boxShadow: `0 0 ${accentGlow}px rgba(216, 171, 88, ${0.35 + accentPulse * 0.55})`,
        }}
      />
    </div>
  );
};

export const JamaatiDay08ReelContent: React.FC = () => {
  const { totalFrames, endCardFrame, dissolveFrames } = DAY08_TIMING;
  const endCardDuration = totalFrames - endCardFrame;

  return (
    <AbsoluteFill>
      <JamaatiForestBackground />

      <OpeningDhikrPrompt />
      <AlhamdulillahWordStage />

      <Sequence from={endCardFrame} durationInFrames={endCardDuration}>
        <JamaatiEndCard
          durationFrames={endCardDuration}
          logoFile="jamaati_day08/jamaati_play_store_512.png"
          dissolveFrames={dissolveFrames}
        />
      </Sequence>

      <Audio src={staticFile("jamaati_day08/narration_day08_voice_only.wav")} />
    </AbsoluteFill>
  );
};

export const JamaatiDay08CoverStill: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: JAMAATI_COLORS.forestGreen }}>
    <AbsoluteFill
      style={{
        backgroundImage:
          "radial-gradient(ellipse 78% 60% at 50% 48%, rgba(16, 76, 59, 0.58) 0%, rgba(7, 41, 31, 0) 72%)",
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
        justifyContent: "center",
        textAlign: "center",
      }}
    >
      <div
        style={{
          fontFamily: JAMAATI_FONTS.editorial,
          fontSize: 34,
          fontWeight: 600,
          color: JAMAATI_COLORS.mutedGold,
          marginBottom: 26,
          letterSpacing: "0.01em",
        }}
      >
        Take a moment for dhikr
      </div>

      <div
        style={{
          fontFamily: JAMAATI_FONTS.editorial,
          fontSize: 92,
          fontWeight: 700,
          color: JAMAATI_COLORS.ivory,
          letterSpacing: "-0.02em",
          lineHeight: 1.15,
          textShadow: "0 6px 28px rgba(0, 0, 0, 0.45)",
        }}
      >
        Alhamdulillah
      </div>

      <div
        style={{
          marginTop: 28,
          width: 140,
          height: 3.5,
          borderRadius: 999,
          backgroundColor: JAMAATI_COLORS.mutedGold,
          opacity: 0.85,
        }}
      />

      <div
        style={{
          marginTop: 78,
          display: "flex",
          alignItems: "center",
          gap: 18,
        }}
      >
        <div
          style={{
            width: 72,
            height: 72,
            borderRadius: 18,
            overflow: "hidden",
            border: `2px solid ${JAMAATI_COLORS.mutedGold}`,
          }}
        >
          <Img
            src={staticFile("jamaati_day08/jamaati_play_store_512.png")}
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        </div>
        <span
          style={{
            fontFamily: JAMAATI_FONTS.editorial,
            fontSize: 38,
            fontWeight: 700,
            color: JAMAATI_COLORS.ivory,
          }}
        >
          Jamaati
        </span>
      </div>
    </div>
  </AbsoluteFill>
);

export const JamaatiPostLaunchDay08Compositions: React.FC = () => (
  <>
    <Composition
      id="JamaatiPostLaunchDay08Reel"
      component={JamaatiDay08ReelContent}
      durationInFrames={DAY08_TIMING.totalFrames}
      fps={FPS}
      width={1080}
      height={1920}
    />
    <Still
      id="JamaatiPostLaunchDay08Cover"
      component={JamaatiDay08CoverStill}
      width={1080}
      height={1920}
    />
  </>
);
