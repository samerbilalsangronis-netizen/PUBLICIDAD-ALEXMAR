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

# ventana central para ahorrar material y tiempo
VENT = (55.0, 7.0)                 # medio largo, medio alto
barra -= prism(stadium(-VENT[0], VENT[0], 0, 2 * VENT[1]), -1, T + 1)

m = barra.to_mesh()
tm = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
dest = os.path.join(HERE, "barra_universal_portaplacas.stl")
tm.export(dest)
print("STL:", dest)
print("estanco:", tm.is_watertight, " volumen cm3: %.1f" % (tm.volume / 1000), " caja:", np.round(tm.extents, 2))
