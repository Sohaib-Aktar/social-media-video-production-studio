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
// BPB_GROWTH_DAY_01 — "Can You Solve This?"
// Source Footage: gameplay.mp4 (SHA-256 identical to Raw_input_files/recording_1.mp4)
//   - Challenge Frame: Remotion 30fps frame 2184 (source t = 72.80s)
//     Score 480, 8x8 board ~69% full (Rows 6 & 7 missing only Col 1),
//     Tray: Purple 1x4 bar (left), Red L-corner (center, locked), Yellow 1x3 bar (right)
//   - Solution Reveal: uncut 1.0x gameplay from t = 72.80s -> 80.80s (240 frames / 8.0s)
//     Places Purple 1x4 -> clears 2 lines (GREAT MOVE! 2 LINES, Combo x2, 480 -> 640)
//     Places unlocked Red L -> clears Row 5 (COMBO x3! ON FIRE, 640 -> 800)
//     Places Yellow 1x3 -> Row 5 Cols 1-3, then new Cyan J clears Row 5 (800 -> 880)
// Total Duration: 23.0s (690 frames @ 30fps), 1080x1920 (9:16)
// =============================================================================

export const BPB_DAY01_CONFIG = {
  totalFrames: 690, // 23.0 seconds
  fps: 30,
  width: 1080,
  height: 1920,
  puzzleSourceFrame: 2184, // t = 72.80s in recording_1.mp4 / gameplay.mp4
  ctaBgStartFrame: 2424, // t = 80.80s in recording_1.mp4 / gameplay.mp4
};

// Scene frame boundaries (30fps)
const S1_START = 0;   // 0.0s
const S1_END = 90;    // 3.0s
const S2_START = 90;  // 3.0s
const S2_END = 210;   // 7.0s
const S3_START = 210; // 7.0s
const S3_END = 330;   // 11.0s
const S4_START = 330; // 11.0s
const S4_END = 570;   // 19.0s
const S5_START = 570; // 19.0s
const S5_END = 690;   // 23.0s

// Safe-zone calibrated viewport for 720x1600 gameplay inside 1080x1920 Instagram Reels UI
// instagram_reels safe_content_box: x=60..930 (width 870), y=220..1580 (height 1360)
const VIEWPORT = {
  left: 175,
  top: 235,
  width: 641,
  height: 1424,
  centerX: 495,
};

