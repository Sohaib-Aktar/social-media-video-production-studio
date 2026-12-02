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
// BPB_GROWTH_DAY_07 — "When You Finally Get the Perfect Combination"
// Generated Video Assets (cropped 945x1680->1080x1920, zero watermark/artifacts):
//   - bpb_day07/day07_gen_satisfaction.mp4 (0.00s - 1.10s, 33 frames @ 30fps): Relaxed office smile
//   - bpb_day07/day07_gen_splash.mp4       (1.07s - 3.00s, 58 of 59 frames): Official splash + zoom portal
// Authentic Raw Gameplay Footage (100% genuine unmodified recording_2.mp4 via CFR30 slice):
//   - Slice: recording_2.mp4 t = 23.63s -> 44.23s (618 frames @ 30fps, max_red_hud=0)
//   - Single unbroken sequence from f=76..690 (reel_t = 2.533s + gp_f/30, src_t = reel_t + 21.10s):
//       * 3.0s - 7.0s   (f=90..210) : Previous clear + Red 1x1 setup -> 3-bar tray spawns at 6.73s
//       * 7.0s - 12.0s  (f=210..360): "ONE... TWO... AND..."
//            - Bar 1 (Purple 1x4, 8.70s) -> Row 5 Clear ("COOL MOVE!", SCORE 480->560, Combo x2)
//            - Bar 2 (Cyan 1x2, 11.10s) -> Row 1 Clear ("COMBO x3! ON FIRE", SCORE 560->720)
//       * 12.0s - 18.0s (f=360..540): "PERFECT COMBINATION!"
//            - Bar 3 (Purple 1x3, 12.27s) -> Row 2 Clear ("COMBO x4! ON FIRE", SCORE 720->960)
//            - Follow-up Red T + Cyan 1x2 (15.90s) -> Row Clear #4 ("COOL MOVE!", SCORE 960->1,040)
//       * 18.0s - 23.0s (f=540..690): Branded ending over live SCORE 1,040 board ("THAT FEELING NEVER GETS OLD.")
// Total Duration: 23.0s (690 frames @ 30fps), 1080x1920 (9:16)
// =============================================================================

export const BPB_DAY07_CONFIG = {
  totalFrames: 690, // 23.0 seconds
  fps: 30,
  width: 1080,
  height: 1920,
};

// Scene frame boundaries (30fps)
const S1_START = 0;        // 0.00s — Immediate Hook ("WHEN EVERYTHING FINALLY FITS...")
const S1_SAT_END = 32;     // 1.07s — Crossfade handoff to splash reveal
const S1_END = 90;         // 3.00s
const S2_START = 90;       // 3.00s — Build Anticipation ("JUST WAIT FOR THE RIGHT COMBINATION...")
const S2_END = 210;        // 7.00s
const S3_START = 210;      // 7.00s — Perfect Setup ("ONE... TWO... AND...")
const S3_END = 360;        // 12.00s
const S4_START = 360;      // 12.00s — Satisfying Payoff ("PERFECT COMBINATION!")
const S4_END = 540;        // 18.00s
const S5_START = 540;      // 18.00s — Branded Ending ("THAT FEELING NEVER GETS OLD." / "PLAY BLOCK PUZZLE BURST")
const S5_END = 690;        // 23.00s

// Safe-zone calibrated gameplay viewport (720x1600 native aspect ratio inside IG/FB/YT safe center)
const VIEWPORT = {
  left: 170,
  top: 235,
  width: 640,
  height: 1422,
};

