import React from "react";
import { Easing, interpolate, useCurrentFrame } from "remotion";
import { BODY, DISPLAY, NARANJA } from "./fonts";

const ease = Easing.bezier(0.16, 1, 0.3, 1);

export const Subtitulo: React.FC<{
  numero: string;
  titulo: string;
  subtitulo: string;
  entrada?: number;
}> = ({ numero, titulo, subtitulo, entrada = 12 }) => {
  const f = useCurrentFrame() - entrada;
  const k = (a: number, b: number) =>
    interpolate(f, [a, b], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: ease,
    });
  const tag = k(0, 10);
  const tit = k(3, 15);
  const bar = k(8, 20);
  const sub = k(12, 24);

  return (
    <div
      style={{
        position: "absolute",
        left: 80,
        width: 820,
        bottom: 420,
        display: "flex",
        flexDirection: "column",
        alignItems: "flex-start",
      }}
    >
      <div
        style={{
          fontFamily: BODY,
          fontWeight: 800,
          fontSize: 34,
          letterSpacing: "0.22em",
          color: NARANJA,
          opacity: tag,
          transform: `translateX(${(1 - tag) * -40}px)`,
          textShadow: "0 2px 12px rgba(0,0,0,.8)",
          marginBottom: 6,
        }}
      >
        ACCESORIO {numero}
      </div>
      <div style={{ overflow: "hidden", paddingTop: 4 }}>
        <div
          style={{
            fontFamily: DISPLAY,
            fontSize: 118,
            lineHeight: 1.02,
            color: "white",
            textTransform: "uppercase",
            transform: `translateY(${(1 - tit) * 110}%)`,
            textShadow: "0 6px 30px rgba(0,0,0,.7)",
          }}
        >
          {titulo}
        </div>
      </div>
      <div
        style={{
          width: 220,
          height: 12,
          background: NARANJA,
          transform: `scaleX(${bar})`,
          transformOrigin: "0 50%",
          margin: "18px 0 22px",
        }}
      />
      <div
        style={{
          fontFamily: BODY,
          fontWeight: 700,
          fontSize: 44,
          color: "white",
          background: "rgba(0,0,0,.62)",
          padding: "12px 22px",
          borderLeft: `8px solid ${NARANJA}`,
          opacity: sub,
          transform: `translateY(${(1 - sub) * 24}px)`,
        }}
      >
        {subtitulo}
      </div>
    </div>
  );
};
