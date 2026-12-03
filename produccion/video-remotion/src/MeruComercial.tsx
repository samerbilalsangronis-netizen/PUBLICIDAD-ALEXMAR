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

export const ESCENAS_MERU = { hook: 96, antena: 84, parrilla: 84, policiales: 84, bombilleria: 84, pisos: 90, forros: 90, cierre: 135 };
const T = 15;
export const DURACION_MERU = Object.values(ESCENAS_MERU).reduce((a, b) => a + b, 0) - 7 * T;

export const MeruComercial: React.FC = () => {
  const { width, height } = useVideoConfig();
  const t = linearTiming({ durationInFrames: T });
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>
        <TransitionSeries.Sequence name="Enganche (HyperFrames)" durationInFrames={ESCENAS_MERU.hook}>
          <Video src={staticFile("clips/meru/hook.mp4")} muted />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={flashZoom()} timing={t} />

        <TransitionSeries.Sequence name="Antena australiana" durationInFrames={ESCENAS_MERU.antena}>
          <Escena clip="meru/antena" numero="01" titulo="Antena australiana" subtitulo="Instalada sobre el capó" zoomDesde={1.0} zoomHasta={1.1} origen="50% 30%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={wipe({ direction: "from-left" })} timing={t} />

        <TransitionSeries.Sequence name="Luces de parrilla" durationInFrames={ESCENAS_MERU.parrilla}>
          <Escena clip="meru/parrilla" numero="02" titulo="Luces de parrilla" subtitulo="Detalle LED en la parrilla" zoomDesde={1.25} zoomHasta={1.15} origen="50% 25%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={clockWipe({ width, height })} timing={t} />

        <TransitionSeries.Sequence name="Luces policiales" durationInFrames={ESCENAS_MERU.policiales}>
          <Escena clip="meru/policiales" numero="03" titulo="Luces policiales" subtitulo="Destellos azul y rojo" zoomDesde={1.3} zoomHasta={1.2} origen="50% 10%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={slide({ direction: "from-bottom" })} timing={springTiming({ config: { damping: 200 }, durationInFrames: T })} />

        <TransitionSeries.Sequence name="Bombillería LED" durationInFrames={ESCENAS_MERU.bombilleria}>
          <Escena clip="meru/bombilleria" numero="04" titulo="Bombillería LED" subtitulo="Faros y exploradoras LED" zoomDesde={1.0} zoomHasta={1.12} origen="50% 35%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={flip({ direction: "from-right" })} timing={t} />

        <TransitionSeries.Sequence name="Pisos 3D tipo bandeja" durationInFrames={ESCENAS_MERU.pisos}>
          <Escena clip="meru/pisos" numero="05" titulo="Pisos 3D tipo bandeja" subtitulo="Moldeados para la Toyota Meru" zoomDesde={1.12} zoomHasta={1.0} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={iris()} timing={t} />

        <TransitionSeries.Sequence name="Forros de asientos" durationInFrames={ESCENAS_MERU.forros}>
          <Escena clip="meru/forros" numero="06" titulo="Forros de asientos" subtitulo="Cambio de look total" zoomDesde={1.0} zoomHasta={1.1} origen="50% 35%" />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={fade()} timing={t} />

        <TransitionSeries.Sequence name="Cierre" durationInFrames={ESCENAS_MERU.cierre}>
          <Cierre clip="meru/cierre" linea1="CAMBIO DE" linea2="LOOK TOTAL" />
        </TransitionSeries.Sequence>
      </TransitionSeries>
    </AbsoluteFill>
  );
};
