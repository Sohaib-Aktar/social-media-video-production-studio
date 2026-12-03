import React from "react";
import {
  AbsoluteFill,
  Audio,
  Composition,
  Img,
  interpolate,
  OffthreadVideo,
  Sequence,
  staticFile,
  useCurrentFrame,
} from "remotion";
import {
  SANA_COLORS,
  SANA_FONTS,
  SANA_CANVAS,
} from "../theme/sana_tokens";

// ─────────────────────────────────────────────────────────────────────────────
// COMPOSITION CONSTANTS — 2-SCENE COZY EDIT (CLEAN FOOTAGE, ZERO WATERMARKS)
// Scene 1: Rainy Window Reading (Chair) -> Animated Monsoon Glide Transition ->
// Scene 2: On Bed Lying & Reading Book
// Duration: 11.80s = 354 frames @ 30 FPS
// ─────────────────────────────────────────────────────────────────────────────

export const TOTAL_FRAMES = 354;
export const FPS = 30;

// Scene Frame Boundaries (with seamless 8-frame cross-dissolve glide)
const S1_START = 0;
const S1_DURATION = 120; // 0:00 – 0:04 (4.0s)
const S2_START = 114;    // Starts at frame 114 (seamless overlap)
const S2_DURATION = 240; // 8.0s (full authentic footage of Sana reading on bed)

export interface SanaRainBooksBedReelProps {
  showFollowUs?: boolean;
}

/**
 * OpeningMinimalText — Clean, understated editorial line:
 * "Kolkata, on a rainy afternoon..."
 * Placed in the top-left safe area over the rainy window glass, away from Sana's face and book.
 */
