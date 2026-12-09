import React from "react";
import { useCurrentFrame } from "remotion";

export interface SyncedWord {
  index: number;
  word: string;
  start: number;
  end: number;
  start_frame: number;
  end_frame: number;
  confidence?: number;
}

export interface SyncedCaption {
  index: number;
  text: string;
  start: number;
  end: number;
  start_frame: number;
  end_frame: number;
  min_confidence?: number;
  words: SyncedWord[];
}

export interface TimingManifest {
  schema_version: string;
  fps: number;
  language: string;
  alignment_source: string;
  forced_alignment_verified: boolean;
  review_required: boolean;
  duration_seconds: number;
  duration_frames: number;
  captions: SyncedCaption[];
}

export type SyncedCaptionsTheme = "dark_gold" | "light_purple" | "cyan_glass";

export interface SyncedCaptionsProps {
  manifest: TimingManifest;
  theme?: SyncedCaptionsTheme;
  aspectRatio?: "9:16" | "16:9";
  fontSize?: number;
  bottomOffset?: number;
}

const THEME_STYLES: Record<
  SyncedCaptionsTheme,
  {
    boxBg: string;
    border: string;
    textColor: string;
    activeColor: string;
    activeBg: string;
    shadow: string;
  }
> = {
  dark_gold: {
    boxBg: "rgba(10, 12, 20, 0.78)",
    border: "1px solid rgba(255, 255, 255, 0.12)",
    textColor: "#F3F4F6",
    activeColor: "#FACC15",
    activeBg: "transparent",
    shadow: "0 8px 28px rgba(0, 0, 0, 0.65)",
  },
  light_purple: {
    boxBg: "#FFFFFF",
    border: "1.5px solid rgba(109, 40, 217, 0.25)",
    textColor: "#1F2937",
    activeColor: "#6D28D9",
    activeBg: "rgba(109, 40, 217, 0.08)",
    shadow: "0 10px 30px rgba(15, 23, 42, 0.14)",
  },
  cyan_glass: {
    boxBg: "rgba(8, 13, 26, 0.90)",
    border: "1.5px solid rgba(0, 242, 254, 0.35)",
    textColor: "#F8FAFC",
    activeColor: "#00F2FE",
    activeBg: "transparent",
    shadow: "0 12px 35px rgba(0, 0, 0, 0.75)",
  },
};

export const SyncedCaptions: React.FC<SyncedCaptionsProps> = ({
  manifest,
  theme = "dark_gold",
  aspectRatio = "9:16",
  fontSize,
  bottomOffset,
}) => {
  const frame = useCurrentFrame();

  const activeCaption = manifest.captions.find(
    (cap) => frame >= cap.start_frame && frame <= cap.end_frame
  );

  if (!activeCaption) {
    return null;
  }

  const isBengali = manifest.language === "bn";
  const isVertical = aspectRatio === "9:16";
  const resolvedFontSize = fontSize ?? (isVertical ? 36 : 30);
  const resolvedBottom = bottomOffset ?? (isVertical ? 220 : 56);
  const palette = THEME_STYLES[theme];

  const fontFamily = isBengali
    ? '"Hind Siliguri", "Noto Sans Bengali", "SolaimanLipi", sans-serif'
    : '"Inter", "Plus Jakarta Sans", system-ui, sans-serif';

  return (
    <div
      style={{
        position: "absolute",
        left: 0,
        right: 0,
        bottom: resolvedBottom,
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        padding: isVertical ? "0 44px" : "0 100px",
        pointerEvents: "none",
        zIndex: 90,
      }}
    >
      <div
        style={{
          background: palette.boxBg,
          border: palette.border,
          boxShadow: palette.shadow,
          borderRadius: 18,
          padding: isVertical ? "14px 28px" : "10px 26px",
          maxWidth: isVertical ? 960 : 1360,
          textAlign: "center",
          lineHeight: 1.45,
        }}
      >
        {activeCaption.words && activeCaption.words.length > 0 ? (
          activeCaption.words.map((w, idx) => {
            const isActive = frame >= w.start_frame && frame <= w.end_frame;
            return (
              <span
                key={`${activeCaption.index}-${w.index}-${idx}`}
                style={{
                  fontFamily,
                  fontSize: resolvedFontSize,
                  fontWeight: isActive ? 800 : 700,
                  color: isActive ? palette.activeColor : palette.textColor,
                  backgroundColor: isActive ? palette.activeBg : "transparent",
                  borderRadius: 6,
                  padding: isActive && palette.activeBg !== "transparent" ? "2px 6px" : "0 2px",
                  marginRight: idx < activeCaption.words.length - 1 ? 8 : 0,
                  display: "inline-block",
                }}
              >
                {w.word}
              </span>
            );
          })
        ) : (
          <span
            style={{
              fontFamily,
              fontSize: resolvedFontSize,
              fontWeight: 700,
              color: palette.textColor,
            }}
          >
            {activeCaption.text}
          </span>
        )}
      </div>
    </div>
  );
};
