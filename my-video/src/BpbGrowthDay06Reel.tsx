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
// BPB_GROWTH_DAY_06 — "The One Move That Changes Everything"
// Generated Video Assets (cropped 945x1680->1080x1920, zero watermark/artifacts):
//   - bpb_day06/day06_gen_focus.mp4 (0.00s - 0.83s, frames 0..25): Commuter raises & focuses on phone
//   - bpb_day06/day06_gen_splash.mp4 (0.83s - 3.00s, frames 25..90): Official splash reveal + zoom portal
// Authentic Raw Gameplay Footage (100% genuine unmodified recording_2.mp4 via CFR30 slice):
//   - Slice: recording_2.mp4 t = 41.60s -> 58.00s (493 frames @ 30fps, max_red_hud=0)
//   - Scene 2 (3.0s - 7.0s): frames 90..210 -> gp_f 0..120 ("THE BOARD IS ALMOST FULL...")
//   - Scene 3 (7.0s - 11.0s): critical_board_45_60s.png (gp_f 120, lone Yellow tall-L, "WHAT WOULD YOU DO NEXT?")
//   - Scene 4 (11.0s - 18.0s): continuous gp_f 120..330 -> Col 2 clear (1,120) -> Col 5 Combo x3 (1,280)
//   - Scene 5 (18.0s - 23.0s): continuous gp_f 330..480 behind official branded CTA ("EVERY MOVE COUNTS.")
// Total Duration: 23.0s (690 frames @ 30fps), 1080x1920 (9:16)
// =============================================================================

export const BPB_DAY06_CONFIG = {
  totalFrames: 690, // 23.0 seconds
  fps: 30,
  width: 1080,
  height: 1920,
};

// Scene frame boundaries (30fps)
const S1_START = 0;       // 0.00s — Hook ("ONE MOVE..." / "CAN CHANGE EVERYTHING!")
const S1_FOCUS_END = 25;  // 0.83s — Hand-off from phone focus to splash reveal
const S1_END = 90;        // 3.00s
const S2_START = 90;      // 3.00s — Build Suspense ("THE BOARD IS ALMOST FULL...")
const S2_END = 210;       // 7.00s
const S3_START = 210;     // 7.00s — Critical Moment ("WHAT WOULD YOU DO NEXT?")
const S3_END = 330;       // 11.00s
const S4_START = 330;     // 11.00s — Payoff ("THAT'S THE MOVE!")
const S4_END = 540;       // 18.00s
const S5_START = 540;     // 18.00s — Branding & CTA ("EVERY MOVE COUNTS." / "PLAY BLOCK PUZZLE BURST")
const S5_END = 690;       // 23.00s

// Safe-zone calibrated gameplay viewport (720x1600 native aspect ratio inside IG/FB/YT safe center)
const VIEWPORT = {
  left: 170,
  top: 235,
  width: 640,
  height: 1422,
};