export const BpbGrowthDay07ReelContent: React.FC = () => {
  const frame = useCurrentFrame();

  const genSatSrc = staticFile("bpb_day07/day07_gen_satisfaction.mp4");
  const genSplashSrc = staticFile("bpb_day07/day07_gen_splash.mp4");
  const gameplaySrc = staticFile("bpb_day07/gameplay_day07_cfr30.mp4");

  const glowDriftX = Math.sin(frame * 0.04) * 28;
  const glowDriftY = Math.cos(frame * 0.03) * 22;

  // Scene 1 portal zoom into phone splash display (measured center: x=646, y=1196)
  const portalZoom =
    frame >= S1_SAT_END && frame < S1_END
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

  // Quick 4-frame blend from satisfaction clip into splash clip
  const satFade = interpolate(frame, [28, 33], [1.0, 0.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Subtle motion & payoff emphasis on gameplay viewport (never clips or obscures tray/board)
  let boardScale = 1.0;
  if (frame >= S2_START && frame < S2_END) {
    boardScale = interpolate(frame, [S2_START, S2_END], [1.0, 1.018], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame >= S3_START && frame < S3_END) {
    boardScale = interpolate(frame, [S3_START, S3_END], [1.018, 1.03], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  } else if (frame >= S4_START && frame < S4_END) {
    boardScale = interpolate(frame, [S4_START, 375, 420, S4_END], [1.03, 1.044, 1.016, 1.0], {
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
          AUDIO LAYER — 5-Phase Ascending Score + Frame-Synced Game SFX
      ===================================================================== */}
      <Audio
        src={staticFile("bpb_day07/bgm_growth_day07_perfectcombo.wav")}
        volume={(f) =>
          interpolate(
            f,
            [0, 10, S4_START - 6, S4_START + 6, S5_START, S5_END - 14, S5_END],
            [0.48, 0.54, 0.54, 0.44, 0.50, 0.50, 0.14],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
          )
        }
      />

      {/* UI & Rhythm Cues */}
      <Sequence from={2} durationInFrames={15} name="SFX: Hook Pop">
        <Audio src={staticFile("bpb_day07/sfx_ui_pop.wav")} volume={0.54} />
      </Sequence>
      <Sequence from={33} durationInFrames={15} name="SFX: Phone Reveal Pop">
        <Audio src={staticFile("bpb_day07/sfx_ui_pop.wav")} volume={0.54} />
      </Sequence>
      <Sequence from={92} durationInFrames={15} name="SFX: Anticipation Pill">
        <Audio src={staticFile("bpb_day07/sfx_ui_pop.wav")} volume={0.50} />
      </Sequence>
      <Sequence from={202} durationInFrames={15} name="SFX: 3-Bar Tray Spawn">
        <Audio src={staticFile("bpb_day07/sfx_ui_pop.wav")} volume={0.56} />
      </Sequence>
      <Sequence from={213} durationInFrames={15} name="SFX: Setup Cue">
        <Audio src={staticFile("bpb_day07/sfx_ui_pop.wav")} volume={0.50} />
      </Sequence>

      {/* Scene 2 Clear + Red 1x1 Setup */}
      <Sequence from={114} durationInFrames={30} name="SFX: S2 Early Row Clear">
        <Audio src={staticFile("bpb_day07/sfx_line_clear.wav")} volume={0.85} />
      </Sequence>
      <Sequence from={193} durationInFrames={18} name="SFX: S2 Red 1x1 Place">
        <Audio src={staticFile("bpb_day07/sfx_block_place.wav")} volume={0.88} />
      </Sequence>

      {/* Scene 3: "ONE... TWO... AND..." Combination Chain */}
      <Sequence from={233} durationInFrames={14} name="SFX: Pickup Bar 1 (Purple 1x4)">
        <Audio src={staticFile("bpb_day07/sfx_ui_pop.wav")} volume={0.50} />
      </Sequence>
      <Sequence from={259} durationInFrames={18} name="SFX: Place Bar 1">
        <Audio src={staticFile("bpb_day07/sfx_block_place.wav")} volume={0.98} />
      </Sequence>
      <Sequence from={261} durationInFrames={30} name="SFX: Row 5 Clear #1">
        <Audio src={staticFile("bpb_day07/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={265} durationInFrames={30} name="SFX: Combo x2 Cool Move">
        <Audio src={staticFile("bpb_day07/sfx_combo_burst.wav")} volume={0.88} />
      </Sequence>

      <Sequence from={304} durationInFrames={14} name="SFX: Pickup Bar 2 (Cyan 1x2)">
        <Audio src={staticFile("bpb_day07/sfx_ui_pop.wav")} volume={0.52} />
      </Sequence>
      <Sequence from={331} durationInFrames={18} name="SFX: Place Bar 2">
        <Audio src={staticFile("bpb_day07/sfx_block_place.wav")} volume={0.98} />
      </Sequence>
      <Sequence from={333} durationInFrames={30} name="SFX: Row 1 Clear #2">
        <Audio src={staticFile("bpb_day07/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={337} durationInFrames={30} name="SFX: Combo x3 On Fire">
        <Audio src={staticFile("bpb_day07/sfx_combo_burst.wav")} volume={0.95} />
      </Sequence>

      <Sequence from={346} durationInFrames={14} name="SFX: Pickup Bar 3 (Purple 1x3)">
        <Audio src={staticFile("bpb_day07/sfx_ui_pop.wav")} volume={0.56} />
      </Sequence>

      {/* Scene 4: "PERFECT COMBINATION!" Payoff Climax (12.0s - 18.0s) */}
      <Sequence from={363} durationInFrames={15} name="SFX: Payoff Banner">
        <Audio src={staticFile("bpb_day07/sfx_ui_pop.wav")} volume={0.56} />
      </Sequence>
      <Sequence from={366} durationInFrames={18} name="SFX: Place Bar 3 (Purple 1x3)">
        <Audio src={staticFile("bpb_day07/sfx_block_place.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={368} durationInFrames={30} name="SFX: Row 2 Clear #3">
        <Audio src={staticFile("bpb_day07/sfx_line_clear.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={371} durationInFrames={30} name="SFX: Combo x4 On Fire Climax">
        <Audio src={staticFile("bpb_day07/sfx_combo_burst.wav")} volume={1.0} />
      </Sequence>
      <Sequence from={445} durationInFrames={18} name="SFX: Place Red T">
        <Audio src={staticFile("bpb_day07/sfx_block_place.wav")} volume={0.90} />
      </Sequence>
      <Sequence from={475} durationInFrames={18} name="SFX: Place Cyan 1x2">
        <Audio src={staticFile("bpb_day07/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={477} durationInFrames={30} name="SFX: Row Clear #4 (Score 1,040)">
        <Audio src={staticFile("bpb_day07/sfx_line_clear.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={481} durationInFrames={30} name="SFX: Cool Move #4">
        <Audio src={staticFile("bpb_day07/sfx_combo_burst.wav")} volume={0.90} />
      </Sequence>

      {/* Scene 5 Branded Ending */}
      <Sequence from={544} durationInFrames={15} name="SFX: CTA Card Pop">
        <Audio src={staticFile("bpb_day07/sfx_ui_pop.wav")} volume={0.58} />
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
          <Sequence from={76} durationInFrames={S5_END - 76} name="Raw Gameplay Continuous Combination">
            <OffthreadVideo
              src={gameplaySrc}
              startFrom={0}
              muted
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>
        </div>
      )}

      {/* Subtle Android OS status bar & edge-handle mask during gameplay (f=90..540) */}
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
          {/* Clip 1B (1.07s - 3.00s): Smiling protagonist reveals official Block Puzzle Burst splash */}
          <Sequence from={S1_SAT_END} durationInFrames={S1_END - S1_SAT_END} name="Generated Clip 1B: Splash Portal">
            <OffthreadVideo
              src={genSplashSrc}
              startFrom={0}
              muted
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>

          {/* Clip 1A (0.00s - 1.10s): Relaxed satisfied reaction at desk with smooth fade */}
          {frame <= S1_SAT_END + 2 && (
            <div style={{ position: "absolute", inset: 0, opacity: satFade }}>
              <OffthreadVideo
                src={genSatSrc}
                startFrom={0}
                muted
                style={{ width: "100%", height: "100%", objectFit: "cover" }}
              />
            </div>
          )}

          {/* Subtle golden aura pulse on phone splash icon */}
          {frame >= S1_SAT_END && frame < 72 && (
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
                transform: `scale(${interpolate(frame, [32, 52, 72], [0.9, 1.15, 1.0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })})`,
                opacity: interpolate(frame, [32, 48, 72], [0.2, 0.72, 0.0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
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

      {/* Scene 1 (0-3s): "WHEN EVERYTHING FINALLY FITS..." */}
      {frame < 74 && (
        <TopSafePill
          text="WHEN EVERYTHING FINALLY FITS..."
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(12, 22, 54, 0.94), rgba(44, 18, 76, 0.94))"
          duration={74}
          fontSize={36}
        />
      )}

      {/* Scene 2 (3-7s): "JUST WAIT FOR THE RIGHT COMBINATION..." */}
      <Sequence from={S2_START} durationInFrames={S2_END - S2_START} name="Overlay: Scene 2 Anticipation">
        <TopSafePill
          text="JUST WAIT FOR THE RIGHT COMBINATION..."
          accent="#FFB020"
          bg="linear-gradient(135deg, rgba(16, 26, 58, 0.95), rgba(44, 22, 76, 0.95))"
          duration={S2_END - S2_START}
          fontSize={31}
        />
      </Sequence>

      {/* Scene 3 (7-12s): "ONE... TWO... AND..." + subtle tray glow pulse */}
      <Sequence from={S3_START} durationInFrames={S3_END - S3_START} name="Overlay: Scene 3 Sequence">
        <Scene3TrayGlow />
        <TopSafePill
          text="ONE... TWO... AND..."
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(18, 28, 66, 0.96), rgba(56, 22, 84, 0.96))"
          duration={S3_END - S3_START}
          fontSize={42}
        />
      </Sequence>

      {/* Scene 4 (12-18s): "PERFECT COMBINATION!" */}
      <Sequence from={S4_START} durationInFrames={S4_END - S4_START} name="Overlay: Scene 4 Payoff">
        <TopSafePill
          text="PERFECT COMBINATION!"
          accent="#38EF7D"
          bg="linear-gradient(135deg, rgba(10, 44, 42, 0.96), rgba(16, 62, 92, 0.96))"
          duration={S4_END - S4_START}
          fontSize={40}
        />
      </Sequence>

      {/* Scene 5 (18-23s): Official Branded CTA ("THAT FEELING NEVER GETS OLD." / "PLAY BLOCK PUZZLE BURST") */}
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
}> = ({ text, accent, bg, duration, fontSize = 36 }) => {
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
        left: 86,
        width: 818,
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
          padding: "14px 28px",
          boxShadow: "0 12px 30px rgba(0,0,0,0.65)",
          textAlign: "center",
          maxWidth: 800,
        }}
      >
        <span
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize,
            fontWeight: 900,
            color: THEME_COLORS.textPrimary,
            letterSpacing: 0.7,
          }}
        >
          {text}
        </span>
      </div>
    </div>
  );
};

const Scene3TrayGlow: React.FC = () => {
  const frame = useCurrentFrame();
  const op = interpolate(frame, [0, 12, 136, 148], [0, 0.85, 0.85, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const pulse = 0.55 + Math.sin(frame * 0.22) * 0.35;

  return (
    <div
      style={{
        position: "absolute",
        left: 204,
        top: 1384,
        width: 572,
        height: 214,
        borderRadius: 28,
        border: `3px solid rgba(255, 215, 0, ${op * pulse})`,
        boxShadow: `0 0 26px rgba(255, 215, 0, ${op * pulse * 0.45})`,
        pointerEvents: "none",
        zIndex: 35,
      }}
    />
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
      {/* Soft dark scrim keeping live SCORE 1,040 gameplay visible underneath */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background: `rgba(7, 15, 38, ${bgDim})`,
        }}
      />

      {/* Safe-zone centered CTA lockup (x=96..884, y=490..1290) */}
      <div
        style={{
          position: "absolute",
          top: 492,
          left: 96,
          width: 788,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          background: "linear-gradient(155deg, rgba(16, 30, 72, 0.96), rgba(38, 22, 74, 0.96))",
          border: `3px solid rgba(255, 215, 0, ${0.72 + ctaGlow * 0.35})`,
          borderRadius: 40,
          padding: "42px 34px",
          boxShadow: `0 24px 64px rgba(0,0,0,0.85), 0 0 36px rgba(255, 215, 0, ${ctaGlow * 0.45})`,
          transform: `scale(${interpolate(cardSpring, [0, 1], [0.88, 1]) * breatheScale})`,
          textAlign: "center",
          gap: 24,
        }}
      >
        <Img
          src={staticFile("bpb_day07/icon_block_game.png")}
          style={{
            width: 152,
            height: 152,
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
            lineHeight: 1.18,
          }}
        >
          THAT FEELING NEVER GETS OLD.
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
            src={staticFile("bpb_day07/pyapiras_games_icon.png")}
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

export const BpbGrowthDay07Reel: React.FC = () => (
  <Composition
    id="BpbGrowthDay07Reel"
    component={BpbGrowthDay07ReelContent}
    durationInFrames={BPB_DAY07_CONFIG.totalFrames}
    fps={BPB_DAY07_CONFIG.fps}
    width={BPB_DAY07_CONFIG.width}
    height={BPB_DAY07_CONFIG.height}
  />
);
