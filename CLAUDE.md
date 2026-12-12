# CLAUDE.md · Publicidad Escudería ALEXMAR

Claude Code lee este archivo al empezar cada sesión en este repositorio. Aquí está todo el contexto del trabajo de publicidad: el negocio, la marca, las plantillas, cómo editar y cómo programar en Metricool.

---

## 1. Reglas de oro

- **Responde siempre en español** (Venezuela), claro y directo. El dueño manda audios transcritos, fotos y videos por el chat.
- **Flujo normal:** el usuario manda material → tú lo editas (luz, plantilla ALEXMAR, transiciones) → entregas archivo + portada + texto para publicar → **programas en Metricool solo cuando él lo pide** ("programa", "carga todo", "en el siguiente espacio").
- **Nunca programes ni publiques sin una orden explícita.** Si lo hiciste sin orden, el clasificador de permisos lo bloquea.
- **Música con derechos o letras explícitas:** avisa siempre que puede bloquear la promoción pagada. Si el usuario dice "deja el audio", **se respeta** (pasó con el video WA0165 del carrusel de sonido).
- **Placas de carros:** revisa cada pieza. Si se ve una placa, difumínala.
- **Contenido con IA:** marca `isAiGenerated: true` en Metricool.
- **Cuando el usuario dice "No publicaremos este",** se deja el archivo hecho y no se programa.
- **Haz commit y push de cada pieza terminada** (rama de desarrollo, ver §9). Metricool necesita las URLs de GitHub.

---

## 2. El negocio

| Dato | Valor |
|---|---|
| Nombre comercial | **Autoperiquitos y Rotulados ALEXMAR** |
| Marca / logo | **Escudería ALEXMAR** |
| Rubro | Accesorios automotrices: luces LED, faros, stops, barras, sonido (radios, pantallas Android, cornetas, plantas, bajos, cajones), antenas, rotulado, periquitos para carros, camionetas y camiones |
| Sede Tovar | Carrera 4ta, El Llano, diagonal a LM Market (Tovar, Mérida) |
| Sede Pueblo Llano | C-9, sector La Curva de Los Luises |
| Horario | Lunes a sábado, 8 am a 6 pm |
| Envíos | A todo el país por MRW y Zoom |
| WhatsApp / teléfono | **0416-676 83 93** |
| Eslóganes | "Tú lo compras, nosotros lo instalamos" · "Marca líder en accesorios" |
| Familia | El papá del dueño aparece en algunos videos (dinámicas) |

**Pie de texto estándar** para cada publicación:

```
📲 Escríbenos por WhatsApp: 0416-676 83 93
📍 Tovar: Carrera 4ta, El Llano, diagonal a LM Market
📍 Pueblo Llano: C-9, sector La Curva de Los Luises
🕗 Lunes a sábado, 8 am a 6 pm
🚚 Envíos a todo el país
```

**Hashtags base:** `#Tovar #PuebloLlano #Merida #Venezuela #AccesoriosAutomotrices #ALEXMAR`. Agrega los del tema, por ejemplo `#SonidoAutomotriz #CarAudio #Pioneer #LucesLED #Camionetas`.

---

## 3. Identidad visual (plantilla ALEXMAR)

- **Logo:** `produccion/video-remotion/public/logo-alexmar.png` (PNG con transparencia). Copia en `produccion/assets/logo-alexmar.png`.
- **Naranja de marca:**
  - En video (Remotion): `#E8501A`, definido en `src/fonts.ts` como `NARANJA`.
  - En fotos (PIL): `(232,93,36)`.
  - Naranja claro para textos secundarios: `(255,170,120)`.
- **Fondo:** casi negro `#0b0b0b`, con degradados negros arriba y abajo para que el texto se lea.
- **Tipografías:**
  - **Anton:** títulos grandes en MAYÚSCULAS.
  - **Inter 700/800:** antetítulos, datos y pie de página. Los antetítulos van en naranja con letter-spacing 0.2em.
- **Ubicación de las fuentes:**
  - Video: `produccion/video-remotion/public/fonts/*.woff2`.
  - Fotos (PIL): `produccion/assets/fuentes-ttf/{Anton,Inter-700,Inter-800}.ttf`.
