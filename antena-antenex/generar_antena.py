"""Genera el STL del radomo ANTENEX / ALEXMAR para imprimir (Bambu Lab P1S).

Unidades en mm. Eje Z hacia arriba, base (rosca) en Z=0. Frente = -Y, lateral izquierdo = -X.
Uso:  python3 generar_antena.py   -> antena_version_angosta_antenex.stl
"""
import math, os
import numpy as np
import trimesh
from manifold3d import Manifold, CrossSection, FillRule, Mesh
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------- Medidas ----------------
D, H = 35.0, 85.0            # diámetro y altura total
R = D / 2
FILETE = 4.0                 # radio del borde superior
CHAF_BASE = 0.5              # chaflán exterior en la base (evita pata de elefante)
# Rosca interior (1-1/8"-18 UNEF / NMO), con 0.25 mm de holgura por lado
PASO, D_MAY, D_MEN, L_ROSCA, D_BISEL = 1.4, 28.5, 27.1, 7.5, 29.4
# Cavidad sobre la rosca (para el contacto central del soporte)
D_CAV, Z_CAV = 27.0, 12.0
# Textos
TOP_TXT, TOP_ANCHO, TOP_RELIEVE = "ANTENEX", 22.0, 0.6
LAT_TXT, LAT_ALTO, LAT_RELIEVE, LAT_ZC = "ALEXMAR", 4.0, 0.4, 48.0
EMBED = 0.2                  # cuánto se hunden las letras en el cuerpo para unir bien
SEG = 256


# ---------------- Utilidades ----------------
class FlatPen(BasePen):
    def __init__(self, gs, steps=8):
        super().__init__(gs); self.c, self.cur, self.steps = [], None, steps
    def _moveTo(self, p): self.cur = [p]; self.c.append(self.cur)
    def _lineTo(self, p): self.cur.append(p)
    def _curveToOne(self, p1, p2, p3):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps; u = 1 - t
            self.cur.append(tuple(u**3*a + 3*u*u*t*b + 3*u*t*t*c + t**3*d for a, b, c, d in zip(p0, p1, p2, p3)))
    def _qCurveToOne(self, p1, p2):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps; u = 1 - t
            self.cur.append(tuple(u*u*a + 2*u*t*b + t*t*c for a, b, c in zip(p0, p1, p2)))
    def _closePath(self): pass


FONT = TTFont(os.path.join(HERE, "fonts", "ArchivoBlack.ttf"))
CMAP, GS, HMTX = FONT.getBestCmap(), FONT.getGlyphSet(), FONT["hmtx"]
CAP = FONT["OS/2"].sCapHeight or 700


def texto(s, tracking=20):
    """Contornos del texto en unidades de la fuente (línea base y=0)."""
    polys, x = [], 0
    for ch in s:
        g = CMAP[ord(ch)]
        pen = FlatPen(GS); GS[g].draw(pen)
        for c in pen.c:
            if len(c) > 2:
                polys.append([(px + x, py) for px, py in c])
        x += HMTX[g][0] + tracking
    return polys, x - tracking


def chevron(x, h, w):
    a = h * 0.42
    return [(x + a, h / 2), (x, 0), (x + a, -h / 2), (x + a + w, -h / 2), (x + w, 0), (x + a + w, h / 2)]


def cs(polys):
    return CrossSection(polys, FillRule.EvenOdd)


def a_manifold(tm):
    return Manifold(Mesh(vert_properties=np.asarray(tm.vertices, np.float32),
                         tri_verts=np.asarray(tm.faces, np.uint32)))


# ---------------- Cuerpo ----------------
perfil = [(0, 0), (R - CHAF_BASE, 0), (R, CHAF_BASE), (R, H - FILETE)]
for i in range(1, 25):
    a = i / 24 * math.pi / 2
    perfil.append((R - FILETE + FILETE * math.cos(a), H - FILETE + FILETE * math.sin(a)))
perfil.append((0, H))
cuerpo = Manifold.revolve(CrossSection([perfil]), SEG)

