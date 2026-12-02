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
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { SPRING_PRESETS, THEME_COLORS, THEME_FONTS } from "./theme/tokens";

// =============================================================================
// BPB_GROWTH_DAY_04 — "Your Brain Needs This Break"
// Lifestyle Assets (zero watermarks, strict same-actor continuity):
//   - day04_01_office.png (0.0s - 4.0s): Tired office laptop work (IMG_0F938759)
//   - day04_02_sofa.png (4.0s - 8.0s): Warm sofa evening break (IMG_7011BF83)
//   - day04_03_phone.png (8.0s - 10.33s): Pick up phone (IMG_B2DB0D90)
// Gameplay Footage (100% genuine unmodified recording_1.mp4 via CFR30 slice):
//   - Slice: recording_1.mp4 t = 135.50s -> 152.00s (495 frames @ 30fps)
//   - Continuous uncut playback from frame 300 (10.0s) through frame 780 (26.0s)
// Total Duration: 26.0s (780 frames @ 30fps), 1080x1920 (9:16)
// =============================================================================

export const BPB_DAY04_CONFIG = {
  totalFrames: 780, // 26.0 seconds
  fps: 30,
  width: 1080,
  height: 1920,
};

// Scene frame boundaries (30fps)
const S1_START = 0;   // 0.0s — Busy Day ("TOO MUCH WORK? GIVE YOUR MIND A LITTLE PUZZLE BREAK.")
const S1_END = 120;   // 4.0s
const S2_START = 120; // 4.0s — Time to Relax ("TIME FOR A LITTLE BREAK.")
const S2_END = 240;   // 8.0s
const S3_START = 240; // 8.0s — Pick Up the Phone ("JUST A MOMENT FOR YOURSELF.")
const S3_GAMEPLAY_START = 300; // 10.0s — Dissolve into real gameplay
const S3_END = 360;   // 12.0s
const S4_START = 360; // 12.0s — Enjoy the Puzzle ("PLAY. PLACE. ENJOY.")
const S4_END = 630;   // 21.0s
const S5_START = 630; // 21.0s — Final CTA ("YOUR LITTLE PUZZLE BREAK." / "PLAY NOW!")
const S5_END = 780;   // 26.0s

// Safe-zone calibrated gameplay viewport (720x1600 native aspect ratio inside x=90..890)
const VIEWPORT = {
  left: 170,
  top: 235,
  width: 640,
  height: 1422,
};

