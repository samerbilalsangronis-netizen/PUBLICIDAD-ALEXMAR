import { loadFont } from "@remotion/fonts";
import { staticFile } from "remotion";

export const DISPLAY = "Anton";
export const BODY = "InterAlex";

loadFont({ family: DISPLAY, url: staticFile("fonts/Anton.woff2"), weight: "400" });
loadFont({ family: BODY, url: staticFile("fonts/Inter-700.woff2"), weight: "700" });
loadFont({ family: BODY, url: staticFile("fonts/Inter-800.woff2"), weight: "800" });

export const NARANJA = "#E8501A";