- **El carácter "→" no existe en Anton.** Usa `>>`.

**Look de las fotos:**
- Contraste +5 %, color +10 %, recorte centrado.
- Logo arriba a la izquierda.
- Antetítulo naranja claro, título blanco grande y barra naranja corta debajo.
- Pie con banda naranja de 12 px al fondo, el teléfono a la izquierda y la numeración `n/total` a la derecha (en carruseles).

**Formatos:**

| Pieza | Tamaño |
|---|---|
| Reel / historia / TikTok | 1080×1920 (9:16), 30 fps |
| Post / carrusel | 1080×1350 (4:5). Si el carrusel lleva video, recórtalo a 4:5 también. |

---

## 4. Estructura del repositorio

```
piezas/<nombre>/            Fotos y carruseles. Cada uno tiene compose.py, sus fotos y las salidas .jpg/.mp4
  carrusel-sonido/          Ejemplo completo de carrusel (portada, producto, cierre, video 4:5)
  historias-sonido/         Ejemplo de historias 9:16 (imagen y video con overlay PNG)
  dia-2-trabajos/editar.py  Edición de fotos de trabajos, sin texto (solo luz y recorte)
  dia-2-ultimas-horas/      Historia "Últimas horas de descuento"
  inicio-semana-0712/       Post y historia de saludo ("Feliz inicio de semana")
  antena-land-cruiser/      Flyer con un logo ajeno reemplazado por el de ALEXMAR (cv2.inpaint)
produccion/video-remotion/  Proyecto Remotion con TODAS las plantillas de video
produccion/assets/          Logo, fuentes y clips base
videos-a-editar/<tema>/     Material crudo que manda el usuario (renombrado: v1.mp4, papa.mp4…)
videos-editados/            Entregables finales:
  alexmar-<tema>.mp4              versión HD
  alexmar-<tema>-whatsapp.mp4     versión liviana para WhatsApp
  alexmar-<tema>-portada.jpg      portada
  texto-para-publicar-<tema>.txt  texto para publicar
  ENLACES.md                      tabla de descargas
.claude/skills/             Skills de video (remotion-*, hyperframes, brag, media-use…)
```

**Las carpetas de clips están en `.gitignore`.** Esto incluye `produccion/video-remotion/public/clips/*`. En una sesión nueva esos clips no existen: hay que regenerarlos con ffmpeg desde `videos-a-editar/`, recortando cada toma a su duración.

---

## 5. Plantilla de video (Remotion)

**Proyecto y versiones:** `produccion/video-remotion`, Remotion 4.0.548, `@remotion/transitions` y `@remotion/media`. Para instalar:

```bash
cd produccion/video-remotion && npm install
```

### Componentes reutilizables

**`EscenaFrase`** (`src/EscenaFrase.tsx`): una toma con texto.
- Props:
  - `clip`: ruta dentro de `public/clips/`, sin la extensión `.mp4`.
  - `antetitulo` y `frase`: los textos.
  - `tamano`: tamaño de la frase, 110 a 150.
  - `zoomDesde` / `zoomHasta`: Ken Burns. Alterna, por ejemplo `[1,1.08]` y luego `[1.08,1]`.
- Muestra el logo arriba a la izquierda, el antetítulo naranja, la frase en Anton blanca y la barra naranja animada.

**`Cierre`** (`src/Cierre.tsx`): la toma final.
- Props: `clip`, `linea1`, `linea2`, `sede`.
- Muestra el logo grande con un rebote, dos líneas grandes, la sede en naranja y el teléfono en una caja naranja.
- Uso típico: `linea1="ESCRÍBENOS" linea2="POR WHATSAPP" sede="TOVAR · PUEBLO LLANO"`.

**Transiciones:**
- `src/transitions.tsx`:
  - `flashZoom()`: destello blanco con zoom. Se usa después del gancho.
  - `iris()`: apertura circular con borde naranja.
- De `@remotion/transitions`: `slide` (alternando `from-right` y `from-left`), `wipe` y `fade`.

### Patrón de un comercial

Usa `src/SonidoComercial.tsx` como ejemplo canónico.

