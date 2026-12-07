import React from "react";
import { AbsoluteFill } from "remotion";
import { TransitionSeries, linearTiming, springTiming, type TransitionPresentation } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import { flashZoom, iris } from "./transitions";
import { EscenaFrase } from "./EscenaFrase";
import { Cierre } from "./Cierre";
import "./fonts";

// Recorrido de la camioneta blanca: cortes en golpes de la música (120 BPM).
const CORTES = [0, 2.5, 5.0, 7.0, 9.0, 11.0, 13.0, 15.0, 19.0];
const T = 10;
const FPS = 30;
const largo = (i: number) => Math.round(CORTES[i + 1] * FPS) - Math.round(CORTES[i] * FPS);
const dur = (i: number) => largo(i) + (i < CORTES.length - 2 ? T : 0);
export const DURACION_WA26 = Math.round(CORTES[CORTES.length - 1] * FPS);

type E = { clip: string; ante?: string; frase?: string; z: [number, number] };
const ESC: E[] = [
  { clip: "c1", ante: "ESCUDERÍA ALEXMAR", frase: "¡Así quedó!", z: [1.0, 1.08] },
  { clip: "c2", ante: "CADA DETALLE", frase: "Brilla", z: [1.08, 1.0] },
  { clip: "c3", z: [1.0, 1.1] },
  { clip: "c4", ante: "PODER Y", frase: "Estilo", z: [1.1, 1.02] },
  { clip: "c5", z: [1.0, 1.1] },
  { clip: "c6", ante: "LISTA PARA", frase: "La ruta", z: [1.05, 1.12] },
  { clip: "c7", z: [1.12, 1.02] },
];

export const Wa26Comercial: React.FC = () => {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const tr: TransitionPresentation<any>[] = [
    flashZoom(), slide({ direction: "from-right" }), wipe({ direction: "from-left" }), slide({ direction: "from-bottom" }),
    iris(), wipe({ direction: "from-top-right" }), fade(),
  ];
  const items: React.ReactNode[] = [];
  ESC.forEach((e, i) => {
    items.push(
      <TransitionSeries.Sequence key={`s${i}`} name={e.clip} durationInFrames={dur(i)}>
        <EscenaFrase clip={`wa26/${e.clip}`} antetitulo={e.ante} frase={e.frase} tamano={140} zoomDesde={e.z[0]} zoomHasta={e.z[1]} />
      </TransitionSeries.Sequence>,
      <TransitionSeries.Transition key={`t${i}`} presentation={tr[i]}
        timing={i % 2 ? springTiming({ config: { damping: 200 }, durationInFrames: T }) : linearTiming({ durationInFrames: T })} />,
    );
  });
  items.push(
    <TransitionSeries.Sequence key="cierre" name="Cierre" durationInFrames={dur(ESC.length)}>
      <Cierre clip="wa26/c8" />
    </TransitionSeries.Sequence>,
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>{items}</TransitionSeries>
    </AbsoluteFill>
  );
};
