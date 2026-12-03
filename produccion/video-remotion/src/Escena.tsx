import React from "react";
import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Video } from "@remotion/media";
import { Subtitulo } from "./Subtitulo";

export const Escena: React.FC<{
  clip: string;
  numero: string;
  titulo: string;
  subtitulo: string;
  zoomDesde?: number;
  zoomHasta?: number;
  origen?: string;
}> = ({ clip, numero, titulo, subtitulo, zoomDesde = 1.0, zoomHasta = 1.08, origen = "50% 50%" }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const zoom = interpolate(frame, [0, durationInFrames], [zoomDesde, zoomHasta]);
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <AbsoluteFill style={{ transform: `scale(${zoom})`, transformOrigin: origen }}>
        <Video src={staticFile(`clips/${clip}.mp4`)} muted objectFit="cover" style={{ width: "100%", height: "100%" }} />
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(0,0,0,.45) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 48%, rgba(0,0,0,.78) 82%, rgba(0,0,0,.85) 100%)",
        }}
      />
      <Img src={staticFile("logo-alexmar.png")} style={{ position: "absolute", left: 70, top: 260, width: 170 }} />
      <Subtitulo numero={numero} titulo={titulo} subtitulo={subtitulo} />
    </AbsoluteFill>
  );
};
