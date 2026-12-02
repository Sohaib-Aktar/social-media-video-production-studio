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
// BPB_GROWTH_DAY_03 — "Wait for the Perfect Clear!"
// Gameplay Footage (100% genuine unmodified recording_1.mp4 via CFR30 slice):
//   - Slice: recording_1.mp4 t = 111.15s -> 127.65s (495 frames @ 30fps, clean HUD)
//   - Scene 1 (0.0s - 3.0s): Build Curiosity ("WAIT FOR IT... THIS CLEAR IS SO SATISFYING!")
//       frames 0..48  : Exact frame 0 still (board_111_15s.png) with subtle zoom
//       frames 48..540: Continuous uncut 1.0x OffthreadVideo (zero mid-play cuts)
//   - Scene 2 (3.0s - 8.0s): The Setup ("JUST ONE MORE MOVE...")
//   - Scene 3 (8.0s - 14.0s): The Perfect Clear ("THAT'S SO SATISFYING!")
//       Hero Clear #1 lands right at 8.00s (f=240), Hero Combo Clear #2 at 12.70s (f=381)
//   - Scene 4 (14.0s - 18.0s): Brand & Universal CTA ("READY FOR YOUR NEXT PUZZLE?")
// Total Duration: 18.0s (540 frames @ 30fps), 1080x1920 (9:16)
// =============================================================================

export const BPB_DAY03_CONFIG = {
  totalFrames: 540, // 18.0 seconds
  fps: 30,
  width: 1080,
  height: 1920,
};

// Scene frame boundaries (30fps)
const S1_START = 0;   // 0.0s — Build Curiosity
const S1_HOLD_END = 48; // 1.6s — Seamless handoff to live playback
const S1_END = 90;    // 3.0s
const S2_START = 90;  // 3.0s — The Setup
const S2_END = 240;   // 8.0s
const S3_START = 240; // 8.0s — The Perfect Clear (Hero Moment)
const S3_END = 420;   // 14.0s
const S4_START = 420; // 14.0s — Brand & Universal CTA
const S4_END = 540;   // 18.0s

// Safe-zone calibrated gameplay viewport (720x1600 native ratio inside IG/FB/YT safe center x=490)
const VIEWPORT = {
  left: 170,
  top: 235,
  width: 640,
  height: 1422,
};

