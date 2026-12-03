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
// BPB_GROWTH_DAY_10 — "Think You're Good at Block Puzzles?" (10-Day Milestone)
// Opening Generated Visuals (0.00s - 3.00s, zero watermarks via clean 945x1680 crop):
//   - bpb_day10/day10_gen_focus.mp4   (0.00s - 0.83s, f=0..25, 25 of 25 frames): Rear phone focus
//   - bpb_day10/day10_gen_splash.mp4  (0.83s - 3.00s, f=25..90, 65 of 66 frames): Official splash + portal zoom
// Authentic Raw Gameplay Footage (100% genuine unmodified recording_1.mp4 via CFR30 slice):
//   - Slice: recording_1.mp4 t = 64.53s -> 89.23s (741 frames @ 30fps, unused in Days 7-9)
//   - Unbroken 1.0x sequence from f=76..810 (reel_t = 2.533s + gp_f/30, src_t = 64.53s + gp_f/30):
//       * 3.0s - 7.0s   (f=90..210):  "LOOK CAREFULLY..." (dense board + move @ f=182)
//       * 7.0s - 12.0s  (f=210..360): "EVERY MOVE COUNTS." (tension setup on board)
//       * 12.0s - 19.0s (f=360..570): "CAN YOU HANDLE THE CHALLENGE?"
//            - f=379 (12.63s, src 74.63s): "GREAT MOVE! 2 LINES" (480 -> 640)
//            - f=443 (14.77s, src 76.76s): "COMBO x3! ON FIRE" (640 -> 800)
//            - f=549 (18.30s, src 80.30s): "COOL MOVE!" (800 -> 880)
//       * 19.0s - 23.0s (f=570..690): "CHALLENGE YOUR FRIEND!" + "WHO'S THE BETTER PLAYER?"
//            - f=598 (19.93s, src 81.93s): "COMBO x3! ON FIRE" (880 -> 1,040)
//       * 23.0s - 27.0s (f=690..810): Official Branded CTA ("READY FOR YOUR NEXT PUZZLE?" / "PLAY BLOCK PUZZLE BURST")
// Total Duration: 27.0s (810 frames @ 30fps), 1080x1920 (9:16)
// =============================================================================

export const BPB_DAY10_CONFIG = {
  totalFrames: 810, // 27.0 seconds
  fps: 30,
  width: 1080,
  height: 1920,
};

// Scene frame boundaries (30fps)
const S1_START = 0;          // 0.00s — Powerful Challenge Hook
const S1_SPLASH_START = 25;  // 0.83s — Official splash reveal
const S1_END = 90;           // 3.00s
const S2_START = 90;         // 3.00s — Show the Challenge ("LOOK CAREFULLY...")
const S2_END = 210;          // 7.00s
const S3_START = 210;        // 7.00s — Build Suspense ("EVERY MOVE COUNTS.")
const S3_END = 360;          // 12.00s
const S4_START = 360;        // 12.00s — Main Gameplay Moment ("CAN YOU HANDLE THE CHALLENGE?")
const S4_END = 570;          // 19.00s
const S5_START = 570;        // 19.00s — Audience Challenge ("CHALLENGE YOUR FRIEND!" / "WHO'S THE BETTER PLAYER?")
const S5_END = 690;          // 23.00s
const S6_START = 690;        // 23.00s — Branded Finish ("READY FOR YOUR NEXT PUZZLE?" / "PLAY BLOCK PUZZLE BURST")
const S6_END = 810;          // 27.00s

// Safe-zone calibrated gameplay viewport (720x1600 native aspect ratio inside IG/FB/YT safe center)
const VIEWPORT = {
  left: 170,
  top: 235,
  width: 640,
  height: 1422,
};

