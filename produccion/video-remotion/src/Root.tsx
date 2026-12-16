import React from "react";
import { Composition } from "remotion";
import { DURACION_TOTAL, VideoAlexmar } from "./VideoAlexmar";
import { DURACION_MERU, MeruComercial } from "./MeruComercial";
import { DURACION_NPR, NprComercial } from "./NprComercial";
import { DURACION_PL, PuebloLlanoComercial } from "./PuebloLlanoComercial";
import { DURACION_ANDES, RutaAndesComercial } from "./RutaAndesComercial";
import { DURACION_HOTSALE, HotSaleComercial } from "./HotSaleComercial";
import { DURACION_DIA2, Dia2Comercial } from "./Dia2Comercial";
import { DURACION_SORPRESA, SorpresaComercial } from "./SorpresaComercial";
import { DURACION_MERCANCIA, MercanciaComercial } from "./MercanciaComercial";
import { DURACION_WA26, Wa26Comercial } from "./Wa26Comercial";
import { MercanciaNuevaComercial, DURACION_MERCANCIA_NUEVA } from "./MercanciaNuevaComercial";
import { DURACION_SONIDO, SonidoComercial } from "./SonidoComercial";
import { ESC_H1, ESC_H2, ESC_H3, Historia1, Historia2, Historia3, duracionHistoria } from "./Dia2Historias";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="AlexmarAccesorios" component={VideoAlexmar} durationInFrames={DURACION_TOTAL} fps={30} width={1080} height={1920} />
      <Composition id="MeruComercial" component={MeruComercial} durationInFrames={DURACION_MERU} fps={30} width={1080} height={1920} />
      <Composition id="NprComercial" component={NprComercial} durationInFrames={DURACION_NPR} fps={30} width={1080} height={1920} />
      <Composition id="PuebloLlanoComercial" component={PuebloLlanoComercial} durationInFrames={DURACION_PL} fps={30} width={1080} height={1920} />
      <Composition id="RutaAndesComercial" component={RutaAndesComercial} durationInFrames={DURACION_ANDES} fps={30} width={1080} height={1920} />
      <Composition id="HotSaleComercial" component={HotSaleComercial} durationInFrames={DURACION_HOTSALE} fps={30} width={1080} height={1920} />
      <Composition id="Dia2Comercial" component={Dia2Comercial} durationInFrames={DURACION_DIA2} fps={30} width={1080} height={1920} />
      <Composition id="Dia2Historia1" component={Historia1} durationInFrames={duracionHistoria(ESC_H1)} fps={30} width={1080} height={1920} />
      <Composition id="Dia2Historia2" component={Historia2} durationInFrames={duracionHistoria(ESC_H2)} fps={30} width={1080} height={1920} />
      <Composition id="SorpresaComercial" component={SorpresaComercial} durationInFrames={DURACION_SORPRESA} fps={30} width={1080} height={1920} />
      <Composition id="MercanciaComercial" component={MercanciaComercial} durationInFrames={DURACION_MERCANCIA} fps={30} width={1080} height={1920} />
      <Composition id="Wa26Comercial" component={Wa26Comercial} durationInFrames={DURACION_WA26} fps={30} width={1080} height={1920} />
      <Composition id="SonidoComercial" component={SonidoComercial} durationInFrames={DURACION_SONIDO} fps={30} width={1080} height={1920} />
      <Composition id="MercanciaNuevaComercial" component={MercanciaNuevaComercial} durationInFrames={DURACION_MERCANCIA_NUEVA} fps={30} width={1080} height={1920} />
      <Composition id="Dia2Historia3" component={Historia3} durationInFrames={duracionHistoria(ESC_H3)} fps={30} width={1080} height={1920} />
    </>
  );
};
