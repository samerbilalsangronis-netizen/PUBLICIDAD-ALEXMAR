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

// Cortes en golpes de la música (120 BPM, golpe cada 0,5 s).
const CORTES = [0, 3.5, 6.0, 8.5, 11.0, 13.5, 18.0, 21.5, 24.5, 29.0];
const T = 10;
const FPS = 30;
const largo = (i: number) => Math.round(CORTES[i + 1] * FPS) - Math.round(CORTES[i] * FPS);
const dur = (i: number) => largo(i) + (i < CORTES.length - 2 ? T : 0);
export const DURACION_DIA2 = Math.round(CORTES[CORTES.length - 1] * FPS);

type E = { clip: string; ante?: string; frase?: string; tam?: number; z?: [number, number] };
const ESCENAS: E[] = [
  { clip: "d1", ante: "DÍA 2 · VIERNES NEGRO", frase: "¡Ya abrimos!", z: [1.0, 1.05] },
  { clip: "d2", ante: "TENEMOS", frase: "Sonido" },
  { clip: "d3", ante: "TENEMOS", frase: "Luces LED" },
  { clip: "d4", ante: "PARA TU CAMIÓN", frase: "Stops LED" },
  { clip: "d5", ante: "Y MUCHO MÁS", frase: "Faros y accesorios", tam: 116 },
  { clip: "d6", ante: "TÚ LO COMPRAS…", frase: "¡Nosotros lo instalamos!", tam: 112, z: [1.05, 1.12] },
  { clip: "d7", ante: "INSTALANDO AHORA", frase: "En Pueblo Llano", tam: 120 },
  { clip: "d8", ante: "DÍA 2 · VIERNES NEGRO", frase: "Aprovecha", z: [1.0, 1.06] },
];
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const TRANS: Array<() => TransitionPresentation<any>> = [
  () => slide({ direction: "from-right" }), () => wipe({ direction: "from-left" }), () => slide({ direction: "from-bottom" }),
  () => wipe({ direction: "from-top-right" }), () => flashZoom(), () => slide({ direction: "from-left" }), () => fade(), () => iris(),
];

export const Dia2Comercial: React.FC = () => {
  const items: React.ReactNode[] = [];
  ESCENAS.forEach((e, i) => {
    items.push(
      <TransitionSeries.Sequence key={`s${i}`} name={e.clip} durationInFrames={dur(i)}>
        <EscenaFrase clip={`dia2/${e.clip}`} antetitulo={e.ante} frase={e.frase} tamano={e.tam ?? 132}
          zoomDesde={e.z?.[0] ?? 1.0} zoomHasta={e.z?.[1] ?? 1.08} />
      </TransitionSeries.Sequence>,
    );
    items.push(
      <TransitionSeries.Transition key={`t${i}`} presentation={TRANS[i]()}
        timing={i % 2 ? springTiming({ config: { damping: 200 }, durationInFrames: T }) : linearTiming({ durationInFrames: T })} />,
    );
  });
  items.push(
    <TransitionSeries.Sequence key="cierre" name="Cierre" durationInFrames={dur(ESCENAS.length)}>
      <Cierre clip="dia2/d9" linea1="TÚ LO COMPRAS," linea2="NOSOTROS LO INSTALAMOS" sede="SEDE PUEBLO LLANO" tamano={84} />
    </TransitionSeries.Sequence>,
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>{items}</TransitionSeries>
    </AbsoluteFill>
  );
};
