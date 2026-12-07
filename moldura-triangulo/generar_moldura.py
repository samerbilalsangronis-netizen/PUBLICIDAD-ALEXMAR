"""
Moldura triangular RH (Toyota/Daihatsu 67491-B4010, Terios/Rush) - VERSION 1 (aproximada).
Hecha con las medidas a mano; se refinara cuando llegue el escaneo.

Sistema (vista desde ATRAS, pieza boca abajo sobre la mesa):
  x -> derecha, y -> arriba (hacia la punta), z -> hacia arriba, saliendo de la cara trasera.
  Esquina inferior derecha BR=(0,0); inferior izquierda BL=(-110,0); punta T.
  Borde recto  T-BR = 147 (A); borde curvo T-BL = 130 (E); base = 110 (B).
La cara vista (frente) queda abajo, con su curvatura; broches, costillas y riel salen hacia +z.
"""
import numpy as np, trimesh
from manifold3d import CrossSection, Manifold, JoinType

ESP = 2.1             # espesor de pared
# ---------------- contorno ----------------
A, B, E = 147.0, 110.0, 130.0
ty = None
# punta: |T-BR|=A, |T-BL|=E  ->  resolver
xT = (E**2 - A**2 - B**2) / (2*B)     # con BL en x=-B
# (x+B)^2+y^2=E^2 ; x^2+y^2=A^2  -> 2Bx + B^2 = E^2 - A^2
xT = (E**2 - A**2 - B**2) / (2*B)
yT = np.sqrt(A**2 - xT**2)
T, BR, BL = np.array([xT, yT]), np.array([0., 0.]), np.array([-B, 0.])

def lerp(p, q, t): return p + (q - p) * t

pts = []
# borde recto (BR -> T)
for t in np.linspace(0, 1, 40, endpoint=False): pts.append(lerp(BR, T, t))
# punta redondeada ligeramente: se hace con offset al final
# borde curvo (T -> BL), leve panza hacia afuera (2 mm)
nE = np.array([-(BL - T)[1], (BL - T)[0]]); nE /= np.linalg.norm(nE)
if nE[0] > 0: nE = -nE
for t in np.linspace(0, 1, 40, endpoint=False):
    pts.append(lerp(T, BL, t) + nE * 2.0 * np.sin(np.pi * t))
# base (BL -> BR): panza hacia abajo y una muesca hacia adentro cerca del lado recto
for t in np.linspace(0, 1, 60, endpoint=False):
    x = -B + B * t
    y = -4.0 * np.sin(np.pi * t)                          # panza
    y += 9.0 * np.exp(-((x + 30.0) / 8.0) ** 2)            # muesca (hacia adentro)
    y += 3.0 * np.exp(-((x + 12.0) / 9.0) ** 2)
    pts.append(np.array([x, y]))
contorno = CrossSection([np.array(pts)]).offset(-0.8, JoinType.Round, circular_segments=32) \
                                        .offset(0.8, JoinType.Round, circular_segments=32)

# ---------------- superficie (alturas medidas del borde) ----------------
uA = (T - BR) / A                       # direccion del borde recto
nA = np.array([-uA[1], uA[0]])          # normal hacia adentro (hacia BL)
if nA[0] > 0: nA = -nA
dist_recto = lambda x, y: (np.stack([x, y], -1) - BR) @ nA

ctrl = np.array([
    [*T, 38.1],                         # 1 punta (supuesto = V)
    [*lerp(T, BR, .5), 10.6],           # 2 mitad borde recto
    [*BR, 1.1],                         # 3 esquina inf. derecha
    [-55.0, -4.0, 3.3],                 # 4 mitad de la base
    [*BL, 19.4],                        # 5 esquina inf. izquierda
    [*(lerp(T, BL, .5) + nE * 2), 23.7],  # 6 mitad borde curvo
])

def _tps_fit(P):
    r = np.linalg.norm(P[:, None, :2] - P[None, :, :2], axis=-1)
    K = np.where(r > 0, r**2 * np.log(r + 1e-12), 0)
    Pm = np.c_[np.ones(len(P)), P[:, :2]]
    M = np.block([[K, Pm], [Pm.T, np.zeros((3, 3))]])
    return np.linalg.solve(M, np.r_[P[:, 2], np.zeros(3)])
W = _tps_fit(ctrl)

def z_frente(x, y):
    q = np.stack([x, y], -1)
    r = np.linalg.norm(q[..., None, :] - ctrl[:, :2], axis=-1)
    K = np.where(r > 0, r**2 * np.log(r + 1e-12), 0)
    n = len(ctrl)
    return K @ W[:n] + W[n] + W[n+1]*x + W[n+2]*y