export const BpbGrowthDay06ReelContent: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const genFocusSrc = staticFile("bpb_day06/day06_gen_focus.mp4");
  const genSplashSrc = staticFile("bpb_day06/day06_gen_splash.mp4");
  const gameplaySrc = staticFile("bpb_day06/gameplay_day06_cfr30.mp4");

  const glowDriftX = Math.sin(frame * 0.04) * 28;
  const glowDriftY = Math.cos(frame * 0.03) * 22;

  // Scene 1 portal zoom into phone splash display (measured center: x=646, y=1196)
  const portalZoom =
    frame >= S1_FOCUS_END && frame < S1_END
      ? interpolate(frame, [66, S1_END], [1.0, 2.45], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 1.0;

  // Smooth dissolve from generated phone splash into authentic raw gameplay at 2.53s -> 3.00s
  const scene1Opacity =
    frame < 76
      ? 1.0
      : interpolate(frame, [76, S1_END], [1.0, 0.0], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });

  const s1IntroFade = interpolate(frame, [21, 26], [1.0, 0.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Gentle breathing scale across Scenes 2-4 so Scene 3 critical pause stays crisp and freeze-free
  let boardScale = 1.0;
  if (frame >= S2_START && frame < S2_END) {
    boardScale = interpolate(frame, [S2_START, S2_END], [1.0, 1.024], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame >= S3_START && frame < S3_END) {
    boardScale = interpolate(frame, [S3_START, 270, S3_END], [1.024, 1.004, 1.03], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame >= S4_START && frame < S4_START + 15) {
    boardScale = interpolate(frame, [S4_START, S4_START + 15], [1.03, 1.0], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame >= S5_START) {
    boardScale = interpolate(frame, [S5_START, S5_END], [1.0, 1.034], {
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
          AUDIO LAYER — 5-Phase Musical Progression + Frame-Synced Game SFX
      ===================================================================== */}
      <Audio
        src={staticFile("bpb_day06/bgm_growth_day06_onemove.wav")}
        volume={(f) =>
          interpolate(
            f,
            [0, 10, S4_START - 6, S4_START + 6, S5_START, S5_END - 14, S5_END],
            [0.48, 0.54, 0.54, 0.42, 0.50, 0.50, 0.14],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
          )
        }
      />

      {/* UI Transition & Hook Pops */}
      <Sequence from={2} durationInFrames={15} name="SFX: Opening Hook Pop">
        <Audio src={staticFile("bpb_day06/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={27} durationInFrames={15} name="SFX: Splash Lockup Pop">
        <Audio src={staticFile("bpb_day06/sfx_ui_pop.wav")} volume={0.58} />
      </Sequence>
      <Sequence from={92} durationInFrames={15} name="SFX: Board Suspense Cue">
        <Audio src={staticFile("bpb_day06/sfx_ui_pop.wav")} volume={0.52} />
      </Sequence>
      <Sequence from={214} durationInFrames={15} name="SFX: Decision Pause Cue">
        <Audio src={staticFile("bpb_day06/sfx_ui_pop.wav")} volume={0.56} />
      </Sequence>
      <Sequence from={334} durationInFrames={15} name="SFX: Payoff Cue">
        <Audio src={staticFile("bpb_day06/sfx_ui_pop.wav")} volume={0.54} />
      </Sequence>

      {/* Scene 2 Moves (gp_f + 90): Yellow 1x3 & Green Z */}
      <Sequence from={132} durationInFrames={12} name="SFX: S2 Pickup 1">
        <Audio src={staticFile("bpb_day06/sfx_ui_pop.wav")} volume={0.44} />
      </Sequence>
      <Sequence from={139} durationInFrames={18} name="SFX: S2 Place Yellow 1x3">
        <Audio src={staticFile("bpb_day06/sfx_block_place.wav")} volume={0.92} />
      </Sequence>
      <Sequence from={172} durationInFrames={12} name="SFX: S2 Pickup 2">
        <Audio src={staticFile("bpb_day06/sfx_ui_pop.wav")} volume={0.44} />
      </Sequence>
      <Sequence from={179} durationInFrames={18} name="SFX: S2 Place Green Z">
        <Audio src={staticFile("bpb_day06/sfx_block_place.wav")} volume={0.92} />
      </Sequence>

      {/* Scene 4 Payoff Moves (gp_f + 210): Critical Yellow Tall-L -> Col 2 Clear -> Purple 1x5 -> Col 5 Combo x3 */}
      <Sequence from={341} durationInFrames={14} name="SFX: Critical Piece Pickup">
        <Audio src={staticFile("bpb_day06/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={385} durationInFrames={18} name="SFX: Critical Place Yellow L">
        <Audio src={staticFile("bpb_day06/sfx_block_place.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={387} durationInFrames={30} name="SFX: Col 2 Line Clear">
        <Audio src={staticFile("bpb_day06/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={391} durationInFrames={30} name="SFX: Cool Move Burst">
        <Audio src={staticFile("bpb_day06/sfx_combo_burst.wav")} volume={0.92} />
      </Sequence>
      <Sequence from={411} durationInFrames={14} name="SFX: Pickup Purple 1x5">
        <Audio src={staticFile("bpb_day06/sfx_ui_pop.wav")} volume={0.50} />
      </Sequence>
      <Sequence from={442} durationInFrames={18} name="SFX: Place Purple 1x5">
        <Audio src={staticFile("bpb_day06/sfx_block_place.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={444} durationInFrames={30} name="SFX: Col 5 Chain Clear">
        <Audio src={staticFile("bpb_day06/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={448} durationInFrames={30} name="SFX: Combo x3 On Fire">
        <Audio src={staticFile("bpb_day06/sfx_combo_burst.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={509} durationInFrames={18} name="SFX: Place Purple Small L">
        <Audio src={staticFile("bpb_day06/sfx_block_place.wav")} volume={0.90} />
      </Sequence>
      <Sequence from={544} durationInFrames={15} name="SFX: CTA Card Pop">
        <Audio src={staticFile("bpb_day06/sfx_ui_pop.wav")} volume={0.58} />
      </Sequence>

      {/* =====================================================================
          AUTHENTIC RAW GAMEPLAY LAYER (Underneath portal dissolve from f=76 -> f=690)
      ===================================================================== */}
      {frame >= 76 && (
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
            transformOrigin: "50% 44%",
          }}
        >
          {/* Portal cross-fade & Scene 2 (frames 76..210): live suspense gameplay gp_f 0..120 */}
          {frame < S3_START && (
            <Sequence from={S2_START} durationInFrames={S2_END - S2_START} name="Raw Gameplay: Scene 2 Setup">
              <OffthreadVideo
                src={gameplaySrc}
                startFrom={0}
                muted
                style={{ width: "100%", height: "100%", objectFit: "cover" }}
              />
            </Sequence>
          )}

          {/* Portal landing preview frame (f=76..90) matches gp_f=0 seamlessly */}
          {frame >= 76 && frame < S2_START && (
            <OffthreadVideo
              src={gameplaySrc}
              startFrom={0}
              muted
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          )}

          {/* Scene 3 (7.0s - 11.0s): Exact pixel-locked critical board state (t=45.60s, SCORE 1,040) */}
          <Sequence from={S3_START} durationInFrames={S3_END - S3_START} name="Raw Gameplay: Critical Pause Still">
            <Img
              src={staticFile("bpb_day06/critical_board_45_60s.png")}
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>

          {/* Scenes 4 & 5 (11.0s - 23.0s): Uncut 1.0x critical move payoff -> chain clear -> outro */}
          <Sequence from={S4_START} durationInFrames={S5_END - S4_START} name="Raw Gameplay: Payoff & Chain Clear">
            <OffthreadVideo
              src={gameplaySrc}
              startFrom={120}
              muted
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>
        </div>
      )}

      {/* Subtle top Android OS status bar mask & edge-handle mask during gameplay (f=90..540) */}
      {frame >= S2_START && frame < S5_START && (
        <>
          <div
            style={{
              position: "absolute",
              left: VIEWPORT.left - 12,
              top: 224,
              width: VIEWPORT.width + 24,
              height: 72,
              background: "linear-gradient(180deg, #0B1938 0%, #0E224A 82%, rgba(14,34,74,0) 100%)",
              zIndex: 24,
              pointerEvents: "none",
            }}
          />
          <div
            style={{
              position: "absolute",
              left: VIEWPORT.left,
              top: 405,
              width: 16,
              height: 95,
              background: "linear-gradient(90deg, #0F234B 60%, rgba(15,35,75,0) 100%)",
              zIndex: 24,
              pointerEvents: "none",
            }}
          />
        </>
      )}

      {/* =====================================================================
          GENERATED CINEMATIC HOOK LAYER (0.0s - 3.0s -> Seamless Zoom Portal)
      ===================================================================== */}
      {frame < S1_END && (
        <AbsoluteFill
          style={{
            opacity: scene1Opacity,
            transform: `scale(${portalZoom})`,
            transformOrigin: "646px 1196px",
            zIndex: 26,
            overflow: "hidden",
          }}
        >
          {/* Clip 1B (0.83s - 3.00s): Commuter turns phone showing official Block Puzzle Burst splash */}
          <Sequence from={S1_FOCUS_END} durationInFrames={S1_END - S1_FOCUS_END} name="Generated Clip 1B: Splash Reveal">
            <OffthreadVideo
              src={genSplashSrc}
              startFrom={0}
              muted
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>

          {/* Clip 1A (0.00s - 0.87s): Commuter lifts & focuses on phone with quick 5-frame crossfade */}
          {frame <= S1_FOCUS_END + 1 && (
            <div style={{ position: "absolute", inset: 0, opacity: s1IntroFade }}>
              <OffthreadVideo
                src={genFocusSrc}
                startFrom={0}
                muted
                style={{ width: "100%", height: "100%", objectFit: "cover" }}
              />
            </div>
          )}

          {/* Subtle golden aura pulse on phone splash icon */}
          {frame >= S1_FOCUS_END && frame < 72 && (
            <div
              style={{
                position: "absolute",
                left: 646 - 115,
                top: 1196 - 115,
                width: 230,
                height: 230,
                borderRadius: "50%",
                background:
                  "radial-gradient(circle, rgba(255,215,0,0.40) 0%, rgba(123,47,190,0.22) 52%, transparent 72%)",
                transform: `scale(${interpolate(frame, [25, 48, 72], [0.9, 1.14, 1.0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })})`,
                opacity: interpolate(frame, [25, 42, 72], [0.2, 0.72, 0.0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
                pointerEvents: "none",
              }}
            />
          )}

          {/* Top atmospheric scrim for legible Scene 1 hook typography */}
          <div
            style={{
              position: "absolute",
              inset: 0,
              background:
                "linear-gradient(180deg, rgba(6,10,24,0.86) 0%, rgba(6,10,24,0.34) 36%, rgba(6,10,24,0) 64%)",
              pointerEvents: "none",
            }}
          />
        </AbsoluteFill>
      )}

      {/* =====================================================================
          SAFE-ZONE CALIBRATED ENGLISH-ONLY TYPOGRAPHY & BRANDING
      ===================================================================== */}

      {/* Scene 1 (0-3s): "ONE MOVE..." -> "CAN CHANGE EVERYTHING!" */}
      {frame < 74 && (
        <Scene1HookOverlay />
      )}

      {/* Scene 2 (3-7s): "THE BOARD IS ALMOST FULL..." */}
      <Sequence from={S2_START} durationInFrames={S2_END - S2_START} name="Overlay: Scene 2 Suspense">
        <TopSafePill
          text="THE BOARD IS ALMOST FULL..."
          accent="#FFB020"
          bg="linear-gradient(135deg, rgba(16, 26, 58, 0.95), rgba(44, 22, 76, 0.95))"
          duration={S2_END - S2_START}
        />
      </Sequence>

      {/* Scene 3 (7-11s): Golden Left-Tray Callout + "WHAT WOULD YOU DO NEXT?" */}
      <Sequence from={S3_START} durationInFrames={S3_END - S3_START} name="Overlay: Scene 3 Critical Moment">
        <Scene3CriticalOverlay />
      </Sequence>

      {/* Scene 4 (11-18s): "THAT'S THE MOVE!" */}
      <Sequence from={S4_START} durationInFrames={S4_END - S4_START} name="Overlay: Scene 4 Payoff">
        <TopSafePill
          text="THAT'S THE MOVE!"
          accent="#38EF7D"
          bg="linear-gradient(135deg, rgba(10, 42, 40, 0.95), rgba(16, 62, 92, 0.95))"
          duration={S4_END - S4_START}
        />
      </Sequence>

      {/* Scene 5 (18-23s): Official Branded CTA ("EVERY MOVE COUNTS." / "PLAY BLOCK PUZZLE BURST") */}
      <Sequence from={S5_START} durationInFrames={S5_END - S5_START} name="Overlay: Scene 5 Brand CTA">
        <Scene5BrandedCtaCard />
      </Sequence>
    </AbsoluteFill>
  );
};

// =============================================================================
// OVERLAY SUB-COMPONENTS
// =============================================================================

const Scene1HookOverlay: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const s1Pop = spring({ frame, fps, config: SPRING_PRESETS.snappy });
  const s2Pop = spring({ frame: Math.max(0, frame - 26), fps, config: SPRING_PRESETS.snappy });
  const s2Op = interpolate(frame, [25, 33], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const fadeOut = interpolate(frame, [62, 72], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ pointerEvents: "none", zIndex: 45, opacity: fadeOut }}>
      <div
        style={{
          position: "absolute",
          top: 236,
          left: 86,
          width: 818,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: 16,
        }}
      >
        <div
          style={{
            transform: `scale(${interpolate(s1Pop, [0, 1], [0.88, 1])})`,
            background: "linear-gradient(135deg, rgba(12, 22, 52, 0.94), rgba(38, 18, 72, 0.94))",
            border: "3px solid #FFD700",
            borderRadius: 26,
            padding: "16px 38px",
            boxShadow: "0 12px 34px rgba(0,0,0,0.65)",
            textAlign: "center",
          }}
        >
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 52,
              fontWeight: 900,
              color: "#FFD700",
              letterSpacing: 1.4,
            }}
          >
            ONE MOVE...
          </span>
        </div>

        <div
          style={{
            opacity: s2Op,
            transform: `scale(${interpolate(s2Pop, [0, 1], [0.88, 1])})`,
            background: "rgba(9, 16, 40, 0.92)",
            border: "2.5px solid rgba(255,255,255,0.28)",
            borderRadius: 24,
            padding: "14px 30px",
            boxShadow: "0 12px 32px rgba(0,0,0,0.60)",
            textAlign: "center",
          }}
        >
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 44,
              fontWeight: 900,
              color: THEME_COLORS.textPrimary,
              letterSpacing: 0.6,
            }}
          >
            CAN CHANGE EVERYTHING!
          </span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const TopSafePill: React.FC<{
  text: string;
  accent: string;
  bg: string;
  duration: number;
}> = ({ text, accent, bg, duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const pop = spring({ frame, fps, config: SPRING_PRESETS.snappy });
  const exit = interpolate(frame, [duration - 10, duration - 1], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        top: 232,
        left: 88,
        width: 814,
        display: "flex",
        justifyContent: "center",
        zIndex: 45,
        opacity: exit,
        transform: `scale(${interpolate(pop, [0, 1], [0.9, 1])})`,
        pointerEvents: "none",
      }}
    >
      <div
        style={{
          background: bg,
          border: `3px solid ${accent}`,
          borderRadius: 42,
          padding: "14px 30px",
          boxShadow: "0 12px 30px rgba(0,0,0,0.65)",
          textAlign: "center",
        }}
      >
        <span
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 38,
            fontWeight: 900,
            color: THEME_COLORS.textPrimary,
            letterSpacing: 0.8,
          }}
        >
          {text}
        </span>
      </div>
    </div>
  );
};

const Scene3CriticalOverlay: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const cardPop = spring({ frame, fps, config: SPRING_PRESETS.snappy });
  const fadeOut = interpolate(frame, [108, 118], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const pulse = 0.72 + Math.sin(frame * 0.25) * 0.28;

  // Exact left tray slot coordinates inside VIEWPORT for critical_board_45_60s.png
  // Source lone Yellow tall-L spans approx x=85..205, y=1325..1545 in 720x1600 -> scaled 0.8889 + offset (170, 235)
  return (
    <AbsoluteFill style={{ pointerEvents: "none", zIndex: 45, opacity: fadeOut }}>
      {/* Non-occluding golden ring around the single remaining Yellow tall-L block */}
      <div
        style={{
          position: "absolute",
          left: 222,
          top: 1388,
          width: 152,
          height: 222,
          borderRadius: 24,
          border: `4px solid rgba(255, 215, 0, ${pulse})`,
          boxShadow: `0 0 28px rgba(255, 215, 0, ${pulse * 0.55})`,
        }}
      />

      {/* Centered Prompt Card inside clean navy gap above tray (y=1110..1295, clears board & tray) */}
      <div
        style={{
          position: "absolute",
          top: 1118,
          left: 96,
          width: 798,
          display: "flex",
          justifyContent: "center",
          transform: `scale(${interpolate(cardPop, [0, 1], [0.9, 1])})`,
        }}
      >
        <div
          style={{
            background: "linear-gradient(135deg, rgba(12, 22, 54, 0.96), rgba(44, 18, 76, 0.96))",
            border: "3px solid #FFD700",
            borderRadius: 30,
            padding: "20px 36px",
            boxShadow: "0 14px 36px rgba(0,0,0,0.75)",
            textAlign: "center",
          }}
        >
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 44,
              fontWeight: 900,
              color: "#FFD700",
              letterSpacing: 0.7,
            }}
          >
            WHAT WOULD YOU DO NEXT?
          </span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Scene5BrandedCtaCard: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const bgDim = interpolate(frame, [0, 14, 150], [0.0, 0.70, 0.76], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const cardSpring = spring({ frame, fps, config: SPRING_PRESETS.snappy });
  const breatheScale = interpolate(frame, [0, 75, 150], [1.0, 1.026, 1.004], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const ctaGlow = 0.35 + Math.sin(frame * 0.16) * 0.25;
  const ctaBtnScale = 1.0 + Math.sin(frame * 0.16) * 0.025;

  return (
    <AbsoluteFill style={{ pointerEvents: "none", zIndex: 50 }}>
      {/* Soft dark scrim keeping live end gameplay visible underneath */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background: `rgba(7, 15, 38, ${bgDim})`,
        }}
      />

      {/* Safe-zone centered CTA lockup (x=96..884, y=490..1280) */}
      <div
        style={{
          position: "absolute",
          top: 500,
          left: 96,
          width: 788,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          background: "linear-gradient(155deg, rgba(16, 30, 72, 0.96), rgba(38, 22, 74, 0.96))",
          border: `3px solid rgba(255, 215, 0, ${0.72 + ctaGlow * 0.35})`,
          borderRadius: 40,
          padding: "44px 36px",
          boxShadow: `0 24px 64px rgba(0,0,0,0.85), 0 0 36px rgba(255, 215, 0, ${ctaGlow * 0.45})`,
          transform: `scale(${interpolate(cardSpring, [0, 1], [0.88, 1]) * breatheScale})`,
          textAlign: "center",
          gap: 24,
        }}
      >
        <Img
          src={staticFile("bpb_day06/icon_block_game.png")}
          style={{
            width: 156,
            height: 156,
            borderRadius: 34,
            boxShadow: `0 12px 30px rgba(0,0,0,0.65), 0 0 24px rgba(255, 190, 40, ${ctaGlow})`,
            border: "3px solid rgba(255,255,255,0.22)",
          }}
        />

        <div
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 50,
            fontWeight: 900,
            color: "#FFD700",
            letterSpacing: 1.0,
            lineHeight: 1.15,
          }}
        >
          EVERY MOVE COUNTS.
        </div>

        <div
          style={{
            background: "linear-gradient(135deg, #FFD700, #FF9F1C)",
            borderRadius: 50,
            padding: "20px 38px",
            boxShadow: `0 10px 28px rgba(255, 180, 0, ${0.35 + ctaGlow * 0.4})`,
            transform: `scale(${ctaBtnScale})`,
          }}
        >
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 38,
              fontWeight: 900,
              color: "#091532",
              letterSpacing: 0.7,
            }}
          >
            PLAY BLOCK PUZZLE BURST
          </span>
        </div>

        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: 14,
            marginTop: 6,
          }}
        >
          <Img
            src={staticFile("bpb_day06/pyapiras_games_icon.png")}
            style={{
              width: 50,
              height: 50,
              borderRadius: "50%",
              border: "2px solid rgba(255,255,255,0.3)",
            }}
          />
          <span
            style={{
              fontFamily: THEME_FONTS.headings,
              fontSize: 28,
              fontWeight: 700,
              color: "rgba(255,255,255,0.88)",
              letterSpacing: 0.8,
            }}
          >
            PYAPIRAS GAMES
          </span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const BpbGrowthDay06Reel: React.FC = () => (
  <Composition
    id="BpbGrowthDay06Reel"
    component={BpbGrowthDay06ReelContent}
    durationInFrames={BPB_DAY06_CONFIG.totalFrames}
    fps={BPB_DAY06_CONFIG.fps}
    width={BPB_DAY06_CONFIG.width}
    height={BPB_DAY06_CONFIG.height}
  />
);
