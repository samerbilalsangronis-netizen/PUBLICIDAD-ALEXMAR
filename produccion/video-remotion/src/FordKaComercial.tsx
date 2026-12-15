import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from "remotion";
import { TransitionSeries, linearTiming, type TransitionPresentation } from "@remotion/transitions";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import { fade } from "@remotion/transitions/fade";
import { flashZoom } from "./transitions";
import { EscenaFrase } from "./EscenaFrase";
import { Cierre } from "./Cierre";
import { BODY, NARANJA } from "./fonts";
import "./fonts";

// Antes y después del Ford Ka (stops, faros, forros de cuero, pisos de bandeja, LED).
// Sin música: Samer le pone la suya.
const FPS = 30;
const T = 8;

type E = { clip: string; seg: number; etapa: "ANTES" | "PROCESO" | "DESPUÉS"; ante: string; frase: string; tam?: number; z: [number, number] };
export const ESC_FORDKA: E[] = [
  { clip: "antes-frente", seg: 3.0, etapa: "ANTES", ante: "AUTOPERIQUITOS Y ROTULADOS ALEXMAR", frase: "Ford Ka: antes y después", tam: 116, z: [1.0, 1.1] },
  { clip: "stop-der", seg: 1.5, etapa: "ANTES", ante: "ANTES", frase: "Stops originales", tam: 128, z: [1.08, 1.0] },
  { clip: "interior", seg: 2.0, etapa: "ANTES", ante: "ANTES", frase: "Volante y pisos gastados", tam: 112, z: [1.0, 1.08] },
  { clip: "trasero", seg: 2.0, etapa: "ANTES", ante: "ANTES", frase: "Asientos de tela", tam: 128, z: [1.08, 1.0] },
  { clip: "motor", seg: 2.0, etapa: "PROCESO", ante: "MANOS A LA OBRA", frase: "Faros y luces LED", tam: 124, z: [1.0, 1.08] },
  { clip: "equipo", seg: 2.0, etapa: "PROCESO", ante: "TÚ LO COMPRAS…", frase: "Nosotros lo instalamos", tam: 112, z: [1.06, 1.0] },
  { clip: "puerta", seg: 2.0, etapa: "PROCESO", ante: "INSTALAMOS", frase: "Bombillos LED adentro y afuera", tam: 104, z: [1.0, 1.08] },
  { clip: "forros", seg: 2.0, etapa: "PROCESO", ante: "INSTALAMOS", frase: "Forros de cuero sintético", tam: 112, z: [1.08, 1.0] },
  { clip: "desp-tablero", seg: 2.5, etapa: "DESPUÉS", ante: "ASÍ QUEDÓ", frase: "Cuero y pisos de bandeja", tam: 112, z: [1.0, 1.08] },
  { clip: "desp-volante", seg: 2.0, etapa: "DESPUÉS", ante: "DESPUÉS", frase: "Forro de volante nuevo", tam: 116, z: [1.08, 1.0] },
  { clip: "desp-trasero", seg: 2.0, etapa: "DESPUÉS", ante: "DESPUÉS", frase: "Asientos en cuero sintético", tam: 108, z: [1.0, 1.08] },
  { clip: "desp-pisos", seg: 2.0, etapa: "DESPUÉS", ante: "DESPUÉS", frase: "Pisos tipo bandeja", tam: 124, z: [1.08, 1.0] },
];
const CIERRE_SEG = 4.0;

const largo = (s: number) => Math.round(s * FPS);
const durs = [...ESC_FORDKA.map((e) => largo(e.seg)), largo(CIERRE_SEG)].map((d, i, a) => d + (i < a.length - 1 ? T : 0));
export const DURACION_FORDKA = durs.reduce((a, b) => a + b, 0) - T * (durs.length - 1);

// Etiqueta ANTES / DESPUÉS arriba a la derecha
const Etiqueta: React.FC<{ texto: string }> = ({ texto }) => {
  const f = useCurrentFrame();
  const k = interpolate(f, [4, 16], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.bezier(0.16, 1, 0.3, 1) });
  const despues = texto === "DESPUÉS";
  return (
    <div
      style={{
        position: "absolute", right: 50, top: 262, fontFamily: BODY, fontWeight: 800, fontSize: 46, letterSpacing: "0.16em",
        color: despues ? "white" : "#111", background: despues ? NARANJA : "rgba(255,255,255,.92)", padding: "14px 26px",
        borderRadius: 8, boxShadow: "0 6px 24px rgba(0,0,0,.45)", opacity: k, transform: `translateX(${(1 - k) * 60}px)`,
      }}
    >
      {texto}
    </div>
  );
};

export const FordKaComercial: React.FC = () => {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const tr: TransitionPresentation<any>[] = [
    flashZoom(), slide({ direction: "from-right" }), slide({ direction: "from-left" }), wipe({ direction: "from-left" }),
    slide({ direction: "from-right" }), slide({ direction: "from-left" }), slide({ direction: "from-right" }), flashZoom(),
    slide({ direction: "from-left" }), slide({ direction: "from-right" }), slide({ direction: "from-left" }), slide({ direction: "from-right" }),
    slide({ direction: "from-left" }), slide({ direction: "from-right" }), fade(),
  ];
  const items: React.ReactNode[] = [];
  ESC_FORDKA.forEach((e, i) => {
    items.push(
      <TransitionSeries.Sequence key={`s${i}`} name={e.clip} durationInFrames={durs[i]}>
        <EscenaFrase clip={`fordka/${e.clip}`} antetitulo={e.ante} frase={e.frase} tamano={e.tam ?? 124} zoomDesde={e.z[0]} zoomHasta={e.z[1]} />
        {e.etapa !== "PROCESO" ? <Etiqueta texto={e.etapa} /> : null}
      </TransitionSeries.Sequence>,
      <TransitionSeries.Transition key={`t${i}`} presentation={i === ESC_FORDKA.length - 1 ? fade() : tr[i]} timing={linearTiming({ durationInFrames: T })} />,
    );
  });
  items.push(
    <TransitionSeries.Sequence key="cierre" name="Cierre" durationInFrames={durs[durs.length - 1]}>
      <Cierre clip="fordka/cierre" linea1="ESCRÍBENOS" linea2="POR WHATSAPP" sede="TOVAR · PUEBLO LLANO" />
    </TransitionSeries.Sequence>,
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>{items}</TransitionSeries>
    </AbsoluteFill>
  );
};
