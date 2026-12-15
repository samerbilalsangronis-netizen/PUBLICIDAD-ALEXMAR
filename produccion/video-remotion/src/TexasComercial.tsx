import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { TransitionSeries, linearTiming, type TransitionPresentation } from "@remotion/transitions";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import { fade } from "@remotion/transitions/fade";
import { flashZoom, iris } from "./transitions";
import { EscenaFrase } from "./EscenaFrase";
import { Cierre } from "./Cierre";
import { BODY, DISPLAY, NARANJA } from "./fonts";

// Emblemas Texas Edition. Cortes en golpes de la música (120 BPM).
const CORTES = [0, 3.5, 5.5, 7.5, 9.0, 10.5, 12.0, 13.5, 16.0, 20.0];
const T = 8;
const FPS = 30;
const largo = (i: number) => Math.round(CORTES[i + 1] * FPS) - Math.round(CORTES[i] * FPS);
const dur = (i: number) => largo(i) + (i < CORTES.length - 2 ? T : 0);
export const DURACION_TEXAS = Math.round(CORTES[CORTES.length - 1] * FPS);

const ease = Easing.bezier(0.16, 1, 0.3, 1);

// Texto inferior: antetítulo naranja, título Anton y subtítulo en caja oscura.
const Textos: React.FC<{ ante: string; titulo: string; sub?: string; tam?: number }> = ({ ante, titulo, sub, tam = 120 }) => {
  const f = useCurrentFrame() - 10;
  const k = (a: number, b: number) => interpolate(f, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });
  const tag = k(0, 10);
  const tit = k(3, 15);
  const bar = k(8, 20);
  const s = k(12, 24);
  return (
    <div style={{ position: "absolute", left: 80, width: 900, bottom: 400, display: "flex", flexDirection: "column", alignItems: "flex-start" }}>
      <div style={{ fontFamily: BODY, fontWeight: 800, fontSize: 38, letterSpacing: "0.2em", color: NARANJA, opacity: tag, transform: `translateX(${(1 - tag) * -40}px)`, textShadow: "0 2px 12px rgba(0,0,0,.8)", marginBottom: 6 }}>
        {ante}
      </div>
      <div style={{ overflow: "hidden", paddingTop: 4 }}>
        <div style={{ fontFamily: DISPLAY, fontSize: tam, lineHeight: 1.02, color: "white", textTransform: "uppercase", transform: `translateY(${(1 - tit) * 110}%)`, textShadow: "0 6px 30px rgba(0,0,0,.7)" }}>
          {titulo}
        </div>
      </div>
      <div style={{ width: 220, height: 12, background: NARANJA, transform: `scaleX(${bar})`, transformOrigin: "0 50%", margin: "18px 0 22px" }} />
      {sub ? (
        <div style={{ fontFamily: BODY, fontWeight: 700, fontSize: 42, color: "white", background: "rgba(0,0,0,.62)", padding: "12px 22px", borderLeft: `8px solid ${NARANJA}`, opacity: s, transform: `translateY(${(1 - s) * 24}px)` }}>
          {sub}
        </div>
      ) : null}
    </div>
  );
};

