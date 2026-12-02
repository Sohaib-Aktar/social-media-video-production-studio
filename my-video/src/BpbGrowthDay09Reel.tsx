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
// BPB_GROWTH_DAY_09 — "POV: You Found Your New Favourite Break"
// Single-Character Lifestyle Continuity (Same protagonist across 0.00s - 10.87s):
//   - bpb_day09/day09_gen_office.mp4  (0.00s - 3.00s, f=0..90, 95 of 96 frames): Office wrap-up breather
//   - bpb_day09/day09_gen_commute.mp4 (3.00s - 7.00s, f=90..210, 120 of 122 frames): Quiet evening commute
//   - bpb_day09/day09_gen_phone.mp4   (7.00s - 8.20s, f=210..246, 36 of 36 frames): Phone pickup focus
//   - bpb_day09/day09_gen_splash.mp4  (8.20s - 10.87s, f=246..326, 80 of 80 frames): Official splash + zoom portal
// Authentic Raw Gameplay Footage (100% genuine unmodified recording_1.mp4 via CFR30 slice):
//   - Slice: recording_1.mp4 t = 83.33s -> 96.33s (391 frames @ 30fps, unused in Days 1-8)
//   - Unbroken 1.0x sequence from f=316..690 (reel_t = 10.533s + gp_f/30, src_t = reel_t + 72.80s):
//       * 11.0s - 18.0s (f=330..540): "PLAY. PLACE. RELAX."
//            - Fresh tray at 11.03s -> Purple 1x4 clear #1 at 13.60s ("COOL MOVE!", 1,040 -> 1,120)
//            - Green Z + Red 1x1 clear #2 at 17.97s ("COOL MOVE!", 1,120 -> 1,200)
//       * 18.0s - 23.0s (f=540..690): Live SCORE 1,200 board behind branded CTA ("MAKE EVERY BREAK A LITTLE MORE FUN.")
// Total Duration: 23.0s (690 frames @ 30fps), 1080x1920 (9:16)
// =============================================================================

export const BPB_DAY09_CONFIG = {
  totalFrames: 690, // 23.0 seconds
  fps: 30,
  width: 1080,
  height: 1920,
};

// Scene frame boundaries (30fps)
const S1_START = 0;         // 0.00s — Opening Hook ("POV: YOU JUST FOUND YOUR NEW FAVOURITE BREAK.")
const S1_END = 90;          // 3.00s
const S2_START = 90;        // 3.00s — Everyday Life Moment ("FINALLY... A MOMENT FOR YOURSELF.")
const S2_END = 210;         // 7.00s
const S3_START = 210;       // 7.00s — Discover the Game ("JUST ONE QUICK PUZZLE...")
const S3_SPLASH_START = 246;// 8.20s — Phone turns to show official Block Puzzle Burst splash
const S3_SPLASH_END = 326;  // 10.87s — Cross-dissolve complete before 11.00s
const S3_END = 330;         // 11.00s
const S4_START = 330;       // 11.00s — Enjoy the Puzzle Break ("PLAY. PLACE. RELAX.")
const S4_END = 540;         // 18.00s
const S5_START = 540;       // 18.00s — Brand & CTA ("MAKE EVERY BREAK A LITTLE MORE FUN." / "PLAY BLOCK PUZZLE BURST")
const S5_END = 690;         // 23.00s

// Safe-zone calibrated gameplay viewport (720x1600 native aspect ratio inside IG/FB/YT safe center)
const VIEWPORT = {
  left: 170,
  top: 235,
  width: 640,
  height: 1422,
};

