"""Barra universal para portaplacas (ALEXMAR). Se imprimen 2 iguales.

Ejes: X a lo largo de la barra, Y alto, Z espesor. Z=0 es la cara que apoya en el carro
(y la que va sobre la cama de impresión). Unidades: mm.
Pista superior (Y=+9): al CARRO. Ranura pasante + rebaje por delante para que la cabeza
                       redonda del tornillo (Ø9.3) quede al ras.
Pista inferior (Y=-9): al PORTAPLACAS. Ranura + canal por detrás donde corre la tuerca
                       hexagonal sin girar (M6 o 12-24).
"""
import os
import numpy as np
import trimesh
from manifold3d import CrossSection, JoinType

HERE = os.path.dirname(os.path.abspath(__file__))

L, H, T = 302.0, 36.0, 10.0        # largo, alto, espesor (va en diagonal en la cama de 256)
R_ESQ = 5.0                        # radio de esquinas
Y_CAR, Y_PP = 9.0, -9.0            # centros de las pistas
# Pista CARRO (cada lado independiente)
CAR_X = (70.0, 140.0)              # desde/hasta el centro -> huecos del carro entre 14 y 28 cm
SLOT_W = 6.6                       # paso del tornillo (M6 / 12-24)
CB_W, CB_D = 10.6, 3.6             # rebaje para la cabeza Ø9.3
# Pista PORTAPLACAS
PP_X = (84.0, 108.0)               # centros entre 16.8 y 21.6 cm (placa nacional 19.6, portaplacas ~20.5)
NUT_W, NUT_D = 10.3, 5.6           # canal de tuerca: entre caras 10 mm (M6) / 9.5 mm (3/8"), alto 5 mm
SEG = 48


def stadium(x1, x2, y, w):
    """Ranura horizontal con extremos redondos entre x1 y x2 (centros)."""
    c1 = CrossSection.circle(w / 2, SEG).translate((x1, y))
    c2 = CrossSection.circle(w / 2, SEG).translate((x2, y))
    return (c1 + c2).hull()


def prism(cs, z0, z1):
    return cs.extrude(z1 - z0).translate((0, 0, z0))


base_cs = CrossSection.square((L - 2 * R_ESQ, H - 2 * R_ESQ), center=True).offset(R_ESQ, JoinType.Round, circular_segments=SEG)
barra = prism(base_cs, 0, T)

for sg in (-1, 1):
    a, b = sorted((sg * CAR_X[0], sg * CAR_X[1]))
    barra -= prism(stadium(a, b, Y_CAR, SLOT_W), -1, T + 1)              # pasante
    barra -= prism(stadium(a, b, Y_CAR, CB_W), T - CB_D, T + 1)          # rebaje cabeza
    a, b = sorted((sg * PP_X[0], sg * PP_X[1]))
    barra -= prism(stadium(a, b, Y_PP, SLOT_W), -1, T + 1)               # paso tornillo
    # canal de tuerca (lados rectos para que la tuerca no gire), abierto por detrás
    canal = CrossSection.square((b - a + NUT_W * 1.2, NUT_W), center=True).translate(((a + b) / 2, Y_PP))
    barra -= prism(canal, -1, NUT_D)

# ALEXMAR grabado en el centro de la cara frontal (bajo relieve: no estorba al portaplacas)
TXT, TXT_ALTO, TXT_PROF, TXT_MAX_ANCHO = "ALEXMAR", 13.0, 1.0, 110.0
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from manifold3d import FillRule


class FlatPen(BasePen):
    def __init__(self, gs, steps=8):
        super().__init__(gs); self.c, self.steps = [], steps
    def _moveTo(self, p): self.c.append([p])
    def _lineTo(self, p): self.c[-1].append(p)
    def _curveToOne(self, p1, p2, p3):
        p0 = self.c[-1][-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps; u = 1 - t
            self.c[-1].append(tuple(u**3*a + 3*u*u*t*b + 3*u*t*t*c + t**3*d for a, b, c, d in zip(p0, p1, p2, p3)))
    def _qCurveToOne(self, p1, p2):
        p0 = self.c[-1][-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps; u = 1 - t
            self.c[-1].append(tuple(u*u*a + 2*u*t*b + t*t*c for a, b, c in zip(p0, p1, p2)))
    def _closePath(self): pass


font = TTFont(os.path.join(HERE, "..", "antena-antenex", "fonts", "ArchivoBlack.ttf"))
cmap, gs, hmtx = font.getBestCmap(), font.getGlyphSet(), font["hmtx"]
cap = font["OS/2"].sCapHeight or 700
polys, x = [], 0
for ch in TXT:
    g = cmap[ord(ch)]; pen = FlatPen(gs); gs[g].draw(pen)
    polys += [[(px + x, py) for px, py in c] for c in pen.c if len(c) > 2]
    x += hmtx[g][0] + 30
ancho = x - 30
k = min(TXT_ALTO / cap, TXT_MAX_ANCHO / ancho)
texto = CrossSection(polys, FillRule.EvenOdd).translate((-ancho / 2, -cap / 2)).scale((k, k))
barra -= prism(texto, T - TXT_PROF, T + 1)
print("texto: %.1f x %.1f mm" % (ancho * k, cap * k))
# bolsillo por detrás bajo el texto (ahorra material, no se ve)
for sg in (-1, 1):  # dos bolsillos, dejando macizo el centro donde va la unión
    barra -= prism(stadium(sg * 26.0, sg * 50.0, 0, 16.0), -1, 5.0)

# ---------------- División en 2 piezas tipo rompecabezas ----------------
# La pieza IZQUIERDA lleva la "llave" (cuello + cabeza redonda) y la DERECHA el hueco.
HOLGURA = 0.15                     # mm por lado, para que encaje a mano sin quedar flojo
NECK, HEAD_R, HEAD_X = 5.0, 8.0, 12.0
llave = (CrossSection.square((HEAD_X, 2 * NECK)).translate((-0.01, -NECK))
         + CrossSection.circle(HEAD_R, 96).translate((HEAD_X, 0)))
grande = CrossSection.square((L, H + 10), center=True)
izq_cs = grande.translate((-L / 2, 0)) + llave
der_cs = grande.translate((L / 2, 0)) - llave.offset(HOLGURA, JoinType.Round, circular_segments=96)
izq = barra ^ prism(izq_cs, -2, T + 2)
der = barra ^ prism(der_cs, -2, T + 2)


def exportar(man, nombre):
    mm = man.to_mesh()
    t = trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts, process=False)
    t.apply_translation((-t.bounds[0][0], -t.bounds[0][1], 0))
    p = os.path.join(HERE, nombre)
    t.export(p)
    print(nombre, " estanco:", t.is_watertight, " vol cm3: %.1f" % (t.volume / 1000), " caja:", np.round(t.extents, 1),
          " cuerpos:", len(man.decompose()))

exportar(izq, "barra_portaplacas_pieza_A_izquierda.stl")
exportar(der, "barra_portaplacas_pieza_B_derecha.stl")

