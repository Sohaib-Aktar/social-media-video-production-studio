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
// BPB_GROWTH_DAY_02 — "I Bet You Can't Stop at One Move"
// Lifestyle Assets (zero watermarks, zero fake screens):
//   - day02_01_sofa_hook.png (0.0s - 3.0s)
//   - day02_02_phone_tap.png (3.0s - 5.2s -> dissolve to real gameplay)
//   - day02_03_smile_reaction.png (13.0s - 14.3s)
// Gameplay Footage (100% genuine unmodified recording_1.mp4 via CFR30 slice):
//   - Slice: recording_1.mp4 t = 30.20s -> 47.20s (510 frames @ 30fps)
//   - Scene 2 tail (5.0s - 7.0s) -> Scene 3 (7.0s - 13.0s): continuous frames 0..240 (t = 30.20s -> 38.20s)
//   - Scene 4 gameplay (14.3s - 19.0s): frames 243..384 (t = 38.30s -> 43.00s)
//   - Scene 5 underlay (19.0s - 23.0s): frames 384..504 (t = 43.00s -> 47.00s)
// Total Duration: 23.0s (690 frames @ 30fps), 1080x1920 (9:16)
// =============================================================================

export const BPB_DAY02_CONFIG = {
  totalFrames: 690, // 23.0 seconds
  fps: 30,
  width: 1080,
  height: 1920,
};

// Scene frame boundaries (30fps)
const S1_START = 0;   // 0.0s — Just a Little Break
const S1_END = 90;    // 3.0s
const S2_START = 90;  // 3.0s — Let's Open the Game
const S2_END = 210;   // 7.0s
const S3_START = 210; // 7.0s — The First Moves
const S3_END = 390;   // 13.0s
const S4_START = 390; // 13.0s — Another Move!
const S4_END = 570;   // 19.0s
const S5_START = 570; // 19.0s — Final Brand and CTA
const S5_END = 690;   // 23.0s

// Scene 2 -> Scene 3 gameplay entry starts at frame 150 (5.0s) with 10-frame cross-dissolve
const S2_GAMEPLAY_START = 150;
// Scene 4 reaction cut runs 390..429 (1.3s), then returns to gameplay at 429..570
const S4_GAMEPLAY_START = 429;

// Safe-zone calibrated gameplay viewport (720x1600 native 9:20 ratio inside multi-platform safe center x=490)
const VIEWPORT = {
  left: 170,
  top: 235,
  width: 640,
  height: 1422,
};

