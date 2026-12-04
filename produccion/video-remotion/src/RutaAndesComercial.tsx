import React from "react";
import { AbsoluteFill } from "remotion";
import { TransitionSeries, linearTiming } from "@remotion/transitions";
import { wipe } from "@remotion/transitions/wipe";
import { flashZoom, iris } from "./transitions";
import { EscenaFrase } from "./EscenaFrase";
import { Cierre } from "./Cierre";
import "./fonts";

export const ESCENAS_ANDES = { camino: 150, rio: 150, heroe: 132, cierre: 135 };
const T = 15;
export const DURACION_ANDES = Object.values(ESCENAS_ANDES).reduce((a, b) => a + b, 0) - 3 * T;

export const RutaAndesComercial: React.FC = () => {
  const t = linearTiming({ durationInFrames: T });
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <TransitionSeries>
        <TransitionSeries.Sequence name="Camino" durationInFrames={ESCENAS_ANDES.camino}>
          <EscenaFrase clip="andes/camino" antetitulo="DE TOVAR AL PÁRAMO" frase="La ruta la pones tú" tamano={96} zoomDesde={1.0} zoomHasta={1.04} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={flashZoom()} timing={t} />
        <TransitionSeries.Sequence name="Río" durationInFrames={ESCENAS_ANDES.rio}>
          <EscenaFrase clip="andes/rio" antetitulo="EQUIPADAS POR ALEXMAR" frase="Ni el río las para" tamano={112} zoomDesde={1.0} zoomHasta={1.05} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={wipe({ direction: "from-bottom-left" })} timing={t} />
        <TransitionSeries.Sequence name="Héroe" durationInFrames={ESCENAS_ANDES.heroe}>
          <EscenaFrase clip="andes/heroe" antetitulo="SILVERADO · SUPER DUTY" frase="Listas para todo" zoomDesde={1.0} zoomHasta={1.0} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={iris()} timing={t} />
        <TransitionSeries.Sequence name="Cierre" durationInFrames={ESCENAS_ANDES.cierre}>
          <Cierre clip="andes/cierre" linea1="MARCA LÍDER" linea2="EN ACCESORIOS" />
        </TransitionSeries.Sequence>
      </TransitionSeries>
    </AbsoluteFill>
  );
};
