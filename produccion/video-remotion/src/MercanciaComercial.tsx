import React from "react";
import { AbsoluteFill } from "remotion";
import { TransitionSeries, linearTiming, type TransitionPresentation } from "@remotion/transitions";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import { flashZoom } from "./transitions";
import { EscenaFrase } from "./EscenaFrase";
import { Cierre } from "./Cierre";
import "./fonts";

// Cortes en golpes de la música (120 BPM).
const CORTES = [0, 3.5, 6.5, 9.5, 13.5];
const T = 10;
const FPS = 30;
const largo = (i: number) => Math.round(CORTES[i + 1] * FPS) - Math.round(CORTES[i] * FPS);
const dur = (i: number) => largo(i) + (i < CORTES.length - 2 ? T : 0);
export const DURACION_MERCANCIA = Math.round(CORTES[CORTES.length - 1] * FPS);

const ESC = [
  { clip: "p1", ante: "LLEGANDO AHORA", frase: "¡Mercancía nueva!", tam: 124 },
  { clip: "p2", ante: "CORNETAS PIONEER", frase: "750 W máx.", tam: 140 },
  { clip: "p3", ante: "16 CM · 6 PULGADAS", frase: "4 vías", tam: 140 },
];

export const MercanciaComercial: React.FC = () => {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const tr: TransitionPresentation<any>[] = [slide({ direction: "from-right" }), wipe({ direction: "from-left" }), flashZoom()];
  const items: React.ReactNode[] = [];
  ESC.forEach((e, i) => {
    items.push(
      <TransitionSeries.Sequence key={`s${i}`} name={e.clip} durationInFrames={dur(i)}>
        <EscenaFrase clip={`mercancia/${e.clip}`} antetitulo={e.ante} frase={e.frase} tamano={e.tam} zoomDesde={1.0} zoomHasta={1.1} />
      </TransitionSeries.Sequence>,
      <TransitionSeries.Transition key={`t${i}`} presentation={tr[i]} timing={linearTiming({ durationInFrames: T })} />,
    );
  });
  items.push(
    <TransitionSeries.Sequence key="cierre" name="Cierre" durationInFrames={dur(ESC.length)}>
      <Cierre clip="mercancia/p4" linea1="¡LLEGÓ MERCANCÍA!" linea2="VEN POR LAS TUYAS" />
    </TransitionSeries.Sequence>,
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>{items}</TransitionSeries>
    </AbsoluteFill>
  );
};
