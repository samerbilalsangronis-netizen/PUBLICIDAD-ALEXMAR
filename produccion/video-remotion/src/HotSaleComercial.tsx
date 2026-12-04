import React from "react";
import { AbsoluteFill } from "remotion";
import { TransitionSeries, linearTiming, springTiming, type TransitionPresentation } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import { clockWipe } from "@remotion/transitions/clock-wipe";
import { flashZoom, iris } from "./transitions";
import { EscenaFrase } from "./EscenaFrase";
import { Cierre } from "./Cierre";
import "./fonts";

// Cortes cuadrados con la nota de voz (segundos donde empieza cada escena).
// Escena 1 con la voz en vivo del video (labios sincronizados); la nota de voz entra en 4,0 s
// desde su segundo 7,4 ("Muchos de nuestros clientes…"), así que el resto va corrido 3,4 s.
const DESFASE = 3.4;
const CORTES = [0, 4.0, ...[12.0, 16.9, 20.2, 25.0, 30.4, 34.2, 36.5, 39.8, 45.0, 51.4, 55.4, 60.2].map((t) => +(t - DESFASE).toFixed(2))];
const T = 10;
const FPS = 30;
const largo = (i: number) => Math.round(CORTES[i + 1] * FPS) - Math.round(CORTES[i] * FPS);
const dur = (i: number) => largo(i) + (i < CORTES.length - 2 ? T : 0);
export const DURACION_HOTSALE = Math.round(CORTES[CORTES.length - 1] * FPS);

type E = { clip: string; ante?: string; frase?: string; tam?: number; z?: [number, number]; o?: string };
const ESCENAS: E[] = [
  { clip: "s01", ante: "¡ATENCIÓN!", frase: "Pueblo Llano", z: [1.0, 1.04] },
  { clip: "s02", z: [1.05, 1.12] },
  { clip: "s03", ante: "¿NO PUDISTE LLEGAR AL", frase: "Viernes Negro?", tam: 120 },
  { clip: "s04", z: [1.0, 1.1] },
  { clip: "s05", ante: "¡EXTENDEMOS LA PROMO!", frase: "Hasta mañana sábado", tam: 116 },
  { clip: "s06", ante: "UN DÍA MÁS PARA", frase: "Ofertas y descuentos", tam: 112 },
  { clip: "s07", ante: "EQUIPA TU", frase: "Vehículo" },
  { clip: "s08", ante: "Y TU", frase: "Camión", z: [1.0, 1.1] },
  { clip: "s09", ante: "UN TOQUE ESPECIAL DE", frase: "Belleza" },
  { clip: "s10", ante: "SEDE PUEBLO LLANO", frase: "Autoperiquitos y Rotulados ALEXMAR", tam: 96 },
  { clip: "s11", ante: "PORQUE UN SOLO DÍA", frase: "No fue suficiente", tam: 120 },
  { clip: "s12", ante: "USTEDES PIDIERON", frase: "Dos días", z: [1.0, 1.08] },
];
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const TRANS: Array<() => TransitionPresentation<any>> = [
  () => flashZoom(), () => slide({ direction: "from-right" }), () => wipe({ direction: "from-left" }),
  () => fade(), () => clockWipe({ width: 1080, height: 1920 }), () => slide({ direction: "from-bottom" }),
  () => flashZoom(), () => wipe({ direction: "from-top-right" }), () => fade(), () => iris(), () => slide({ direction: "from-left" }),
  () => iris(),
];

export const HotSaleComercial: React.FC = () => {
  const items: React.ReactNode[] = [];
  ESCENAS.forEach((e, i) => {
    items.push(
      <TransitionSeries.Sequence key={`s${i}`} name={e.clip} durationInFrames={dur(i)}>
        <EscenaFrase clip={`hotsale/${e.clip}`} antetitulo={e.ante} frase={e.frase} tamano={e.tam ?? 132}
          zoomDesde={e.z?.[0] ?? 1.0} zoomHasta={e.z?.[1] ?? 1.06} origen={e.o ?? "50% 50%"} />
      </TransitionSeries.Sequence>,
    );
    items.push(
      <TransitionSeries.Transition key={`t${i}`} presentation={TRANS[i]()}
        timing={i % 2 ? springTiming({ config: { damping: 200 }, durationInFrames: T }) : linearTiming({ durationInFrames: T })} />,
    );
  });
  items.push(
    <TransitionSeries.Sequence key="cierre" name="Cierre" durationInFrames={dur(ESCENAS.length)}>
      <Cierre clip="hotsale/s13" linea1="¡UN DÍA MÁS!" linea2="TE ESPERAMOS" sede="SEDE PUEBLO LLANO" />
    </TransitionSeries.Sequence>,
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>{items}</TransitionSeries>
    </AbsoluteFill>
  );
};
