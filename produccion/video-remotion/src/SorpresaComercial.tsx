import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Video } from "@remotion/media";
import { TransitionSeries, linearTiming, type TransitionPresentation } from "@remotion/transitions";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import { flashZoom } from "./transitions";
import { EscenaFrase } from "./EscenaFrase";
import { Cierre } from "./Cierre";
import { BODY, DISPLAY, NARANJA } from "./fonts";

const FPS = 30;
const T = 10;
const CORTES = [0, 13.2, 14.8, 16.4, 20.4];
const largo = (i: number) => Math.round(CORTES[i + 1] * FPS) - Math.round(CORTES[i] * FPS);
const dur = (i: number) => largo(i) + (i < CORTES.length - 2 ? T : 0);
export const DURACION_SORPRESA = Math.round(CORTES[CORTES.length - 1] * FPS);

// Subtítulos (segundos dentro de la toma de papá). [desde, hasta, línea1, línea2?, resaltado?]
type Sub = { a: number; b: number; l1: string; l2?: string; hot?: boolean };
const SUBS: Sub[] = [
  { a: 0.0, b: 1.5, l1: "¡HOLA A TODOS", l2: "NUESTROS CLIENTES" },
  { a: 1.5, b: 3.1, l1: "DE PUEBLO LLANO!" },
  { a: 3.2, b: 4.8, l1: "LES HAGO UNA", l2: "CORDIAL INVITACIÓN" },
  { a: 4.85, b: 6.0, l1: "EL PRIMER CLIENTE", l2: "QUE LLEGUE" },
  { a: 6.0, b: 7.7, l1: "Y ME MUESTRE", l2: "ESTE VIDEO", hot: true },
  { a: 7.8, b: 10.2, l1: "¡VA A TENER UN", l2: "REGALO SORPRESA! 🎁", hot: true },
  { a: 10.3, b: 11.9, l1: "¡ESTARÁ ACÁ!" },
  { a: 12.0, b: 13.6, l1: "¡TE ESPERAMOS!" },
];

const Subtitulo: React.FC<{ s: Sub }> = ({ s }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  if (t < s.a || t >= s.b) return null;
  const p = spring({ frame: frame - Math.round(s.a * fps), fps, config: { damping: 14, stiffness: 180 } });
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top: 1180, display: "flex", flexDirection: "column", alignItems: "center",
      transform: `scale(${0.8 + 0.2 * p})`, opacity: Math.min(1, p * 1.5) }}>
      <div style={{ fontFamily: DISPLAY, fontSize: 96, lineHeight: 1.05, color: "white", textAlign: "center",
        WebkitTextStroke: "3px black", paintOrder: "stroke fill", textShadow: "0 6px 24px rgba(0,0,0,.85)" }}>{s.l1}</div>
      {s.l2 ? (
        <div style={{ marginTop: 10, fontFamily: DISPLAY, fontSize: 104, lineHeight: 1.05, textAlign: "center",
          color: "white", background: s.hot ? NARANJA : "transparent", padding: s.hot ? "4px 28px" : 0,
          WebkitTextStroke: s.hot ? "0" : "3px black", paintOrder: "stroke fill",
          textShadow: s.hot ? "none" : "0 6px 24px rgba(0,0,0,.85)" }}>{s.l2}</div>
      ) : null}
    </div>
  );
};

const TomaPapa: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const zoom = interpolate(frame, [0, durationInFrames], [1.0, 1.06], { easing: Easing.inOut(Easing.quad) });
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <AbsoluteFill style={{ transform: `scale(${zoom})`, transformOrigin: "50% 35%" }}>
        <Video src={staticFile("clips/sorpresa/papa.mp4")} muted objectFit="cover" style={{ width: "100%", height: "100%" }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,.35) 0%, rgba(0,0,0,0) 20%, rgba(0,0,0,0) 55%, rgba(0,0,0,.45) 85%)" }} />
      <Img src={staticFile("logo-alexmar.png")} style={{ position: "absolute", left: 50, top: 200, width: 300 }} />
      <div style={{ position: "absolute", right: 50, top: 250, padding: "10px 22px", background: NARANJA, fontFamily: BODY,
        fontWeight: 800, fontSize: 34, letterSpacing: "0.12em", color: "white" }}>DINÁMICA SORPRESA 🎁</div>
      {SUBS.map((s, i) => <Subtitulo key={i} s={s} />)}
    </AbsoluteFill>
  );
};

export const SorpresaComercial: React.FC = () => {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const tr: TransitionPresentation<any>[] = [flashZoom(), slide({ direction: "from-right" }), wipe({ direction: "from-left" })];
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>
        <TransitionSeries.Sequence name="Papa" durationInFrames={dur(0)}><TomaPapa /></TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={tr[0]} timing={linearTiming({ durationInFrames: T })} />
        <TransitionSeries.Sequence name="Broll1" durationInFrames={dur(1)}>
          <EscenaFrase clip="dia2/d3" antetitulo="MUESTRA ESTE VIDEO" frase="¡Solo el primero!" tamano={124} zoomDesde={1.0} zoomHasta={1.1} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={tr[1]} timing={linearTiming({ durationInFrames: T })} />
        <TransitionSeries.Sequence name="Broll2" durationInFrames={dur(2)}>
          <EscenaFrase clip="dia2/d5" antetitulo="Y LLÉVATE UN" frase="Regalo sorpresa" tamano={124} zoomDesde={1.05} zoomHasta={1.12} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={tr[2]} timing={linearTiming({ durationInFrames: T })} />
        <TransitionSeries.Sequence name="Cierre" durationInFrames={dur(3)}>
          <Cierre clip="dia2/d1" linea1="MUESTRA ESTE VIDEO" linea2="Y GANA TU SORPRESA" sede="SEDE PUEBLO LLANO" tamano={84} />
        </TransitionSeries.Sequence>
      </TransitionSeries>
    </AbsoluteFill>
  );
};