# ---------------- Rosca interior (sólido a restar) ----------------
def radio_rosca(fase):
    """Perfil de la rosca hembra (60°) en una vuelta: radio del hueco según fase axial 0..PASO."""
    rmin, rmax = D_MEN / 2, D_MAY / 2
    prof = rmax - rmin
    flanco = prof * math.tan(math.radians(30))
    fondo = 0.25                                   # plano en el diámetro mayor
    t = fase % PASO
    if t < fondo: return rmax
    t -= fondo
    if t < flanco: return rmax - prof * t / flanco
    t -= flanco
    cresta = PASO - fondo - 2 * flanco
    if t < cresta: return rmin
    t -= cresta
    return rmin + prof * t / flanco

NT, z0, z1 = 360, -1.0, L_ROSCA
zs = np.arange(z0, z1 + 1e-9, 0.04)
th = np.linspace(0, 2 * math.pi, NT, endpoint=False)
V = []
for z in zs:
    for t in th:
        r = radio_rosca(z - PASO * t / (2 * math.pi))
        V.append((r * math.cos(t), r * math.sin(t), z))
V.append((0, 0, z0)); V.append((0, 0, z1))
F, nz = [], len(zs)
for j in range(nz - 1):
    for i in range(NT):
        a, b = j * NT + i, j * NT + (i + 1) % NT
        c, d = a + NT, b + NT
        F += [(a, b, d), (a, d, c)]
cb, ct = len(V) - 2, len(V) - 1
for i in range(NT):
    F.append((cb, (i + 1) % NT, i))
    F.append((ct, (nz - 1) * NT + i, (nz - 1) * NT + (i + 1) % NT))
tm = trimesh.Trimesh(V, F, process=True)
trimesh.repair.fix_normals(tm)
rosca = a_manifold(tm)

bisel = Manifold.cylinder((D_BISEL - D_MEN) / 2 + 1, D_BISEL / 2 + 1, D_MEN / 2, SEG).translate((0, 0, -1))
cavidad = (Manifold.cylinder(Z_CAV - L_ROSCA + 0.5, D_CAV / 2, D_CAV / 2, SEG).translate((0, 0, L_ROSCA - 0.5))
           + Manifold.cylinder(D_CAV / 2, D_CAV / 2, 0, SEG).translate((0, 0, Z_CAV)))   # techo a 45°, sin soportes
pieza = cuerpo - (rosca + bisel + cavidad)

# ---------------- ANTENEX arriba ----------------
polys, w = texto(TOP_TXT)
h_ch = CAP * 0.8
polys.append(chevron(w + 60, h_ch, 120)); polys.append(chevron(w + 60 + h_ch * 0.42, h_ch, 120))
for p in polys[-2:]:
    p[:] = [(x, y + CAP / 2) for x, y in p]
ancho_total = w + 60 + h_ch * 0.42 + h_ch * 0.42 + 120
k = TOP_ANCHO / ancho_total
top = (cs(polys).translate((-ancho_total / 2, -CAP / 2)).scale((k, k))
       .extrude(TOP_RELIEVE + EMBED).translate((0, 0, H - EMBED)))
pieza = pieza + top

# ---------------- ALEXMAR en el lateral izquierdo (vertical, de abajo hacia arriba) ----------------
polys, w = texto(LAT_TXT)
k = LAT_ALTO / CAP
lat = cs(polys).translate((-w / 2, -CAP / 2)).scale((k, k)).extrude(LAT_RELIEVE + EMBED).refine_to_length(0.4)
r0 = R - EMBED
def envolver(v):
    tx, ty, tz = v[0], v[1], v[2]
    phi = math.pi - ty / R
    rr = r0 + tz
    return (rr * math.cos(phi), rr * math.sin(phi), LAT_ZC + tx)
lat = lat.warp(envolver)
pieza = pieza + lat

# ---------------- Exportar ----------------
m = pieza.to_mesh()
out = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
dest = os.path.join(HERE, "antena_version_angosta_antenex.stl")
out.export(dest)
print("STL:", dest)
print("estanco:", out.is_watertight, " volumen cm3: %.1f" % (out.volume / 1000), " caja:", np.round(out.extents, 2),
      " triángulos:", len(out.faces), " cuerpos sueltos:", len(pieza.decompose()))
