import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { TUTORIAL_COLORS, TUTORIAL_FONTS, TUTORIAL_SPRINGS } from "../../../theme/tutorial_tokens";

export interface JwtTokenFlowProps {
  mode?: "breakdown" | "decoded_json" | "security_checklist";
  highlight?: "header" | "payload" | "signature" | "security" | "all";
  width?: number;
  height?: number;
}

export const JwtTokenFlow: React.FC<JwtTokenFlowProps> = ({
  mode = "breakdown",
  highlight = "all",
  width = 960,
  height = 900,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Color standards for JWT parts
  const HEADER_COLOR = "#FB7185"; // Coral/Rose
  const PAYLOAD_COLOR = "#A855F7"; // Purple/Violet
  const SIGNATURE_COLOR = "#00F2FE"; // Electric Cyan

  // Entrance spring
  const enterSpring = spring({
    frame,
    fps,
    config: TUTORIAL_SPRINGS.snappy,
  });

  return (
    <div
      style={{
        width,
        height,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        position: "relative",
        fontFamily: TUTORIAL_FONTS.headings,
      }}
    >
      {/* ───────────────────────────────────────────────────────────────────
          1. COMPACT JWT STRING BANNER (Always visible at top)
      ─────────────────────────────────────────────────────────────────── */}
      <div
        style={{
          width: "92%",
          background: TUTORIAL_COLORS.surfaceGlass,
          backdropFilter: "blur(12px)",
          border: `2px solid rgba(255, 255, 255, 0.12)`,
          borderRadius: 20,
          padding: "20px 24px",
          boxShadow: "0 16px 40px rgba(0, 0, 0, 0.6)",
          marginBottom: 36,
          transform: `scale(${enterSpring})`,
          opacity: enterSpring,
        }}
      >
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            marginBottom: 12,
          }}
        >
          <span
            style={{
              fontFamily: TUTORIAL_FONTS.mono,
              fontSize: 16,
              fontWeight: 700,
              color: TUTORIAL_COLORS.textSlate,
              letterSpacing: 1.5,
              textTransform: "uppercase",
            }}
          >
            Compact Encoded Token (RFC 7519)
          </span>
          <span
            style={{
              background: "rgba(0, 242, 254, 0.15)",
              color: TUTORIAL_COLORS.cyanPrimary,
              padding: "4px 12px",
              borderRadius: 20,
              fontSize: 14,
              fontFamily: TUTORIAL_FONTS.mono,
              fontWeight: 600,
              border: `1px solid ${TUTORIAL_COLORS.cyanBorder}`,
            }}
          >
            Base64Url Format
          </span>
        </div>

        {/* 3-Part Token String */}
        <div
          style={{
            fontFamily: TUTORIAL_FONTS.mono,
            fontSize: 19,
            fontWeight: 700,
            wordBreak: "break-all",
            lineHeight: 1.6,
            background: "rgba(8, 13, 26, 0.95)",
            padding: "16px 20px",
            borderRadius: 14,
            border: "1px solid rgba(255, 255, 255, 0.08)",
          }}
        >
          <span style={{ color: HEADER_COLOR }}>
            eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9
          </span>
          <span style={{ color: "#FFFFFF", margin: "0 4px", fontSize: 24 }}>.</span>
          <span style={{ color: PAYLOAD_COLOR }}>
            eyJzdWIiOiIxMDQyIiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzE4OTAwMDAwfQ
          </span>
          <span style={{ color: "#FFFFFF", margin: "0 4px", fontSize: 24 }}>.</span>
          <span style={{ color: SIGNATURE_COLOR }}>
            4Z7XqN9iL6W3b0P2vK8sJ1mY5hE7rT9uV4z
          </span>
        </div>

        {/* Color Legend Bar */}
        <div
          style={{
            display: "flex",
            gap: 24,
            marginTop: 14,
            justifyContent: "center",
          }}
        >
          <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
            <div style={{ width: 12, height: 12, borderRadius: 3, background: HEADER_COLOR }} />
            <span style={{ fontSize: 14, color: TUTORIAL_COLORS.textSlate }}>Header (alg + typ)</span>
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
            <div style={{ width: 12, height: 12, borderRadius: 3, background: PAYLOAD_COLOR }} />
            <span style={{ fontSize: 14, color: TUTORIAL_COLORS.textSlate }}>Payload (Claims)</span>
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
            <div style={{ width: 12, height: 12, borderRadius: 3, background: SIGNATURE_COLOR }} />
            <span style={{ fontSize: 14, color: TUTORIAL_COLORS.textSlate }}>Signature (HMAC)</span>
          </div>
        </div>
      </div>

      {/* ───────────────────────────────────────────────────────────────────
          2. DYNAMIC CONTENT AREA BASED ON MODE
      ─────────────────────────────────────────────────────────────────── */}
      {mode === "breakdown" && (
        <div
          style={{
            display: "flex",
            gap: 20,
            width: "92%",
            justifyContent: "space-between",
          }}
        >
          {/* Card 1: HEADER */}
          <div
            style={{
              flex: 1,
              background: "rgba(19, 31, 55, 0.90)",
              border: `2px solid ${highlight === "header" || highlight === "all" ? HEADER_COLOR : "rgba(255, 255, 255, 0.1)"}`,
              borderRadius: 18,
              padding: "22px 20px",
              boxShadow: highlight === "header" ? `0 0 25px rgba(251, 113, 133, 0.4)` : "none",
              transform: `translateY(${interpolate(frame, [0, 20], [30, 0], { extrapolateRight: "clamp" })}px)`,
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 12 }}>
              <div style={{ width: 16, height: 16, borderRadius: "50%", background: HEADER_COLOR }} />
              <span style={{ fontSize: 18, fontWeight: 800, color: HEADER_COLOR }}>1. HEADER</span>
            </div>
            <p style={{ fontSize: 14, color: TUTORIAL_COLORS.textSlate, lineHeight: 1.5, margin: 0, marginBottom: 14 }}>
              Defines metadata and cryptographic signing algorithm.
            </p>
            <div
              style={{
                background: "rgba(8, 13, 26, 0.8)",
                padding: "12px 14px",
                borderRadius: 10,
                fontFamily: TUTORIAL_FONTS.mono,
                fontSize: 14,
                color: TUTORIAL_COLORS.textOffWhite,
                border: "1px solid rgba(251, 113, 133, 0.2)",
              }}
            >
              <div>alg: "HS256"</div>
              <div>typ: "JWT"</div>
            </div>
          </div>

          {/* Card 2: PAYLOAD */}
          <div
            style={{
              flex: 1,
              background: "rgba(19, 31, 55, 0.90)",
              border: `2px solid ${highlight === "payload" || highlight === "all" ? PAYLOAD_COLOR : "rgba(255, 255, 255, 0.1)"}`,
              borderRadius: 18,
              padding: "22px 20px",
              boxShadow: highlight === "payload" ? `0 0 25px rgba(168, 85, 247, 0.4)` : "none",
              transform: `translateY(${interpolate(frame, [5, 25], [30, 0], { extrapolateRight: "clamp" })}px)`,
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 12 }}>
              <div style={{ width: 16, height: 16, borderRadius: "50%", background: PAYLOAD_COLOR }} />
              <span style={{ fontSize: 18, fontWeight: 800, color: PAYLOAD_COLOR }}>2. PAYLOAD</span>
            </div>
            <p style={{ fontSize: 14, color: TUTORIAL_COLORS.textSlate, lineHeight: 1.5, margin: 0, marginBottom: 14 }}>
              Identity claims, permissions, roles, and expiration time.
            </p>
            <div
              style={{
                background: "rgba(8, 13, 26, 0.8)",
                padding: "12px 14px",
                borderRadius: 10,
                fontFamily: TUTORIAL_FONTS.mono,
                fontSize: 14,
                color: TUTORIAL_COLORS.textOffWhite,
                border: "1px solid rgba(168, 85, 247, 0.2)",
              }}
            >
              <div>sub: "1042"</div>
              <div>role: "admin"</div>
              <div>exp: 1718900000</div>
            </div>
          </div>

          {/* Card 3: SIGNATURE */}
          <div
            style={{
              flex: 1,
              background: "rgba(19, 31, 55, 0.90)",
              border: `2px solid ${highlight === "signature" || highlight === "all" ? SIGNATURE_COLOR : "rgba(255, 255, 255, 0.1)"}`,
              borderRadius: 18,
              padding: "22px 20px",
              boxShadow: highlight === "signature" ? `0 0 25px rgba(0, 242, 254, 0.4)` : "none",
              transform: `translateY(${interpolate(frame, [10, 30], [30, 0], { extrapolateRight: "clamp" })}px)`,
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 12 }}>
              <div style={{ width: 16, height: 16, borderRadius: "50%", background: SIGNATURE_COLOR }} />
              <span style={{ fontSize: 18, fontWeight: 800, color: SIGNATURE_COLOR }}>3. SIGNATURE</span>
            </div>
            <p style={{ fontSize: 14, color: TUTORIAL_COLORS.textSlate, lineHeight: 1.5, margin: 0, marginBottom: 14 }}>
              HMAC hash proving token has not been tampered with.
            </p>
            <div
              style={{
                background: "rgba(8, 13, 26, 0.8)",
                padding: "12px 14px",
                borderRadius: 10,
                fontFamily: TUTORIAL_FONTS.mono,
                fontSize: 13,
                color: TUTORIAL_COLORS.textOffWhite,
                border: "1px solid rgba(0, 242, 254, 0.2)",
              }}
            >
              <div>HMACSHA256(</div>
              <div style={{ paddingLeft: 8, color: TUTORIAL_COLORS.cyanPrimary }}>header + payload,</div>
              <div style={{ paddingLeft: 8, color: TUTORIAL_COLORS.orangeAccent }}>SECRET_KEY</div>
              <div>)</div>
            </div>
          </div>
        </div>
      )}

      {mode === "decoded_json" && (
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            gap: 20,
            width: "92%",
          }}
        >
          {/* JSON Inspector View */}
          <div
            style={{
              display: "flex",
              gap: 20,
              width: "100%",
            }}
          >
            {/* Header JSON Box */}
            <div
              style={{
                flex: 1,
                background: "rgba(14, 23, 38, 0.95)",
                border: `2px solid ${HEADER_COLOR}`,
                borderRadius: 16,
                padding: 20,
              }}
            >
              <div style={{ fontSize: 16, fontWeight: 800, color: HEADER_COLOR, marginBottom: 10 }}>
                DECODED HEADER (JSON)
              </div>
              <pre
                style={{
                  fontFamily: TUTORIAL_FONTS.mono,
                  fontSize: 15,
                  color: TUTORIAL_COLORS.textOffWhite,
                  margin: 0,
                  lineHeight: 1.6,
                }}
              >
                {`{\n  "alg": "HS256",\n  "typ": "JWT"\n}`}
              </pre>
            </div>

            {/* Payload JSON Box */}
            <div
              style={{
                flex: 1,
                background: "rgba(14, 23, 38, 0.95)",
                border: `2px solid ${PAYLOAD_COLOR}`,
                borderRadius: 16,
                padding: 20,
              }}
            >
              <div style={{ fontSize: 16, fontWeight: 800, color: PAYLOAD_COLOR, marginBottom: 10 }}>
                DECODED PAYLOAD (JSON)
              </div>
              <pre
                style={{
                  fontFamily: TUTORIAL_FONTS.mono,
                  fontSize: 15,
                  color: TUTORIAL_COLORS.textOffWhite,
                  margin: 0,
                  lineHeight: 1.6,
                }}
              >
                {`{\n  "sub": "1042",\n  "name": "Alex Dev",\n  "role": "admin",\n  "exp": 1718900000\n}`}
              </pre>
            </div>
          </div>

          {/* Warning Badge */}
          <div
            style={{
              background: "rgba(255, 107, 53, 0.15)",
              border: `2px solid ${TUTORIAL_COLORS.orangeAccent}`,
              borderRadius: 14,
              padding: "16px 20px",
              display: "flex",
              alignItems: "center",
              gap: 14,
              boxShadow: `0 8px 24px rgba(255, 107, 53, 0.2)`,
            }}
          >
            <span style={{ fontSize: 26 }}>⚠️</span>
            <span
              style={{
                fontSize: 16,
                color: TUTORIAL_COLORS.textOffWhite,
                fontWeight: 600,
                lineHeight: 1.4,
              }}
            >
              <strong>Security Note:</strong> Base64Url is <em>encoding</em>, not encryption! Anyone who intercepts the token can read the payload claims. Never store unencrypted passwords or API secrets in the payload.
            </span>
          </div>
        </div>
      )}

      {mode === "security_checklist" && (
        <div
          style={{
            width: "92%",
            background: "rgba(14, 23, 38, 0.95)",
            border: `2px solid ${TUTORIAL_COLORS.cyanPrimary}`,
            borderRadius: 20,
            padding: "26px 32px",
            boxShadow: `0 16px 40px rgba(0, 242, 254, 0.25)`,
          }}
        >
          <div style={{ fontSize: 20, fontWeight: 800, color: TUTORIAL_COLORS.cyanPrimary, marginBottom: 20 }}>
            🛡️ PRODUCTION JWT SECURITY CHECKLIST
          </div>

          <div style={{ display: "flex", flexDirection: "column", gap: 16 }}>
            {[
              {
                title: "1. No Sensitive Data in Payload",
                desc: "Never place passwords, credit cards, or internal API secrets in claims.",
              },
              {
                title: "2. Short-Lived Access Tokens (5–15 mins)",
                desc: "Limits exposure window if a client token is ever intercepted.",
              },
              {
                title: "3. Refresh Token Rotation",
                desc: "Store long-lived refresh tokens in secure HttpOnly SameSite cookies.",
              },
              {
                title: "4. Always Enforce HTTPS / TLS",
                desc: "Prevents man-in-the-middle sniffing of Authorization headers.",
              },
            ].map((item, idx) => {
              const checkSpring = spring({
                frame: frame - idx * 6,
                fps,
                config: TUTORIAL_SPRINGS.snappy,
              });
              return (
                <div
                  key={idx}
                  style={{
                    display: "flex",
                    alignItems: "flex-start",
                    gap: 14,
                    transform: `scale(${Math.max(0, checkSpring)})`,
                    opacity: checkSpring,
                  }}
                >
                  <div
                    style={{
                      width: 24,
                      height: 24,
                      borderRadius: "50%",
                      background: TUTORIAL_COLORS.greenSuccess,
                      color: "#FFFFFF",
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "center",
                      fontSize: 14,
                      fontWeight: 900,
                      flexShrink: 0,
                      marginTop: 2,
                    }}
                  >
                    ✓
                  </div>
                  <div>
                    <div style={{ fontSize: 16, fontWeight: 700, color: TUTORIAL_COLORS.textOffWhite }}>
                      {item.title}
                    </div>
                    <div style={{ fontSize: 14, color: TUTORIAL_COLORS.textSlate }}>
                      {item.desc}
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};