export const BpbGrowthDay09ReelContent: React.FC = () => {
  const frame = useCurrentFrame();

  const genOfficeSrc = staticFile("bpb_day09/day09_gen_office.mp4");
  const genCommuteSrc = staticFile("bpb_day09/day09_gen_commute.mp4");
  const genPhoneSrc = staticFile("bpb_day09/day09_gen_phone.mp4");
  const genSplashSrc = staticFile("bpb_day09/day09_gen_splash.mp4");
  const gameplaySrc = staticFile("bpb_day09/gameplay_day09_cfr30.mp4");

  const glowDriftX = Math.sin(frame * 0.04) * 28;
  const glowDriftY = Math.cos(frame * 0.03) * 22;

  // Office -> Commute 5-frame crossfade (f=90..95)
  const officeOpacity = interpolate(frame, [90, 95], [1.0, 0.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Phone focus -> Splash 4-frame blend (f=246..250)
  const phoneFade = interpolate(frame, [242, 246], [1.0, 0.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Portal zoom into phone display center (x=646, y=1196) over f=302..326
  const portalZoom =
    frame >= S3_SPLASH_START && frame < S3_SPLASH_END
      ? interpolate(frame, [302, S3_SPLASH_END], [1.0, 2.45], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 1.0;

  // Cross-dissolve from splash zoom into real gameplay over f=314..326
  const portalOpacity =
    frame < 314
      ? 1.0
      : interpolate(frame, [314, S3_SPLASH_END], [1.0, 0.0], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });

  // Gentle breathing scale on Scenes 4-5 gameplay
  let boardScale = 1.0;
  if (frame >= S4_START && frame < S5_START) {
    boardScale = interpolate(frame, [S4_START, 435, S5_START], [1.0, 1.022, 1.0], {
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
          AUDIO LAYER — Warm Lifestyle Groove + Playful Puzzle Break SFX
      ===================================================================== */}
      <Audio
        src={staticFile("bpb_day09/bgm_growth_day09_favbreak.wav")}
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
      <Sequence from={2} durationInFrames={15} name="SFX: Opening Hook Pop">
        <Audio src={staticFile("bpb_day09/sfx_ui_pop.wav")} volume={0.50} />
      </Sequence>
      <Sequence from={92} durationInFrames={15} name="SFX: Personal Break Cue">
        <Audio src={staticFile("bpb_day09/sfx_ui_pop.wav")} volume={0.48} />
      </Sequence>
      <Sequence from={213} durationInFrames={15} name="SFX: Phone Pickup Cue">
        <Audio src={staticFile("bpb_day09/sfx_ui_pop.wav")} volume={0.50} />
      </Sequence>
      <Sequence from={248} durationInFrames={15} name="SFX: Splash Reveal Cue">
        <Audio src={staticFile("bpb_day09/sfx_ui_pop.wav")} volume={0.54} />
      </Sequence>
      <Sequence from={331} durationInFrames={15} name="SFX: Tray Spawn Cue">
        <Audio src={staticFile("bpb_day09/sfx_ui_pop.wav")} volume={0.54} />
      </Sequence>

      {/* Scene 4 Genuine Puzzle Moves (11.0s - 18.0s) */}
      <Sequence from={405} durationInFrames={18} name="SFX: Place Purple 1x4">
        <Audio src={staticFile("bpb_day09/sfx_block_place.wav")} volume={0.94} />
      </Sequence>
      <Sequence from={408} durationInFrames={30} name="SFX: Row Clear #1 (1,120)">
        <Audio src={staticFile("bpb_day09/sfx_line_clear.wav")} volume={0.96} />
      </Sequence>
      <Sequence from={412} durationInFrames={30} name="SFX: Cool Move #1">
        <Audio src={staticFile("bpb_day09/sfx_combo_burst.wav")} volume={0.90} />
      </Sequence>
      <Sequence from={472} durationInFrames={18} name="SFX: Place Green Z">
        <Audio src={staticFile("bpb_day09/sfx_block_place.wav")} volume={0.92} />
      </Sequence>
      <Sequence from={536} durationInFrames={18} name="SFX: Place Red 1x1">
        <Audio src={staticFile("bpb_day09/sfx_block_place.wav")} volume={0.95} />
      </Sequence>
      <Sequence from={539} durationInFrames={30} name="SFX: Row Clear #2 (1,200)">
        <Audio src={staticFile("bpb_day09/sfx_line_clear.wav")} volume={0.96} />
      </Sequence>
      <Sequence from={542} durationInFrames={30} name="SFX: Cool Move #2">
        <Audio src={staticFile("bpb_day09/sfx_combo_burst.wav")} volume={0.90} />
      </Sequence>

      {/* Scene 5 Brand CTA Cue */}
      <Sequence from={544} durationInFrames={15} name="SFX: CTA Card Pop">
        <Audio src={staticFile("bpb_day09/sfx_ui_pop.wav")} volume={0.56} />
      </Sequence>

      {/* =====================================================================
          AUTHENTIC RAW GAMEPLAY LAYER (Unbroken 1.0x sequence f=316..690)
      ===================================================================== */}
      {frame >= 314 && (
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
          <Sequence from={314} durationInFrames={S5_END - 314} name="Raw Gameplay Puzzle Break">
            <OffthreadVideo
              src={gameplaySrc}
              startFrom={0}
              muted
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>
        </div>
      )}

      {/* Subtle Android OS status bar mask & edge-handle mask during gameplay (f=326..540) */}
      {frame >= S3_SPLASH_END && frame < S5_START && (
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
          SAME-CHARACTER LIFESTYLE STORYTELLING LAYER (0.00s - 10.87s)
      ===================================================================== */}

      {/* Scenes 1 & 2: Office work breather -> Commute breather */}
      {frame < S3_START && (
        <AbsoluteFill style={{ zIndex: 26, overflow: "hidden" }}>
          <Sequence from={S2_START} durationInFrames={S3_START - S2_START} name="Lifestyle Scene 2: Evening Commute">
            <OffthreadVideo
              src={genCommuteSrc}
              startFrom={0}
              muted
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>

          {frame < 95 && (
            <Sequence from={S1_START} durationInFrames={95} name="Lifestyle Scene 1: Office Desk">
              <AbsoluteFill style={{ opacity: officeOpacity }}>
                <OffthreadVideo
                  src={genOfficeSrc}
                  startFrom={0}
                  muted
                  style={{ width: "100%", height: "100%", objectFit: "cover" }}
                />
              </AbsoluteFill>
            </Sequence>
          )}

          {/* Top atmospheric scrim for readable lifestyle captions */}
          <div
            style={{
              position: "absolute",
              inset: 0,
              background:
                "linear-gradient(180deg, rgba(6,10,24,0.82) 0%, rgba(6,10,24,0.22) 34%, rgba(6,10,24,0) 60%)",
              pointerEvents: "none",
            }}
          />
        </AbsoluteFill>
      )}

      {/* Scene 3 (7.00s - 10.87s): Phone pickup + Official Splash Reveal + Portal Zoom */}
      {frame >= S3_START && frame < S3_SPLASH_END && (
        <AbsoluteFill
          style={{
            opacity: portalOpacity,
            transform: `scale(${portalZoom})`,
            transformOrigin: "646px 1196px",
            zIndex: 27,
            overflow: "hidden",
          }}
        >
          <Sequence from={S3_SPLASH_START} durationInFrames={S3_SPLASH_END - S3_SPLASH_START} name="Lifestyle Scene 3B: Splash Reveal">
            <OffthreadVideo
              src={genSplashSrc}
              startFrom={0}
              muted
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>

          {frame < S3_SPLASH_START && (
            <Sequence from={S3_START} durationInFrames={S3_SPLASH_START - S3_START} name="Lifestyle Scene 3A: Phone Pickup">
              <AbsoluteFill style={{ opacity: phoneFade }}>
                <OffthreadVideo
                  src={genPhoneSrc}
                  startFrom={0}
                  muted
                  style={{ width: "100%", height: "100%", objectFit: "cover" }}
                />
              </AbsoluteFill>
            </Sequence>
          )}

          {/* Subtle golden aura pulse on phone splash icon */}
          {frame >= S3_SPLASH_START && frame < 306 && (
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
                transform: `scale(${interpolate(frame, [246, 276, 306], [0.9, 1.15, 1.0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })})`,
                opacity: interpolate(frame, [246, 266, 306], [0.2, 0.72, 0.0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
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

      {/* Scene 1 (0-3s): "POV: YOU JUST FOUND YOUR NEW FAVOURITE BREAK." */}
      <Sequence from={S1_START} durationInFrames={S1_END - S1_START} name="Overlay: Scene 1 POV Hook">
        <TopSafePill
          text="POV: YOU JUST FOUND YOUR NEW FAVOURITE BREAK."
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(12, 22, 54, 0.94), rgba(44, 18, 76, 0.94))"
          duration={S1_END - S1_START}
          fontSize={31}
        />
      </Sequence>

      {/* Scene 2 (3-7s): "FINALLY... A MOMENT FOR YOURSELF." */}
      <Sequence from={S2_START} durationInFrames={S2_END - S2_START} name="Overlay: Scene 2 Moment">
        <TopSafePill
          text="FINALLY... A MOMENT FOR YOURSELF."
          accent="#38EF7D"
          bg="linear-gradient(135deg, rgba(12, 30, 56, 0.94), rgba(20, 54, 68, 0.94))"
          duration={S2_END - S2_START}
          fontSize={34}
        />
      </Sequence>

      {/* Scene 3 (7-10.4s): "JUST ONE QUICK PUZZLE..." */}
      <Sequence from={S3_START} durationInFrames={104} name="Overlay: Scene 3 Quick Puzzle">
        <TopSafePill
          text="JUST ONE QUICK PUZZLE..."
          accent="#FFD700"
          bg="linear-gradient(135deg, rgba(16, 26, 62, 0.95), rgba(48, 22, 82, 0.95))"
          duration={104}
          fontSize={37}
        />
      </Sequence>

      {/* Scene 4 (11-18s): "PLAY. PLACE. RELAX." */}
      <Sequence from={S4_START} durationInFrames={S4_END - S4_START} name="Overlay: Scene 4 Gameplay">
        <TopSafePill
          text="PLAY. PLACE. RELAX."
          accent="#38EF7D"
          bg="linear-gradient(135deg, rgba(10, 44, 42, 0.96), rgba(16, 62, 92, 0.96))"
          duration={S4_END - S4_START}
          fontSize={36}
          top={222}
          padding="10px 28px"
        />
      </Sequence>

      {/* Scene 5 (18-23s): Official Branded CTA */}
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
      {/* Soft dark scrim keeping live SCORE 1,200 board visible underneath */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background: `rgba(7, 15, 38, ${bgDim})`,
        }}
      />

      {/* Safe-zone centered CTA lockup (x=96..884, y=488..1280) */}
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
          src={staticFile("bpb_day09/icon_block_game.png")}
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
          MAKE EVERY BREAK A LITTLE MORE FUN.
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
            src={staticFile("bpb_day09/pyapiras_games_icon.png")}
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

export const BpbGrowthDay09Reel: React.FC = () => (
  <Composition
    id="BpbGrowthDay09Reel"
    component={BpbGrowthDay09ReelContent}
    durationInFrames={BPB_DAY09_CONFIG.totalFrames}
    fps={BPB_DAY09_CONFIG.fps}
    width={BPB_DAY09_CONFIG.width}
    height={BPB_DAY09_CONFIG.height}
  />
);
