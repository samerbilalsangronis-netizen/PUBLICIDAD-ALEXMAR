import React from "react";
import { Composition } from "remotion";
import { DURACION_TOTAL, VideoAlexmar } from "./VideoAlexmar";

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="AlexmarAccesorios"
      component={VideoAlexmar}
      durationInFrames={DURACION_TOTAL}
      fps={30}
      width={1080}
      height={1920}
    />
  );
};
