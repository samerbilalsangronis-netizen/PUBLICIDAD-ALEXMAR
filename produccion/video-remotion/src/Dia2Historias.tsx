import React from "react";
import { AbsoluteFill } from "remotion";
import { TransitionSeries, linearTiming, type TransitionPresentation } from "@remotion/transitions";
import { slide } from "@remotion/transitions/slide";
import { flashZoom } from "./transitions";
import { EscenaFrase } from "./EscenaFrase";
import { Cierre } from "./Cierre";
import "./fonts";

type E = { clip: string; ante: string; frase: string; tam?: number; f: number };
const T = 10;
const CIERRE = 105;
export const duracionHistoria = (e: E[]) => e.reduce((a, x) => a + x.f, 0) + CIERRE;

const Historia: React.FC<{ escenas: E[]; l1?: string; l2?: string }> = ({ escenas, l1 = "ABIERTOS HOY", l2 = "HASTA LAS 4 PM" }) => (
  <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
    <TransitionSeries>
      {escenas.flatMap((e, i) => [
        <TransitionSeries.Sequence key={`s${i}`} durationInFrames={e.f + T}>
          <EscenaFrase clip={`dia2/${e.clip}`} antetitulo={e.ante} frase={e.frase} tamano={e.tam ?? 124} zoomDesde={1.0} zoomHasta={1.08} />
        </TransitionSeries.Sequence>,
        <TransitionSeries.Transition key={`t${i}`} presentation={(i === 0 ? slide({ direction: "from-right" }) : flashZoom()) as TransitionPresentation<Record<string, unknown>>} timing={linearTiming({ durationInFrames: T })} />,
      ])}
      <TransitionSeries.Sequence durationInFrames={CIERRE}>
        <Cierre clip="dia2/d1" linea1={l1} linea2={l2} sede="SEDE PUEBLO LLANO" />
      </TransitionSeries.Sequence>
    </TransitionSeries>
  </AbsoluteFill>
);

export const ESC_H1: E[] = [
  { clip: "d6", ante: "DÍA 2 · VIERNES NEGRO", frase: "Instalando ahora", f: 135 },
  { clip: "d7", ante: "TÚ LO COMPRAS…", frase: "¡Nosotros lo instalamos!", tam: 112, f: 110 },
];
export const ESC_H2: E[] = [
  { clip: "d8", ante: "OTRO CLIENTE", frase: "Sale equipado", f: 95 },
  { clip: "d4", ante: "STOPS LED", frase: "Te los instalamos hoy", tam: 112, f: 85 },
];
export const Historia1: React.FC = () => <Historia escenas={ESC_H1} />;
export const Historia2: React.FC = () => <Historia escenas={ESC_H2} />;
export const ESC_H3: E[] = [
  { clip: "d2", ante: "DÍA 2 · VIERNES NEGRO", frase: "¡Última hora!", f: 85 },
  { clip: "d5", ante: "APROVECHA LAS PROMOS", frase: "Cerramos a las 4", tam: 102, f: 85 },
];
export const Historia3: React.FC = () => <Historia escenas={ESC_H3} l1="¡CORRE QUE" l2="CERRAMOS A LAS 4!" />;