export const BpbGrowthDay01ReelContent: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Continuous subtle zoom/motion across Scenes 1-3 so static puzzle pause stays crisp
  // yet visually dynamic (and satisfies anti-freeze QC without abrupt jumps)
  let boardScale = 1.0;
  if (frame < S1_END) {
    boardScale = interpolate(frame, [S1_START, S1_END], [1.0, 1.038], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame < S2_END) {
    boardScale = interpolate(frame, [S2_START, S2_END], [1.038, 1.006], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame < S3_END) {
    boardScale = interpolate(frame, [S3_START, S3_END], [1.006, 1.036], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame < S4_START + 12) {
    boardScale = interpolate(frame, [S4_START, S4_START + 12], [1.036, 1.0], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  }

  // Subtle ambient background glow drift
  const glowDriftX = Math.sin(frame * 0.04) * 35;
  const glowDriftY = Math.cos(frame * 0.03) * 28;

  const gameplaySrc = staticFile("gameplay.mp4");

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
          AUDIO LAYER — Cheerful BGM + Frame-Synced Authentic Game SFX
      ===================================================================== */}
      <Audio
        src={staticFile("bpb_day01/bgm_growth_day01_playful.wav")}
        volume={(f) =>
          interpolate(
            f,
            [0, 12, S4_START - 6, S4_START + 6, S4_END - 6, S4_END + 6, S5_END - 12, S5_END],
            [0.48, 0.50, 0.50, 0.22, 0.22, 0.48, 0.48, 0.14],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
          )
        }
      />

      {/* Reveal transition pop */}
      <Sequence from={330} durationInFrames={15} name="SFX: Reveal Pop">
        <Audio src={staticFile("bpb_day01/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>

      {/* Move 1: Purple 1x4 pickup -> place -> 2-line clear -> Combo x2 */}
      <Sequence from={342} durationInFrames={15} name="SFX: Pick Purple Bar">
        <Audio src={staticFile("bpb_day01/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={384} durationInFrames={18} name="SFX: Place Purple Bar">
        <Audio src={staticFile("bpb_day01/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={387} durationInFrames={30} name="SFX: 2-Line Clear">
        <Audio src={staticFile("bpb_day01/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={392} durationInFrames={30} name="SFX: Combo x2">
        <Audio src={staticFile("bpb_day01/sfx_combo_burst.wav")} volume={0.90} />
      </Sequence>

      {/* Move 2: Unlocked Red L-piece pickup -> place -> Row 5 clear -> Combo x3 */}
      <Sequence from={421} durationInFrames={15} name="SFX: Pick Red L">
        <Audio src={staticFile("bpb_day01/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={450} durationInFrames={18} name="SFX: Place Red L">
        <Audio src={staticFile("bpb_day01/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={453} durationInFrames={30} name="SFX: Line Clear Row 5">
        <Audio src={staticFile("bpb_day01/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={457} durationInFrames={30} name="SFX: Combo x3 On Fire">
        <Audio src={staticFile("bpb_day01/sfx_combo_burst.wav")} volume={1.0} />
      </Sequence>

      {/* Move 3: Yellow 1x3 pickup -> place */}
      <Sequence from={471} durationInFrames={15} name="SFX: Pick Yellow Bar">
        <Audio src={staticFile("bpb_day01/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={495} durationInFrames={18} name="SFX: Place Yellow Bar">
        <Audio src={staticFile("bpb_day01/sfx_block_place.wav")} volume={0.95} />
      </Sequence>

      {/* Move 4 (Next Tray): Cyan J pickup -> place -> bonus clear */}
      <Sequence from={534} durationInFrames={15} name="SFX: Pick Cyan J">
        <Audio src={staticFile("bpb_day01/sfx_ui_pop.wav")} volume={0.50} />
      </Sequence>
      <Sequence from={553} durationInFrames={18} name="SFX: Place Cyan J">
        <Audio src={staticFile("bpb_day01/sfx_block_place.wav")} volume={0.90} />
      </Sequence>
      <Sequence from={556} durationInFrames={30} name="SFX: Bonus Clear">
        <Audio src={staticFile("bpb_day01/sfx_line_clear.wav")} volume={0.95} />
      </Sequence>

      {/* =====================================================================
          GAMEPLAY VIEWPORT CONTAINER (Authentic 720x1600 inside safe zone)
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
        {/* Scenes 1-3 (0-11s): Exact pixel-locked challenge frame (t=72.80s, SCORE 480) */}
        <Sequence from={S1_START} durationInFrames={S3_END} name="Challenge Puzzle Board">
          <Img
            src={staticFile("bpb_day01/challenge_board_72_80s.png")}
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        </Sequence>

        {/* Scene 4 (11-19s): Uncut genuine solution reveal */}
        <Sequence from={S4_START} durationInFrames={S4_END - S4_START} name="Solution Reveal Gameplay">
          <OffthreadVideo
            src={gameplaySrc}
            startFrom={BPB_DAY01_CONFIG.puzzleSourceFrame}
            muted
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        </Sequence>

        {/* Scene 5 (19-23s): Continuing live gameplay softly behind CTA */}
        <Sequence from={S5_START} durationInFrames={S5_END - S5_START} name="CTA Live Underlay">
          <OffthreadVideo
            src={gameplaySrc}
            startFrom={BPB_DAY01_CONFIG.ctaBgStartFrame}
            muted
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        </Sequence>
      </div>

      {/* Clean status-bar mask covering Android phone status icons (y=224..298) */}
      {frame < S5_START && (
        <div
          style={{
            position: "absolute",
            left: VIEWPORT.left - 15,
            top: 222,
            width: VIEWPORT.width + 30,
            height: 76,
            background: "linear-gradient(180deg, #0B1938 0%, #0E224A 85%, rgba(14,34,74,0) 100%)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            zIndex: 30,
            pointerEvents: "none",
          }}
        >
          {frame < S4_START ? (
            <div
              style={{
                background: "rgba(18, 36, 78, 0.92)",
                border: "2px solid rgba(255, 215, 0, 0.55)",
                borderRadius: 40,
                padding: "8px 28px",
                boxShadow: "0 6px 20px rgba(0,0,0,0.45)",
              }}
            >
              <span
                style={{
                  fontFamily: THEME_FONTS.headings,
                  fontSize: 24,
                  fontWeight: 800,
                  color: THEME_COLORS.goldHighlight,
                  letterSpacing: 1.5,
                }}
              >
                PUZZLE CHALLENGE
              </span>
            </div>
          ) : (
            <RevealHeaderPill frame={frame - S4_START} fps={fps} />
          )}
        </div>
      )}

      {/* =====================================================================
          TEXT & INTERACTIVE OVERLAYS (Inside Empty Gap y=1085..1405)
      ===================================================================== */}

      {/* Scene 1 (0-3s): Immediate Opening Hook */}
      <Sequence from={S1_START} durationInFrames={S1_END - S1_START} name="Scene 1: Hook">
        <Scene1HookOverlay />
      </Sequence>

      {/* Scene 2 (3-7s): Look Carefully + Subtle Tray Highlight */}
      <Sequence from={S2_START} durationInFrames={S2_END - S2_START} name="Scene 2: Look Carefully">
        <Scene2LookOverlay />
      </Sequence>

      {/* Scene 3 (7-11s): 3-Second Thinking Countdown */}
      <Sequence from={S3_START} durationInFrames={S3_END - S3_START} name="Scene 3: Countdown">
        <Scene3CountdownOverlay />
      </Sequence>

      {/* Scene 5 (19-23s): Official Branded CTA */}
      <Sequence from={S5_START} durationInFrames={S5_END - S5_START} name="Scene 5: Final CTA">
        <Scene5CtaOverlay />
      </Sequence>
    </AbsoluteFill>
  );
};

// -----------------------------------------------------------------------------
// SUB-COMPONENTS
// -----------------------------------------------------------------------------

const Scene1HookOverlay: React.FC = () => {
  const frame = useCurrentFrame();
  // Frame 0 is immediately readable at scale 0.95 -> 1.00 (zero invisible fade-in)
  const popScale = interpolate(frame, [0, 8], [0.95, 1.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const pulse = 1 + Math.sin(frame * 0.2) * 0.015;

  return (
    <div
      style={{
        position: "absolute",
        left: 95,
        width: 800,
        top: 1120,
        display: "flex",
        justifyContent: "center",
        zIndex: 40,
        pointerEvents: "none",
        transform: `scale(${popScale * pulse})`,
      }}
    >
      <div
        style={{
          background: "linear-gradient(135deg, rgba(105, 34, 178, 0.96), rgba(40, 18, 92, 0.96))",
          border: `3.5px solid ${THEME_COLORS.goldHighlight}`,
          borderRadius: 24,
          padding: "20px 36px",
          boxShadow: `0 12px 36px rgba(0,0,0,0.75), 0 0 28px ${THEME_COLORS.goldGlowSoft}`,
          textAlign: "center",
          maxWidth: 760,
        }}
      >
        <div
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 44,
            fontWeight: 900,
            color: "#FFFFFF",
            lineHeight: 1.18,
            letterSpacing: 0.8,
            textShadow: "0 3px 10px rgba(0,0,0,0.8)",
          }}
        >
          ONLY SMART PLAYERS CAN SOLVE THIS!
        </div>
      </div>
    </div>
  );
};

const Scene2LookOverlay: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const enter = spring({ frame, fps, config: SPRING_PRESETS.pop });
  const trayGlow = 0.55 + Math.sin(frame * 0.16) * 0.25;

  return (
    <>
      {/* Instruction Banner cleanly inside gap (y=1120..1280) */}
      <div
        style={{
          position: "absolute",
          left: 95,
          width: 800,
          top: 1120,
          display: "flex",
          justifyContent: "center",
          zIndex: 40,
          pointerEvents: "none",
          transform: `scale(${0.92 + 0.08 * enter})`,
        }}
      >
        <div
          style={{
            background: "rgba(12, 23, 52, 0.94)",
            border: "3px solid rgba(0, 229, 255, 0.78)",
            borderRadius: 22,
            padding: "20px 36px",
            boxShadow: "0 12px 36px rgba(0,0,0,0.72), 0 0 24px rgba(0,229,255,0.28)",
            textAlign: "center",
            maxWidth: 760,
          }}
        >
          <div
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 38,
              fontWeight: 800,
              color: "#FFFFFF",
              lineHeight: 1.24,
            }}
          >
            Look at the blocks.
          </div>
          <div
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 40,
              fontWeight: 900,
              color: THEME_COLORS.goldHighlight,
              lineHeight: 1.24,
              marginTop: 4,
            }}
          >
            What's your first move?
          </div>
        </div>
      </div>

      {/* Subtle frame around the real 3-piece tray (y=1418..1574) — zero occlusion */}
      <div
        style={{
          position: "absolute",
          left: 185,
          top: 1418,
          width: 621,
          height: 156,
          borderRadius: 20,
          border: `3px solid rgba(255, 215, 0, ${trayGlow})`,
          boxShadow: `0 0 24px rgba(255, 215, 0, ${trayGlow * 0.45})`,
          zIndex: 35,
          pointerEvents: "none",
        }}
      />
    </>
  );
};

const Scene3CountdownOverlay: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // 120 frames total (7.0s -> 11.0s):
  //   0..24   (7.0-7.8s): "3" ready lead-in
  //   24..54  (7.8-8.8s): "3"
  //   54..84  (8.8-9.8s): "2"
  //   84..114 (9.8-10.8s): "1"
  //   114..120(10.8-11.0s): "1" resolve pulse
  let digit = "3";
  let stepLocalFrame = frame;
  if (frame >= 84) {
    digit = "1";
    stepLocalFrame = frame - 84;
  } else if (frame >= 54) {
    digit = "2";
    stepLocalFrame = frame - 54;
  } else if (frame >= 24) {
    digit = "3";
    stepLocalFrame = frame - 24;
  }

  const digitSpring = spring({
    frame: stepLocalFrame,
    fps,
    config: SPRING_PRESETS.celebrate,
  });
  const barProgress = interpolate(frame, [24, 114], [1.0, 0.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        left: 95,
        width: 800,
        top: 1094,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: 14,
        zIndex: 45,
        pointerEvents: "none",
      }}
    >
      {/* Top prompt line */}
      <div
        style={{
          background: "rgba(12, 23, 52, 0.94)",
          border: `2.5px solid ${THEME_COLORS.goldHighlight}`,
          borderRadius: 18,
          padding: "10px 30px",
          boxShadow: "0 8px 24px rgba(0,0,0,0.65)",
          textAlign: "center",
        }}
      >
        <span
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 33,
            fontWeight: 900,
            color: "#FFFFFF",
          }}
        >
          You have 3 seconds.{" "}
        </span>
        <span
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 33,
            fontWeight: 900,
            color: THEME_COLORS.goldHighlight,
          }}
        >
          Think fast!
        </span>
      </div>

      {/* Circular Countdown 3 -> 2 -> 1 + Progress Bar strictly inside gap */}
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: 24,
          background: "rgba(10, 18, 42, 0.94)",
          border: "2px solid rgba(255, 255, 255, 0.22)",
          borderRadius: 60,
          padding: "12px 34px",
          boxShadow: "0 12px 30px rgba(0,0,0,0.7)",
        }}
      >
        <div
          style={{
            width: 86,
            height: 86,
            borderRadius: "50%",
            background: `linear-gradient(135deg, ${THEME_COLORS.goldHighlight}, #FF9100)`,
            border: "4px solid #FFFFFF",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            transform: `scale(${0.85 + 0.2 * digitSpring})`,
            boxShadow: `0 0 28px ${THEME_COLORS.goldGlow}`,
          }}
        >
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 52,
              fontWeight: 900,
              color: "#111827",
              lineHeight: 1,
            }}
          >
            {digit}
          </span>
        </div>

        <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
          <div
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 28,
              fontWeight: 800,
              color: "#FFFFFF",
              letterSpacing: 1,
            }}
          >
            3 • 2 • 1
          </div>
          <div
            style={{
              width: 240,
              height: 14,
              borderRadius: 10,
              background: "rgba(255,255,255,0.16)",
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

const RevealHeaderPill: React.FC<{ frame: number; fps: number }> = ({ frame, fps }) => {
  const pop = spring({ frame, fps, config: SPRING_PRESETS.pop });
  return (
    <div
      style={{
        transform: `scale(${0.88 + 0.12 * pop})`,
        background: "linear-gradient(135deg, #00C853, #009624)",
        border: "2.5px solid #FFFFFF",
        borderRadius: 40,
        padding: "8px 34px",
        boxShadow: "0 6px 24px rgba(0, 230, 118, 0.45)",
      }}
    >
      <span
        style={{
          fontFamily: THEME_FONTS.headings,
          fontSize: 30,
          fontWeight: 900,
          color: "#FFFFFF",
          letterSpacing: 0.8,
        }}
      >
        Here's the move!
      </span>
    </div>
  );
};

const Scene5CtaOverlay: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const cardSpring = spring({ frame, fps, config: SPRING_PRESETS.smooth });
  const ctaPulse = 1 + Math.sin(frame * 0.18) * 0.025;
  const backdropOpacity = interpolate(frame, [0, 10], [0.25, 0.86], {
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
          left: 85,
          width: 820,
          top: 340,
          bottom: 380,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          gap: 28,
          textAlign: "center",
          transform: `scale(${0.92 + 0.08 * cardSpring})`,
        }}
      >
        {/* Official Game App Icon */}
        <Img
          src={staticFile("icon_block_game.png")}
          style={{
            width: 170,
            height: 170,
            borderRadius: 38,
            border: `4px solid ${THEME_COLORS.goldHighlight}`,
            boxShadow: `0 18px 50px rgba(0,0,0,0.8), 0 0 36px ${THEME_COLORS.goldGlowSoft}`,
          }}
        />

        {/* Main Headline */}
        <div
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 56,
            fontWeight: 900,
            color: "#FFFFFF",
            lineHeight: 1.15,
            textShadow: "0 4px 20px rgba(0,0,0,0.9)",
          }}
        >
          THINK YOU CAN BEAT IT?
        </div>

        {/* Supporting Game Title */}
        <div
          style={{
            background: "rgba(18, 36, 78, 0.9)",
            border: `2.5px solid rgba(255, 215, 0, 0.6)`,
            borderRadius: 20,
            padding: "14px 36px",
          }}
        >
          <div
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 38,
              fontWeight: 900,
              color: THEME_COLORS.goldHighlight,
              letterSpacing: 1,
            }}
          >
            PLAY BLOCK PUZZLE BURST
          </div>
        </div>

        {/* Actionable Bio-Link CTA */}
        <div
          style={{
            transform: `scale(${ctaPulse})`,
            background: `linear-gradient(135deg, ${THEME_COLORS.goldHighlight}, #FFA000)`,
            borderRadius: 56,
            border: "4px solid #FFFFFF",
            padding: "20px 44px",
            boxShadow: `0 12px 38px rgba(0,0,0,0.8), 0 0 32px ${THEME_COLORS.goldGlowSoft}`,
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
            Download from the link in bio.
          </span>
        </div>

        <div
          style={{
            fontFamily: THEME_FONTS.main,
            fontSize: 24,
            fontWeight: 700,
            color: "rgba(255,255,255,0.68)",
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

export const BpbGrowthDay01Reel: React.FC = () => {
  return (
    <Composition
      id="BpbGrowthDay01Reel"
      component={BpbGrowthDay01ReelContent}
      durationInFrames={BPB_DAY01_CONFIG.totalFrames}
      fps={BPB_DAY01_CONFIG.fps}
      width={BPB_DAY01_CONFIG.width}
      height={BPB_DAY01_CONFIG.height}
    />
  );
};
