# Post faro LED amarilla 10" · apagada (recorte real) + encendida (foto real)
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


def panel(fn, box, label, col):
    im0 = ImageOps.exif_transpose(Image.open(f'{D}/{fn}')).convert('RGB'); k = im0.width / 1659
    c = im0.crop(tuple(int(v * k) for v in box))
    c = ImageEnhance.Color(ImageEnhance.Contrast(c).enhance(1.05)).enhance(1.1)
    return c, label, col
P = [panel('rojo.jpg', (300, 560, 1340, 1980), 'LUZ ROJA', (215, 40, 40)),
     panel('ambar.jpg', (280, 650, 1320, 2070), 'LUZ ÁMBAR', (240, 150, 20))]

im = Image.new('RGBA', (W, H), (11, 11, 11, 255)); d = ImageDraw.Draw(im)
lg = LOGO.copy(); lg.thumbnail((200, 200)); im.alpha_composite(lg, (40, 26))
sh(d, (60, 220), 'LUCES LED · IVICA', I8(28), NARC, sp=5)
sh(d, (56, 258), 'FARO LUZ DE CRUCE', A(108), (255, 255, 255))
d.rectangle((60, 405, 260, 417), fill=NAR)
pw, ph, py = 470, 640, 455
for i, (c, lab, col) in enumerate(P):
    px = 60 + i * (pw + 20)
    p = ImageOps.fit(c, (pw, ph), Image.LANCZOS).convert('RGBA')
    rm = Image.new('L', (pw, ph), 0); ImageDraw.Draw(rm).rounded_rectangle((0, 0, pw, ph), 22, fill=255); p.putalpha(rm)
    im.alpha_composite(p, (px, py))
    d.rounded_rectangle((px, py, px + pw, py + ph), 22, outline=NAR, width=4)
    f = I8(26); w = tw(d, lab, f, 4)
    d.rounded_rectangle((px + 18, py + 18, px + 18 + w + 36, py + 66), 10, fill=col)
    sh(d, (px + 36, py + 28), lab, f, (255, 255, 255), sp=4)
datos = ['12V - 24V', '16 LED', '11,5 x 12 CM']
f = I8(30); gap = 26
tot = sum(tw(d, t, f, 2) + 48 for t in datos) + gap * (len(datos) - 1); x = (W - tot) / 2
for t in datos:
    w = tw(d, t, f, 2) + 48
    d.rounded_rectangle((x, 1118, x + w, 1176), 29, outline=NARC, width=3)
    sh(d, (x + 24, 1128), t, f, (255, 255, 255), sp=2); x += w + gap
ct(d, 1196, 'TÚ LO COMPRAS, NOSOTROS LO INSTALAMOS', I7(28), NARC, sp=1)

# pie
d.rectangle((0, 1240, W, H), fill=(0, 0, 0))
sh(d, (60, 1258), '0416-676 83 93', A(52), (255, 255, 255), sp=1)
t1 = 'TOVAR · PUEBLO LLANO'; t2 = 'LUN A SÁB · 8 AM A 6 PM'
sh(d, (W - 60 - tw(d, t1, I8(24), 2), 1262), t1, I8(24), NARC, sp=2)
sh(d, (W - 60 - tw(d, t2, I7(22), 1), 1296), t2, I7(22), (220, 220, 220), sp=1)
d.rectangle((0, H - 12, W, H), fill=NAR)
im.convert('RGB').save(f'{D}/alexmar-faro-cruce-ivica.jpg', quality=93)
print('ok')