export const BpbGrowthDay10ReelContent: React.FC = () => {
  const frame = useCurrentFrame();

  const genFocusSrc = staticFile("bpb_day10/day10_gen_focus.mp4");
  const genSplashSrc = staticFile("bpb_day10/day10_gen_splash.mp4");
  const gameplaySrc = staticFile("bpb_day10/gameplay_day10_cfr30.mp4");

  const glowDriftX = Math.sin(frame * 0.04) * 28;
  const glowDriftY = Math.cos(frame * 0.03) * 22;

  // Focus -> Splash clean crossfade at f=23..26
  const focusOpacity = interpolate(frame, [22, 25], [1.0, 0.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Portal zoom into phone center (x=646, y=1196) over f=66..90
  const portalZoom =
    frame >= S1_SPLASH_START && frame < S1_END
      ? interpolate(frame, [66, S1_END], [1.0, 2.45], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 1.0;

  // Cross-dissolve into authentic gameplay over f=76..90
  const portalOpacity =
    frame < 76
      ? 1.0
      : interpolate(frame, [76, S1_END], [1.0, 0.0], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });

  // Subtle controlled gameplay pulse across active challenge scenes + continuous motion on CTA
  let boardScale = 1.0;
  if (frame >= S2_START && frame < S6_START) {
    boardScale = 1.0 + Math.sin((frame - S2_START) * 0.018) * 0.012 + 0.012;
  } else if (frame >= S6_START) {
    boardScale = interpolate(frame, [S6_START, S6_END], [1.0, 1.032], {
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
            "radial-gradient(circle, rgba(46,110,235,0.22) 0%, rgba(123,47,190,0.14) 45%, transparent 72%)",
          pointerEvents: "none",
        }}
      />

      {/* =====================================================================
          AUDIO LAYER — 126 BPM Energetic Milestone Groove + Frame-Synced SFX
      ===================================================================== */}
      <Audio
        src={staticFile("bpb_day10/bgm_growth_day10_milestone.wav")}
        volume={(f) =>
          interpolate(
            f,
            [0, 10, S4_START - 6, S4_START + 6, S6_START, S6_END - 14, S6_END],
            [0.50, 0.56, 0.54, 0.46, 0.52, 0.52, 0.14],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
          )
        }
      />

      {/* UI & Scene Cues */}
      <Sequence from={2} durationInFrames={15} name="SFX: Opening Hook Pop">
        <Audio src={staticFile("bpb_day10/sfx_ui_pop.wav")} volume={0.54} />
      </Sequence>
      <Sequence from={27} durationInFrames={15} name="SFX: PROVE IT Cue">
        <Audio src={staticFile("bpb_day10/sfx_ui_pop.wav")} volume={0.58} />
      </Sequence>
      <Sequence from={92} durationInFrames={15} name="SFX: Look Carefully Cue">
        <Audio src={staticFile("bpb_day10/sfx_ui_pop.wav")} volume={0.52} />
      </Sequence>
      <Sequence from={212} durationInFrames={15} name="SFX: Every Move Counts Cue">
        <Audio src={staticFile("bpb_day10/sfx_ui_pop.wav")} volume={0.52} />
      </Sequence>
      <Sequence from={362} durationInFrames={15} name="SFX: Challenge Drop Cue">
        <Audio src={staticFile("bpb_day10/sfx_ui_pop.wav")} volume={0.54} />
      </Sequence>

      {/* Genuine Raw Gameplay SFX aligned to probed board events */}
      <Sequence from={182} durationInFrames={18} name="SFX: Scene 2 Setup Place">
        <Audio src={staticFile("bpb_day10/sfx_block_place.wav")} volume={0.90} />
      </Sequence>

      {/* Clear #1: Double-Line Clear "GREAT MOVE! 2 LINES" (480 -> 640 @ f=379) */}
      <Sequence from={376} durationInFrames={18} name="SFX: Place Double Clear">
        <Audio src={staticFile("bpb_day10/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={379} durationInFrames={30} name="SFX: Double Line Clear (640)">
        <Audio src={staticFile("bpb_day10/sfx_line_clear.wav")} volume={0.98} />
      </Sequence>
      <Sequence from={383} durationInFrames={30} name="SFX: Double Clear Burst">
        <Audio src={staticFile("bpb_day10/sfx_combo_burst.wav")} volume={0.92} />
      </Sequence>

      {/* Clear #2: Combo x3 "COMBO x3! ON FIRE" (640 -> 800 @ f=443) */}
      <Sequence from={440} durationInFrames={18} name="SFX: Place Combo x3">
        <Audio src={staticFile("bpb_day10/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={443} durationInFrames={30} name="SFX: Row Clear Combo (800)">
        <Audio src={staticFile("bpb_day10/sfx_line_clear.wav")} volume={0.98} />
      </Sequence>
      <Sequence from={447} durationInFrames={30} name="SFX: Combo x3 On Fire">
        <Audio src={staticFile("bpb_day10/sfx_combo_burst.wav")} volume={0.94} />
      </Sequence>

      {/* Setup Placement @ f=508 */}
      <Sequence from={508} durationInFrames={18} name="SFX: Setup Block Place">
        <Audio src={staticFile("bpb_day10/sfx_block_place.wav")} volume={0.92} />
      </Sequence>

      {/* Clear #3: "COOL MOVE!" (800 -> 880 @ f=549) */}
      <Sequence from={546} durationInFrames={18} name="SFX: Place Cool Move">
        <Audio src={staticFile("bpb_day10/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={549} durationInFrames={30} name="SFX: Row Clear (880)">
        <Audio src={staticFile("bpb_day10/sfx_line_clear.wav")} volume={0.96} />
      </Sequence>
      <Sequence from={553} durationInFrames={30} name="SFX: Cool Move Burst">
        <Audio src={staticFile("bpb_day10/sfx_combo_burst.wav")} volume={0.90} />
      </Sequence>

      {/* Scene 5 Challenge Prompt + Combo Clear #4 (880 -> 1,040 @ f=598) */}
      <Sequence from={572} durationInFrames={15} name="SFX: Friend Challenge Cue">
        <Audio src={staticFile("bpb_day10/sfx_ui_pop.wav")} volume={0.56} />
      </Sequence>
      <Sequence from={578} durationInFrames={18} name="SFX: Scene 5 Setup Place">
        <Audio src={staticFile("bpb_day10/sfx_block_place.wav")} volume={0.90} />
      </Sequence>
      <Sequence from={595} durationInFrames={18} name="SFX: Place Combo #4">
        <Audio src={staticFile("bpb_day10/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={598} durationInFrames={30} name="SFX: Combo Clear (1,040)">
        <Audio src={staticFile("bpb_day10/sfx_line_clear.wav")} volume={0.96} />
      </Sequence>
      <Sequence from={602} durationInFrames={30} name="SFX: Combo #4 Burst">
        <Audio src={staticFile("bpb_day10/sfx_combo_burst.wav")} volume={0.92} />
      </Sequence>
      <Sequence from={660} durationInFrames={18} name="SFX: Pre-CTA Place">
        <Audio src={staticFile("bpb_day10/sfx_block_place.wav")} volume={0.86} />
      </Sequence>

      {/* Scene 6 Branded CTA Cue */}
      <Sequence from={693} durationInFrames={15} name="SFX: Branded CTA Pop">
        <Audio src={staticFile("bpb_day10/sfx_ui_pop.wav")} volume={0.56} />
      </Sequence>

      {/* =====================================================================
          AUTHENTIC RAW GAMEPLAY LAYER (Unbroken 1.0x cascade f=76..810)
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
          <Sequence from={76} durationInFrames={S6_END - 76} name="Raw Gameplay Challenge Cascade">
            <OffthreadVideo
              src={gameplaySrc}
              startFrom={0}
              muted
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>
        </div>
      )}

      {/* Subtle Android OS status bar mask & edge-handle mask during gameplay (f=90..690) */}
      {frame >= S1_END && frame < S6_START && (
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
          GENERATED OPENING HOOK + OFFICIAL SPLASH PORTAL (0.00s - 3.00s)
      ===================================================================== */}
      {frame < S1_END && (
        <AbsoluteFill
          style={{
            opacity: portalOpacity,
            transform: `scale(${portalZoom})`,
            transformOrigin: "646px 1196px",
            zIndex: 27,
            overflow: "hidden",
          }}
        >
          <Sequence from={S1_SPLASH_START} durationInFrames={S1_END - S1_SPLASH_START} name="Scene 1B: Official Splash">
            <OffthreadVideo
              src={genSplashSrc}
              startFrom={0}
              muted
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>

          {frame < S1_SPLASH_START && (
            <Sequence from={S1_START} durationInFrames={S1_SPLASH_START} name="Scene 1A: Phone Pickup">
              <AbsoluteFill style={{ opacity: focusOpacity }}>
                <OffthreadVideo
                  src={genFocusSrc}
                  startFrom={0}
                  muted
                  style={{ width: "100%", height: "100%", objectFit: "cover" }}
                />
              </AbsoluteFill>
            </Sequence>
          )}

          {/* Golden aura pulse on splash phone screen */}
          {frame >= S1_SPLASH_START && frame < 76 && (
            <div
              style={{
                position: "absolute",
                left: 646 - 115,
                top: 1196 - 115,
                width: 230,
                height: 230,
                borderRadius: "50%",
                background:
                  "radial-gradient(circle, rgba(255,215,0,0.44) 0%, rgba(123,47,190,0.24) 52%, transparent 72%)",
                transform: `scale(${interpolate(frame, [25, 50, 76], [0.9, 1.18, 1.0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })})`,
                opacity: interpolate(frame, [25, 42, 76], [0.25, 0.78, 0.0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
                pointerEvents: "none",
              }}
            />
          )}

          <div
            style={{
              position: "absolute",
              inset: 0,
              background:
                "linear-gradient(180deg, rgba(6,10,24,0.82) 0%, rgba(6,10,24,0.24) 36%, rgba(6,10,24,0) 62%)",
              pointerEvents: "none",
            }}
          />
        </AbsoluteFill>
      )}

      {/* =====================================================================
          SAFE-ZONE CALIBRATED ENGLISH-ONLY TYPOGRAPHY & BRANDING
      ===================================================================== */}

      {/* Scene 1 (0-3s): "THINK YOU'RE GOOD AT BLOCK PUZZLES?" + "PROVE IT!" */}
      <Sequence from={S1_START} durationInFrames={S1_END - S1_START} name="Overlay: Scene 1 Hook Question">
        <TopSafePill
          text="THINK YOU'RE GOOD AT BLOCK PUZZLES?"
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(12, 22, 54, 0.95), rgba(48, 18, 86, 0.95))"
          duration={S1_END - S1_START}
          fontSize={32}
          top={234}
        />
      </Sequence>
      <Sequence from={26} durationInFrames={46} name="Overlay: Scene 1 PROVE IT">
        <ProveItBadge duration={46} />
      </Sequence>

      {/* Scene 2 (3-7s): "LOOK CAREFULLY..." */}
      <Sequence from={S2_START} durationInFrames={S2_END - S2_START} name="Overlay: Scene 2 Look Carefully">
        <TopSafePill
          text="LOOK CAREFULLY..."
          accent="#00E5FF"
          bg="linear-gradient(135deg, rgba(10, 28, 58, 0.96), rgba(18, 52, 84, 0.96))"
          duration={S2_END - S2_START}
          fontSize={36}
          top={222}
          padding="10px 28px"
        />
      </Sequence>

      {/* Scene 3 (7-12s): "EVERY MOVE COUNTS." */}
      <Sequence from={S3_START} durationInFrames={S3_END - S3_START} name="Overlay: Scene 3 Every Move">
        <TopSafePill
          text="EVERY MOVE COUNTS."
          accent="#FF9F1C"
          bg="linear-gradient(135deg, rgba(28, 18, 58, 0.96), rgba(56, 22, 74, 0.96))"
          duration={S3_END - S3_START}
          fontSize={36}
          top={222}
          padding="10px 28px"
        />
      </Sequence>

      {/* Scene 4 (12-19s): "CAN YOU HANDLE THE CHALLENGE?" */}
      <Sequence from={S4_START} durationInFrames={S4_END - S4_START} name="Overlay: Scene 4 Main Challenge">
        <TopSafePill
          text="CAN YOU HANDLE THE CHALLENGE?"
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(16, 28, 66, 0.96), rgba(52, 20, 88, 0.96))"
          duration={S4_END - S4_START}
          fontSize={32}
          top={222}
          padding="10px 26px"
        />
      </Sequence>

      {/* Scene 5 (19-23s): "CHALLENGE YOUR FRIEND!" + "WHO'S THE BETTER PLAYER?" */}
      <Sequence from={S5_START} durationInFrames={S5_END - S5_START} name="Overlay: Scene 5 Top Friend Challenge">
        <TopSafePill
          text="CHALLENGE YOUR FRIEND!"
          accent="#38EF7D"
          bg="linear-gradient(135deg, rgba(10, 44, 42, 0.96), rgba(16, 62, 92, 0.96))"
          duration={S5_END - S5_START}
          fontSize={35}
          top={222}
          padding="10px 28px"
        />
      </Sequence>
      <Sequence from={S5_START} durationInFrames={S5_END - S5_START} name="Overlay: Scene 5 Lower Challenge">
        <LowerGapChallengeCard text="WHO'S THE BETTER PLAYER?" duration={S5_END - S5_START} />
      </Sequence>

      {/* Scene 6 (23-27s): Official Branded Finish */}
      <Sequence from={S6_START} durationInFrames={S6_END - S6_START} name="Overlay: Scene 6 Branded CTA">
        <Scene6BrandedCtaCard />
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
  top?: number;
  padding?: string;
}> = ({ text, accent, bg, duration, fontSize = 34, top = 230, padding = "14px 28px" }) => {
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
        top,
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
          borderRadius: 42,
          padding,
          boxShadow: "0 12px 30px rgba(0,0,0,0.65)",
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
            letterSpacing: 0.7,
          }}
        >
          {text}
        </span>
      </div>
    </div>
  );
};

const ProveItBadge: React.FC<{ duration: number }> = ({ duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: SPRING_PRESETS.pop });
  const exit = interpolate(frame, [duration - 8, duration - 1], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        top: 342,
        left: 82,
        width: 826,
        display: "flex",
        justifyContent: "center",
        zIndex: 46,
        opacity: exit,
        transform: `scale(${interpolate(pop, [0, 1], [0.75, 1])})`,
        pointerEvents: "none",
      }}
    >
      <div
        style={{
          background: "linear-gradient(135deg, #FFD700, #FF9F1C)",
          border: "3px solid #FFFFFF",
          borderRadius: 40,
          padding: "12px 38px",
          boxShadow: "0 14px 36px rgba(255, 190, 0, 0.45), 0 8px 20px rgba(0,0,0,0.6)",
          textAlign: "center",
        }}
      >
        <span
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 40,
            fontWeight: 900,
            color: "#091532",
            letterSpacing: 1.2,
          }}
        >
          PROVE IT!
        </span>
      </div>
    </div>
  );
};

const LowerGapChallengeCard: React.FC<{ text: string; duration: number }> = ({ text, duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: SPRING_PRESETS.snappy });
  const exit = interpolate(frame, [duration - 10, duration - 1], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const pulse = 1.0 + Math.sin(frame * 0.14) * 0.02;

  return (
    <div
      style={{
        position: "absolute",
        top: 1118,
        left: 90,
        width: 800,
        display: "flex",
        justifyContent: "center",
        zIndex: 46,
        opacity: exit,
        transform: `scale(${interpolate(pop, [0, 1], [0.88, 1]) * pulse})`,
        pointerEvents: "none",
      }}
    >
      <div
        style={{
          background: "linear-gradient(135deg, rgba(14, 24, 58, 0.96), rgba(52, 20, 86, 0.96))",
          border: "3px solid #FFD700",
          borderRadius: 34,
          padding: "14px 34px",
          boxShadow: "0 12px 34px rgba(0,0,0,0.75), 0 0 22px rgba(255,215,0,0.32)",
          textAlign: "center",
        }}
      >
        <span
          style={{
            fontFamily: THEME_FONTS.headings,
            fontSize: 36,
            fontWeight: 900,
            color: "#FFD700",
            letterSpacing: 0.8,
          }}
        >
          {text}
        </span>
      </div>
    </div>
  );
};

const Scene6BrandedCtaCard: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const bgDim = interpolate(frame, [0, 14, 120], [0.0, 0.70, 0.76], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const cardSpring = spring({ frame, fps, config: SPRING_PRESETS.snappy });
  const breatheScale = interpolate(frame, [0, 60, 120], [1.0, 1.026, 1.004], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const ctaGlow = 0.35 + Math.sin(frame * 0.16) * 0.25;
  const ctaBtnScale = 1.0 + Math.sin(frame * 0.16) * 0.025;

  return (
    <AbsoluteFill style={{ pointerEvents: "none", zIndex: 50 }}>
      {/* Soft dark scrim keeping live gameplay cascade visible underneath */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background: `rgba(7, 15, 38, ${bgDim})`,
        }}
      />

      {/* Safe-zone centered CTA lockup */}
      <div
        style={{
          position: "absolute",
          top: 488,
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
          src={staticFile("bpb_day10/icon_block_game.png")}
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
            fontSize: 42,
            fontWeight: 900,
            color: "#FFD700",
            letterSpacing: 0.9,
            lineHeight: 1.18,
          }}
        >
          READY FOR YOUR NEXT PUZZLE?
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
            src={staticFile("bpb_day10/pyapiras_games_icon.png")}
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

export const BpbGrowthDay10Reel: React.FC = () => (
  <Composition
    id="BpbGrowthDay10Reel"
    component={BpbGrowthDay10ReelContent}
    durationInFrames={BPB_DAY10_CONFIG.totalFrames}
    fps={BPB_DAY10_CONFIG.fps}
    width={BPB_DAY10_CONFIG.width}
    height={BPB_DAY10_CONFIG.height}
  />
);
