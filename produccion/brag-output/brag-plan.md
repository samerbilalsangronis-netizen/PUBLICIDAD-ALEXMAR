# Plan /brag — Escudería ALEXMAR · Accesorios Toyota

**Qué es:** Escudería ALEXMAR (Tovar, Mérida) instala accesorios para vehículos. El video muestra una Toyota equipada por ellos.
**Para quién:** dueños de camionetas que quieren que su vehículo destaque, sobre todo de noche.
**Qué lo distingue:** el material es real: la camioneta, las luces encendidas y la propia tienda ALEXMAR ("Marca líder en accesorios", según su letrero).
**Enganche visual:** de la oscuridad a un estallido de luz blanca.
**Tono:** `cinematic` + `app-store` (tarjetas por accesorio), en español, sin audio.
**Formato:** vertical 1080×1920, 30 fps, ~20 s.
**Leyenda para compartir:** ver `share-copy.txt`.

## Herramientas

| Parte | Herramienta |
|---|---|
| Ángulo, enganche, guion, póster, texto para compartir | brag (brag-slim en Opus 5.5) |
| Enganche animado (0–3,2 s) | HyperFrames → `hook-hyperframes/` |
| Montaje de accesorios, transiciones, subtítulos, cierre | Remotion → `video-remotion/` (usa el enganche renderizado como primera toma) |

## Identidad visual

- Naranja ALEXMAR `#E8501A`, blanco `#FFFFFF`, negro `#0B0B0B` (tomados del logo).
- Títulos: Anton. Subtítulos: Inter 800.
- Logo sin fondo: `assets/logo-alexmar.png`.
- Texto legible siempre entre y 250 y 1536, y fuera de los 140 px derechos en la mitad inferior.

## Guion escena por escena

| # | Tiempo aprox. | Toma (fuente) | Texto en pantalla | Entrada |
|---|---|---|---|---|
| 0 | 0,0–1,6 | Camioneta a oscuras (`10.54.55` 17,7 s) | **¿DE NOCHE / NADIE TE VE?** | — |
| 0b | 1,6–3,2 | Estallido de luces que se asientan (`10.55.04 (1)` 4,6 s) | Logo + **HAZTE NOTAR** | destello blanco |
| 1 | ~3–5,6 | Base de antena ALEXMAR (`10.54.58` 0 s) | **ANTENA** · Base cromada con sello ALEXMAR | barrido diagonal (wipe) |
| 2 | ~5,6–8,1 | Frente con LED ámbar (`10.55.04 (1)` 7,4 s) | **LUCES DE PARRILLA** · LED ámbar en la parrilla | deslizamiento lateral (slide) |
| 3 | ~8,1–10,4 | Faros encendiéndose (`10.54.55` 5 s) | **BOMBILLERÍA LED** · Faros de luz blanca | destello con zoom (personalizada) |
| 4 | ~10,4–13,1 | Destellos azul y rojo (`10.54.55` 7 s) | **LUCES POLICIALES** · Destellos azul y rojo | barrido de reloj (clockWipe) |
| 5 | ~13,1–15,4 | Estrobos blancos en el parachoques (`10.55.04 (1)` 11 s) | **ESTROBOS LED** · Destello blanco en el parachoques | giro 3D (flip) |
| 6 | ~15,4–18 | Stops traseros frente a la tienda (`10.55.04` 0 s) | **STOPS LED** · Luces traseras secuenciales | apertura circular (iris, personalizada) |
| 7 | ~18–20,5 | Tienda ALEXMAR de fondo (`10.55.04` 4 s) | Logo · MARCA LÍDER EN ACCESORIOS · TOVAR – MÉRIDA · 0416-676 83 93 | fundido (fade) |

Siete transiciones, todas distintas. Cada accesorio lleva su nombre como título y un subtítulo descriptivo debajo.

## Sonido

Sin audio, a pedido del cliente. El render final no lleva pista de audio.
