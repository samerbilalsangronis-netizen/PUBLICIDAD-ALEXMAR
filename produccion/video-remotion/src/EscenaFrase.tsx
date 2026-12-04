import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Video } from "@remotion/media";
import { BODY, DISPLAY, NARANJA } from "./fonts";

const ease = Easing.bezier(0.16, 1, 0.3, 1);

// Escena con una frase (sin etiqueta de accesorio): antetítulo naranja + frase grande.
export const EscenaFrase: React.FC<{
  clip: string;
  antetitulo?: string;
  frase?: string;
  tamano?: number;
  zoomDesde?: number;
  zoomHasta?: number;
  origen?: string;
}> = ({ clip, antetitulo = "", frase = "", tamano = 132, zoomDesde = 1.0, zoomHasta = 1.08, origen = "50% 50%" }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const zoom = interpolate(frame, [0, durationInFrames], [zoomDesde, zoomHasta]);
  const f = frame - 12;
  const k = (a: number, b: number) =>
    interpolate(f, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });
  const tag = k(0, 10);
  const tit = k(3, 16);
  const bar = k(9, 22);
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <AbsoluteFill style={{ transform: `scale(${zoom})`, transformOrigin: origen }}>
        <Video src={staticFile(`clips/${clip}.mp4`)} muted objectFit="cover" style={{ width: "100%", height: "100%" }} />
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(0,0,0,.45) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 46%, rgba(0,0,0,.78) 80%, rgba(0,0,0,.85) 100%)",
        }}
      />
      <Img src={staticFile("logo-alexmar.png")} style={{ position: "absolute", left: 50, top: 240, width: 340 }} />
      {frase ? <div style={{ position: "absolute", left: 80, width: 840, bottom: 430, display: "flex", flexDirection: "column", alignItems: "flex-start" }}>
        <div
          style={{
            fontFamily: BODY, fontWeight: 800, fontSize: 40, letterSpacing: "0.2em", color: NARANJA,
            opacity: tag, transform: `translateX(${(1 - tag) * -40}px)`, textShadow: "0 2px 12px rgba(0,0,0,.8)", marginBottom: 8,
          }}
        >
          {antetitulo}
        </div>
        <div style={{ overflow: "hidden", paddingTop: 6 }}>
          <div
            style={{
              fontFamily: DISPLAY, fontSize: tamano, lineHeight: 1.0, color: "white", textTransform: "uppercase",
              transform: `translateY(${(1 - tit) * 110}%)`, textShadow: "0 6px 30px rgba(0,0,0,.6)",
            }}
          >
            {frase}
          </div>
        </div>
        <div style={{ marginTop: 18, height: 12, width: 220, background: NARANJA, transform: `scaleX(${bar})`, transformOrigin: "0 50%" }} />
      </div> : null}
    </AbsoluteFill>
  );
};