export const BpbGrowthDay02ReelContent: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const gameplaySrc = staticFile("bpb_day02/gameplay_day02_cfr30.mp4");
  const glowDriftX = Math.sin(frame * 0.04) * 30;
  const glowDriftY = Math.cos(frame * 0.03) * 24;

  // Subtle camera motion on gameplay container (non-distorting, keeps entire board & tray crisp)
  const gameplayScale =
    frame >= S2_GAMEPLAY_START && frame < S3_END
      ? interpolate(frame, [S2_GAMEPLAY_START, 290, S3_END], [1.0, 1.022, 1.004], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : frame >= S4_GAMEPLAY_START && frame < S5_START
        ? interpolate(frame, [S4_GAMEPLAY_START, 505, S5_START], [1.0, 1.025, 1.0], {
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
          AUDIO LAYER — 4-Phase Music Arc + Frame-Synced Genuine Game SFX
      ===================================================================== */}
      <Audio
        src={staticFile("bpb_day02/bgm_growth_day02_onemoremove.wav")}
        volume={(f) =>
          interpolate(
            f,
            [0, 12, S2_GAMEPLAY_START, S3_START, S4_END, S5_END - 14, S5_END],
            [0.44, 0.50, 0.46, 0.36, 0.44, 0.46, 0.12],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
          )
        }
      />

      {/* Scene 2 -> Gameplay launch pop */}
      <Sequence from={154} durationInFrames={15} name="SFX: Open Game Pop">
        <Audio src={staticFile("bpb_day02/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>

      {/* Scene 3: Continuous gameplay t=30.20s -> 38.20s */}
      <Sequence from={216} durationInFrames={15} name="SFX: S3 Pickup 1">
        <Audio src={staticFile("bpb_day02/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={256} durationInFrames={18} name="SFX: S3 Place 1">
        <Audio src={staticFile("bpb_day02/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={258} durationInFrames={30} name="SFX: S3 Double Clear">
        <Audio src={staticFile("bpb_day02/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={262} durationInFrames={30} name="SFX: S3 Combo Burst">
        <Audio src={staticFile("bpb_day02/sfx_combo_burst.wav")} volume={0.90} />
      </Sequence>
      <Sequence from={291} durationInFrames={15} name="SFX: S3 Pickup 2">
        <Audio src={staticFile("bpb_day02/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={348} durationInFrames={18} name="SFX: S3 Place 2">
        <Audio src={staticFile("bpb_day02/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={357} durationInFrames={15} name="SFX: S3 Pickup 3">
        <Audio src={staticFile("bpb_day02/sfx_ui_pop.wav")} volume={0.50} />
      </Sequence>

      {/* Scene 4: Reaction pop + t=38.30s -> 43.00s back-to-back clears */}
      <Sequence from={394} durationInFrames={15} name="SFX: S4 Reaction Pop">
        <Audio src={staticFile("bpb_day02/sfx_ui_pop.wav")} volume={0.48} />
      </Sequence>
      <Sequence from={435} durationInFrames={18} name="SFX: S4 Place 1">
        <Audio src={staticFile("bpb_day02/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={456} durationInFrames={30} name="SFX: S4 Line Clear 1">
        <Audio src={staticFile("bpb_day02/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={501} durationInFrames={15} name="SFX: S4 Pickup 2">
        <Audio src={staticFile("bpb_day02/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={545} durationInFrames={18} name="SFX: S4 Place 2">
        <Audio src={staticFile("bpb_day02/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={547} durationInFrames={30} name="SFX: S4 Line Clear 2">
        <Audio src={staticFile("bpb_day02/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={551} durationInFrames={30} name="SFX: S4 Combo x2">
        <Audio src={staticFile("bpb_day02/sfx_combo_burst.wav")} volume={1.0} />
      </Sequence>

      {/* Scene 5: Clean branded card pop */}
      <Sequence from={574} durationInFrames={15} name="SFX: S5 Brand Pop">
        <Audio src={staticFile("bpb_day02/sfx_ui_pop.wav")} volume={0.60} />
      </Sequence>

      {/* =====================================================================
          VISUAL TRACKS
      ===================================================================== */}

      {/* Scene 1 (0.0s - 3.0s): Sofa Break Opening Hook */}
      <Sequence from={S1_START} durationInFrames={S1_END - S1_START} name="Scene 1: Sofa Break">
        <LifestyleMotionScene
          imageSrc={staticFile("bpb_day02/day02_01_sofa_hook.png")}
          startScale={1.0}
          endScale={1.065}
          panY={-10}
          duration={S1_END - S1_START}
        />
      </Sequence>

      {/* Scene 2a (3.0s - 5.33s): Pick up phone & start quick game */}
      <Sequence from={S2_START} durationInFrames={70} name="Scene 2a: Phone Tap">
        <LifestyleMotionScene
          imageSrc={staticFile("bpb_day02/day02_02_phone_tap.png")}
          startScale={1.01}
          endScale={1.085}
          panY={-12}
          duration={70}
        />
      </Sequence>

      {/* Scene 2b + Scene 3 (5.0s - 13.0s): Seamless dissolve into genuine gameplay */}
      <Sequence
        from={S2_GAMEPLAY_START}
        durationInFrames={S3_END - S2_GAMEPLAY_START}
        name="Scene 2b-3: Genuine Gameplay 1"
      >
        <GameplayViewport
          src={gameplaySrc}
          startFrom={0}
          scale={gameplayScale}
          fadeInFrames={10}
          showHeaderMask
        />
      </Sequence>

      {/* Scene 4a (13.0s - 14.3s): Relaxed smile reaction */}
      <Sequence
        from={S4_START}
        durationInFrames={S4_GAMEPLAY_START - S4_START}
        name="Scene 4a: Player Smile Reaction"
      >
        <LifestyleMotionScene
          imageSrc={staticFile("bpb_day02/day02_03_smile_reaction.png")}
          startScale={1.0}
          endScale={1.055}
          panY={-8}
          duration={S4_GAMEPLAY_START - S4_START}
        />
      </Sequence>

      {/* Scene 4b (14.3s - 19.0s): Genuine Gameplay — Another Move + Clears */}
      <Sequence
        from={S4_GAMEPLAY_START}
        durationInFrames={S4_END - S4_GAMEPLAY_START}
        name="Scene 4b: Genuine Gameplay 2"
      >
        <GameplayViewport
          src={gameplaySrc}
          startFrom={243}
          scale={gameplayScale}
          fadeInFrames={6}
          showHeaderMask
        />
      </Sequence>

      {/* Scene 5 (19.0s - 23.0s): Live Gameplay Underlay + Branded CTA */}
      <Sequence from={S5_START} durationInFrames={S5_END - S5_START} name="Scene 5: CTA Underlay">
        <GameplayViewport
          src={gameplaySrc}
          startFrom={384}
          scale={1.0}
          fadeInFrames={0}
          showHeaderMask={false}
        />
      </Sequence>

      {/* =====================================================================
          SAFE-ZONE CALIBRATED TEXT OVERLAYS (x: 90..890, y: 230..1510)
      ===================================================================== */}

      {/* Scene 1 Hook (Immediate at frame 0) */}
      <Sequence from={S1_START} durationInFrames={S1_END - S1_START} name="Overlay: Scene 1 Hook">
        <ImmediateHookBanner text="You said just one round… remember?" />
      </Sequence>

      {/* Scene 2 Overlay */}
      <Sequence from={S2_START} durationInFrames={S2_END - S2_START} name="Overlay: Scene 2 Pill">
        <TopSafePill
          text="Just one quick game."
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(16, 26, 56, 0.94), rgba(45, 22, 85, 0.94))"
          duration={S2_END - S2_START}
        />
      </Sequence>

      {/* Scene 3 Overlay */}
      <Sequence from={S3_START} durationInFrames={S3_END - S3_START} name="Overlay: Scene 3 Pill">
        <TopSafePill
          text="One move…"
          accent="#00E5FF"
          bg="linear-gradient(135deg, rgba(12, 27, 62, 0.95), rgba(20, 46, 98, 0.95))"
          duration={S3_END - S3_START}
          compact
        />
      </Sequence>

      {/* Scene 4 Overlay */}
      <Sequence from={S4_START} durationInFrames={S4_END - S4_START} name="Overlay: Scene 4 Pill">
        <TopSafePill
          text="Okay… just ONE more!"
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(108, 36, 178, 0.95), rgba(38, 16, 86, 0.95))"
          duration={S4_END - S4_START}
          compact
        />
      </Sequence>

      {/* Scene 5 Brand & Universal CTA */}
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
}> = ({ imageSrc, startScale, endScale, panY, duration }) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, duration], [startScale, endScale], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const translateY = interpolate(frame, [0, duration], [0, panY], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#0B1020" }}>
      <Img
        src={imageSrc}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale}) translateY(${translateY}px)`,
        }}
      />
      {/* Natural warm top & bottom subtle vignette for crisp text readability */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background:
            "linear-gradient(180deg, rgba(10,12,24,0.42) 0%, rgba(0,0,0,0) 32%, rgba(0,0,0,0.08) 75%, rgba(8,10,20,0.48) 100%)",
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

      {/* Masks only Android top status icons (y=226..294) while keeping SCORE/STREAK/board untouched */}
      {showHeaderMask && (
        <div
          style={{
            position: "absolute",
            left: VIEWPORT.left - 12,
            top: 224,
            width: VIEWPORT.width + 24,
            height: 74,
            background: "linear-gradient(180deg, #0B1938 0%, #0E224A 82%, rgba(14,34,74,0) 100%)",
            zIndex: 25,
            pointerEvents: "none",
          }}
        />
      )}
    </AbsoluteFill>
  );
};

const ImmediateHookBanner: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  // Frame 0 is immediately 100% opaque and crisp so hook registers on first frame
  const pop = interpolate(frame, [0, 7], [0.96, 1.0], {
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
        <span
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 42,
            fontWeight: 900,
            color: "#FFFFFF",
            lineHeight: 1.2,
            textShadow: "0 3px 10px rgba(0,0,0,0.85)",
          }}
        >
          {text}
        </span>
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
          padding: compact ? "10px 34px" : "14px 38px",
          boxShadow: "0 10px 28px rgba(0,0,0,0.68)",
          textAlign: "center",
        }}
      >
        <span
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: compact ? 32 : 36,
            fontWeight: 900,
            color: "#FFFFFF",
            letterSpacing: 0.4,
            textShadow: "0 2px 8px rgba(0,0,0,0.8)",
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
  const backdropOpacity = interpolate(frame, [0, 10], [0.22, 0.78], {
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
        {/* Official Game App Icon & Studio Badge */}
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

        {/* Main Text */}
        <div
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 52,
            fontWeight: 900,
            color: "#FFFFFF",
            lineHeight: 1.15,
            textShadow: "0 4px 18px rgba(0,0,0,0.9)",
          }}
        >
          READY FOR ONE MORE MOVE?
        </div>

        {/* Supporting Text */}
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
              fontSize: 34,
              fontWeight: 900,
              color: THEME_COLORS.goldHighlight,
              letterSpacing: 1,
            }}
          >
            PLAY BLOCK PUZZLE BURST
          </span>
        </div>

        {/* Universal Platform-Agnostic CTA Button (Zero "Link in bio") */}
        <div
          style={{
            transform: `scale(${ctaPulse})`,
            background: `linear-gradient(135deg, ${THEME_COLORS.goldHighlight}, #FFA000)`,
            borderRadius: 56,
            border: "4px solid #FFFFFF",
            padding: "18px 46px",
            boxShadow: `0 12px 36px rgba(0,0,0,0.82), 0 0 30px ${THEME_COLORS.goldGlowSoft}`,
          }}
        >
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 34,
              fontWeight: 900,
              color: "#111827",
            }}
          >
            Play Block Puzzle Burst!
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

export const BpbGrowthDay02Reel: React.FC = () => {
  return (
    <Composition
      id="BpbGrowthDay02Reel"
      component={BpbGrowthDay02ReelContent}
      durationInFrames={BPB_DAY02_CONFIG.totalFrames}
      fps={BPB_DAY02_CONFIG.fps}
      width={BPB_DAY02_CONFIG.width}
      height={BPB_DAY02_CONFIG.height}
    />
  );
};
