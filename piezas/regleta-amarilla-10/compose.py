# Post regleta LED amarilla 10" · apagada (recorte real) + encendida (foto real)
# Uso: python3 compose.py   (lee apagada.jpg, encendida.jpg y /tmp/cut.png de rembg)
import os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps, ImageFilter, ImageChops
D = os.path.dirname(os.path.abspath(__file__))
F = '/home/user/PUBLICIDAD-ALEXMAR/produccion/assets/fuentes-ttf'
A = lambda s: ImageFont.truetype(f'{F}/Anton.ttf', s)
I8 = lambda s: ImageFont.truetype(f'{F}/Inter-800.ttf', s)
I7 = lambda s: ImageFont.truetype(f'{F}/Inter-700.ttf', s)
W, H = 1080, 1350; NAR = (232, 93, 36); NARC = (255, 170, 120)
LOGO = Image.open('/home/user/PUBLICIDAD-ALEXMAR/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA')

def sh(d, xy, t, f, fill, sp=0):
    x, y = xy
    for c in t:
        d.text((x + 3, y + 4), c, font=f, fill=(0, 0, 0, 160)); d.text((x, y), c, font=f, fill=fill)
        x += d.textlength(c, font=f) + sp
def tw(d, t, f, sp=0): return sum(d.textlength(c, font=f) for c in t) + sp * (len(t) - 1)
def ct(d, y, t, f, fill, sp=0): sh(d, ((W - tw(d, t, f, sp)) / 2, y), t, f, fill, sp)

# ---------- 1) regleta apagada: máscara geométrica de la barra (foto real) ----------
src = ImageOps.exif_transpose(Image.open(f'{D}/apagada.jpg')).convert('RGB')
S = src.width / 1530                     # medidas tomadas a 1530x2040
def edge(p, q, y): return p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1])
L0, L1 = (915, 240), (666, 1840); R0, R1 = (1090, 400), (833, 1840)
TOP, BOT = 128, 1948
m = Image.new('L', (1530, 2040), 0); md = ImageDraw.Draw(m)
pts = []
for y in range(TOP + 60, BOT - 50, 10): pts.append((edge(L0, L1, y), y))
for y in range(BOT - 50, TOP + 60, -10): pts.append((edge(R0, R1, y), y))
md.polygon(pts, fill=255)
for yc in (TOP + 62, BOT - 52):          # extremos redondeados
    xl, xr = edge(L0, L1, yc), edge(R0, R1, yc); r = (xr - xl) / 2
    md.ellipse((xl, yc - r * 0.62, xr, yc + r * 0.62), fill=255)
m = m.resize(src.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(2))
bar = src.copy(); bar = ImageEnhance.Color(ImageEnhance.Contrast(bar).enhance(1.08)).enhance(1.15)
# la punta inferior es translúcida y deja ver el vidrio azulado del mostrador: se tiñe a ámbar
import numpy as np
a = np.asarray(bar).astype(np.float32); r, g, bl = a[..., 0], a[..., 1], a[..., 2]
lum = 0.3 * r + 0.59 * g + 0.11 * bl
amb = np.stack([np.minimum(255, lum * 1.45), np.minimum(255, lum * 0.95), lum * 0.25], -1)
t = np.clip((bl - r + 70) / 80, 0, 1)[..., None]
bar = Image.fromarray((a * (1 - t) + amb * t).astype(np.uint8))
bar.putalpha(m); bar = bar.crop(m.getbbox())
bar = bar.rotate(-(90 - 8.9), expand=True, resample=Image.BICUBIC)   # horizontal, endereza la inclinación
bar = bar.crop(bar.getbbox())

# ---------- 2) regleta encendida: recorte real de la foto ----------
on = ImageOps.exif_transpose(Image.open(f'{D}/encendida.jpg')).convert('RGB')
k = on.width / 2000
on = on.crop((int(250 * k), int(300 * k), int(1950 * k), int(860 * k)))
on = ImageEnhance.Contrast(on).enhance(1.12)

# ---------- composición ----------
im = Image.new('RGBA', (W, H), (11, 11, 11, 255))
glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse((90, 380, 990, 700), fill=110)
glow = glow.filter(ImageFilter.GaussianBlur(120))
im.alpha_composite(Image.composite(Image.new('RGBA', (W, H), NAR + (255,)), Image.new('RGBA', (W, H), (0, 0, 0, 0)), glow))
d = ImageDraw.Draw(im)

lg = LOGO.copy(); lg.thumbnail((200, 200)); im.alpha_composite(lg, (40, 26))
sh(d, (60, 220), 'LUCES LED', I8(28), NARC, sp=5)
sh(d, (56, 258), 'REGLETA AMARILLA 10"', A(108), (255, 255, 255))
d.rectangle((60, 412, 260, 424), fill=NAR)

# apagada
bw = 960; b = bar.resize((bw, round(bar.height * bw / bar.width)), Image.LANCZOS)
by = 545
shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sa = b.split()[3].point(lambda v: v * 0.7)
shadow.paste((0, 0, 0, 255), ((W - bw) // 2 + 10, by + 22), sa); shadow = shadow.filter(ImageFilter.GaussianBlur(14))
im.alpha_composite(shadow); im.alpha_composite(b, ((W - bw) // 2, by))
sh(d, (60, 488), 'APAGADA', I8(26), (255, 255, 255), sp=4)

# encendida
pw, ph = 960, 316; px, py = 60, 745
p = ImageOps.fit(on, (pw, ph), Image.LANCZOS, centering=(0.5, 0.45)).convert('RGBA')
rm = Image.new('L', (pw, ph), 0); ImageDraw.Draw(rm).rounded_rectangle((0, 0, pw, ph), 22, fill=255); p.putalpha(rm)
im.alpha_composite(p, (px, py))
d.rounded_rectangle((px, py, px + pw, py + ph), 22, outline=NAR, width=4)
lab = 'ENCENDIDA'; f = I8(26); w = tw(d, lab, f, 4)
d.rounded_rectangle((px + 20, py + 20, px + 20 + w + 36, py + 68), 10, fill=NAR)
sh(d, (px + 38, py + 30), lab, f, (255, 255, 255), sp=4)

# datos confirmados
datos = ['10 PULGADAS', 'LUZ AMARILLA', 'ALTO BRILLO']
f = I8(30); gap = 26
tot = sum(tw(d, t, f, 2) + 48 for t in datos) + gap * (len(datos) - 1); x = (W - tot) / 2
for t in datos:
    w = tw(d, t, f, 2) + 48
    d.rounded_rectangle((x, 1112, x + w, 1170), 29, outline=NARC, width=3)
    sh(d, (x + 24, 1122), t, f, (255, 255, 255), sp=2); x += w + gap

ct(d, 1196, 'TÚ LO COMPRAS, NOSOTROS LO INSTALAMOS', I7(28), NARC, sp=1)

# pie
d.rectangle((0, 1240, W, H), fill=(0, 0, 0))
sh(d, (60, 1258), '0416-676 83 93', A(52), (255, 255, 255), sp=1)
t1 = 'TOVAR · PUEBLO LLANO'; t2 = 'LUN A SÁB · 8 AM A 6 PM'
sh(d, (W - 60 - tw(d, t1, I8(24), 2), 1262), t1, I8(24), NARC, sp=2)
sh(d, (W - 60 - tw(d, t2, I7(22), 1), 1296), t2, I7(22), (220, 220, 220), sp=1)
d.rectangle((0, H - 12, W, H), fill=NAR)
im.convert('RGB').save(f'{D}/alexmar-regleta-amarilla-10.jpg', quality=93)
print('ok')
