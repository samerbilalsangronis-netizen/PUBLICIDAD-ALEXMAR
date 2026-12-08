import React from "react";
import { AbsoluteFill } from "remotion";
import { TransitionSeries, linearTiming, type TransitionPresentation } from "@remotion/transitions";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import { fade } from "@remotion/transitions/fade";
import { flashZoom, iris } from "./transitions";
import { EscenaFrase } from "./EscenaFrase";
import { Cierre } from "./Cierre";
import "./fonts";

// Publicidad de la rama de sonido. Cortes en golpes de la música (120 BPM).
const CORTES = [0, 3.0, 4.5, 6.0, 7.5, 9.0, 10.5, 12.5, 14.5, 16.5, 20.5];
const T = 8;
const FPS = 30;
const largo = (i: number) => Math.round(CORTES[i + 1] * FPS) - Math.round(CORTES[i] * FPS);
const dur = (i: number) => largo(i) + (i < CORTES.length - 2 ? T : 0);
export const DURACION_SONIDO = Math.round(CORTES[CORTES.length - 1] * FPS);

type E = { clip: string; ante?: string; frase?: string; tam?: number; z: [number, number] };
const ESC: E[] = [
  { clip: "gancho", ante: "AUTOPERIQUITOS Y ROTULADOS ALEXMAR", frase: "¿Tu carro suena así? 🔊", tam: 118, z: [1.0, 1.12] },
  { clip: "p1", ante: "TENEMOS", frase: "Radios", tam: 150, z: [1.0, 1.08] },
  { clip: "p2", ante: "TENEMOS", frase: "Pantallas", tam: 150, z: [1.08, 1.0] },
  { clip: "p3", ante: "TENEMOS", frase: "Plantas", tam: 150, z: [1.0, 1.08] },
  { clip: "p4", ante: "TENEMOS", frase: "Cornetas", tam: 150, z: [1.08, 1.0] },
  { clip: "p5", ante: "TENEMOS", frase: "Bajos y cajones", tam: 128, z: [1.0, 1.08] },
  { clip: "p6", ante: "¡Y MUCHO MÁS!", frase: "Todo en sonido", tam: 128, z: [1.0, 1.06] },
  { clip: "i1", ante: "TÚ LO COMPRAS…", frase: "Nosotros lo instalamos", tam: 112, z: [1.0, 1.08] },
  { clip: "i2", ante: "INSTALACIÓN", frase: "Profesional", tam: 140, z: [1.06, 1.0] },
];

export const SonidoComercial: React.FC = () => {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const tr: TransitionPresentation<any>[] = [
    flashZoom(), slide({ direction: "from-right" }), slide({ direction: "from-left" }), slide({ direction: "from-right" }),
    slide({ direction: "from-left" }), wipe({ direction: "from-left" }), iris(), slide({ direction: "from-bottom" }), fade(),
  ];
  const items: React.ReactNode[] = [];
  ESC.forEach((e, i) => {
    items.push(
      <TransitionSeries.Sequence key={`s${i}`} name={e.clip} durationInFrames={dur(i)}>
        <EscenaFrase clip={`sonido/${e.clip}`} antetitulo={e.ante} frase={e.frase} tamano={e.tam ?? 140} zoomDesde={e.z[0]} zoomHasta={e.z[1]} />
      </TransitionSeries.Sequence>,
      <TransitionSeries.Transition key={`t${i}`} presentation={tr[i]} timing={linearTiming({ durationInFrames: T })} />,
    );
  });
  items.push(
    <TransitionSeries.Sequence key="cierre" name="Cierre" durationInFrames={dur(ESC.length)}>
      <Cierre clip="sonido/cierre" linea1="ESCRÍBENOS" linea2="POR WHATSAPP" sede="TOVAR · PUEBLO LLANO" />
    </TransitionSeries.Sequence>,
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>{items}</TransitionSeries>
    </AbsoluteFill>
  );
};
