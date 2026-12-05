import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Video } from "@remotion/media";
import { BODY, DISPLAY, NARANJA } from "./fonts";

export const Cierre: React.FC<{ clip?: string; linea1?: string; linea2?: string; sede?: string; tamano?: number }> = ({
  clip = "outro",
  linea1 = "MARCA LÍDER",
  linea2 = "EN ACCESORIOS",
  sede = "TOVAR · MÉRIDA",
  tamano = 92,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const logo = spring({ frame: frame - 6, fps, config: { damping: 12, stiffness: 120 } });
  const k = (a: number, b: number) =>
    interpolate(frame, [a, b], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: Easing.bezier(0.16, 1, 0.3, 1),
    });
  const l1 = k(18, 32);
  const l2 = k(26, 40);
  const l3 = k(34, 48);
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <AbsoluteFill style={{ transform: `scale(${interpolate(frame, [0, 120], [1.05, 1.15])})` }}>
        <Video src={staticFile(`clips/${clip}.mp4`)} muted objectFit="cover" style={{ width: "100%", height: "100%" }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,.45) 0%, rgba(0,0,0,.82) 75%)" }} />
      <AbsoluteFill style={{ alignItems: "center" }}>
        <Img
          src={staticFile("logo-alexmar.png")}
          style={{ position: "absolute", top: 300, width: 680, transform: `scale(${logo})` }}
        />
        <div style={{ position: "absolute", top: 960, width: 900, textAlign: "center" }}>
          <div
            style={{
              fontFamily: DISPLAY,
              fontSize: tamano,
              color: "white",
              lineHeight: 1.05,
              opacity: l1,
              transform: `translateY(${(1 - l1) * 40}px)`,
              textShadow: "0 6px 30px rgba(0,0,0,.8)",
            }}
          >
            {linea1}
            <br />
            {linea2}
          </div>
          <div
            style={{
              fontFamily: BODY,
              fontWeight: 800,
              fontSize: 46,
              letterSpacing: "0.2em",
              color: NARANJA,
              marginTop: 26,
              opacity: l2,
              transform: `translateY(${(1 - l2) * 30}px)`,
              textShadow: "0 2px 14px rgba(0,0,0,.9)",
            }}
          >
            {sede}
          </div>
          <div
            style={{
              display: "inline-block",
              marginTop: 34,
              padding: "14px 40px",
              background: NARANJA,
              fontFamily: DISPLAY,
              fontSize: 84,
              color: "white",
              opacity: l3,
              transform: `scale(${0.85 + 0.15 * l3})`,
            }}
          >
            0416-676 83 93
          </div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