// Lámina de un emblema: fondo desenfocado de la foto real + recorte del emblema que entra girando, con brillo.
const EscenaEmblema: React.FC<{ img: string; fondo: string; ante: string; titulo: string; sub: string }> = ({ img, fondo, ante, titulo, sub }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const ent = spring({ frame: frame - 2, fps, config: { damping: 14, stiffness: 110 } });
  const brillo = interpolate(frame, [14, 34], [-40, 140], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const flota = interpolate(frame, [0, durationInFrames], [1.0, 1.05]);
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <AbsoluteFill style={{ transform: `scale(${1.2 * flota})` }}>
        <Img src={staticFile(`clips/texas/${fondo}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", filter: "blur(28px) brightness(.45) saturate(1.2)" }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,.5) 0%, rgba(0,0,0,0) 25%, rgba(0,0,0,0) 45%, rgba(0,0,0,.8) 78%, rgba(0,0,0,.9) 100%)" }} />
      <div style={{ position: "absolute", left: 40, top: 690, width: 1000, perspective: 1400 }}>
        <div
          style={{
            position: "relative", borderRadius: 26, overflow: "hidden", boxShadow: "0 30px 80px rgba(0,0,0,.75)", border: `4px solid ${NARANJA}`,
            transform: `rotateY(${(1 - ent) * 38}deg) scale(${(0.8 + 0.2 * ent) * flota})`, opacity: Math.min(1, ent * 1.6),
          }}
        >
          <Img src={staticFile(`clips/texas/${img}.jpg`)} style={{ width: "100%", display: "block" }} />
          <div style={{ position: "absolute", inset: 0, background: `linear-gradient(105deg, rgba(255,255,255,0) ${brillo - 18}%, rgba(255,255,255,.55) ${brillo}%, rgba(255,255,255,0) ${brillo + 18}%)`, mixBlendMode: "screen" }} />
        </div>
      </div>
      <Img src={staticFile("logo-alexmar.png")} style={{ position: "absolute", left: 50, top: 240, width: 340 }} />
      <Textos ante={ante} titulo={titulo} sub={sub} />
    </AbsoluteFill>
  );
};

// Foto real a pantalla completa con Ken Burns.
const EscenaFoto: React.FC<{ img: string; ante: string; titulo: string; sub?: string; tam?: number }> = ({ img, ante, titulo, sub, tam }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const z = interpolate(frame, [0, durationInFrames], [1.12, 1.0]);
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <AbsoluteFill style={{ transform: `scale(${z})` }}>
        <Img src={staticFile(`clips/texas/${img}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", filter: "contrast(1.05) saturate(1.1)" }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,.45) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 40%, rgba(0,0,0,.8) 75%, rgba(0,0,0,.9) 100%)" }} />
      <Img src={staticFile("logo-alexmar.png")} style={{ position: "absolute", left: 50, top: 240, width: 340 }} />
      <Textos ante={ante} titulo={titulo} sub={sub} tam={tam} />
    </AbsoluteFill>
  );
};

const EMBLEMAS = [
  { img: "bandera", fondo: "f6", titulo: "Bandera USA", sub: "Letras cromadas + barra con bandera" },
  { img: "rojo", fondo: "f5", titulo: "Cromado y rojo", sub: "Letras cromadas + barra roja" },
  { img: "negro-cromado", fondo: "f4", titulo: "Cromado y negro", sub: "Letras cromadas + barra negra" },
  { img: "bandera-bn", fondo: "f4", titulo: "Bandera negra", sub: "Bandera en blanco y negro" },
  { img: "negro-total", fondo: "f3", titulo: "Negro total", sub: "Todo en negro brillante" },
];

export const TexasComercial: React.FC = () => {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const tr: TransitionPresentation<any>[] = [
    flashZoom(), wipe({ direction: "from-left" }), slide({ direction: "from-right" }), slide({ direction: "from-left" }),
    slide({ direction: "from-right" }), slide({ direction: "from-left" }), iris(), fade(),
  ];
  const escenas: { name: string; el: React.ReactNode }[] = [
    { name: "gancho", el: <EscenaFrase clip="texas/gancho" antetitulo="AUTOPERIQUITOS ALEXMAR" frase="¿Tu camioneta pasa desapercibida?" tamano={104} zoomDesde={1.0} zoomHasta={1.06} /> },
    { name: "llegaron", el: <EscenaFoto img="f1" ante="¡LLEGARON!" titulo="Emblemas Texas Edition" sub="5 modelos disponibles" tam={112} /> },
    ...EMBLEMAS.map((e, i) => ({
      name: e.img,
      el: <EscenaEmblema img={e.img} fondo={e.fondo} ante={`MODELO ${i + 1} DE ${EMBLEMAS.length}`} titulo={e.titulo} sub={e.sub} />,
    })),
    { name: "instala", el: <EscenaFrase clip="texas/instala" antetitulo="TÚ LO COMPRAS…" frase="Nosotros lo instalamos" tamano={112} zoomDesde={1.05} zoomHasta={1.3} origen="53% 45%" /> },
  ];
  const items: React.ReactNode[] = [];
  escenas.forEach((e, i) => {
    items.push(
      <TransitionSeries.Sequence key={`s${i}`} name={e.name} durationInFrames={dur(i)}>
        {e.el}
      </TransitionSeries.Sequence>,
      <TransitionSeries.Transition key={`t${i}`} presentation={tr[i]} timing={linearTiming({ durationInFrames: T })} />,
    );
  });
  items.push(
    <TransitionSeries.Sequence key="cierre" name="Cierre" durationInFrames={dur(escenas.length)}>
      <Cierre clip="texas/cierre" linea1="ESCRÍBENOS" linea2="POR WHATSAPP" sede="TOVAR · PUEBLO LLANO" />
    </TransitionSeries.Sequence>,
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>{items}</TransitionSeries>
    </AbsoluteFill>
  );
};