export const BpbGrowthDay04ReelContent: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const gameplaySrc = staticFile("bpb_day04/gameplay_day04_cfr30.mp4");
  const glowDriftX = Math.sin(frame * 0.04) * 30;
  const glowDriftY = Math.cos(frame * 0.03) * 24;

  const gameplayScale =
    frame >= S4_START && frame < S5_START
      ? interpolate(frame, [S4_START, 500, S5_START], [1.0, 1.022, 1.0], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 1.0;

  return (
    <AbsoluteFill
      style={{
        background: "linear-gradient(180deg, #0D1F44 0%, #091532 55%, #060E22 100%)",
        overflow: "hidden",
      }}
    >
      {/* Ambient studio radial glow */}
      <div
        style={{
          position: "absolute",
          left: 80 + glowDriftX,
          top: 320 + glowDriftY,
          width: 820,
          height: 820,
          borderRadius: "50%",
          background:
            "radial-gradient(circle, rgba(46,110,235,0.22) 0%, rgba(123,47,190,0.12) 45%, transparent 72%)",
          pointerEvents: "none",
        }}
      />

      {/* =====================================================================
          AUDIO LAYER — Emotional Busy-Day -> Relax -> Playful Arc + Real SFX
      ===================================================================== */}
      <Audio
        src={staticFile("bpb_day04/bgm_growth_day04_puzzlebreak.wav")}
        volume={(f) =>
          interpolate(
            f,
            [0, 12, S3_GAMEPLAY_START, S4_START, S5_START, S5_END - 15, S5_END],
            [0.44, 0.50, 0.48, 0.40, 0.46, 0.48, 0.12],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
          )
        }
      />

      {/* Phone-to-game transition cue */}
      <Sequence from={304} durationInFrames={15} name="SFX: Open Game">
        <Audio src={staticFile("bpb_day04/sfx_ui_pop.wav")} volume={0.52} />
      </Sequence>

      {/* Scene 4: Continuous gameplay recording_1.mp4 (t=135.50s -> 151.50s) */}
      <Sequence from={405} durationInFrames={15} name="SFX: S4 Pickup 1">
        <Audio src={staticFile("bpb_day04/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={436} durationInFrames={18} name="SFX: S4 Place 1">
        <Audio src={staticFile("bpb_day04/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={438} durationInFrames={30} name="SFX: S4 Clear 1">
        <Audio src={staticFile("bpb_day04/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={442} durationInFrames={30} name="SFX: S4 Combo 1">
        <Audio src={staticFile("bpb_day04/sfx_combo_burst.wav")} volume={0.92} />
      </Sequence>
      <Sequence from={468} durationInFrames={15} name="SFX: S4 Pickup 2">
        <Audio src={staticFile("bpb_day04/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={523} durationInFrames={18} name="SFX: S4 Place 2">
        <Audio src={staticFile("bpb_day04/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={525} durationInFrames={30} name="SFX: S4 Clear 2">
        <Audio src={staticFile("bpb_day04/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={529} durationInFrames={30} name="SFX: S4 Combo 2">
        <Audio src={staticFile("bpb_day04/sfx_combo_burst.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={549} durationInFrames={15} name="SFX: S4 Pickup 3">
        <Audio src={staticFile("bpb_day04/sfx_ui_pop.wav")} volume={0.52} />
      </Sequence>
      <Sequence from={606} durationInFrames={18} name="SFX: S4 Place 3">
        <Audio src={staticFile("bpb_day04/sfx_block_place.wav")} volume={0.92} />
      </Sequence>

      {/* Scene 5: CTA pop */}
      <Sequence from={634} durationInFrames={15} name="SFX: S5 Brand Pop">
        <Audio src={staticFile("bpb_day04/sfx_ui_pop.wav")} volume={0.58} />
      </Sequence>

      {/* =====================================================================
          VISUAL TRACKS
      ===================================================================== */}

      {/* Scene 1 (0.0s - 4.0s): Office Busy Day */}
      <Sequence from={S1_START} durationInFrames={S1_END - S1_START} name="Scene 1: Busy Day">
        <LifestyleMotionScene
          imageSrc={staticFile("bpb_day04/day04_01_office.png")}
          startScale={1.0}
          endScale={1.07}
          panY={-12}
          duration={S1_END - S1_START}
          fadeInFrames={0}
        />
      </Sequence>

      {/* Scene 2 (4.0s - 8.0s): Relaxing Evening Sofa */}
      <Sequence from={S2_START} durationInFrames={S2_END - S2_START} name="Scene 2: Time to Relax">
        <LifestyleMotionScene
          imageSrc={staticFile("bpb_day04/day04_02_sofa.png")}
          startScale={1.0}
          endScale={1.065}
          panY={-10}
          duration={S2_END - S2_START}
          fadeInFrames={10}
        />
      </Sequence>

      {/* Scene 3a (8.0s - 10.33s): Pick Up Smartphone */}
      <Sequence from={S3_START} durationInFrames={70} name="Scene 3a: Phone Pickup">
        <LifestyleMotionScene
          imageSrc={staticFile("bpb_day04/day04_03_phone.png")}
          startScale={1.01}
          endScale={1.08}
          panY={-12}
          duration={70}
          fadeInFrames={8}
        />
      </Sequence>

      {/* Scene 3b + 4 + 5 (10.0s - 26.0s): Continuous Genuine Gameplay */}
      <Sequence
        from={S3_GAMEPLAY_START}
        durationInFrames={S5_END - S3_GAMEPLAY_START}
        name="Scene 3b-5: Genuine Gameplay"
      >
        <GameplayViewport
          src={gameplaySrc}
          startFrom={0}
          scale={gameplayScale}
          fadeInFrames={10}
          showHeaderMask
        />
      </Sequence>

      {/* =====================================================================
          SAFE-ZONE CALIBRATED TEXT OVERLAYS (x: 90..890, y: 230..1510)
      ===================================================================== */}

      {/* Scene 1 Hook (0.0s - 4.0s): Frame 0 immediate visibility */}
      <Sequence from={S1_START} durationInFrames={S1_END - S1_START} name="Overlay: Scene 1 Hook">
        <Scene1WorkHookOverlay />
      </Sequence>

      {/* Scene 2 (4.0s - 8.0s) */}
      <Sequence from={S2_START} durationInFrames={S2_END - S2_START} name="Overlay: Scene 2 Pill">
        <TopSafePill
          text="TIME FOR A LITTLE BREAK."
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(16, 26, 56, 0.94), rgba(45, 22, 85, 0.94))"
          duration={S2_END - S2_START}
        />
      </Sequence>

      {/* Scene 3 (8.0s - 12.0s) */}
      <Sequence from={S3_START} durationInFrames={S3_END - S3_START} name="Overlay: Scene 3 Pill">
        <TopSafePill
          text="JUST A MOMENT FOR YOURSELF."
          accent="#00E5FF"
          bg="linear-gradient(135deg, rgba(12, 27, 62, 0.95), rgba(20, 46, 98, 0.95))"
          duration={S3_END - S3_START}
        />
      </Sequence>

      {/* Scene 4 (12.0s - 21.0s) */}
      <Sequence from={S4_START} durationInFrames={S4_END - S4_START} name="Overlay: Scene 4 Pill">
        <TopSafePill
          text="PLAY. PLACE. ENJOY."
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(108, 36, 178, 0.95), rgba(38, 16, 86, 0.95))"
          duration={S4_END - S4_START}
          compact
        />
      </Sequence>

      {/* Scene 5 Brand & Universal CTA (21.0s - 26.0s) */}
      <Sequence from={S5_START} durationInFrames={S5_END - S5_START} name="Overlay: Scene 5 CTA">
        <Scene5BrandCtaOverlay fps={fps} />
      </Sequence>
    </AbsoluteFill>
  );
};

// -----------------------------------------------------------------------------
// SUB-COMPONENTS
// -----------------------------------------------------------------------------

const LifestyleMotionScene: React.FC<{
  imageSrc: string;
  startScale: number;
  endScale: number;
  panY: number;
  duration: number;
  fadeInFrames: number;
}> = ({ imageSrc, startScale, endScale, panY, duration, fadeInFrames }) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, duration], [startScale, endScale], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const translateY = interpolate(frame, [0, duration], [0, panY], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const opacity =
    fadeInFrames > 0
      ? interpolate(frame, [0, fadeInFrames], [0, 1], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 1;

  return (
    <AbsoluteFill style={{ overflow: "hidden", opacity }}>
      <Img
        src={imageSrc}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale}) translateY(${translateY}px)`,
        }}
      />
      <div
        style={{
          position: "absolute",
          inset: 0,
          background:
            "linear-gradient(180deg, rgba(10,12,24,0.44) 0%, rgba(0,0,0,0) 32%, rgba(0,0,0,0.08) 76%, rgba(8,10,20,0.48) 100%)",
          pointerEvents: "none",
        }}
      />
    </AbsoluteFill>
  );
};

const GameplayViewport: React.FC<{
  src: string;
  startFrom: number;
  scale: number;
  fadeInFrames: number;
  showHeaderMask: boolean;
}> = ({ src, startFrom, scale, fadeInFrames, showHeaderMask }) => {
  const frame = useCurrentFrame();
  const opacity =
    fadeInFrames > 0
      ? interpolate(frame, [0, fadeInFrames], [0, 1], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 1;

  return (
    <AbsoluteFill style={{ opacity, pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: VIEWPORT.left,
          top: VIEWPORT.top,
          width: VIEWPORT.width,
          height: VIEWPORT.height,
          borderRadius: 28,
          overflow: "hidden",
          boxShadow: "0 20px 60px rgba(0,0,0,0.65), 0 0 0 2px rgba(255,255,255,0.12)",
          transform: `scale(${scale})`,
          transformOrigin: "50% 42%",
        }}
      >
        <OffthreadVideo
          src={src}
          startFrom={startFrom}
          muted
          style={{ width: "100%", height: "100%", objectFit: "cover" }}
        />
      </div>

      {showHeaderMask && (
        <div
          style={{
            position: "absolute",
            left: VIEWPORT.left - 12,
            top: 224,
            width: VIEWPORT.width + 24,
            height: 72,
            background: "linear-gradient(180deg, #0B1938 0%, #0E224A 82%, rgba(14,34,74,0) 100%)",
            zIndex: 25,
            pointerEvents: "none",
          }}
        />
      )}
    </AbsoluteFill>
  );
};

const Scene1WorkHookOverlay: React.FC = () => {
  const frame = useCurrentFrame();
  const pop = interpolate(frame, [0, 7], [0.96, 1.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const subOpacity = interpolate(frame, [0, 82, 92], [1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        left: 90,
        width: 800,
        top: 245,
        display: "flex",
        justifyContent: "center",
        zIndex: 45,
        pointerEvents: "none",
        transform: `scale(${pop})`,
      }}
    >
      <div
        style={{
          background: "linear-gradient(135deg, rgba(16, 24, 52, 0.94), rgba(52, 22, 92, 0.94))",
          border: `3px solid ${THEME_COLORS.goldHighlight}`,
          borderRadius: 26,
          padding: "18px 34px",
          boxShadow: `0 12px 34px rgba(0,0,0,0.72), 0 0 24px ${THEME_COLORS.goldGlowSoft}`,
          textAlign: "center",
          maxWidth: 780,
        }}
      >
        <div
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 44,
            fontWeight: 900,
            color: THEME_COLORS.goldHighlight,
            lineHeight: 1.15,
            textShadow: "0 3px 10px rgba(0,0,0,0.85)",
          }}
        >
          TOO MUCH WORK?
        </div>
        {subOpacity > 0 && (
          <div
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 30,
              fontWeight: 800,
              color: "#FFFFFF",
              lineHeight: 1.25,
              marginTop: 6,
              opacity: subOpacity,
            }}
          >
            GIVE YOUR MIND A LITTLE PUZZLE BREAK.
          </div>
        )}
      </div>
    </div>
  );
};

const TopSafePill: React.FC<{
  text: string;
  accent: string;
  bg: string;
  duration: number;
  compact?: boolean;
}> = ({ text, accent, bg, duration, compact = false }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const enter = spring({ frame, fps, config: SPRING_PRESETS.pop });
  const exitOpacity = interpolate(frame, [duration - 7, duration], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        left: 90,
        width: 800,
        top: 230,
        display: "flex",
        justifyContent: "center",
        zIndex: 45,
        pointerEvents: "none",
        opacity: exitOpacity,
        transform: `scale(${0.92 + 0.08 * enter})`,
      }}
    >
      <div
        style={{
          background: bg,
          border: `2.5px solid ${accent}`,
          borderRadius: 42,
          padding: compact ? "10px 34px" : "12px 34px",
          boxShadow: "0 10px 28px rgba(0,0,0,0.68)",
          textAlign: "center",
        }}
      >
        <span
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: compact ? 31 : 33,
            fontWeight: 900,
            color: "#FFFFFF",
            letterSpacing: 0.4,
            textShadow: "0 2px 8px rgba(0,0,0,0.85)",
          }}
        >
          {text}
        </span>
      </div>
    </div>
  );
};

const Scene5BrandCtaOverlay: React.FC<{ fps: number }> = ({ fps }) => {
  const frame = useCurrentFrame();
  const cardSpring = spring({ frame, fps, config: SPRING_PRESETS.smooth });
  const ctaPulse = 1 + Math.sin(frame * 0.18) * 0.025;
  const backdropOpacity = interpolate(frame, [0, 10], [0.22, 0.80], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ zIndex: 55, pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          inset: 0,
          backgroundColor: `rgba(7, 14, 32, ${backdropOpacity})`,
        }}
      />

      <div
        style={{
          position: "absolute",
          left: 90,
          width: 800,
          top: 320,
          bottom: 390,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          gap: 26,
          textAlign: "center",
          transform: `scale(${0.92 + 0.08 * cardSpring})`,
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 24 }}>
          <Img
            src={staticFile("icon_block_game.png")}
            style={{
              width: 156,
              height: 156,
              borderRadius: 34,
              border: `4px solid ${THEME_COLORS.goldHighlight}`,
              boxShadow: `0 16px 45px rgba(0,0,0,0.82), 0 0 32px ${THEME_COLORS.goldGlowSoft}`,
            }}
          />
          <Img
            src={staticFile("pyapiras_games_icon.png")}
            style={{
              width: 136,
              height: 136,
              borderRadius: "50%",
              border: `3.5px solid ${THEME_COLORS.purpleBorder}`,
              boxShadow: `0 14px 40px rgba(0,0,0,0.8), 0 0 28px ${THEME_COLORS.purpleGlow}`,
            }}
          />
        </div>

        <div
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 50,
            fontWeight: 900,
            color: "#FFFFFF",
            lineHeight: 1.15,
            textShadow: "0 4px 18px rgba(0,0,0,0.9)",
          }}
        >
          YOUR LITTLE PUZZLE BREAK.
        </div>

        <div
          style={{
            background: "rgba(18, 36, 78, 0.92)",
            border: "2.5px solid rgba(255, 215, 0, 0.65)",
            borderRadius: 20,
            padding: "12px 34px",
          }}
        >
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 36,
              fontWeight: 900,
              color: THEME_COLORS.goldHighlight,
              letterSpacing: 1,
            }}
          >
            BLOCK PUZZLE BURST
          </span>
        </div>

        <div
          style={{
            transform: `scale(${ctaPulse})`,
            background: `linear-gradient(135deg, ${THEME_COLORS.goldHighlight}, #FFA000)`,
            borderRadius: 56,
            border: "4px solid #FFFFFF",
            padding: "18px 54px",
            boxShadow: `0 12px 36px rgba(0,0,0,0.82), 0 0 30px ${THEME_COLORS.goldGlowSoft}`,
          }}
        >
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 38,
              fontWeight: 900,
              color: "#111827",
            }}
          >
            PLAY NOW!
          </span>
        </div>

        <div
          style={{
            fontFamily: THEME_FONTS.main,
            fontSize: 24,
            fontWeight: 700,
            color: "rgba(255,255,255,0.72)",
            letterSpacing: 2,
            textTransform: "uppercase",
          }}
        >
          Pyapiras Games
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const BpbGrowthDay04Reel: React.FC = () => {
  return (
    <Composition
      id="BpbGrowthDay04Reel"
      component={BpbGrowthDay04ReelContent}
      durationInFrames={BPB_DAY04_CONFIG.totalFrames}
      fps={BPB_DAY04_CONFIG.fps}
      width={BPB_DAY04_CONFIG.width}
      height={BPB_DAY04_CONFIG.height}
    />
  );
};