```ts
const CORTES = [0, 3.0, 4.5, 6.0, ...];   // segundos, en golpes de la música (120 BPM → múltiplos de 0.5 s)
const T = 8;                               // frames de transición
const largo = (i) => Math.round(CORTES[i+1]*FPS) - Math.round(CORTES[i]*FPS);
const dur   = (i) => largo(i) + (i < CORTES.length - 2 ? T : 0);   // todas menos la última suman T
```

**Estructura narrativa:**
1. **Gancho** de unos 3 s. Es una pregunta, como "¿Tu carro suena así?", "¿De noche nadie te ve?" o "¿Te ven llegar?".
2. **Productos o tomas** de 1.5 a 2 s cada uno, con el antetítulo "TENEMOS" o similar.
3. **Instalación:** "Tú lo compras… / Nosotros lo instalamos".
4. **Cierre** de unos 4 s con el teléfono.

Duración total: 15 a 25 s.

**Para una composición nueva:**
1. Crea `src/<Tema>Comercial.tsx`.
2. Regístrala en `src/Root.tsx` como `<Composition … fps={30} width={1080} height={1920} />`, antes de `Dia2Historia3`.
3. Agrega su carpeta de clips a `.gitignore`.

**Composiciones existentes:** AlexmarAccesorios, MeruComercial, NprComercial, PuebloLlanoComercial, RutaAndesComercial, HotSaleComercial, Dia2Comercial, Dia2Historia1-3, SorpresaComercial, MercanciaComercial, Wa26Comercial, SonidoComercial.

### Render

```bash
cd produccion/video-remotion
npx remotion render SonidoComercial out/sonido.mp4 --codec=h264 --crf=16 --muted --log=error
```

La salida queda en `produccion/video-remotion/out/`, que está en `.gitignore`. El audio se agrega después con ffmpeg.

---

## 6. Recetas de ffmpeg

**Preparar un clip** para `public/clips/<tema>/pN.mp4`. Ajusta el corte, el giro y la luz:

```bash
ffmpeg -ss 2.0 -t 2.3 -i entrada.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=brightness=0.04:contrast=1.08:saturation=1.12" -an -c:v libx264 -crf 16 clip.mp4
```

**Música por defecto** (licencia libre CC BY 4.0, apta para promoción pagada):
- Archivo: `.claude/skills/brag/assets/music/happy-beats-business-moves-vol-1-by-ende-dot-app.mp3`.
- Empieza en `-ss 3.02` para caer en el golpe, a 120 BPM. Hay otros volúmenes (9-12) en la misma carpeta.
- **Crédito obligatorio en el texto:** `Música: Sascha Ende, ende.app (CC BY 4.0)`.

**Mezcla final HD:**

```bash
ffmpeg -i video.mp4 -ss 3.02 -i musica.mp3 -map 0:v -map 1:a -c:v libx264 -crf 20 -maxrate 9M -bufsize 18M -profile:v high -level 4.0 -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5,afade=t=out:st=<dur-0.8>:d=0.8" -c:a aac -b:a 192k -shortest -movflags +faststart videos-editados/alexmar-<tema>.mp4
```

**Versión WhatsApp:** 720×1280, H.264 Main@3.1, unos 2 Mbps, audio AAC a 128k.

**Portada:** un frame representativo exportado a jpg con `-ss <t> -frames:v 1`.

**Voz** (como en el video del papá):
- Filtros: `highpass=f=90,afftdn,acompressor,equalizer` y luego `loudnorm`.
- La transcripción se hace con `faster-whisper`, pasando el audio como f32le a 16 kHz decodificado con ffmpeg.

**Video de baja resolución:** el de WhatsApp llega a veces en 360×640. Escálalo y avísale al usuario que la calidad es limitada.

**Si el usuario quiere conservar el audio original de un video:**

```bash
ffmpeg -i editado.mp4 -i original.mp4 -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14 -c:a aac -b:a 192k -shortest out.mp4
```

---

## 7. Fotos, posts, carruseles e historias (PIL)

- **Ejemplo canónico:** `piezas/carrusel-sonido/compose.py`. Se ejecuta así:

  ```bash
  python3 compose.py <carpeta-fuentes> <carpeta-pieza>
  ```