export const BpbGrowthDay03ReelContent: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const gameplaySrc = staticFile("bpb_day03/gameplay_day03_cfr30.mp4");
  const glowDriftX = Math.sin(frame * 0.045) * 30;
  const glowDriftY = Math.cos(frame * 0.035) * 24;

  // Non-distorting subtle zoom on opening & slight payoff pulse at 8.0s clear
  let boardScale = 1.0;
  if (frame < S1_HOLD_END) {
    boardScale = interpolate(frame, [S1_START, S1_HOLD_END], [1.0, 1.024], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame < S1_END) {
    boardScale = interpolate(frame, [S1_HOLD_END, S1_END], [1.024, 1.006], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame >= S3_START && frame < S3_START + 24) {
    boardScale = interpolate(frame, [S3_START, S3_START + 10, S3_START + 24], [1.0, 1.026, 1.0], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  }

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
          AUDIO LAYER — Anticipation-to-Payoff BGM + Exact Synced Game SFX
      ===================================================================== */}
      <Audio
        src={staticFile("bpb_day03/bgm_growth_day03_perfectclear.wav")}
        volume={(f) =>
          interpolate(
            f,
            [0, 10, S3_START - 6, S3_START + 6, S4_END - 14, S4_END],
            [0.44, 0.48, 0.42, 0.38, 0.44, 0.12],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
          )
        }
      />

      {/* Hook opening cue */}
      <Sequence from={2} durationInFrames={15} name="SFX: Hook Cue">
        <Audio src={staticFile("bpb_day03/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>

      {/* Scene 1 warmup move (exact frames measured on recording_1 CFR30 slice) */}
      <Sequence from={51} durationInFrames={15} name="SFX: S1 Pickup">
        <Audio src={staticFile("bpb_day03/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={54} durationInFrames={18} name="SFX: S1 Place">
        <Audio src={staticFile("bpb_day03/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={87} durationInFrames={30} name="SFX: S1 Teaser Clear">
        <Audio src={staticFile("bpb_day03/sfx_line_clear.wav")} volume={0.92} />
      </Sequence>

      {/* Scene 2 Setup Moves */}
      <Sequence from={108} durationInFrames={15} name="SFX: S2 Pickup 1">
        <Audio src={staticFile("bpb_day03/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={144} durationInFrames={18} name="SFX: S2 Place 1">
        <Audio src={staticFile("bpb_day03/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={213} durationInFrames={15} name="SFX: S2 Pickup 2">
        <Audio src={staticFile("bpb_day03/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={225} durationInFrames={18} name="SFX: S2 Place 2">
        <Audio src={staticFile("bpb_day03/sfx_block_place.wav")} volume={0.95} />
      </Sequence>

      {/* Scene 3 Hero Clear #1 right at 8.00s (f=240) */}
      <Sequence from={238} durationInFrames={18} name="SFX: Place Hero Piece">
        <Audio src={staticFile("bpb_day03/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={240} durationInFrames={30} name="SFX: Hero Line Clear 1">
        <Audio src={staticFile("bpb_day03/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={244} durationInFrames={30} name="SFX: Hero Combo Burst 1">
        <Audio src={staticFile("bpb_day03/sfx_combo_burst.wav")} volume={1.0} />
      </Sequence>

      {/* Scene 3 Combo Setup & Clear #2 at 12.70s (f=381) */}
      <Sequence from={264} durationInFrames={15} name="SFX: S3 Pickup 1">
        <Audio src={staticFile("bpb_day03/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={312} durationInFrames={18} name="SFX: S3 Place 1">
        <Audio src={staticFile("bpb_day03/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={379} durationInFrames={18} name="SFX: S3 Place Clear 2">
        <Audio src={staticFile("bpb_day03/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={381} durationInFrames={30} name="SFX: Hero Line Clear 2">
        <Audio src={staticFile("bpb_day03/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={385} durationInFrames={30} name="SFX: Hero Combo Burst 2">
        <Audio src={staticFile("bpb_day03/sfx_combo_burst.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={405} durationInFrames={15} name="SFX: S3 Next Pickup">
        <Audio src={staticFile("bpb_day03/sfx_ui_pop.wav")} volume={0.50} />
      </Sequence>

      {/* Scene 4 CTA pop */}
      <Sequence from={424} durationInFrames={15} name="SFX: CTA Pop">
        <Audio src={staticFile("bpb_day03/sfx_ui_pop.wav")} volume={0.58} />
      </Sequence>

      {/* =====================================================================
          GENUINE GAMEPLAY VIEWPORT (100% Authentic UI, Zero Alterations)
      ===================================================================== */}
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
          transform: `scale(${boardScale})`,
          transformOrigin: "50% 42%",
        }}
      >
        {/* Frames 0..48 (0.0s - 1.6s): Exact pixel-locked opening board */}
        <Sequence from={S1_START} durationInFrames={S1_HOLD_END} name="Opening Board Preview">
          <Img
            src={staticFile("bpb_day03/board_111_15s.png")}
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        </Sequence>

        {/* Frames 48..540 (1.6s - 18.0s): One uncut continuous CFR30 gameplay stream */}
        <Sequence from={S1_HOLD_END} durationInFrames={S4_END - S1_HOLD_END} name="Genuine Gameplay Continuous">
          <OffthreadVideo
            src={gameplaySrc}
            startFrom={0}
            muted
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        </Sequence>
      </div>

      {/* Masks only Android top status clock/battery bar (y=224..294) */}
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

      {/* =====================================================================
          SAFE-ZONE CALIBRATED TEXT OVERLAYS (x: 90..890, y: 230..1510)
      ===================================================================== */}

      {/* Scene 1 Opening Hook (0.0s - 2.0s): Placed cleanly in dark navy gap below grid, above tray */}
      <Sequence from={0} durationInFrames={60} name="Overlay: Opening Hook">
        <OpeningHookBanner text="WAIT FOR IT… THIS CLEAR IS SO SATISFYING!" />
      </Sequence>

      {/* Scene 1 Top Pill (0.0s - 3.0s) */}
      <Sequence from={0} durationInFrames={90} name="Overlay: Scene 1 Pill">
        <TopSafePill
          text="WAIT FOR IT…"
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(16, 28, 66, 0.95), rgba(52, 22, 92, 0.95))"
          duration={90}
        />
      </Sequence>

      {/* Scene 2 Top Pill (3.0s - 8.0s) */}
      <Sequence from={S2_START} durationInFrames={S2_END - S2_START} name="Overlay: Scene 2 Pill">
        <TopSafePill
          text="JUST ONE MORE MOVE…"
          accent="#00E5FF"
          bg="linear-gradient(135deg, rgba(12, 27, 62, 0.95), rgba(20, 46, 98, 0.95))"
          duration={S2_END - S2_START}
        />
      </Sequence>

      {/* Scene 3 Top Pill (8.0s - 14.0s) */}
      <Sequence from={S3_START} durationInFrames={S3_END - S3_START} name="Overlay: Scene 3 Pill">
        <TopSafePill
          text="THAT'S SO SATISFYING!"
          accent="#00E676"
          bg="linear-gradient(135deg, rgba(0, 130, 64, 0.95), rgba(14, 46, 68, 0.95))"
          duration={S3_END - S3_START}
        />
      </Sequence>

      {/* Scene 4 Brand & Universal CTA (14.0s - 18.0s) */}
      <Sequence from={S4_START} durationInFrames={S4_END - S4_START} name="Overlay: Scene 4 Brand CTA">
        <Scene4BrandCtaOverlay fps={fps} />
      </Sequence>
    </AbsoluteFill>
  );
};

// -----------------------------------------------------------------------------
// SUB-COMPONENTS
// -----------------------------------------------------------------------------

const OpeningHookBanner: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  // Frame 0 starts opaque & legible immediately
  const pop = interpolate(frame, [0, 6], [0.96, 1.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const fadeOut = interpolate(frame, [52, 60], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        left: 90,
        width: 800,
        top: 1110,
        display: "flex",
        justifyContent: "center",
        zIndex: 45,
        pointerEvents: "none",
        opacity: fadeOut,
        transform: `scale(${pop})`,
      }}
    >
      <div
        style={{
          background: "linear-gradient(135deg, rgba(16, 24, 52, 0.96), rgba(62, 22, 108, 0.96))",
          border: `3.5px solid ${THEME_COLORS.goldHighlight}`,
          borderRadius: 24,
          padding: "16px 32px",
          boxShadow: `0 12px 34px rgba(0,0,0,0.78), 0 0 26px ${THEME_COLORS.goldGlowSoft}`,
          textAlign: "center",
          maxWidth: 780,
        }}
      >
        <span
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 38,
            fontWeight: 900,
            color: "#FFFFFF",
            lineHeight: 1.2,
            letterSpacing: 0.5,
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
}> = ({ text, accent, bg, duration }) => {
  const frame = useCurrentFrame();
  const enter = interpolate(frame, [0, 6], [0.95, 1.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const exitOpacity = interpolate(frame, [duration - 6, duration], [1, 0], {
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
        transform: `scale(${enter})`,
      }}
    >
      <div
        style={{
          background: bg,
          border: `2.5px solid ${accent}`,
          borderRadius: 42,
          padding: "10px 32px",
          boxShadow: "0 8px 24px rgba(0,0,0,0.68)",
          textAlign: "center",
        }}
      >
        <span
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 31,
            fontWeight: 900,
            color: "#FFFFFF",
            letterSpacing: 0.6,
            textShadow: "0 2px 8px rgba(0,0,0,0.85)",
          }}
        >
          {text}
        </span>
      </div>
    </div>
  );
};

const Scene4BrandCtaOverlay: React.FC<{ fps: number }> = ({ fps }) => {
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
            fontSize: 50,
            fontWeight: 900,
            color: "#FFFFFF",
            lineHeight: 1.15,
            textShadow: "0 4px 18px rgba(0,0,0,0.9)",
          }}
        >
          READY FOR YOUR NEXT PUZZLE?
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
            PLAY BLOCK PUZZLE BURST!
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

export const BpbGrowthDay03Reel: React.FC = () => {
  return (
    <Composition
      id="BpbGrowthDay03Reel"
      component={BpbGrowthDay03ReelContent}
      durationInFrames={BPB_DAY03_CONFIG.totalFrames}
      fps={BPB_DAY03_CONFIG.fps}
      width={BPB_DAY03_CONFIG.width}
      height={BPB_DAY03_CONFIG.height}
    />
  );
};
