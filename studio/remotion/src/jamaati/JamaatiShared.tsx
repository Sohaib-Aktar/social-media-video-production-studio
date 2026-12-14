import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { SPRING_PRESETS } from "../theme/tokens";
import { JAMAATI_COLORS, JAMAATI_FONTS } from "../theme/jamaati_tokens";

export const JamaatiForestBackground: React.FC = () => {
  const frame = useCurrentFrame();
  const cx = 48 + 4 * Math.sin(frame / 72);
  const cy = 44 + 4 * Math.cos(frame / 85);

  return (
    <AbsoluteFill style={{ backgroundColor: JAMAATI_COLORS.forestGreen, overflow: "hidden" }}>
      <AbsoluteFill
        style={{
          backgroundImage: `radial-gradient(ellipse 85% 65% at ${cx}% ${cy}%, rgba(16, 76, 59, 0.52) 0%, rgba(11, 53, 41, 0.18) 48%, rgba(7, 41, 31, 0) 75%)`,
          pointerEvents: "none",
        }}
      />
      <AbsoluteFill
        style={{
          backgroundImage:
            "linear-gradient(180deg, rgba(7,41,31,0.35) 0%, rgba(7,41,31,0) 25%, rgba(4,24,18,0.45) 100%)",
          pointerEvents: "none",
        }}
      />
    </AbsoluteFill>
  );
};

export interface JamaatiEndCardProps {
  durationFrames: number;
  logoFile?: string;
  dissolveFrames?: number;
}

export const JamaatiEndCard: React.FC<JamaatiEndCardProps> = ({
  durationFrames,
  logoFile = "jamaati_day01/jamaati_play_store_512.png",
  dissolveFrames = 12,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const enter = spring({
    frame,
    fps,
    config: SPRING_PRESETS.smooth,
  });

  const opacity = interpolate(frame, [0, dissolveFrames], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Gentle scale breathe across the end card (NEVER fades out so final 3s remain crisp)
  const cardScale = interpolate(frame, [0, durationFrames], [0.985, 1.018], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const logoSize = 216;
  const contentTranslateY = interpolate(enter, [0, 1], [20, 0]);

  return (
    <AbsoluteFill
      style={{
        backgroundColor: JAMAATI_COLORS.forestGreen,
        opacity,
        zIndex: 40,
      }}
    >
      <AbsoluteFill
        style={{
          backgroundImage:
            "radial-gradient(ellipse 75% 55% at 47% 46%, rgba(16, 76, 59, 0.6) 0%, rgba(7, 41, 31, 0) 72%)",
        }}
      />
      <div
        style={{
          position: "absolute",
          left: 72,
          right: 170,
          top: 240,
          bottom: 380,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          textAlign: "center",
          transform: `translateY(${contentTranslateY}px) scale(${cardScale})`,
        }}
      >
        <div
          style={{
            width: logoSize,
            height: logoSize,
            borderRadius: 46,
            overflow: "hidden",
            border: `2.5px solid ${JAMAATI_COLORS.mutedGold}`,
            boxShadow: `0 22px 54px ${JAMAATI_COLORS.cardShadow}`,
            marginBottom: 42,
            backgroundColor: JAMAATI_COLORS.forestGreen,
          }}
        >
          <Img
            src={staticFile(logoFile)}
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        </div>

        <h1
          style={{
            fontFamily: JAMAATI_FONTS.editorial,
            fontSize: 88,
            fontWeight: 800,
            color: JAMAATI_COLORS.ivory,
            margin: "0 0 26px 0",
            letterSpacing: "-0.02em",
            lineHeight: 1.08,
            textShadow: "0 6px 24px rgba(0,0,0,0.45)",
          }}
        >
          Jamaati
        </h1>

        <div
          style={{
            padding: "20px 44px",
            borderRadius: 999,
            backgroundColor: JAMAATI_COLORS.forestLight,
            border: `2px solid ${JAMAATI_COLORS.mutedGold}`,
            boxShadow: `0 12px 32px ${JAMAATI_COLORS.cardShadow}`,
          }}
        >
          <span
            style={{
              fontFamily: JAMAATI_FONTS.editorial,
              fontSize: 40,
              fontWeight: 700,
              color: JAMAATI_COLORS.mutedGold,
              letterSpacing: "0.01em",
            }}
          >
            Find it on Google Play
          </span>
        </div>
      </div>
    </AbsoluteFill>
  );
};
