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

// Grúa Ford Super Duty: luces policiales, barra LED, colectera, luces de plataforma y laterales, copas, rotulado.
// Sin música: Samer le pone la suya. Placa difuminada en "parrilla" y "barra".
const FPS = 30;
const T = 8;

type E = { clip: string; seg: number; ante: string; frase: string; tam?: number; z: [number, number] };
export const ESC_GRUA: E[] = [
  { clip: "gancho", seg: 3.0, ante: "GRÚA FORD SUPER DUTY", frase: "¿Te ven llegar?", tam: 150, z: [1.0, 1.1] },
  { clip: "taller", seg: 2.5, ante: "MANOS A LA OBRA", frase: "Así llegó al taller", tam: 118, z: [1.0, 1.06] },
  { clip: "parrilla", seg: 4.0, ante: "INSTALAMOS", frase: "Luces policiales de parrilla", tam: 112, z: [1.08, 1.0] },
  { clip: "barra", seg: 4.5, ante: "INSTALAMOS", frase: "Barra LED", tam: 140, z: [1.0, 1.08] },
  { clip: "colectera", seg: 2.0, ante: "REPARAMOS", frase: "Colectera policial", tam: 124, z: [1.08, 1.0] },
  { clip: "plataforma", seg: 5.0, ante: "INSTALAMOS", frase: "Luces de plataforma", tam: 124, z: [1.0, 1.08] },
  { clip: "control", seg: 4.5, ante: "INSTALAMOS", frase: "Control de luces", tam: 128, z: [1.08, 1.0] },
  { clip: "laterales", seg: 4.5, ante: "INSTALAMOS", frase: "Luces laterales", tam: 128, z: [1.0, 1.08] },
  { clip: "copas1", seg: 4.0, ante: "COLOCAMOS", frase: "Copas cromadas", tam: 132, z: [1.08, 1.0] },
  { clip: "copas2", seg: 3.5, ante: "ADELANTE Y ATRÁS", frase: "Copas cromadas", tam: 132, z: [1.0, 1.08] },
  { clip: "rotulado", seg: 4.0, ante: "TAMBIÉN HACEMOS", frase: "Rotulado", tam: 140, z: [1.06, 1.0] },
  { clip: "quedo", seg: 4.0, ante: "ASÍ QUEDÓ", frase: "Lista para trabajar", tam: 124, z: [1.0, 1.08] },
  { clip: "instalamos", seg: 4.0, ante: "TÚ LO COMPRAS…", frase: "Nosotros lo instalamos", tam: 112, z: [1.08, 1.0] },
];
const CIERRE_SEG = 5.0;

const largo = (s: number) => Math.round(s * FPS);
const durs = [...ESC_GRUA.map((e) => largo(e.seg)), largo(CIERRE_SEG)].map((d, i, a) => d + (i < a.length - 1 ? T : 0));
export const DURACION_GRUA = durs.reduce((a, b) => a + b, 0) - T * (durs.length - 1);

export const GruaComercial: React.FC = () => {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const tr: TransitionPresentation<any>[] = [
    flashZoom(), slide({ direction: "from-left" }), slide({ direction: "from-right" }), wipe({ direction: "from-left" }), slide({ direction: "from-left" }),
    slide({ direction: "from-right" }), wipe({ direction: "from-right" }), slide({ direction: "from-left" }), slide({ direction: "from-right" }),
    iris(), slide({ direction: "from-left" }), wipe({ direction: "from-left" }), fade(),
  ];
  const items: React.ReactNode[] = [];
  ESC_GRUA.forEach((e, i) => {
    items.push(
      <TransitionSeries.Sequence key={`s${i}`} name={e.clip} durationInFrames={durs[i]}>
        <EscenaFrase clip={`grua/${e.clip}`} antetitulo={e.ante} frase={e.frase} tamano={e.tam ?? 124} zoomDesde={e.z[0]} zoomHasta={e.z[1]} />
      </TransitionSeries.Sequence>,
      <TransitionSeries.Transition key={`t${i}`} presentation={tr[i]} timing={linearTiming({ durationInFrames: T })} />,
    );
  });
  items.push(
    <TransitionSeries.Sequence key="cierre" name="Cierre" durationInFrames={durs[durs.length - 1]}>
      <Cierre clip="grua/cierre" linea1="ESCRÍBENOS" linea2="POR WHATSAPP" sede="TOVAR · PUEBLO LLANO" />
    </TransitionSeries.Sequence>,
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>{items}</TransitionSeries>
    </AbsoluteFill>
  );
};
