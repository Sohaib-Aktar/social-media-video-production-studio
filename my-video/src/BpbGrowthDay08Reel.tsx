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
// BPB_GROWTH_DAY_08 — "Can You Beat Your Previous Score?"
// Generated Video Assets (cropped 945x1680->1080x1920, zero watermark/artifacts):
//   - bpb_day08/day08_gen_focus.mp4  (0.00s - 0.83s, 25 frames @ 30fps): Commuter focuses on phone
//   - bpb_day08/day08_gen_splash.mp4 (0.83s - 3.00s, 65 of 66 frames): Official splash + zoom portal
// Authentic Raw Gameplay Footage (100% genuine unmodified recording_1.mp4 via CFR30 slice):
//   - Slice: recording_1.mp4 t = 140.53s -> 161.13s (619 frames @ 30fps, clean HUD, pre-Game-Over)
//   - Single unbroken sequence f=76..690 (reel_t = 2.533s + gp_f/30, src_t = reel_t + 138.00s):
//       * 3.0s - 7.0s   (f=90..210) : "EVERY PLAYER HAS A PERSONAL BEST..."
//            - SCORE 1,760 (BEST: 18,090) -> Clear #1 at 4.90s ("COMBO x3! ON FIRE", SCORE 1,920)
//       * 7.0s - 12.0s  (f=210..360): "ONE MORE MOVE. ONE MORE CHANCE."
//            - Tense placements at 1,920 building toward column clear
//       * 12.0s - 18.0s (f=360..540): "CAN YOU BEAT YOUR BEST?"
//            - Column Clear at 15.50s ("COOL MOVE!", SCORE 1,920 -> 2,000 live milestone)
//       * 18.0s - 23.0s (f=540..690): Branded ending over live SCORE 2,000 board ("WHAT'S YOUR BEST SCORE?" / "COMMENT BELOW!")
// Total Duration: 23.0s (690 frames @ 30fps), 1080x1920 (9:16)
// =============================================================================

export const BPB_DAY08_CONFIG = {
  totalFrames: 690, // 23.0 seconds
  fps: 30,
  width: 1080,
  height: 1920,
};

// Scene frame boundaries (30fps)
const S1_START = 0;        // 0.00s — Opening Hook ("THINK YOU CAN BEAT YOUR HIGH SCORE?")
const S1_FOCUS_END = 25;   // 0.83s — Hand-off from phone focus to splash reveal
const S1_END = 90;         // 3.00s
const S2_START = 90;       // 3.00s — Challenge Intro ("EVERY PLAYER HAS A PERSONAL BEST...")
const S2_END = 210;        // 7.00s
const S3_START = 210;      // 7.00s — Build Excitement ("ONE MORE MOVE. ONE MORE CHANCE.")
const S3_END = 360;        // 12.00s
const S4_START = 360;      // 12.00s — Achievement Focus ("CAN YOU BEAT YOUR BEST?")
const S4_END = 540;        // 18.00s
const S5_START = 540;      // 18.00s — Engagement & Branding ("WHAT'S YOUR BEST SCORE?" / "COMMENT BELOW!" / "PLAY BLOCK PUZZLE BURST")
const S5_END = 690;        // 23.00s

// Safe-zone calibrated gameplay viewport (720x1600 native aspect ratio inside IG/FB/YT safe center)
const VIEWPORT = {
  left: 170,
  top: 235,
  width: 640,
  height: 1422,
};

