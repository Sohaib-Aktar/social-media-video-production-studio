import React from "react";
import { AbsoluteFill, OffthreadVideo } from "remotion";
import { SANA_COLORS } from "../theme/sana_tokens";

export interface SanaVideoLayerProps {
  src: string;
  startFrom?: number;
  endAt?: number;
  volume?: number;
  filmGrain?: boolean;
  warmGrade?: boolean;
  vignette?: boolean;
}

/**
 * SanaVideoLayer — Primary video layer for Sana AI Influencer footage.
 *
 * Enforces:
 * 1. Strict non-mirroring guarantee (transform: none) to protect left-cheek beauty mark.
 * 2. 9:16 aspect ratio object-fit cover with zero letterbox distortion.
 * 3. Warm golden-hour grading overlay tuned for Kolkata lifestyle aesthetics.
 */
export const SanaVideoLayer: React.FC<SanaVideoLayerProps> = ({
  src,
  startFrom = 0,
  endAt,
  volume = 0, // Default mute raw footage; background music & soundscapes handled on audio bus
  filmGrain = false,
  warmGrade = true,
  vignette = true,
}) => {
  return (
    <AbsoluteFill style={{ backgroundColor: SANA_COLORS.background }}>
      {/* Primary Video Element */}
      <OffthreadVideo
        src={src}
        startFrom={startFrom}
        endAt={endAt}
        volume={volume}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: "none", // STRICT: Never horizontal-flip or mirror Sana's face
        }}
      />

      {/* Warm Golden Hour Grading Overlay */}
      {warmGrade && (
        <AbsoluteFill
          style={{
            background:
              "radial-gradient(ellipse at 50% 40%, rgba(229, 168, 35, 0.08) 0%, rgba(184, 74, 57, 0.06) 60%, rgba(18, 14, 13, 0.25) 100%)",
            mixBlendMode: "overlay",
            pointerEvents: "none",
          }}
        />
      )}

      {/* Cinematic Vignette to keep focus centered and text readable */}
      {vignette && (
        <AbsoluteFill
          style={{
            background:
              "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 65%, rgba(18, 14, 13, 0.55) 100%)",
            pointerEvents: "none",
          }}
        />
      )}

      {/* Optional Film Grain Texture (simulated subtle texture) */}
      {filmGrain && (
        <AbsoluteFill
          style={{
            backgroundImage:
              "radial-gradient(rgba(248, 246, 240, 0.03) 1px, transparent 0)",
            backgroundSize: "4px 4px",
            opacity: 0.6,
            pointerEvents: "none",
          }}
        />
      )}
    </AbsoluteFill>
  );
};
