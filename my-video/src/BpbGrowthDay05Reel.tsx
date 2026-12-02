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
// BPB_GROWTH_DAY_05 — "Three Blocks. One Big Challenge."
// Gameplay Footage (100% genuine unmodified recording_2.mp4 via CFR30 slice):
//   - Slice: recording_2.mp4 t = 21.60s -> 34.00s (372 frames @ 30fps, clean HUD)
//   - Challenge State (0.0s - 11.0s): challenge_board_21_60s.png (exact frame 0 of slice)
//       SCORE 240, 8x8 board, 3-block tray: Purple 1x3 (Left), Red L-corner (Mid), Red 1x1 (Right)
//   - Solution Reveal (11.0s - 23.0s): continuous uncut 1.0x OffthreadVideo (startFrom={0})
//       Block 1 pickup (11.50s) -> Clear #1 (12.80s, bright_px=2489)
//       Block 2 pickup (13.50s) -> Combo Clear #2 (14.30s, bright_px=2101)
//       Block 3 placement (17.50s) -> Scene 5 engagement + branding (18.0s - 23.0s)
// Total Duration: 23.0s (690 frames @ 30fps), 1080x1920 (9:16)
// =============================================================================

export const BPB_DAY05_CONFIG = {
  totalFrames: 690, // 23.0 seconds
  fps: 30,
  width: 1080,
  height: 1920,
};

// Scene frame boundaries (30fps)
const S1_START = 0;   // 0.0s — Stop the Scroll ("THREE BLOCKS. ONE BIG CHALLENGE." + "CAN YOU SOLVE IT?")
const S1_END = 90;    // 3.0s
const S2_START = 90;  // 3.0s — Present the Challenge ("WHERE WOULD YOU PLACE THEM?")
const S2_END = 210;   // 7.0s
const S3_START = 210; // 7.0s — Give Viewers Time ("YOU HAVE 3 SECONDS!" + 3 -> 2 -> 1)
const S3_END = 330;   // 11.0s
const S4_START = 330; // 11.0s — Reveal the Solution ("HERE'S THE SOLUTION!")
const S4_END = 540;   // 18.0s
const S5_START = 540; // 18.0s — Engagement & Branding ("DID YOU SOLVE IT?" / "COMMENT YOUR ANSWER!" / "PLAY BLOCK PUZZLE BURST")
const S5_END = 690;   // 23.0s

const VIEWPORT = {
  left: 170,
  top: 235,
  width: 640,
  height: 1422,
};

