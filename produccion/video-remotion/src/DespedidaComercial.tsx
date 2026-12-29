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

// Despedida de año 2026 con la voz del jefe (voz-reel-90s.m4a, 89,7 s).
// Bloques de voz: saludo 0-14,6 · gracias 15-38 · unión 38,4-63 · despedida 63,3-89,7.
const CORTES = [0, 5.0, 10.0, 15.0, 19.5, 23.3, 27.1, 30.9, 34.7, 38.5, 41.7, 46.2, 50.5, 55.0, 59.0, 63.3, 68.0, 70.1, 73.3, 77.8, 83.5, 93.0];
const T = 8;
const FPS = 30;
const largo = (i: number) => Math.round(CORTES[i + 1] * FPS) - Math.round(CORTES[i] * FPS);
const dur = (i: number) => largo(i) + (i < CORTES.length - 2 ? T : 0);
export const DURACION_DESPEDIDA = Math.round(CORTES[CORTES.length - 1] * FPS);

type E = { clip: string; ante?: string; frase?: string; tam?: number; z: [number, number] };
const ESC: E[] = [
  { clip: "s01", ante: "AUTOPERIQUITOS Y ROTULADOS", frase: "¡Hola, familia!", tam: 140, z: [1.0, 1.06] },
  { clip: "s02", ante: "LES DESEAMOS UNA", frase: "Feliz Navidad", tam: 150, z: [1.06, 1.0] },
  { clip: "s03", ante: "Y UN BENDECIDO", frase: "Próspero 2027", tam: 150, z: [1.0, 1.06] },
  { clip: "s04", ante: "GRACIAS A NUESTROS", frase: "Clientes", tam: 160, z: [1.06, 1.0] },
  { clip: "s05", ante: "A NUESTRO EQUIPO", frase: "Segunda familia", tam: 130, z: [1.0, 1.06] },
  { clip: "s06", z: [1.06, 1.0] },
  { clip: "s07", z: [1.0, 1.06] },
  { clip: "s08", z: [1.06, 1.0] },
  { clip: "s09", ante: "Y A TODOS LOS QUE NOS", frase: "Recomendaron", tam: 140, z: [1.0, 1.06] },
  { clip: "s10", ante: "EN ESTA NAVIDAD", frase: "Pedimos unión", tam: 140, z: [1.06, 1.0] },
  { clip: "s11", z: [1.0, 1.06] },
  { clip: "s12", z: [1.06, 1.0] },
  { clip: "s13", ante: "POR LA FAMILIA VENEZOLANA", frase: "Aquí y lejos", tam: 150, z: [1.0, 1.04] },
  { clip: "s14", ante: "QUE NO SE NOS APAGUE", frase: "La esperanza", tam: 150, z: [1.06, 1.0] },
  { clip: "s15", ante: "JUNTOS SIEMPRE", frase: "Salimos adelante", tam: 130, z: [1.0, 1.04] },
  { clip: "s16", ante: "GRACIAS POR ESTE", frase: "2026", tam: 170, z: [1.06, 1.0] },
  { clip: "s17", z: [1.0, 1.06] },
  { clip: "s18", ante: "DE PARTE DE TODA LA", frase: "Familia ALEXMAR", tam: 130, z: [1.06, 1.0] },
  { clip: "s19", ante: "¡FELIZ AÑO NUEVO!", frase: "¡Feliz 2027!", tam: 160, z: [1.0, 1.03] },
  { clip: "s20", z: [1.0, 1.0] },
];

export const DespedidaComercial: React.FC = () => {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const tr: TransitionPresentation<any>[] = [
    fade(), slide({ direction: "from-right" }), flashZoom(), slide({ direction: "from-left" }), slide({ direction: "from-right" }),
    slide({ direction: "from-left" }), slide({ direction: "from-right" }), slide({ direction: "from-left" }), iris(), wipe({ direction: "from-left" }),
    slide({ direction: "from-right" }), slide({ direction: "from-left" }), fade(), wipe({ direction: "from-right" }), fade(),
    slide({ direction: "from-right" }), slide({ direction: "from-left" }), fade(), fade(), fade(),
  ];
  const items: React.ReactNode[] = [];
  ESC.forEach((e, i) => {
    items.push(
      <TransitionSeries.Sequence key={`s${i}`} name={e.clip} durationInFrames={dur(i)}>
        <EscenaFrase clip={`despedida/${e.clip}`} antetitulo={e.ante} frase={e.frase} tamano={e.tam ?? 130} zoomDesde={e.z[0]} zoomHasta={e.z[1]} />
      </TransitionSeries.Sequence>,
      <TransitionSeries.Transition key={`t${i}`} presentation={tr[i]} timing={linearTiming({ durationInFrames: T })} />,
    );
  });
  items.push(
    <TransitionSeries.Sequence key="cierre" name="Cierre" durationInFrames={dur(ESC.length)}>
      <Cierre clip="despedida/cierre" linea1="FELIZ NAVIDAD" linea2="Y PRÓSPERO 2027" sede="TOVAR · PUEBLO LLANO" />
    </TransitionSeries.Sequence>,
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>{items}</TransitionSeries>
    </AbsoluteFill>
  );
};
