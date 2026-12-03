import React from "react";
import { AbsoluteFill, staticFile, useVideoConfig } from "remotion";
import { Video } from "@remotion/media";
import { TransitionSeries, linearTiming, springTiming } from "@remotion/transitions";
import { slide } from "@remotion/transitions/slide";
import { clockWipe } from "@remotion/transitions/clock-wipe";
import { wipe } from "@remotion/transitions/wipe";
import { flashZoom, iris } from "./transitions";
import { Escena } from "./Escena";
import { Cierre } from "./Cierre";
import "./fonts";

export const ESCENAS_PL = { hook: 96, estrobos: 84, parrilla: 78, neblineros: 78, salida: 96, cierre: 120 };
const T = 15;
export const DURACION_PL = Object.values(ESCENAS_PL).reduce((a, b) => a + b, 0) - 5 * T;

export const PuebloLlanoComercial: React.FC = () => {
  const { width, height } = useVideoConfig();
  const t = linearTiming({ durationInFrames: T });
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>
        <TransitionSeries.Sequence name="Enganche (HyperFrames)" durationInFrames={ESCENAS_PL.hook}>
          <Video src={staticFile("clips/pueblollano/hook.mp4")} muted />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={flashZoom()} timing={t} />

        <TransitionSeries.Sequence name="Estrobos LED" durationInFrames={ESCENAS_PL.estrobos}>
          <Escena clip="pueblollano/estrobos" numero="01" titulo="Estrobos LED" subtitulo="Destellos que se ven a lo lejos" zoomDesde={1.0} zoomHasta={1.08} origen="40% 40%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={slide({ direction: "from-right" })} timing={springTiming({ config: { damping: 200 }, durationInFrames: T })} />

        <TransitionSeries.Sequence name="Luces de parrilla" durationInFrames={ESCENAS_PL.parrilla}>
          <Escena clip="pueblollano/parrilla" numero="02" titulo="Luces de parrilla" subtitulo="LED en la parrilla de la Silverado" zoomDesde={1.12} zoomHasta={1.22} origen="50% 45%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={clockWipe({ width, height })} timing={t} />

        <TransitionSeries.Sequence name="Neblineros LED" durationInFrames={ESCENAS_PL.neblineros}>
          <Escena clip="pueblollano/neblineros" numero="03" titulo="Neblineros LED" subtitulo="Luz blanca para la neblina" zoomDesde={1.15} zoomHasta={1.25} origen="70% 50%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={wipe({ direction: "from-bottom-left" })} timing={t} />

        <TransitionSeries.Sequence name="Salida" durationInFrames={ESCENAS_PL.salida}>
          <Escena clip="pueblollano/salida" numero="04" titulo="Look completo" subtitulo="Saliendo de Tovar a Pueblo Llano" zoomDesde={1.45} zoomHasta={1.75} origen="48% 52%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={iris()} timing={t} />

        <TransitionSeries.Sequence name="Cierre" durationInFrames={ESCENAS_PL.cierre}>
          <Cierre clip="pueblollano/cierre" linea1="RUMBO A" linea2="PUEBLO LLANO" />
        </TransitionSeries.Sequence>
      </TransitionSeries>
    </AbsoluteFill>
  );
};
