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

import numpy as np
from scipy import ndimage as nd
# recorte: alfa de rembg (rembg-f1.png, isnet-general-use) limpiado y con huecos rellenos
src = ImageOps.exif_transpose(Image.open(f'{D}/f1.jpg')).convert('RGB').resize((1530, 2040), Image.LANCZOS)
a = np.array(Image.open(f'{D}/rembg-f1.png'))[:, :, 3] > 200
a = nd.binary_opening(a, iterations=6); a = nd.binary_closing(a, iterations=8); a = nd.binary_fill_holes(a)
lab, n = nd.label(a); sz = nd.sum(a, lab, range(1, n + 1)); a = lab == (np.argmax(sz) + 1)
m = Image.fromarray((a * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5))
src = ImageEnhance.Color(ImageEnhance.Contrast(src).enhance(1.08)).enhance(1.12)
src.putalpha(m); grp = src.crop(m.getbbox())

im = Image.new('RGBA', (W, H), (11, 11, 11, 255))
glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse((60, 430, 760, 1200), fill=120)
glow = glow.filter(ImageFilter.GaussianBlur(130))
im.alpha_composite(Image.composite(Image.new('RGBA', (W, H), NAR + (255,)), Image.new('RGBA', (W, H), (0, 0, 0, 0)), glow))
d = ImageDraw.Draw(im)
lg = LOGO.copy(); lg.thumbnail((200, 200)); im.alpha_composite(lg, (40, 26))
sh(d, (60, 220), 'LUCES LED · CAMIONES', I8(28), NARC, sp=5)
sh(d, (56, 258), 'FARO STOP LED', A(118), (255, 255, 255))
d.rectangle((60, 412, 260, 424), fill=NAR)

gh = 720; g = grp.resize((round(grp.width * gh / grp.height), gh), Image.LANCZOS)
gx, gy = 110, 445
shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sa = g.split()[3].point(lambda v: v * 0.75)
shadow.paste((0, 0, 0, 255), (gx + 14, gy + 22), sa); shadow = shadow.filter(ImageFilter.GaussianBlur(16))
im.alpha_composite(shadow); im.alpha_composite(g, (gx, gy))
d = ImageDraw.Draw(im)
# etiquetas de color a la derecha de cada faro (centros relativos medidos en el recorte)
etq = [(0.13, 'ÁMBAR', (245, 160, 30)), (0.43, 'ROJO', (220, 40, 40)), (0.76, 'BLANCO', (235, 235, 235))]
for fy, t, col in etq:
    y = gy + fy * gh
    d.line((gx + g.width + 30, y, 690, y), fill=col, width=4)
    d.ellipse((gx + g.width + 22, y - 8, gx + g.width + 38, y + 8), fill=col)
    sh(d, (710, y - 42), t, A(76), col)
ct(d, 1180, 'TÚ LO COMPRAS, NOSOTROS LO INSTALAMOS', I7(30), NARC, sp=1)

# pie
d.rectangle((0, 1240, W, H), fill=(0, 0, 0))
sh(d, (60, 1258), '0416-676 83 93', A(52), (255, 255, 255), sp=1)
t1 = 'TOVAR · PUEBLO LLANO'; t2 = 'LUN A SÁB · 8 AM A 6 PM'
sh(d, (W - 60 - tw(d, t1, I8(24), 2), 1262), t1, I8(24), NARC, sp=2)
sh(d, (W - 60 - tw(d, t2, I7(22), 1), 1296), t2, I7(22), (220, 220, 220), sp=1)
d.rectangle((0, H - 12, W, H), fill=NAR)
im.convert('RGB').save(f'{D}/alexmar-faro-stop-led.jpg', quality=93)
print('ok')
