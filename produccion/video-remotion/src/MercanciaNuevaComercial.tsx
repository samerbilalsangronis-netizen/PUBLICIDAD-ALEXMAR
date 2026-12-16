import React from "react";
import { AbsoluteFill } from "remotion";
import { TransitionSeries, linearTiming, type TransitionPresentation } from "@remotion/transitions";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import { flashZoom, iris } from "./transitions";
import { EscenaFrase } from "./EscenaFrase";
import { Cierre } from "./Cierre";
import "./fonts";

// "Llegó mercancía nueva" (16 dic 2026). Tomas de ~4 s (Samer prefiere tomas largas). Sin música: la pone Samer.
const CORTES = [0, 3.0, 7.0, 11.0, 15.0, 19.0, 23.0, 27.0, 31.0, 35.5];
const T = 8;
const FPS = 30;
const largo = (i: number) => Math.round(CORTES[i + 1] * FPS) - Math.round(CORTES[i] * FPS);
const dur = (i: number) => largo(i) + (i < CORTES.length - 2 ? T : 0);
export const DURACION_MERCANCIA_NUEVA = Math.round(CORTES[CORTES.length - 1] * FPS);

const ESC = [
  { clip: "p1", ante: "¿YA LO VISTE?", frase: "¡Llegó mercancía nueva!", tam: 120 },
  { clip: "p2", ante: "CARGADOR DE BATERÍA", frase: "12V · 24V", tam: 140 },
  { clip: "p3", ante: "KIT LED K150 PRO", frase: "55.000 lúmenes", tam: 130 },
  { clip: "p4", ante: "BOMBILLOS LED", frase: "Para tus faros", tam: 130 },
  { clip: "p5", ante: "HALÓGENOS SCORPIONS", frase: "Carros, motos y camiones", tam: 112 },
  { clip: "p6", ante: "CARGADOR USB", frase: "Universal", tam: 140 },
  { clip: "p7", ante: "AMBIENTADOR", frase: "Black Odor", tam: 140 },
  { clip: "p8", ante: "ADITIVO PARA DIÉSEL", frase: "Gas Oil Inyectores", tam: 120 },
];

export const MercanciaNuevaComercial: React.FC = () => {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const tr: TransitionPresentation<any>[] = [
    flashZoom(), slide({ direction: "from-right" }), slide({ direction: "from-left" }), wipe({ direction: "from-left" }),
    slide({ direction: "from-right" }), slide({ direction: "from-left" }), wipe({ direction: "from-right" }), iris(),
  ];
  const items: React.ReactNode[] = [];
  ESC.forEach((e, i) => {
    const z = i % 2 === 0 ? [1.0, 1.08] : [1.08, 1.0];
    items.push(
      <TransitionSeries.Sequence key={`s${i}`} name={e.clip} durationInFrames={dur(i)}>
        <EscenaFrase clip={`mercancia2/${e.clip}`} antetitulo={e.ante} frase={e.frase} tamano={e.tam} zoomDesde={z[0]} zoomHasta={z[1]} />
      </TransitionSeries.Sequence>,
      <TransitionSeries.Transition key={`t${i}`} presentation={tr[i]} timing={linearTiming({ durationInFrames: T })} />,
    );
  });
  items.push(
    <TransitionSeries.Sequence key="cierre" name="Cierre" durationInFrames={dur(ESC.length)}>
      <Cierre clip="mercancia2/p9" linea1="ESCRÍBENOS" linea2="POR WHATSAPP" sede="TOVAR · PUEBLO LLANO" />
    </TransitionSeries.Sequence>,
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>{items}</TransitionSeries>
    </AbsoluteFill>
  );
};
