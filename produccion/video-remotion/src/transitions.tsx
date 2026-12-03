import React from "react";
import { AbsoluteFill, interpolate } from "remotion";
import type {
  TransitionPresentation,
  TransitionPresentationComponentProps,
} from "@remotion/transitions";

type Empty = Record<string, never>;

// Destello con zoom: la toma saliente se acerca y se quema a blanco; la entrante sale del blanco.
const FlashZoom: React.FC<TransitionPresentationComponentProps<Empty>> = ({
  children,
  presentationDirection,
  presentationProgress: p,
}) => {
  if (presentationDirection === "exiting") {
    const scale = interpolate(p, [0, 1], [1, 1.35]);
    const white = interpolate(p, [0, 0.5, 1], [0, 1, 1]);
    return (
      <AbsoluteFill>
        <AbsoluteFill style={{ transform: `scale(${scale})` }}>{children}</AbsoluteFill>
        <AbsoluteFill style={{ backgroundColor: "white", opacity: white }} />
      </AbsoluteFill>
    );
  }
  const scale = interpolate(p, [0, 1], [1.25, 1]);
  const visible = p > 0.5 ? 1 : 0;
  const white = interpolate(p, [0.5, 1], [1, 0], { extrapolateLeft: "clamp" });
  return (
    <AbsoluteFill style={{ opacity: visible }}>
      <AbsoluteFill style={{ transform: `scale(${scale})` }}>{children}</AbsoluteFill>
      <AbsoluteFill style={{ backgroundColor: "white", opacity: white }} />
    </AbsoluteFill>
  );
};

export const flashZoom = (): TransitionPresentation<Empty> => ({
  component: FlashZoom,
  props: {},
});

// Apertura circular (iris) con borde naranja.
const Iris: React.FC<TransitionPresentationComponentProps<Empty>> = ({
  children,
  presentationDirection,
  presentationProgress: p,
}) => {
  if (presentationDirection === "exiting") {
    return <AbsoluteFill>{children}</AbsoluteFill>;
  }
  const r = interpolate(p, [0, 1], [0, 120]);
  return (
    <AbsoluteFill style={{ clipPath: `circle(${r}% at 50% 50%)` }}>
      {children}
    </AbsoluteFill>
  );
};

export const iris = (): TransitionPresentation<Empty> => ({
  component: Iris,
  props: {},
});
