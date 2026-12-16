import React from "react";
import { AbsoluteFill, random, useCurrentFrame, useVideoConfig } from "remotion";
import { TransitionSeries, linearTiming, type TransitionPresentation } from "@remotion/transitions";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import { fade } from "@remotion/transitions/fade";
import { iris } from "./transitions";
import { EscenaFrase } from "./EscenaFrase";
import { Cierre } from "./Cierre";
import "./fonts";

// La toma del equipo (IA, dron alejándose) se parte en equipo-a y equipo-b, unidas con fade.
// Saludo de fin de año para el locutor. Los cortes siguen la nota de voz (45 s).
const CORTES = [0, 4.5, 9.0, 13.0, 16.5, 20.5, 24.5, 28.0, 36.0, 40.0, 45.1];
const T = 10;
const FPS = 30;
const largo = (i: number) => Math.round(CORTES[i + 1] * FPS) - Math.round(CORTES[i] * FPS);
const dur = (i: number) => largo(i) + (i < CORTES.length - 2 ? T : 0);
export const DURACION_LOCUTOR = Math.round(CORTES[CORTES.length - 1] * FPS);

type E = { clip: string; ante?: string; frase?: string; tam?: number; z: [number, number] };
const ESC: E[] = [
  { clip: "s0", ante: "AUTOPERIQUITOS ALEXMAR", frase: "¡Gracias!", tam: 170, z: [1.0, 1.08] },
  { clip: "s1", ante: "A TODOS NUESTROS", frase: "Clientes y amigos", tam: 120, z: [1.08, 1.0] },
  { clip: "s2", ante: "GRACIAS POR SU", frase: "Preferencia", tam: 140, z: [1.0, 1.08] },
  { clip: "s3", ante: "QUE ESTAS FIESTAS TRAIGAN", frase: "Amor y unión", tam: 140, z: [1.08, 1.0] },
  { clip: "s4", ante: "A SUS HOGARES", frase: "Paz y esperanza", tam: 130, z: [1.0, 1.08] },
  { clip: "s5", ante: "QUE EL 2027 LLEGUE CON", frase: "Salud y prosperidad", tam: 112, z: [1.08, 1.0] },
  { clip: "s6", ante: "Y MUCHOS", frase: "Caminos por recorrer", tam: 108, z: [1.0, 1.08] },
  { clip: "equipo-a", ante: "JUNTO A NUESTRO EQUIPO", frase: "¡Feliz Navidad!", tam: 140, z: [1.0, 1.0] },
  { clip: "equipo-b", ante: "SEDE PRINCIPAL TOVAR", frase: "Sucursal Pueblo Llano", tam: 96, z: [1.0, 1.0] },
];

// Nieve suave encima de todo el video.
const Nieve: React.FC = () => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const copos = Array.from({ length: 55 }, (_, i) => {
    const x0 = random(`x${i}`) * width;
    const vel = 1.2 + random(`v${i}`) * 2.2;
    const tam = 4 + random(`t${i}`) * 9;
    const y = ((random(`y${i}`) * (height + 100) + frame * vel) % (height + 100)) - 50;
    const x = x0 + Math.sin((frame + i * 20) / 35) * 25;
    return <div key={i} style={{ position: "absolute", left: x, top: y, width: tam, height: tam, borderRadius: "50%", background: "white", opacity: 0.35 + random(`o${i}`) * 0.45, filter: "blur(1px)" }} />;
  });
  return <AbsoluteFill style={{ pointerEvents: "none" }}>{copos}</AbsoluteFill>;
};

export const LocutorComercial: React.FC = () => {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const tr: TransitionPresentation<any>[] = [
    fade(), slide({ direction: "from-right" }), fade(), slide({ direction: "from-left" }), wipe({ direction: "from-left" }),
    fade(), iris(), fade(), fade(),
  ];
  const items: React.ReactNode[] = [];
  ESC.forEach((e, i) => {
    items.push(
      <TransitionSeries.Sequence key={`s${i}`} name={e.clip} durationInFrames={dur(i)}>
        <EscenaFrase clip={`locutor/${e.clip}`} antetitulo={e.ante} frase={e.frase} tamano={e.tam ?? 130} zoomDesde={e.z[0]} zoomHasta={e.z[1]} />
      </TransitionSeries.Sequence>,
      <TransitionSeries.Transition key={`t${i}`} presentation={tr[i]} timing={linearTiming({ durationInFrames: T })} />,
    );
  });
  items.push(
    <TransitionSeries.Sequence key="cierre" name="Cierre" durationInFrames={dur(ESC.length)}>
      <Cierre clip="locutor/cierre" linea1="FELIZ NAVIDAD" linea2="Y PRÓSPERO 2027" sede="TOVAR · PUEBLO LLANO" />
    </TransitionSeries.Sequence>,
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>{items}</TransitionSeries>
      <Nieve />
    </AbsoluteFill>
  );
};
