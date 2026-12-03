import React from "react";
import { Composition } from "remotion";
import { DURACION_TOTAL, VideoAlexmar } from "./VideoAlexmar";
import { DURACION_MERU, MeruComercial } from "./MeruComercial";
import { DURACION_NPR, NprComercial } from "./NprComercial";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="AlexmarAccesorios" component={VideoAlexmar} durationInFrames={DURACION_TOTAL} fps={30} width={1080} height={1920} />
      <Composition id="MeruComercial" component={MeruComercial} durationInFrames={DURACION_MERU} fps={30} width={1080} height={1920} />
      <Composition id="NprComercial" component={NprComercial} durationInFrames={DURACION_NPR} fps={30} width={1080} height={1920} />
    </>
  );
};