- **Funciones del ejemplo:**
  - `foto()`: recorte 4:5 con mejora de color.
  - `grad()`: degradado negro.
  - `sh()`: texto con sombra.
  - `ct()`: texto centrado.
  - `pie()`: banda naranja con teléfono y numeración.
  - `producto()`, `portada()` y `cierre()`.
- **Estructura de carrusel:** portada (collage 2×2 + título + botón "DESLIZA >>") → láminas de producto (categoría + modelo) → cierre (eslogan + teléfono + las dos sedes + horario).
- **Historias:**
  - Imágenes de 1080×1920 con un llamado a la acción ("ESCRÍBENOS…", "¡DISPONIBLE YA!").
  - Las historias en video se hacen así: overlay PNG transparente sobre el video, con `ffmpeg -filter_complex overlay`.
- **Fotos de trabajos sin texto:** solo luz y recorte, con `piezas/dia-2-trabajos/editar.py`. Las fotos horizontales se recortan en horizontal.
- **Skill `/proshot`:** convierte la foto real de un producto en una foto de estudio de 1080×1350 con la marca.

---

## 8. Metricool (programación en Instagram)

- **Datos de la cuenta:** `blogId` **7455167**, zona horaria **America/Caracas**, red `instagram`.
- **Revisa el calendario antes de programar** con `getScheduledPosts`, para no duplicar ni chocar con otras publicaciones.
- **Las URLs de medios deben ser de GitHub con el SHA del commit, no con el nombre de la rama:**
  ```
  https://github.com/samerbilalsangronis-netizen/PUBLICIDAD-ALEXMAR/raw/<SHA-del-commit>/ruta/al/archivo.mp4
  ```
  `/raw/main/` falla porque esos archivos no están en `main`. Haz push primero y usa `git rev-parse HEAD`.
- **Tipos de publicación:**
  - `instagramData.type = "POST"` para fotos y carruseles. El campo `media` lleva la lista en orden.
  - `"REEL"` con `videoCoverMilliseconds`, de 1200 a 1500, para elegir la portada.
  - `"STORY"` **sin texto**, porque las historias no llevan caption.
- **Horarios habituales:**
  - Reels y posts: 11:30, 13:00 y 17:30.
  - Historias: repartidas en el día (12:30, 15:00, 17:30).
  - Un reel principal por día.
  - "En el siguiente espacio" significa el primer hueco libre del calendario en esos horarios.
- **Para modificar una publicación** usa `updateScheduledPost` y envía la publicación completa. El `id` cambia y el `uuid` se mantiene.
- **Al terminar, entrega una tabla** con fecha, hora y pieza, más el enlace al planner (`plannerUrl`).

---

## 9. Git

- **Rama de trabajo:** `claude/elegant-maxwell-y87e1z`. Haz push ahí y nunca directo a `main`.
- **Pie de commit:** usa las líneas de atribución que indique la propia sesión (`Co-Authored-By: …` y `Claude-Session: …`).
- **GitHub rechaza archivos de más de 100 MB.** Comprime antes de subir.

---

## 10. Estado de la campaña (a dic. 2026)

**Campaña de sonido:**

| Pieza | Estado |
|---|---|
| Carrusel de 14 láminas | Programado el jue 10 dic, 17:30. Su video (WA0165) conserva el **audio original** por pedido del usuario. |
| Reel `alexmar-sonido-reel.mp4` | Programado el vie 11, 11:30. El gancho es de IA y va marcado `isAiGenerated`. |
| 3 historias | Vie 11 a las 12:30, 15:00 y 17:30 |

**Otras piezas:**
- Reel Pioneer "Llegó mercancía": programado el sáb 12, 11:30.
- Reel camioneta blanca: programado el lun 14, 11:30.
- Flyer de la antena de la Land Cruiser: programado el 7 dic.
- Video "Dinámica sorpresa" con el papá: hecho, pero **no se publica**.

**El usuario promociona con publicidad pagada.**
- Recomendación: objetivo "Mensajes de WhatsApp", segmentado a Tovar, Pueblo Llano y Mérida, de 18 a 45 años, durante 5 a 7 días.
- Para promocionar, usa piezas con música libre de derechos.

**Créditos de Higgsfield** (generación con IA): casi agotados, alrededor de 1 crédito. Avisa antes de generar algo.

**Historial completo de videos:** `videos-editados/ENLACES.md`.