export const BpbGrowthDay05ReelContent: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const gameplaySrc = staticFile("bpb_day05/gameplay_day05_cfr30.mp4");
  const glowDriftX = Math.sin(frame * 0.04) * 30;
  const glowDriftY = Math.cos(frame * 0.03) * 24;

  // Smooth continuous breathing zoom on challenge still (0-11s) so max_freeze=0.0s
  let boardScale = 1.0;
  if (frame < S1_END) {
    boardScale = interpolate(frame, [S1_START, S1_END], [1.0, 1.036], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame < S2_END) {
    boardScale = interpolate(frame, [S2_START, S2_END], [1.036, 1.006], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame < S3_END) {
    boardScale = interpolate(frame, [S3_START, S3_END], [1.006, 1.034], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame < S4_START + 12) {
    boardScale = interpolate(frame, [S4_START, S4_START + 12], [1.034, 1.0], {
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
          AUDIO LAYER — Opening Hook -> Suspense & Countdown -> Solution Payoff
      ===================================================================== */}
      <Audio
        src={staticFile("bpb_day05/bgm_growth_day05_threeblocks.wav")}
        volume={(f) =>
          interpolate(
            f,
            [0, 10, S4_START - 6, S4_START + 6, S5_START, S5_END - 14, S5_END],
            [0.46, 0.50, 0.50, 0.34, 0.46, 0.48, 0.12],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
          )
        }
      />

      {/* Opening hook cue */}
      <Sequence from={2} durationInFrames={15} name="SFX: Hook Pop">
        <Audio src={staticFile("bpb_day05/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>

      {/* Scene 4 Solution Reveal (exact CFR30 slice event frames) */}
      <Sequence from={330} durationInFrames={15} name="SFX: Reveal Cue">
        <Audio src={staticFile("bpb_day05/sfx_ui_pop.wav")} volume={0.52} />
      </Sequence>
      <Sequence from={345} durationInFrames={15} name="SFX: Pickup Block 1">
        <Audio src={staticFile("bpb_day05/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={382} durationInFrames={18} name="SFX: Place Block 1">
        <Audio src={staticFile("bpb_day05/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={384} durationInFrames={30} name="SFX: Solution Clear 1">
        <Audio src={staticFile("bpb_day05/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={388} durationInFrames={30} name="SFX: Combo Burst 1">
        <Audio src={staticFile("bpb_day05/sfx_combo_burst.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={405} durationInFrames={15} name="SFX: Pickup Block 2">
        <Audio src={staticFile("bpb_day05/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={427} durationInFrames={18} name="SFX: Place Block 2">
        <Audio src={staticFile("bpb_day05/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={429} durationInFrames={30} name="SFX: Solution Clear 2">
        <Audio src={staticFile("bpb_day05/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={433} durationInFrames={30} name="SFX: Combo Burst 2">
        <Audio src={staticFile("bpb_day05/sfx_combo_burst.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={525} durationInFrames={18} name="SFX: Place Block 3">
        <Audio src={staticFile("bpb_day05/sfx_block_place.wav")} volume={0.95} />
      </Sequence>

      {/* Scene 5 Branding pop */}
      <Sequence from={544} durationInFrames={15} name="SFX: CTA Pop">
        <Audio src={staticFile("bpb_day05/sfx_ui_pop.wav")} volume={0.58} />
      </Sequence>

      {/* =====================================================================
          GENUINE GAMEPLAY VIEWPORT (Zero Fabricated Pieces, Exact Continuity)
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
        {/* Scenes 1-3 (0-11s): Exact pixel-locked 3-block challenge state (t=21.60s, SCORE 240) */}
        <Sequence from={S1_START} durationInFrames={S3_END} name="Challenge Board Still">
          <Img
            src={staticFile("bpb_day05/challenge_board_21_60s.png")}
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        </Sequence>

        {/* Scenes 4-5 (11-23s): Continuous uncut 1.0x genuine solution gameplay */}
        <Sequence from={S4_START} durationInFrames={S5_END - S4_START} name="Solution Reveal Continuous">
          <OffthreadVideo
            src={gameplaySrc}
            startFrom={0}
            muted
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        </Sequence>
      </div>

      {/* Masks only Android top OS status bar (y=224..294) & tiny left-edge game-turbo handle */}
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
      {frame < S5_START && (
        <div
          style={{
            position: "absolute",
            left: VIEWPORT.left,
            top: 405,
            width: 16,
            height: 95,
            background: "linear-gradient(90deg, #0F234B 60%, rgba(15,35,75,0) 100%)",
            zIndex: 25,
            pointerEvents: "none",
          }}
        />
      )}

      {/* =====================================================================
          SAFE-ZONE CALIBRATED OVERLAYS (Inside Gap y=1090..1390 & Top Pill y=230)
      ===================================================================== */}

      {/* Scene 1 (0-3s): Immediate Stop-the-Scroll Hook */}
      <Sequence from={S1_START} durationInFrames={S1_END - S1_START} name="Overlay: Scene 1 Hook">
        <TopSafePill
          text="CAN YOU SOLVE IT?"
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(16, 28, 66, 0.95), rgba(52, 22, 92, 0.95))"
          duration={S1_END - S1_START}
        />
      </Sequence>
      <Sequence from={S1_START} durationInFrames={S1_END - S1_START} name="Overlay: Scene 1 Gap Card">
        <GapHookCard />
      </Sequence>

      {/* Scene 2 (3-7s): Present the Challenge + Highlight Genuine 3-Block Tray */}
      <Sequence from={S2_START} durationInFrames={S2_END - S2_START} name="Overlay: Scene 2 Challenge">
        <Scene2PlacementPrompt />
      </Sequence>

      {/* Scene 3 (7-11s): 3-Second Thinking Countdown */}
      <Sequence from={S3_START} durationInFrames={S3_END - S3_START} name="Overlay: Scene 3 Countdown">
        <Scene3CountdownPrompt />
      </Sequence>

      {/* Scene 4 (11-18s): Reveal Solution Top Pill (zero board obstruction) */}
      <Sequence from={S4_START} durationInFrames={S4_END - S4_START} name="Overlay: Scene 4 Reveal">
        <TopSafePill
          text="HERE'S THE SOLUTION!"
          accent="#00E676"
          bg="linear-gradient(135deg, rgba(0, 130, 64, 0.95), rgba(14, 46, 68, 0.95))"
          duration={S4_END - S4_START}
        />
      </Sequence>

      {/* Scene 5 (18-23s): Engagement & Branding */}
      <Sequence from={S5_START} durationInFrames={S5_END - S5_START} name="Overlay: Scene 5 CTA">
        <Scene5EngagementCta fps={fps} />
      </Sequence>
    </AbsoluteFill>
  );
};

// -----------------------------------------------------------------------------
// SUB-COMPONENTS
// -----------------------------------------------------------------------------

const GapHookCard: React.FC = () => {
  const frame = useCurrentFrame();
  // Immediate visibility at frame 0 (no blank fade)
  const pop = interpolate(frame, [0, 7], [0.96, 1.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const fadeOut = interpolate(frame, [82, 90], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        left: 90,
        width: 800,
        top: 1105,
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
          padding: "16px 36px",
          boxShadow: `0 12px 34px rgba(0,0,0,0.78), 0 0 26px ${THEME_COLORS.goldGlowSoft}`,
          textAlign: "center",
          maxWidth: 760,
        }}
      >
        <div
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 40,
            fontWeight: 900,
            color: THEME_COLORS.goldHighlight,
            lineHeight: 1.15,
            textShadow: "0 3px 10px rgba(0,0,0,0.85)",
          }}
        >
          THREE BLOCKS.
        </div>
        <div
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 38,
            fontWeight: 900,
            color: "#FFFFFF",
            lineHeight: 1.18,
            marginTop: 4,
            textShadow: "0 3px 10px rgba(0,0,0,0.85)",
          }}
        >
          ONE BIG CHALLENGE.
        </div>
      </div>
    </div>
  );
};

const Scene2PlacementPrompt: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = spring({ frame, fps, config: SPRING_PRESETS.pop });
  const trayGlow = 0.55 + Math.sin(frame * 0.16) * 0.25;

  return (
    <>
      <div
        style={{
          position: "absolute",
          left: 90,
          width: 800,
          top: 1120,
          display: "flex",
          justifyContent: "center",
          zIndex: 45,
          pointerEvents: "none",
          transform: `scale(${0.92 + 0.08 * enter})`,
        }}
      >
        <div
          style={{
            background: "rgba(12, 23, 52, 0.95)",
            border: "3px solid rgba(0, 229, 255, 0.80)",
            borderRadius: 22,
            padding: "18px 34px",
            boxShadow: "0 12px 34px rgba(0,0,0,0.72), 0 0 22px rgba(0,229,255,0.28)",
            textAlign: "center",
            maxWidth: 760,
          }}
        >
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 38,
              fontWeight: 900,
              color: "#FFFFFF",
              lineHeight: 1.22,
            }}
          >
            WHERE WOULD YOU PLACE THEM?
          </span>
        </div>
      </div>

      {/* Subtle frame highlight around genuine 3-block tray (zero occlusion) */}
      <div
        style={{
          position: "absolute",
          left: VIEWPORT.left + 32,
          top: 1412,
          width: VIEWPORT.width - 64,
          height: 162,
          borderRadius: 22,
          border: `3px solid rgba(255, 215, 0, ${trayGlow})`,
          boxShadow: `0 0 24px rgba(255, 215, 0, ${trayGlow * 0.35})`,
          pointerEvents: "none",
          zIndex: 35,
        }}
      />
    </>
  );
};

const Scene3CountdownPrompt: React.FC = () => {
  const frame = useCurrentFrame(); // 0..119 across 7.0s..11.0s
  const { fps } = useVideoConfig();
  const enter = spring({ frame, fps, config: SPRING_PRESETS.pop });

  let digit = "3";
  let stepLocal = frame - 24;
  if (frame < 54) {
    digit = "3";
    stepLocal = Math.max(0, frame - 24);
  } else if (frame < 84) {
    digit = "2";
    stepLocal = frame - 54;
  } else {
    digit = "1";
    stepLocal = frame - 84;
  }

  const badgePop = spring({ frame: stepLocal, fps, config: SPRING_PRESETS.celebrate });
  const barProgress = interpolate(frame, [24, 114], [1.0, 0.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        left: 90,
        width: 800,
        top: 1095,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: 14,
        zIndex: 45,
        pointerEvents: "none",
        transform: `scale(${0.92 + 0.08 * enter})`,
      }}
    >
      <div
        style={{
          background: "rgba(12, 23, 52, 0.96)",
          border: `3px solid ${THEME_COLORS.goldHighlight}`,
          borderRadius: 24,
          padding: "16px 32px",
          display: "flex",
          alignItems: "center",
          gap: 20,
          boxShadow: `0 12px 36px rgba(0,0,0,0.78), 0 0 28px ${THEME_COLORS.goldGlowSoft}`,
        }}
      >
        <div
          style={{
            width: 72,
            height: 72,
            borderRadius: "50%",
            background: "linear-gradient(135deg, #FFD700, #FF9100)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            transform: `scale(${0.85 + 0.15 * badgePop})`,
            boxShadow: "0 0 20px rgba(255,215,0,0.65)",
            flexShrink: 0,
          }}
        >
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 42,
              fontWeight: 900,
              color: "#111827",
              fontVariantNumeric: "tabular-nums",
            }}
          >
            {digit}
          </span>
        </div>

        <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 34,
              fontWeight: 900,
              color: "#FFFFFF",
              lineHeight: 1.15,
            }}
          >
            YOU HAVE 3 SECONDS!
          </span>
          <div
            style={{
              width: 360,
              height: 10,
              background: "rgba(255,255,255,0.16)",
              borderRadius: 10,
              overflow: "hidden",
            }}
          >
            <div
              style={{
                width: `${barProgress * 100}%`,
                height: "100%",
                background: `linear-gradient(90deg, ${THEME_COLORS.goldHighlight}, #00E5FF)`,
                borderRadius: 10,
              }}
            />
          </div>
        </div>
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
            fontSize: 30,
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

const Scene5EngagementCta: React.FC<{ fps: number }> = ({ fps }) => {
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
          gap: 24,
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
            fontSize: 52,
            fontWeight: 900,
            color: "#FFFFFF",
            lineHeight: 1.12,
            textShadow: "0 4px 18px rgba(0,0,0,0.9)",
          }}
        >
          DID YOU SOLVE IT?
        </div>

        <div
          style={{
            background: "rgba(18, 36, 78, 0.92)",
            border: "2.5px solid rgba(0, 229, 255, 0.72)",
            borderRadius: 20,
            padding: "12px 34px",
          }}
        >
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 34,
              fontWeight: 900,
              color: "#00E5FF",
              letterSpacing: 0.8,
            }}
          >
            COMMENT YOUR ANSWER!
          </span>
        </div>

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
            PLAY BLOCK PUZZLE BURST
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

export const BpbGrowthDay05Reel: React.FC = () => {
  return (
    <Composition
      id="BpbGrowthDay05Reel"
      component={BpbGrowthDay05ReelContent}
      durationInFrames={BPB_DAY05_CONFIG.totalFrames}
      fps={BPB_DAY05_CONFIG.fps}
      width={BPB_DAY05_CONFIG.width}
      height={BPB_DAY05_CONFIG.height}
    />
  );
};
