import React from "react";
import {
  AbsoluteFill,
  Img,
  Still,
  cancelRender,
  continueRender,
  delayRender,
  staticFile,
} from "remotion";
import { JAMAATI_COLORS } from "../theme/jamaati_tokens";

const BENGALI_FONT = "KalpurushLocal";

const useKalpurushFont = () => {
  const [handle] = React.useState(() => delayRender("Loading Kalpurush Bengali font"));
  React.useEffect(() => {
    const face = new FontFace(
      BENGALI_FONT,
      `url(${staticFile("jamaati_day02/kalpurush.ttf")})`,
      { weight: "400" },
    );
    face
      .load()
      .then((f) => {
        document.fonts.add(f);
        continueRender(handle);
      })
      .catch((e) => cancelRender(e));
  }, [handle]);
};

interface Day02PosterProps {
  variant: "feed" | "status";
}

const Day02ForestPoster: React.FC<Day02PosterProps> = ({ variant }) => {
  useKalpurushFont();

  const isStatus = variant === "status";
  const fontFamily = `${BENGALI_FONT}, "Nirmala UI", sans-serif`;

  const headlineSize = isStatus ? 92 : 84;
  const subSize = isStatus ? 44 : 40;
  const footerBottom = isStatus ? 340 : 84;
  const sideInset = isStatus ? 90 : 84;
  const logoWidth = isStatus ? 124 : 118;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: "#051F17",
        overflow: "hidden",
      }}
    >
      {/* Atmospheric forest green radial falloff matching Bengali Forest Teaser Poster */}
      <AbsoluteFill
        style={{
          backgroundImage:
            "radial-gradient(ellipse 78% 62% at 50% 47%, #0E3F31 0%, #07291F 52%, #031510 100%)",
        }}
      />

      {/* Ultra-fine matte paper grain overlay */}
      <svg
        width="100%"
        height="100%"
        style={{
          position: "absolute",
          inset: 0,
          opacity: 0.035,
          pointerEvents: "none",
        }}
      >
        <filter id={`forestGrain_${variant}`}>
          <feTurbulence
            type="fractalNoise"
            baseFrequency="0.85"
            numOctaves={3}
            stitchTiles="stitch"
          />
        </filter>
        <rect
          width="100%"
          height="100%"
          filter={`url(#forestGrain_${variant})`}
        />
      </svg>

      {/* Centerpiece Bengali Typography */}
      <div
        style={{
          position: "absolute",
          left: sideInset,
          right: sideInset,
          top: isStatus ? 260 : 120,
          bottom: isStatus ? 480 : 230,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          textAlign: "center",
          fontFamily,
        }}
      >
        {/* Subtle gold eyebrow with flanking hairlines */}
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: 20,
            marginBottom: isStatus ? 44 : 34,
          }}
        >
          <div
            style={{
              width: 44,
              height: 1.5,
              backgroundColor: JAMAATI_COLORS.mutedGold,
              opacity: 0.72,
            }}
          />
          <span
            style={{
              fontSize: isStatus ? 36 : 34,
              color: JAMAATI_COLORS.mutedGold,
              letterSpacing: "0.02em",
            }}
          >
            একটু থামুন
          </span>
          <div
            style={{
              width: 44,
              height: 1.5,
              backgroundColor: JAMAATI_COLORS.mutedGold,
              opacity: 0.72,
            }}
          />
        </div>

        {/* Main Warm Ivory Poetic Headline */}
        <div
          style={{
            fontSize: headlineSize,
            lineHeight: 1.38,
            color: JAMAATI_COLORS.ivory,
            textShadow: "0 4px 28px rgba(0, 0, 0, 0.45)",
          }}
        >
          <div>ব্যস্ত দিনের মাঝেও</div>
          <div>এক মিনিট জিকির হোক।</div>
        </div>

        {/* Quiet Reflection Subline */}
        <div
          style={{
            marginTop: isStatus ? 42 : 34,
            fontSize: subSize,
            lineHeight: 1.5,
            color: "rgba(255, 241, 217, 0.85)",
            textShadow: "0 2px 18px rgba(0, 0, 0, 0.35)",
          }}
        >
          মন শান্ত রাখার সবচেয়ে সহজ উপায়।
        </div>
      </div>

      {/* Lower-Left Understated Brand Signature */}
      <div
        style={{
          position: "absolute",
          left: sideInset,
          bottom: footerBottom + 12,
          fontFamily,
          display: "flex",
          flexDirection: "column",
          gap: 6,
        }}
      >
        <div
          style={{
            fontSize: isStatus ? 36 : 33,
            color: JAMAATI_COLORS.mutedGold,
            letterSpacing: "0.01em",
          }}
        >
          জামাতি · Jamaati
        </div>
        <div
          style={{
            fontSize: isStatus ? 28 : 26,
            color: "rgba(255, 241, 217, 0.68)",
          }}
        >
          Google Play-তে পাওয়া যাচ্ছে
        </div>
      </div>

      {/* Lower-Right Unboxed Masjid Clock Mark */}
      <Img
        src={staticFile("jamaati_day02/masjid_clock_transparent.png")}
        style={{
          position: "absolute",
          right: sideInset,
          bottom: footerBottom,
          width: logoWidth,
          height: "auto",
          filter: "drop-shadow(0 6px 18px rgba(0, 0, 0, 0.45))",
        }}
      />
    </AbsoluteFill>
  );
};

export const JamaatiDay02FeedStill: React.FC = () => (
  <Day02ForestPoster variant="feed" />
);

export const JamaatiDay02StatusStill: React.FC = () => (
  <Day02ForestPoster variant="status" />
);

export const JamaatiPostLaunchDay02Compositions: React.FC = () => (
  <>
    <Still
      id="JamaatiPostLaunchDay02Feed"
      component={JamaatiDay02FeedStill}
      width={1080}
      height={1350}
    />
    <Still
      id="JamaatiPostLaunchDay02Status"
      component={JamaatiDay02StatusStill}
      width={1080}
      height={1920}
    />
  </>
);
