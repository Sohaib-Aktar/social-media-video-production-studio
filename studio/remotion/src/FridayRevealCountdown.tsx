import React from "react";
import {
  AbsoluteFill,
  Audio,
  Composition,
  Img,
  OffthreadVideo,
  Sequence,
  cancelRender,
  continueRender,
  delayRender,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";

// General (non-project) promotional teaser v2:
// Mountain Road + 1st Rajab 1448 AH + Pure Arabic Rajab Dua + Option C "জামাতি" clue, Bengali, 9:16, 19s @ 30fps.
const FPS = 30;
const IVORY = "#FFF1D9";
const GOLD = "#D8AB58";
const FONT = "NotoSansBengaliLocal";

const sec = (s: number) => Math.round(s * FPS);

const useBengaliFont = () => {
  const [handle] = React.useState(() => delayRender("Loading Noto Sans Bengali"));
  React.useEffect(() => {
    const face = new FontFace(
      FONT,
      `url(${staticFile("friday_reveal/NotoSansBengali-Bold.ttf")})`,
      { weight: "700" },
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

// opacity in/out with soft upward drift
const useReveal = (start: number, end: number, fadeIn = 0.35, fadeOut = 0.35) => {
  const frame = useCurrentFrame();
  const opacity = interpolate(
    frame,
    [sec(start), sec(start + fadeIn), sec(end - fadeOut), sec(end)],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );
  const y = interpolate(frame, [sec(start), sec(start + fadeIn + 0.4)], [24, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return { opacity, transform: `translateY(${y}px)` };
};

const textBlock: React.CSSProperties = {
  position: "absolute",
  left: 80,
  right: 170, // extra room on the right for Reel controls
  top: 0,
  bottom: 0,
  display: "flex",
  flexDirection: "column",
  alignItems: "center",
  justifyContent: "center",
  textAlign: "center",
  fontFamily: `${FONT}, "Nirmala UI", sans-serif`,
  fontWeight: 700,
  color: IVORY,
  textShadow: "0 4px 26px rgba(0,0,0,0.45)",
};

const Background: React.FC = () => {
  const frame = useCurrentFrame();
  const cx = 50 + 5 * Math.sin(frame / 75);
  const cy =
    42 +
    interpolate(frame, [sec(2.3), sec(11.3)], [0, 10], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });

  // Fade road footage in at 2.3s..3.1s and out at 10.8s..11.5s
  const roadOpacity = interpolate(
    frame,
    [sec(2.3), sec(3.1), sec(10.8), sec(11.5)],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  return (
    <AbsoluteFill style={{ backgroundColor: "#07291F" }}>
      <Sequence from={sec(2.3)} durationInFrames={sec(9.2)}>
        <AbsoluteFill style={{ opacity: roadOpacity }}>
          <OffthreadVideo
            src={staticFile("friday_reveal/gilgit_road_clean.mp4")}
            muted
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
          <AbsoluteFill style={{ backgroundColor: "rgba(7, 41, 31, 0.58)" }} />
          <AbsoluteFill
            style={{
              backgroundImage:
                "linear-gradient(180deg, rgba(7,41,31,0.75) 0%, rgba(7,41,31,0.25) 45%, rgba(7,41,31,0.80) 100%)",
            }}
          />
        </AbsoluteFill>
      </Sequence>
      <AbsoluteFill
        style={{
          backgroundImage: `radial-gradient(ellipse 85% 60% at ${cx}% ${cy}%, rgba(11,53,41,0.55) 0%, rgba(11,53,41,0) 70%)`,
          pointerEvents: "none",
        }}
      />
    </AbsoluteFill>
  );
};

// 0.00s - 2.50s
const Scene1: React.FC = () => {
  const style = useReveal(0.0, 2.5, 0.25, 0.35);
  return (
    <div style={{ ...textBlock, ...style }}>
      <div style={{ fontSize: 100, lineHeight: 1.5 }}>অপেক্ষা আর মাত্র</div>
      <div style={{ fontSize: 118, lineHeight: 1.5, color: GOLD }}>এক দিন</div>
    </div>
  );
};

// 2.50s - 5.50s (over forest-green mountain road)
const Scene2: React.FC = () => {
  const style = useReveal(2.5, 5.5, 0.45, 0.45);
  return (
    <div style={{ ...textBlock, ...style }}>
      <div style={{ fontSize: 104, lineHeight: 1.45 }}>কাল পবিত্র জুমা</div>
      <div style={{ fontSize: 58, lineHeight: 1.5, color: GOLD, marginTop: 10 }}>
        ও রজব মাসের প্রথম দিন
      </div>
      <div style={{ fontSize: 72, lineHeight: 1.55, marginTop: 22 }}>দোয়ায় মনে রেখো</div>
    </div>
  );
};

// 5.50s - 11.30s (pure Arabic Rajab Dua recited)
const Scene3: React.FC = () => {
  const style = useReveal(5.5, 11.3, 0.5, 0.5);
  return (
    <div style={{ ...textBlock, ...style }}>
      <div style={{ fontSize: 44, lineHeight: 1.4, color: GOLD, marginBottom: 24 }}>
        রজব মাসের দোয়া
      </div>
      <div style={{ fontSize: 68, lineHeight: 1.55 }}>“আল্লাহুম্মা বারিক লানা</div>
      <div style={{ fontSize: 68, lineHeight: 1.55 }}>ফি রজাবা ওয়া শাবান,</div>
      <div style={{ fontSize: 68, lineHeight: 1.55 }}>ওয়া বাল্লিগনা রমাদান”</div>
      <div style={{ fontSize: 38, lineHeight: 1.5, opacity: 0.88, marginTop: 28 }}>
        <div>হে আল্লাহ, রজব ও শাবানে বরকত দিন</div>
        <div>এবং আমাদের রমজান পর্যন্ত পৌঁছে দিন</div>
      </div>
    </div>
  );
};

// 11.30s - 14.80s (callback to teaser poster)
const Scene4: React.FC = () => {
  const style = useReveal(11.3, 14.8, 0.5, 0.45);
  return (
    <div style={{ ...textBlock, ...style }}>
      <div style={{ fontSize: 92, lineHeight: 1.5 }}>কিছু একটা আসছে…</div>
    </div>
  );
};

// 14.80s - 19.00s (final end card held cleanly until end, NO fade-out)
const Scene5: React.FC = () => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [sec(14.8), sec(15.3)], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const logoOpacity = interpolate(frame, [sec(15.4), sec(16.0)], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const y = interpolate(frame, [sec(14.8), sec(15.5)], [22, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const logoW = Math.round(1080 * 0.08);
  return (
    <>
      <div style={{ ...textBlock, opacity, transform: `translateY(${y}px)` }}>
        <div style={{ fontSize: 90, lineHeight: 1.5 }}>কালই দেখাবো,</div>
        <div style={{ fontSize: 90, lineHeight: 1.5 }}>ইনশাআল্লাহ</div>
        <div style={{ fontSize: 54, lineHeight: 1.5, marginTop: 34, color: GOLD }}>
          জামাতি · এক নতুন শুরু
        </div>
        <div style={{ fontSize: 48, lineHeight: 1.55, opacity: 0.92, marginTop: 18 }}>
          শুক্রবার · ১১ ডিসেম্বর ২০২৬
        </div>
      </div>
      <Img
        src={staticFile("friday_reveal/masjid_clock_logo.png")}
        style={{
          position: "absolute",
          right: 130,
          bottom: 380,
          width: logoW,
          opacity: logoOpacity,
        }}
      />
    </>
  );
};

export const FridayRevealCountdownContent: React.FC = () => {
  useBengaliFont();
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Background />
      {frame < sec(2.5) + 15 && <Scene1 />}
      {frame >= sec(2.5) - 15 && frame < sec(5.5) + 15 && <Scene2 />}
      {frame >= sec(5.5) - 15 && frame < sec(11.3) + 15 && <Scene3 />}
      {frame >= sec(11.3) - 15 && frame < sec(14.8) + 15 && <Scene4 />}
      {frame >= sec(14.8) - 5 && <Scene5 />}
      <Audio src={staticFile("friday_reveal/friday_reveal_audio_v2.wav")} />
    </AbsoluteFill>
  );
};

export const FridayRevealCountdown: React.FC = () => (
  <Composition
    id="FridayRevealCountdownBn"
    component={FridayRevealCountdownContent}
    durationInFrames={sec(19)}
    fps={FPS}
    width={1080}
    height={1920}
  />
);