# lomo (D) en la cara vista: pestana plana C=8.7 junto al borde recto, luego lomo de 18.2 de ancho
C_PEST, D_LOMO, H_LOMO = 8.7, 18.2, 2.5
def _suave(a, b, t):
    u = np.clip((t - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def lomo(x, y):
    q = np.stack([x, y], -1) - BR
    d = q @ nA                      # distancia al borde recto
    s_l = q @ uA                    # posicion a lo largo del borde recto
    perfil = _suave(C_PEST, C_PEST + 4, d) * (1 - _suave(C_PEST + D_LOMO - 4, C_PEST + D_LOMO, d))
    extremos = _suave(6, 16, s_l) * (1 - _suave(A - 30, A - 12, s_l))
    return H_LOMO * perfil * extremos

z_tras = lambda x, y: z_frente(x, y) + ESP

def pegar_a_trasera(m, rigido=False, centro=None):
    """Sube una pieza modelada desde z=0 hasta la cara trasera."""
    if rigido:
        return m.translate((0, 0, float(z_tras(*centro)) - 0.6))
    m = m.refine_to_length(2.0)
    return m.warp(lambda v: (v[0], v[1], v[2] + float(z_tras(v[0], v[1])) - 0.6))

# ---------------- cascara ----------------
casc = Manifold.extrude(contorno, ESP).refine_to_length(0.6)
casc = casc.warp(lambda v: (v[0], v[1],
                            v[2] + float(z_frente(v[0], v[1])) - float(lomo(v[0], v[1])) * (1 - v[2] / ESP)))

# reborde perimetral (pestana de 4 mm hacia atras)
reborde_cs = contorno - contorno.offset(-ESP, JoinType.Round, circular_segments=32)
piezas = [pegar_a_trasera(Manifold.extrude(reborde_cs, 4.0 + 0.6))]

recorte = contorno.offset(-ESP + 0.3, JoinType.Round)   # para que nada se salga del borde

# riel S: pared de 2.1 a lo largo del borde recto, en el limite pestana/lomo; seccion 3 mas alta
def tira(p, q, ancho):
    d = q - p; L = np.linalg.norm(d); a = np.degrees(np.arctan2(d[1], d[0]))
    return CrossSection.square((L, ancho)).translate((0, -ancho/2)).rotate(a).translate(tuple(p))
s0, s1 = 10.0, A - 22.0
cortes = np.linspace(s0, s1, 6)
for i in range(5):
    alto = 18.6 if i == 2 else 17.3
    p = BR + uA * cortes[i] + nA * (C_PEST + ESP/2)
    q = BR + uA * cortes[i+1] + nA * (C_PEST + ESP/2)
    cs = tira(p, q, ESP) ^ recorte
    piezas.append(pegar_a_trasera(Manifold.extrude(cs, alto + 0.6)))

# costillas (4), 5.2 de alto, 1.5 de grueso, del borde curvo hasta el riel
for y0, y1 in [(20, 28), (48, 54), (76, 80), (100, 103)]:
    p = np.array([-B, y0]); q = np.array([10.0, y1])
    cs = tira(p, q, 1.5) ^ recorte
    cs = cs - CrossSection.square((400, 400), center=True).translate(tuple(BR + nA * (-200 + C_PEST)))  # no cruzar el riel
    piezas.append(pegar_a_trasera(Manifold.extrude(cs, 5.2 + 0.6)))

# ---------------- broches ----------------
def punto(d_recto, y):
    """punto a 'd_recto' mm del borde recto y a altura y."""
    s = (y - nA[1] * d_recto) / uA[1]
    return BR + uA * s + nA * d_recto

ang = np.degrees(np.arctan2(uA[1], uA[0]))
def clip(c, largo_x, grueso, alto, gancho=5.2):
    """Broche tipo arpon: placa + dientes en la punta (gancho de 5.2 de ancho total)."""
    placa = Manifold.cube((largo_x, grueso, alto + 0.6)).translate((-largo_x/2, -grueso/2, 0))
    diente = (Manifold.cube((largo_x, gancho, 0.1)).translate((-largo_x/2, -gancho/2, alto - 6))
              + Manifold.cube((largo_x, grueso, 0.1)).translate((-largo_x/2, -grueso/2, alto - 1.5))).hull()
    base = Manifold.cube((largo_x + 3, grueso + 3, 2.6)).translate((-(largo_x+3)/2, -(grueso+3)/2, 0))
    m = (placa + diente + base).rotate((0, 0, ang))
    return pegar_a_trasera(m.translate((c[0], c[1], 0)), rigido=True, centro=c)

def pin_bola(c):
    tallo = Manifold.cylinder(29.5 - 2.4 + 0.6, 2.1, circular_segments=48)
    bola = Manifold.sphere(2.4, 48).translate((0, 0, 29.5 + 0.6 - 2.4))
    base = Manifold.cylinder(2.6, 4.0, circular_segments=48)
    m = (tallo + bola + base).translate((c[0], c[1], 0))
    return pegar_a_trasera(m, rigido=True, centro=c)

Q = punto(17.0, 75.0); R = punto(17.0, 32.0); PIN = punto(36.8, 26.6)
piezas += [clip(Q, 8.0, 2.8, 29.6), clip(R, 8.9, 2.8, 31.1), pin_bola(PIN)]

moldura = casc
for p in piezas: moldura = moldura + p
# quitar astillas de volumen cero que dejan los booleanos
moldura = max(moldura.decompose(), key=lambda m: m.volume())

mesh = moldura.to_mesh()
tm = trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts, process=False)
tm.apply_translation(-tm.bounds[0])
out = "moldura_triangulo_RH_v1.stl"
tm.export(out)
# espejo para el lado izquierdo (LH)
lh = tm.copy(); lh.apply_transform(np.diag([-1, 1, 1, 1])); lh.invert(); lh.apply_translation(-lh.bounds[0])
lh.export("moldura_triangulo_LH_v1_espejo.stl")
print(out, "watertight", tm.is_watertight, "bbox", np.round(tm.extents, 1),
      "vol cm3", round(tm.volume / 1000, 1), "cuerpos", len(moldura.decompose()))
print("Q", Q.round(1), "R", R.round(1), "PIN", PIN.round(1), "punta", T.round(1))
