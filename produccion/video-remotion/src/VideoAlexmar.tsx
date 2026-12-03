import React from "react";
import { AbsoluteFill, staticFile, useVideoConfig } from "remotion";
import { Video } from "@remotion/media";
import { TransitionSeries, linearTiming, springTiming } from "@remotion/transitions";
import { wipe } from "@remotion/transitions/wipe";
import { slide } from "@remotion/transitions/slide";
import { clockWipe } from "@remotion/transitions/clock-wipe";
import { flip } from "@remotion/transitions/flip";
import { fade } from "@remotion/transitions/fade";
import { flashZoom, iris } from "./transitions";
import { Escena } from "./Escena";
import { Cierre } from "./Cierre";
import "./fonts";

export const ESCENAS = { hook: 96, antena: 84, parrilla: 81, faros: 75, policiales: 84, estrobos: 75, stops: 84, cierre: 120 };
export const TRANSICION = 15;
export const DURACION_TOTAL = Object.values(ESCENAS).reduce((a, b) => a + b, 0) - 7 * TRANSICION;

export const VideoAlexmar: React.FC = () => {
  const { width, height } = useVideoConfig();
  const t = linearTiming({ durationInFrames: TRANSICION });
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>
        <TransitionSeries.Sequence name="Enganche (HyperFrames)" durationInFrames={ESCENAS.hook}>
          <Video src={staticFile("clips/hook.mp4")} muted />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={wipe({ direction: "from-top-left" })} timing={t} />

        <TransitionSeries.Sequence name="Antena" durationInFrames={ESCENAS.antena}>
          <Escena clip="antena" numero="01" titulo="Antena" subtitulo="Base cromada con sello ALEXMAR" zoomDesde={1.12} zoomHasta={1.0} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={slide({ direction: "from-right" })} timing={springTiming({ config: { damping: 200 }, durationInFrames: TRANSICION })} />

        <TransitionSeries.Sequence name="Luces de parrilla" durationInFrames={ESCENAS.parrilla}>
          <Escena clip="parrilla" numero="02" titulo="Luces de parrilla" subtitulo="LED ámbar en la parrilla" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={flashZoom()} timing={t} />

        <TransitionSeries.Sequence name="Bombillería LED" durationInFrames={ESCENAS.faros}>
          <Escena clip="faros" numero="03" titulo="Bombillería LED" subtitulo="Faros de luz blanca" zoomDesde={1.0} zoomHasta={1.12} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={clockWipe({ width, height })} timing={t} />

        <TransitionSeries.Sequence name="Luces policiales" durationInFrames={ESCENAS.policiales}>
          <Escena clip="policiales" numero="04" titulo="Luces policiales" subtitulo="Destellos azul y rojo" zoomDesde={1.15} zoomHasta={1.05} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={flip({ direction: "from-left" })} timing={t} />

        <TransitionSeries.Sequence name="Estrobos LED" durationInFrames={ESCENAS.estrobos}>
          <Escena clip="estrobos" numero="05" titulo="Estrobos LED" subtitulo="Destello blanco en el parachoques" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={iris()} timing={t} />

        <TransitionSeries.Sequence name="Stops LED" durationInFrames={ESCENAS.stops}>
          <Escena clip="stops" numero="06" titulo="Stops LED" subtitulo="Luces traseras secuenciales" zoomDesde={1.0} zoomHasta={1.1} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={fade()} timing={linearTiming({ durationInFrames: TRANSICION })} />

        <TransitionSeries.Sequence name="Cierre" durationInFrames={ESCENAS.cierre}>
          <Cierre />
        </TransitionSeries.Sequence>
      </TransitionSeries>
    </AbsoluteFill>
  );
};
