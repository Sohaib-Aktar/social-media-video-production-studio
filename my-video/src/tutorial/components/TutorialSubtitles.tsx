import React from "react";
import { useCurrentFrame } from "remotion";
import { TUTORIAL_COLORS, TUTORIAL_FONTS } from "../../theme/tutorial_tokens";

export interface WordCue {
  word: string;
  start: number;
  end: number;
}

export interface SubtitleItem {
  text: string;
  text_bn?: string;
  start_frame: number;
  end_frame: number;
  words?: WordCue[];
}

export interface TutorialSubtitlesProps {
  subtitles: SubtitleItem[];
  language?: "en" | "bn";
  aspectRatio?: "9:16" | "16:9";
  fontSize?: number;
}

export const TutorialSubtitles: React.FC<TutorialSubtitlesProps> = ({
  subtitles,
  language = "en",
  aspectRatio = "9:16",
  fontSize = 32,
}) => {
  const frame = useCurrentFrame();

  // Find currently active subtitle cue
  const activeCue = subtitles.find(
    (s) => frame >= s.start_frame && frame <= s.end_frame
  );

  if (!activeCue) {
    return null;
  }

  const isBengali = language === "bn";
  const displayText = isBengali && activeCue.text_bn ? activeCue.text_bn : activeCue.text;
  const isVertical = aspectRatio === "9:16";

  // Position: Respecting mobile/reels safe area
  // In 9:16 vertical (1080x1920), bottom safe area is ~260px from bottom (above chapter nav bar at bottom: 40px)
  // In 16:9 horizontal (1920x1080), bottom is ~90px from bottom
  const bottomPos = isVertical ? 220 : 80;

  return (
    <div
      style={{
        position: "absolute",
        left: 0,
        right: 0,
        bottom: bottomPos,
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        padding: isVertical ? "0 48px" : "0 120px",
        pointerEvents: "none",
        zIndex: 80,
      }}
    >
      <div
        style={{
          background: "rgba(8, 13, 26, 0.92)",
          backdropFilter: "blur(16px)",
          border: `1.5px solid rgba(0, 242, 254, 0.35)`,
          boxShadow: "0 12px 35px rgba(0, 0, 0, 0.75), 0 0 20px rgba(0, 242, 254, 0.2)",
          borderRadius: 24,
          padding: "16px 36px",
          maxWidth: isVertical ? 960 : 1400,
          textAlign: "center",
        }}
      >
        <span
          style={{
            fontFamily: isBengali ? TUTORIAL_FONTS.bengali : TUTORIAL_FONTS.headings,
            fontSize,
            fontWeight: 700,
            color: TUTORIAL_COLORS.textWhite,
            lineHeight: 1.45,
            letterSpacing: isBengali ? 0.2 : 0.3,
            textShadow: "0 2px 10px rgba(0, 0, 0, 0.9)",
          }}
        >
          {displayText}
        </span>
      </div>
    </div>
  );
};
