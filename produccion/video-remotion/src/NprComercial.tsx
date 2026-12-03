import React from "react";
import { AbsoluteFill, staticFile, useVideoConfig } from "remotion";
import { Video } from "@remotion/media";
import { TransitionSeries, linearTiming, springTiming } from "@remotion/transitions";
import { wipe } from "@remotion/transitions/wipe";
import { slide } from "@remotion/transitions/slide";
import { clockWipe } from "@remotion/transitions/clock-wipe";
import { flip } from "@remotion/transitions/flip";
import { flashZoom, iris } from "./transitions";
import { Escena } from "./Escena";
import { Cierre } from "./Cierre";
import "./fonts";

export const ESCENAS_NPR = { hook: 96, ojos: 84, parrilla: 84, policiales: 84, bombilleria: 84, calle: 96, cierre: 135 };
const T = 15;
export const DURACION_NPR = Object.values(ESCENAS_NPR).reduce((a, b) => a + b, 0) - 6 * T;

export const NprComercial: React.FC = () => {
  const { width, height } = useVideoConfig();
  const t = linearTiming({ durationInFrames: T });
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>
        <TransitionSeries.Sequence name="Enganche (HyperFrames)" durationInFrames={ESCENAS_NPR.hook}>
          <Video src={staticFile("clips/npr/hook.mp4")} muted />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={flashZoom()} timing={t} />

        <TransitionSeries.Sequence name="Ojos LED" durationInFrames={ESCENAS_NPR.ojos}>
          <Escena clip="npr/ojos" numero="01" titulo="Ojos LED" subtitulo="Pantalla animada en el parabrisas" zoomDesde={1.15} zoomHasta={1.0} origen="50% 30%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={slide({ direction: "from-right" })} timing={springTiming({ config: { damping: 200 }, durationInFrames: T })} />

        <TransitionSeries.Sequence name="Luces de parrilla" durationInFrames={ESCENAS_NPR.parrilla}>
          <Escena clip="npr/parrilla" numero="02" titulo="Luces de parrilla" subtitulo="Estrobos LED en la parrilla" zoomDesde={1.3} zoomHasta={1.45} origen="50% 50%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={clockWipe({ width, height })} timing={t} />

        <TransitionSeries.Sequence name="Luces policiales" durationInFrames={ESCENAS_NPR.policiales}>
          <Escena clip="npr/policiales" numero="03" titulo="Luces policiales" subtitulo="Destellos azul y rojo" zoomDesde={1.0} zoomHasta={1.12} origen="50% 45%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={flip({ direction: "from-left" })} timing={t} />

        <TransitionSeries.Sequence name="Bombillería LED" durationInFrames={ESCENAS_NPR.bombilleria}>
          <Escena clip="npr/bombilleria" numero="04" titulo="Bombillería LED" subtitulo="Faros de luz blanca" zoomDesde={1.0} zoomHasta={1.1} origen="50% 40%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={wipe({ direction: "from-top-right" })} timing={t} />

        <TransitionSeries.Sequence name="En la calle" durationInFrames={ESCENAS_NPR.calle}>
          <Escena clip="npr/calle" numero="05" titulo="Look completo" subtitulo="Listo para rodar de noche" zoomDesde={1.05} zoomHasta={1.15} origen="40% 45%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={iris()} timing={t} />

        <TransitionSeries.Sequence name="Cierre" durationInFrames={ESCENAS_NPR.cierre}>
          <Cierre clip="npr/cierre" linea1="IMPOSIBLE" linea2="NO VERTE" />
        </TransitionSeries.Sequence>
      </TransitionSeries>
    </AbsoluteFill>
  );
};
