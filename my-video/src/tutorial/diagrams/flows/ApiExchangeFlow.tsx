import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { TUTORIAL_COLORS, TUTORIAL_FONTS, TUTORIAL_SPRINGS } from "../../../theme/tutorial_tokens";
import { DatabaseCylinder } from "../isometric/DatabaseCylinder";
import { ServerRack } from "../isometric/ServerRack";
import { ConnectingLine } from "../../components/ConnectingLine";

export interface ApiExchangeFlowProps {
  step?: "login_issuance" | "stateless_verification";
  highlightKey?: boolean;
  dbLookupRequired?: boolean;
  width?: number;
  height?: number;
  layout?: "vertical" | "landscape";
}

export const ApiExchangeFlow: React.FC<ApiExchangeFlowProps> = ({
  step = "login_issuance",
  highlightKey = true,
  dbLookupRequired = false,
  width = 960,
  height = 920,
  layout = "vertical",
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Entrance spring
  const enterSpring = spring({
    frame,
    fps,
    config: TUTORIAL_SPRINGS.snappy,
  });

  const isLogin = step === "login_issuance";

  // Packet animation loop (40 frame cycle)
  const packetProgress = (frame % 45) / 45;

  // Responsive wire and packet coordinates based on actual width & height
  const midY = height * 0.5;
  const wire1Start = width * 0.18;
  const wire1End = width * 0.44;
  const wire2Start = width * 0.54;
  const wire2End = width * 0.82;

  return (
    <div
      style={{
        width,
        height,
        position: "relative",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        fontFamily: TUTORIAL_FONTS.headings,
        transform: `scale(${enterSpring})`,
        opacity: enterSpring,
      }}
    >
      {/* ───────────────────────────────────────────────────────────────────
          1. TOP STATUS PILL (Request Type & Workflow Header)
      ─────────────────────────────────────────────────────────────────── */}
      <div
        style={{
          background: "rgba(14, 23, 38, 0.95)",
          border: `2px solid ${isLogin ? TUTORIAL_COLORS.orangeAccent : TUTORIAL_COLORS.greenSuccess}`,
          borderRadius: 30,
          padding: "10px 28px",
          display: "flex",
          alignItems: "center",
          gap: 12,
          marginBottom: 30,
          boxShadow: `0 8px 30px ${isLogin ? TUTORIAL_COLORS.orangeGlow : TUTORIAL_COLORS.greenGlow}`,
        }}
      >
        <span
          style={{
            background: isLogin ? TUTORIAL_COLORS.orangeAccent : TUTORIAL_COLORS.greenSuccess,
            color: "#FFFFFF",
            fontFamily: TUTORIAL_FONTS.mono,
            fontWeight: 800,
            fontSize: 14,
            padding: "4px 10px",
            borderRadius: 6,
          }}
        >
          {isLogin ? "POST /auth/login" : "GET /api/dashboard"}
        </span>
        <span
          style={{
            fontSize: 16,
            fontWeight: 700,
            color: TUTORIAL_COLORS.textOffWhite,
          }}
        >
          {isLogin ? "Step 1: Token Issuance & Signing" : "Step 2: Stateless Local Verification"}
        </span>
      </div>

      {/* ───────────────────────────────────────────────────────────────────
          2. SVG CANVAS FOR CONNECTING WIRES & TRAVELING PACKETS
      ─────────────────────────────────────────────────────────────────── */}
      <svg
        style={{
          position: "absolute",
          top: 0,
          left: 0,
          width: "100%",
          height: "100%",
          pointerEvents: "none",
          zIndex: 10,
        }}
        viewBox={`0 0 ${width} ${height}`}
      >
        {/* Wire 1: Client to Server */}
        <ConnectingLine
          startX={wire1Start}
          startY={midY}
          endX={wire1End}
          endY={midY}
          color={isLogin ? TUTORIAL_COLORS.orangeAccent : TUTORIAL_COLORS.cyanPrimary}
          lineStyle="solid"
        />

        {/* Wire 2: Server to Database */}
        <ConnectingLine
          startX={wire2Start}
          startY={midY}
          endX={wire2End}
          endY={midY}
          color={isLogin ? TUTORIAL_COLORS.cyanPrimary : "rgba(148, 163, 184, 0.25)"}
          lineStyle={isLogin ? "solid" : "dashed"}
        />

        {/* Traveling Packet Client -> Server */}
        <circle
          cx={wire1Start + (wire1End - wire1Start) * packetProgress}
          cy={midY}
          r={7}
          fill={isLogin ? TUTORIAL_COLORS.orangeAccent : TUTORIAL_COLORS.cyanPrimary}
          filter="drop-shadow(0 0 8px #00F2FE)"
        />

        {/* If login: Packet Server -> DB */}
        {isLogin && (
          <circle
            cx={wire2Start + (wire2End - wire2Start) * packetProgress}
            cy={midY}
            r={6}
            fill={TUTORIAL_COLORS.cyanPrimary}
          />
        )}
      </svg>

      {/* ───────────────────────────────────────────────────────────────────
          3. ISOMETRIC ARCHITECTURE NODES (Client, Server, Database)
      ─────────────────────────────────────────────────────────────────── */}
      <div
        style={{
          display: "flex",
          width: "96%",
          justifyContent: "space-between",
          alignItems: "center",
          zIndex: 20,
          marginTop: 10,
        }}
      >
        {/* Node 1: CLIENT (Mobile / Browser) */}
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            width: 220,
          }}
        >
          <div
            style={{
              width: 140,
              height: 200,
              background: "rgba(14, 23, 38, 0.95)",
              border: `2px solid ${TUTORIAL_COLORS.cyanPrimary}`,
              borderRadius: 22,
              padding: 14,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              boxShadow: "0 14px 35px rgba(0, 0, 0, 0.6), 0 0 20px rgba(0, 242, 254, 0.2)",
              position: "relative",
            }}
          >
            {/* Screen Notch */}
            <div style={{ width: 40, height: 6, background: "#1E293B", borderRadius: 4, marginBottom: 12 }} />

            {/* Client Icon / Screen Content */}
            <div
              style={{
                width: "100%",
                flex: 1,
                background: "rgba(8, 13, 26, 0.9)",
                borderRadius: 12,
                border: "1px solid rgba(255, 255, 255, 0.08)",
                padding: 8,
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                justifyContent: "center",
                gap: 6,
              }}
            >
              <span style={{ fontSize: 28 }}>📱</span>
              <span style={{ fontSize: 13, fontWeight: 700, color: TUTORIAL_COLORS.textOffWhite }}>
                Client App
              </span>
              <div
                style={{
                  background: isLogin ? "rgba(255, 107, 53, 0.2)" : "rgba(0, 242, 254, 0.2)",
                  color: isLogin ? TUTORIAL_COLORS.orangeAccent : TUTORIAL_COLORS.cyanPrimary,
                  fontSize: 10,
                  fontFamily: TUTORIAL_FONTS.mono,
                  padding: "2px 6px",
                  borderRadius: 4,
                  textAlign: "center",
                }}
              >
                {isLogin ? "Sends Credentials" : "Bearer <token>"}
              </div>
            </div>
          </div>
          <span style={{ marginTop: 14, fontSize: 16, fontWeight: 700, color: TUTORIAL_COLORS.textWhite }}>
            Client (Browser / Mobile)
          </span>
        </div>

        {/* Node 2: AUTH & API SERVER RACK */}
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            width: 260,
          }}
        >
          <div style={{ position: "relative" }}>
            <ServerRack
              x={0}
              y={0}
              slotCount={4}
              status={isLogin ? "writing" : "reading"}
              label="Auth & API Server"
              width={200}
              height={180}
            />

            {/* Secret Key Badge floating next to server */}
            {highlightKey && (
              <div
                style={{
                  position: "absolute",
                  top: -24,
                  right: -10,
                  background: "rgba(255, 107, 53, 0.95)",
                  color: "#FFFFFF",
                  fontFamily: TUTORIAL_FONTS.mono,
                  fontSize: 12,
                  fontWeight: 800,
                  padding: "4px 10px",
                  borderRadius: 12,
                  boxShadow: `0 4px 14px ${TUTORIAL_COLORS.orangeGlow}`,
                  display: "flex",
                  alignItems: "center",
                  gap: 4,
                  zIndex: 30,
                }}
              >
                <span>🔑</span> SECRET_KEY
              </div>
            )}

            {/* Signature Verification Checkmark on Server (in step 2) */}
            {!isLogin && (
              <div
                style={{
                  position: "absolute",
                  bottom: -16,
                  left: "50%",
                  transform: "translateX(-50%)",
                  background: "rgba(16, 185, 129, 0.95)",
                  color: "#FFFFFF",
                  fontFamily: TUTORIAL_FONTS.mono,
                  fontSize: 12,
                  fontWeight: 800,
                  padding: "6px 14px",
                  borderRadius: 20,
                  boxShadow: `0 4px 18px ${TUTORIAL_COLORS.greenGlow}`,
                  display: "flex",
                  alignItems: "center",
                  gap: 6,
                  whiteSpace: "nowrap",
                  zIndex: 30,
                }}
              >
                <span>✓</span> Verified In-Memory!
              </div>
            )}
          </div>
          <span style={{ marginTop: 22, fontSize: 16, fontWeight: 700, color: TUTORIAL_COLORS.textWhite }}>
            Backend API Server
          </span>
        </div>

        {/* Node 3: DATABASE CYLINDER */}
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            width: 220,
            opacity: isLogin ? 1.0 : 0.65,
          }}
        >
          <div style={{ position: "relative" }}>
            <DatabaseCylinder
              x={0}
              y={0}
              status={isLogin ? "write" : "normal"}
              label="User DB / Redis"
            />

            {/* Cryptographic Local Verification Badge */}
            {!isLogin && (
              <div
                style={{
                  position: "absolute",
                  top: -16,
                  left: "50%",
                  transform: "translateX(-50%)",
                  background: "rgba(14, 23, 38, 0.95)",
                  border: `1.5px solid ${TUTORIAL_COLORS.greenSuccess}`,
                  color: TUTORIAL_COLORS.greenSuccess,
                  fontFamily: TUTORIAL_FONTS.mono,
                  fontSize: 11,
                  fontWeight: 800,
                  padding: "4px 10px",
                  borderRadius: 14,
                  whiteSpace: "nowrap",
                  zIndex: 30,
                }}
              >
                ⚡ 0 DB Queries (Local Verify)
              </div>
            )}
          </div>
          <span style={{ marginTop: 14, fontSize: 16, fontWeight: 700, color: TUTORIAL_COLORS.textSlate }}>
            Central Database
          </span>
        </div>
      </div>

      {/* ───────────────────────────────────────────────────────────────────
          4. BOTTOM EXPLANATION BANNER
      ─────────────────────────────────────────────────────────────────── */}
      <div
        style={{
          marginTop: 40,
          width: "92%",
          background: "rgba(14, 23, 38, 0.90)",
          border: `1px solid rgba(255, 255, 255, 0.1)`,
          borderRadius: 16,
          padding: "16px 24px",
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
          <div
            style={{
              width: 10,
              height: 10,
              borderRadius: "50%",
              background: isLogin ? TUTORIAL_COLORS.orangeAccent : TUTORIAL_COLORS.greenSuccess,
            }}
          />
          <span style={{ fontSize: 14, color: TUTORIAL_COLORS.textOffWhite, fontWeight: 600 }}>
            {isLogin
              ? "Login: Server checks credentials once, signs JWT with secret key, and returns token."
              : "Verify: Server re-hashes header + payload locally with secret key. 0 DB queries needed for verification (DB only queried for revocation denylists)."}
          </span>
        </div>
        <span
          style={{
            fontFamily: TUTORIAL_FONTS.mono,
            fontSize: 12,
            color: isLogin ? TUTORIAL_COLORS.orangeAccent : TUTORIAL_COLORS.cyanPrimary,
            fontWeight: 700,
            whiteSpace: "nowrap",
          }}
        >
          {isLogin ? "STATEFUL (Once)" : "STATELESS VERIFY"}
        </span>
      </div>
    </div>
  );
};
