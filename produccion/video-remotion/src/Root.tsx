import React from "react";
import { Composition } from "remotion";
import { DURACION_TOTAL, VideoAlexmar } from "./VideoAlexmar";
import { DURACION_MERU, MeruComercial } from "./MeruComercial";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="AlexmarAccesorios" component={VideoAlexmar} durationInFrames={DURACION_TOTAL} fps={30} width={1080} height={1920} />
      <Composition id="MeruComercial" component={MeruComercial} durationInFrames={DURACION_MERU} fps={30} width={1080} height={1920} />
    </>
  );
};