const OpeningMinimalText: React.FC = () => {
  const frame = useCurrentFrame();

  if (frame < 10 || frame > 100) {
    return null;
  }

  // Gentle fade-in (15-35) and fade-out (75-95)
  const opacity = interpolate(
    frame,
    [15, 35, 75, 95],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  const translateY = interpolate(
    frame,
    [15, 35],
    [10, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  return (
    <div
      style={{
        position: "absolute",
        top: SANA_CANVAS.safeZones.topPadding + 30, // 250px from top (well clear of IG header)
        left: SANA_CANVAS.safeZones.leftPadding + 20,
        maxWidth: 580,
        opacity,
        transform: `translateY(${translateY}px)`,
        zIndex: 40,
        pointerEvents: "none",
      }}
    >
      <p
        style={{
          margin: 0,
          fontFamily: SANA_FONTS.editorial,
          fontSize: 34,
          fontWeight: 400,
          fontStyle: "italic",
          lineHeight: 1.35,
          color: SANA_COLORS.vintageLinen,
          letterSpacing: "0.5px",
          textShadow:
            "0 2px 14px rgba(0, 0, 0, 0.70), 0 0 25px rgba(0, 0, 0, 0.45)",
        }}
      >
        Kolkata, on a rainy afternoon...
      </p>
    </div>
  );
};

/**
 * FollowUsSticker — Animated Follow Us Sticker (640x640 source)
 * Sourced from Raw_input_files/follow-us.gif with transparent alpha cutout.
 * Situated above the bottom-right corner (above the original Gemini icon location).
 * Plays smoothly during Scene 2 with gentle spring pop-in and soft exit fade.
 */
const FollowUsSticker: React.FC = () => {
  const frame = useCurrentFrame();

  // Entrance starts at frame 160 (Scene 2 settled), exits by frame 340
  const START_FRAME = 160;
  const EXIT_FRAME = 336;
  const END_FRAME = 350;

  if (frame < START_FRAME || frame > END_FRAME) {
    return null;
  }

  // Pop-in scale with gentle bounce
  const scale = interpolate(
    frame,
    [START_FRAME, START_FRAME + 12, START_FRAME + 20],
    [0.1, 1.06, 1.0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  // Fade in and fade out
  const opacity = interpolate(
    frame,
    [START_FRAME, START_FRAME + 10, EXIT_FRAME, END_FRAME],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  // Subtle floating bob
  const activeFrame = frame - START_FRAME;
  const floatY = Math.sin((activeFrame / 30) * Math.PI * 2) * 4;

  // Frame-accurate 50fps animation loop synced with Remotion's 30fps clock
  const stickerFrameIdx = Math.floor(activeFrame * (50 / 30)) % 120;
  const stickerFrameStr = String(stickerFrameIdx).padStart(3, "0");

  return (
    <div
      style={{
        position: "absolute",
        bottom: 230,
        right: 65,
        width: 210,
        height: 210,
        opacity,
        transform: `translateY(${floatY}px) scale(${scale})`,
        transformOrigin: "bottom right",
        zIndex: 45,
        pointerEvents: "none",
        filter: "drop-shadow(0 8px 22px rgba(0, 0, 0, 0.50))",
      }}
    >
      <Img
        src={staticFile(`sana/follow_us_frames/frame_${stickerFrameStr}.png`)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "contain",
        }}
      />
    </div>
  );
};

/**
 * AnimatedMonsoonRoomGlide — Bespoke animated transition effect between
 * the rainy window armchair scene and the cozy bed reading scene.
 * Combines a soft directional light sweep, warm sheer-curtain lens wash,
 * and a subtle camera whip-glide across the bedroom.
 */
const AnimatedMonsoonRoomGlide: React.FC = () => {
  const frame = useCurrentFrame();
  const transitionStart = 106;
  const transitionEnd = 126;

  if (frame < transitionStart || frame > transitionEnd) {
    return null;
  }

  const progress = interpolate(
    frame,
    [transitionStart, transitionEnd],
    [0, 1],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  // Soft daylight sweep opacity curve (peaking at frame 115)
  const sweepOpacity = interpolate(
    progress,
    [0, 0.45, 0.55, 1],
    [0, 0.38, 0.38, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  const translateX = interpolate(progress, [0, 1], [-90, 90]);

  // Dreamy soft-focus bloom across the seam
  const bloomOpacity = interpolate(
    progress,
    [0.3, 0.5, 0.7],
    [0, 0.18, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  return (
    <>
      {/* 1. Directional Warm Daylight Wash */}
      <AbsoluteFill
        style={{
          opacity: sweepOpacity,
          pointerEvents: "none",
          zIndex: 35,
          mixBlendMode: "screen",
          background: `linear-gradient(115deg, transparent 25%, rgba(255, 248, 235, 0.45) 45%, rgba(248, 246, 240, 0.75) 50%, rgba(255, 248, 235, 0.45) 55%, transparent 75%)`,
          transform: `translateX(${translateX}%)`,
        }}
      />

      {/* 2. Soft Ambient Bloom / Bokeh Glow */}
      <AbsoluteFill
        style={{
          opacity: bloomOpacity,
          pointerEvents: "none",
          zIndex: 36,
          backgroundColor: "#FFF9F0",
          mixBlendMode: "overlay",
        }}
      />
    </>
  );
};

/**
 * SanaRainBooksBedReelContent — Main Visual & Audio Pipeline
 */
export const SanaRainBooksBedReelContent: React.FC<SanaRainBooksBedReelProps> = ({
  showFollowUs = true,
}) => {
  const frame = useCurrentFrame();

  // ───────────────────────────────────────────────────────────────────────────
  // AUDIO MIXING & GAIN CURVES
  // ───────────────────────────────────────────────────────────────────────────

  // Continuous rain ambience across entire Reel with smooth edge fades
  const rainVolume = interpolate(
    frame,
    [0, 15, TOTAL_FRAMES - 25, TOTAL_FRAMES],
    [0, 0.58, 0.58, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  // Soft background acoustic music underneath rain ambience
  const musicVolume = interpolate(
    frame,
    [0, 20, TOTAL_FRAMES - 25, TOTAL_FRAMES],
    [0, 0.20, 0.20, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  // ───────────────────────────────────────────────────────────────────────────
  // SCENE 1 CAMERA MOTION: Push-in & Glide Transition Out (Frames 0 to 120)
  // ───────────────────────────────────────────────────────────────────────────
  const c1Scale = interpolate(
    frame,
    [0, 102, 118],
    [1.00, 1.03, 1.07],
    { extrapolateRight: "clamp" }
  );

  const c1TranslateX = interpolate(
    frame,
    [104, 118],
    [0, -7],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  const c1Blur = interpolate(
    frame,
    [106, 118],
    [0, 4.5],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  const c1Opacity = interpolate(
    frame,
    [112, 118],
    [1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  // ───────────────────────────────────────────────────────────────────────────
  // SCENE 2 CAMERA MOTION: Glide In & Settle into Cozy Bed (Frames 114 to 354)
  // ───────────────────────────────────────────────────────────────────────────
  const c2RelFrame = frame - S2_START;

  const c2Scale = interpolate(
    c2RelFrame,
    [0, 16, S2_DURATION],
    [1.06, 1.00, 1.035],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  const c2TranslateX = interpolate(
    c2RelFrame,
    [0, 16],
    [7, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  const c2Blur = interpolate(
    c2RelFrame,
    [0, 14],
    [4.5, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  const c2Opacity = interpolate(
    c2RelFrame,
    [0, 6],
    [0, 1],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  return (
    <AbsoluteFill
      style={{
        backgroundColor: SANA_COLORS.background,
        overflow: "hidden",
      }}
    >
      {/* ─────────────────────────────────────────────────────────────────── */}
      {/* AUDIO BUS */}
      {/* ─────────────────────────────────────────────────────────────────── */}

      {/* 1. Continuous Rain Ambience Track (Primary Atmosphere) */}
      <Audio
        src={staticFile("sana/rain_ambience.wav")}
        volume={rainVolume}
        startFrom={0}
        endAt={TOTAL_FRAMES}
      />

      {/* 2. Soft Acoustic Background Music (Gentle Lo-Fi / Acoustic Layer) */}
      <Audio
        src={staticFile("sana/bgm_acoustic_monsoon.wav")}
        volume={musicVolume}
        startFrom={0}
        endAt={TOTAL_FRAMES}
      />

      {/* 3. Subtle Page-Turn / Linen Rustle at the transition moment (frame 112) */}
      <Sequence from={112} durationInFrames={30}>
        <Audio
          src={staticFile("sana/sfx_page_turn.wav")}
          volume={0.34}
        />
      </Sequence>

      {/* ─────────────────────────────────────────────────────────────────── */}
      {/* VIDEO TIMELINE (PRISTINE CLEAN FOOTAGE — ZERO WATERMARKS) */}
      {/* ─────────────────────────────────────────────────────────────────── */}

      {/* SCENE 1: Rainy Window Reading (Chair) (0:00 – 0:04 / Frames 0 to 120) */}
      {frame <= S1_DURATION && (
        <AbsoluteFill
          style={{
            opacity: c1Opacity,
            transform: `scale(${c1Scale}) translateX(${c1TranslateX}%)`,
            filter: c1Blur > 0 ? `blur(${c1Blur}px)` : "none",
            transformOrigin: "45% 45%",
          }}
        >
          <OffthreadVideo
            src={staticFile("sana/clip1_rainy_window_clean.mp4")}
            volume={0}
            style={{
              width: "100%",
              height: "100%",
              objectFit: "cover",
              transform: "none", // Strict non-mirroring to preserve left-cheek beauty mark
            }}
          />
        </AbsoluteFill>
      )}

      {/* SCENE 2: Cozy Bed Reading (0:04 – 0:11.8 / Frames 114 to 354) */}
      {frame >= S2_START && (
        <AbsoluteFill
          style={{
            opacity: c2Opacity,
            transform: `scale(${c2Scale}) translateX(${c2TranslateX}%)`,
            filter: c2Blur > 0 ? `blur(${c2Blur}px)` : "none",
            transformOrigin: "50% 60%",
          }}
        >
          <OffthreadVideo
            src={staticFile("sana/clip3_lazy_reading_clean.mp4")}
            volume={0}
            style={{
              width: "100%",
              height: "100%",
              objectFit: "cover",
              transform: "none", // Strict non-mirroring
            }}
          />
        </AbsoluteFill>
      )}

      {/* ─────────────────────────────────────────────────────────────────── */}
      {/* TRANSITIONS & TEXT OVERLAYS */}
      {/* ─────────────────────────────────────────────────────────────────── */}

      {/* Animated Monsoon Room Glide across frames 106 to 126 */}
      <AnimatedMonsoonRoomGlide />

      {/* Minimal opening text: "Kolkata, on a rainy afternoon..." */}
      <OpeningMinimalText />

      {/* Animated Follow Us Sticker (above bottom-right corner) */}
      {showFollowUs && <FollowUsSticker />}

      {/* ─────────────────────────────────────────────────────────────────── */}
      {/* SOFT NATURAL DAYLIGHT GRADING (Subtle Vignette) */}
      {/* Maintains soft grey rainy daylight and natural skin tones */}
      {/* ─────────────────────────────────────────────────────────────────── */}
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 70%, rgba(18, 14, 13, 0.32) 100%)",
          pointerEvents: "none",
          zIndex: 30,
        }}
      />
    </AbsoluteFill>
  );
};

/**
 * SanaRainBooksBedReel — Primary Composition (with Follow Us Sticker & No Watermark)
 */
export const SanaRainBooksBedReel: React.FC = () => {
  return (
    <Composition
      id="SanaRainBooksBedReel"
      component={SanaRainBooksBedReelContent}
      durationInFrames={TOTAL_FRAMES}
      fps={FPS}
      width={SANA_CANVAS.width}
      height={SANA_CANVAS.height}
      defaultProps={{
        showFollowUs: true,
      }}
    />
  );
};

/**
 * SanaRainBooksBedReelClean — Pure Cinematic Composition (No Sticker & No Watermark)
 */
export const SanaRainBooksBedReelClean: React.FC = () => {
  return (
    <Composition
      id="SanaRainBooksBedReelClean"
      component={SanaRainBooksBedReelContent}
      durationInFrames={TOTAL_FRAMES}
      fps={FPS}
      width={SANA_CANVAS.width}
      height={SANA_CANVAS.height}
      defaultProps={{
        showFollowUs: false,
      }}
    />
  );
};