export const BpbGrowthDay08ReelContent: React.FC = () => {
  const frame = useCurrentFrame();

  const genFocusSrc = staticFile("bpb_day08/day08_gen_focus.mp4");
  const genSplashSrc = staticFile("bpb_day08/day08_gen_splash.mp4");
  const gameplaySrc = staticFile("bpb_day08/gameplay_day08_cfr30.mp4");

  const glowDriftX = Math.sin(frame * 0.04) * 28;
  const glowDriftY = Math.cos(frame * 0.03) * 22;

  // Scene 1 portal zoom into phone splash display (center: x=646, y=1196)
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

  // Subtle motion & SCORE 2,000 emphasis (keeps board & score 100% readable)
  let boardScale = 1.0;
  if (frame >= S2_START && frame < S2_END) {
    boardScale = interpolate(frame, [S2_START, S2_END], [1.0, 1.018], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame >= S3_START && frame < S3_END) {
    boardScale = interpolate(frame, [S3_START, S3_END], [1.018, 1.028], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame >= S4_START && frame < S4_END) {
    boardScale = interpolate(frame, [S4_START, 466, 505, S4_END], [1.028, 1.012, 1.036, 1.0], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame >= S5_START) {
    boardScale = interpolate(frame, [S5_START, S5_END], [1.0, 1.032], {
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
          AUDIO LAYER — Energetic 5-Phase Score + Frame-Synced Game SFX
      ===================================================================== */}
      <Audio
        src={staticFile("bpb_day08/bgm_growth_day08_highscore.wav")}
        volume={(f) =>
          interpolate(
            f,
            [0, 10, S4_START - 6, S4_START + 6, S5_START, S5_END - 14, S5_END],
            [0.48, 0.54, 0.54, 0.44, 0.50, 0.50, 0.14],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
          )
        }
      />

      {/* UI & Transition Cues */}
      <Sequence from={2} durationInFrames={15} name="SFX: Hook Pop">
        <Audio src={staticFile("bpb_day08/sfx_ui_pop.wav")} volume={0.55} />
      </Sequence>
      <Sequence from={26} durationInFrames={15} name="SFX: Splash Reveal Pop">
        <Audio src={staticFile("bpb_day08/sfx_ui_pop.wav")} volume={0.54} />
      </Sequence>
      <Sequence from={92} durationInFrames={15} name="SFX: Scene 2 Banner">
        <Audio src={staticFile("bpb_day08/sfx_ui_pop.wav")} volume={0.50} />
      </Sequence>
      <Sequence from={213} durationInFrames={15} name="SFX: Scene 3 Banner">
        <Audio src={staticFile("bpb_day08/sfx_ui_pop.wav")} volume={0.50} />
      </Sequence>
      <Sequence from={267} durationInFrames={15} name="SFX: Fresh Tray 8.90s">
        <Audio src={staticFile("bpb_day08/sfx_ui_pop.wav")} volume={0.50} />
      </Sequence>
      <Sequence from={363} durationInFrames={15} name="SFX: Scene 4 Banner">
        <Audio src={staticFile("bpb_day08/sfx_ui_pop.wav")} volume={0.54} />
      </Sequence>
      <Sequence from={470} durationInFrames={15} name="SFX: Fresh Tray 15.67s">
        <Audio src={staticFile("bpb_day08/sfx_ui_pop.wav")} volume={0.52} />
      </Sequence>

      {/* Scene 2–4 Genuine Gameplay Moves */}
      <Sequence from={145} durationInFrames={18} name="SFX: Place Green 1x2">
        <Audio src={staticFile("bpb_day08/sfx_block_place.wav")} volume={0.94} />
      </Sequence>
      <Sequence from={147} durationInFrames={30} name="SFX: Clear #1 (1,920)">
        <Audio src={staticFile("bpb_day08/sfx_line_clear.wav")} volume={0.96} />
      </Sequence>
      <Sequence from={150} durationInFrames={30} name="SFX: Combo x3 On Fire">
        <Audio src={staticFile("bpb_day08/sfx_combo_burst.wav")} volume={0.92} />
      </Sequence>
      <Sequence from={175} durationInFrames={18} name="SFX: Place Purple 1x4">
        <Audio src={staticFile("bpb_day08/sfx_block_place.wav")} volume={0.90} />
      </Sequence>
      <Sequence from={246} durationInFrames={18} name="SFX: Place Red 1x1">
        <Audio src={staticFile("bpb_day08/sfx_block_place.wav")} volume={0.90} />
      </Sequence>
      <Sequence from={289} durationInFrames={18} name="SFX: Place Red T">
        <Audio src={staticFile("bpb_day08/sfx_block_place.wav")} volume={0.90} />
      </Sequence>
      <Sequence from={402} durationInFrames={18} name="SFX: Place Yellow 1x3">
        <Audio src={staticFile("bpb_day08/sfx_block_place.wav")} volume={0.92} />
      </Sequence>
      <Sequence from={463} durationInFrames={18} name="SFX: Place Green Z">
        <Audio src={staticFile("bpb_day08/sfx_block_place.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={465} durationInFrames={30} name="SFX: Column Clear (SCORE 2,000)">
        <Audio src={staticFile("bpb_day08/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={469} durationInFrames={30} name="SFX: Cool Move 2,000">
        <Audio src={staticFile("bpb_day08/sfx_combo_burst.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={496} durationInFrames={18} name="SFX: Place Piece 16.53s">
        <Audio src={staticFile("bpb_day08/sfx_block_place.wav")} volume={0.88} />
      </Sequence>
      <Sequence from={526} durationInFrames={18} name="SFX: Place Piece 17.53s">
        <Audio src={staticFile("bpb_day08/sfx_block_place.wav")} volume={0.88} />
      </Sequence>

      {/* Scene 5 Branding Pop */}
      <Sequence from={544} durationInFrames={15} name="SFX: CTA Card Pop">
        <Audio src={staticFile("bpb_day08/sfx_ui_pop.wav")} volume={0.58} />
      </Sequence>

      {/* =====================================================================
          AUTHENTIC RAW GAMEPLAY LAYER (Unbroken 1.0x sequence f=76..690)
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
          <Sequence from={76} durationInFrames={S5_END - 76} name="Raw Gameplay High-Score Climb">
            <OffthreadVideo
              src={gameplaySrc}
              startFrom={0}
              muted
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>
        </div>
      )}

      {/* Subtle Android OS status bar mask & edge-handle mask (y=224..288, clears SCORE readout below y=300) */}
      {frame >= S2_START && frame < S5_START && (
        <>
          <div
            style={{
              position: "absolute",
              left: VIEWPORT.left - 12,
              top: 224,
              width: VIEWPORT.width + 24,
              height: 66,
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

          {/* Clip 1A (0.00s - 0.87s): Commuter lifts & focuses on phone */}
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
                transform: `scale(${interpolate(frame, [25, 48, 72], [0.9, 1.15, 1.0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })})`,
                opacity: interpolate(frame, [25, 42, 72], [0.2, 0.72, 0.0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
                pointerEvents: "none",
              }}
            />
          )}

          {/* Top atmospheric scrim for legible Scene 1 hook pill */}
          <div
            style={{
              position: "absolute",
              inset: 0,
              background:
                "linear-gradient(180deg, rgba(6,10,24,0.84) 0%, rgba(6,10,24,0.28) 36%, rgba(6,10,24,0) 62%)",
              pointerEvents: "none",
            }}
          />
        </AbsoluteFill>
      )}

      {/* =====================================================================
          SAFE-ZONE CALIBRATED ENGLISH-ONLY TYPOGRAPHY & BRANDING
      ===================================================================== */}

      {/* Scene 1 (0-3s): "THINK YOU CAN BEAT YOUR HIGH SCORE?" */}
      {frame < 74 && (
        <TopSafePill
          text="THINK YOU CAN BEAT YOUR HIGH SCORE?"
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(12, 22, 54, 0.95), rgba(44, 18, 76, 0.95))"
          duration={74}
          fontSize={31}
        />
      )}

      {/* Scene 2 (3-7s): "EVERY PLAYER HAS A PERSONAL BEST..." */}
      <Sequence from={S2_START} durationInFrames={S2_END - S2_START} name="Overlay: Scene 2 Challenge">
        <TopSafePill
          text="EVERY PLAYER HAS A PERSONAL BEST..."
          accent="#FFB020"
          bg="linear-gradient(135deg, rgba(16, 26, 58, 0.95), rgba(44, 22, 76, 0.95))"
          duration={S2_END - S2_START}
          fontSize={30}
        />
      </Sequence>

      {/* Scene 3 (7-12s): "ONE MORE MOVE. ONE MORE CHANCE." */}
      <Sequence from={S3_START} durationInFrames={S3_END - S3_START} name="Overlay: Scene 3 Tension">
        <TopSafePill
          text="ONE MORE MOVE. ONE MORE CHANCE."
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(18, 28, 66, 0.96), rgba(56, 22, 84, 0.96))"
          duration={S3_END - S3_START}
          fontSize={31}
        />
      </Sequence>

      {/* Scene 4 (12-18s): "CAN YOU BEAT YOUR BEST?" + Subtle SCORE 2,000 Halo */}
      <Sequence from={S4_START} durationInFrames={S4_END - S4_START} name="Overlay: Scene 4 Achievement">
        <Scene4ScoreHalo />
        <TopSafePill
          text="CAN YOU BEAT YOUR BEST?"
          accent="#38EF7D"
          bg="linear-gradient(135deg, rgba(10, 44, 42, 0.96), rgba(16, 62, 92, 0.96))"
          duration={S4_END - S4_START}
          fontSize={36}
        />
      </Sequence>

      {/* Scene 5 (18-23s): Official Branded Engagement CTA */}
      <Sequence from={S5_START} durationInFrames={S5_END - S5_START} name="Overlay: Scene 5 Brand CTA">
        <Scene5BrandedCtaCard />
      </Sequence>
    </AbsoluteFill>
  );
};

// =============================================================================
// OVERLAY SUB-COMPONENTS
// =============================================================================

const TopSafePill: React.FC<{
  text: string;
  accent: string;
  bg: string;
  duration: number;
  fontSize?: number;
}> = ({ text, accent, bg, duration, fontSize = 33 }) => {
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
        top: 222,
        left: 82,
        width: 826,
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
          borderRadius: 40,
          padding: "10px 26px",
          boxShadow: "0 10px 26px rgba(0,0,0,0.65)",
          textAlign: "center",
          maxWidth: 816,
        }}
      >
        <span
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize,
            fontWeight: 900,
            color: THEME_COLORS.textPrimary,
            letterSpacing: 0.6,
          }}
        >
          {text}
        </span>
      </div>
    </div>
  );
};

const Scene4ScoreHalo: React.FC = () => {
  const frame = useCurrentFrame();
  // Appears subtly around live SCORE 2,000 + BEST: 18,090 header right as clear lands (f=105..170 in Scene 4)
  const op = interpolate(frame, [98, 108, 162, 174], [0, 0.9, 0.9, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const pulse = 0.6 + Math.sin(frame * 0.25) * 0.35;

  return (
    <div
      style={{
        position: "absolute",
        left: 365,
        top: 298,
        width: 250,
        height: 106,
        borderRadius: 22,
        border: `3px solid rgba(255, 215, 0, ${op * pulse})`,
        boxShadow: `0 0 24px rgba(255, 215, 0, ${op * pulse * 0.5})`,
        pointerEvents: "none",
        zIndex: 35,
      }}
    />
  );
};

const Scene5BrandedCtaCard: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const bgDim = interpolate(frame, [0, 14, 150], [0.0, 0.72, 0.78], {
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
      {/* Soft dark scrim keeping live SCORE 2,000 board visible underneath */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background: `rgba(7, 15, 38, ${bgDim})`,
        }}
      />

      {/* Safe-zone centered CTA lockup (x=96..884, y=460..1320) */}
      <div
        style={{
          position: "absolute",
          top: 465,
          left: 96,
          width: 788,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          background: "linear-gradient(155deg, rgba(16, 30, 72, 0.96), rgba(38, 22, 74, 0.96))",
          border: `3px solid rgba(255, 215, 0, ${0.72 + ctaGlow * 0.35})`,
          borderRadius: 40,
          padding: "40px 34px",
          boxShadow: `0 24px 64px rgba(0,0,0,0.85), 0 0 36px rgba(255, 215, 0, ${ctaGlow * 0.45})`,
          transform: `scale(${interpolate(cardSpring, [0, 1], [0.88, 1]) * breatheScale})`,
          textAlign: "center",
          gap: 20,
        }}
      >
        <Img
          src={staticFile("bpb_day08/icon_block_game.png")}
          style={{
            width: 148,
            height: 148,
            borderRadius: 34,
            boxShadow: `0 12px 30px rgba(0,0,0,0.65), 0 0 24px rgba(255, 190, 40, ${ctaGlow})`,
            border: "3px solid rgba(255,255,255,0.22)",
          }}
        />

        <div
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 44,
            fontWeight: 900,
            color: "#FFD700",
            letterSpacing: 0.9,
            lineHeight: 1.15,
          }}
        >
          WHAT'S YOUR BEST SCORE?
        </div>

        <div
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 34,
            fontWeight: 800,
            color: "#38EF7D",
            letterSpacing: 1.0,
          }}
        >
          COMMENT BELOW!
        </div>

        <div
          style={{
            background: "linear-gradient(135deg, #FFD700, #FF9F1C)",
            borderRadius: 50,
            padding: "20px 38px",
            boxShadow: `0 10px 28px rgba(255, 180, 0, ${0.35 + ctaGlow * 0.4})`,
            transform: `scale(${ctaBtnScale})`,
            marginTop: 4,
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
            src={staticFile("bpb_day08/pyapiras_games_icon.png")}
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

export const BpbGrowthDay08Reel: React.FC = () => (
  <Composition
    id="BpbGrowthDay08Reel"
    component={BpbGrowthDay08ReelContent}
    durationInFrames={BPB_DAY08_CONFIG.totalFrames}
    fps={BPB_DAY08_CONFIG.fps}
    width={BPB_DAY08_CONFIG.width}
    height={BPB_DAY08_CONFIG.height}
  />
);
