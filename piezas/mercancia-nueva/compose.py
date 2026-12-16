# Posts de producto "Llegó mercancía nueva" (16 dic) · una imagen 1080x1350 por producto
# Uso: python3 compose.py   (lee fotos y frames de videos-a-editar/mercancia-nueva)
import os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps, ImageFilter
R = '/home/user/PUBLICIDAD-ALEXMAR'
D = os.path.dirname(os.path.abspath(__file__))
S = f'{R}/videos-a-editar/mercancia-nueva'
F = f'{R}/produccion/assets/fuentes-ttf'
A = lambda s: ImageFont.truetype(f'{F}/Anton.ttf', s)
I8 = lambda s: ImageFont.truetype(f'{F}/Inter-800.ttf', s)
I7 = lambda s: ImageFont.truetype(f'{F}/Inter-700.ttf', s)
W, H = 1080, 1350; NAR = (232, 93, 36); NARC = (255, 170, 120)
LOGO = Image.open(f'{R}/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA')

# (salida, fuente, giro, centro x, centro y, ancho del recorte 0-1, antetítulo, líneas del título, datos)
# Las fotos se usan SIN el giro EXIF (así el texto de la caja queda derecho); f1 va al revés (180).
P = [
    ('01-cargador-bateria', 'frame-v1.jpg', 0, 0.5, 0.22, 1.0, 'CARGADOR DE BATERÍA', ['CARGADOR', '12V · 24V'], '8A / 4A  ·  REPARACIÓN POR PULSOS'),
    ('02-kit-led-k150-pro', 'frame-v3.jpg', 0, 0.5, 0.36, 1.0, 'LUCES LED · KIT', ['KIT LED', 'K150 PRO'], '55.000 LM  ·  300 W  ·  60 MESES DE GARANTÍA'),
    ('03-bombillos-led-h1', 'frame-v4.jpg', 0, 0.5, 0.62, 1.0, 'LUCES LED · FAROS', ['BOMBILLOS LED', 'H1'], 'LED HEADLIGHT  ·  SCORPIONS'),
    ('04-halogeno-57-24v', 'f1-57-24v.jpg', 180, 0.5, 0.5, 1.0, 'BOMBILLO HALÓGENO', ['57 · 24V 4W'], 'PARA CAMIONES  ·  ORIGINAL PREMIUM'),
    ('05-halogeno-67-12v', 'f2-67-12v.jpg', 0, 0.5, 0.5, 0.9, 'BOMBILLO HALÓGENO', ['67 · 12V 10W'], 'CARROS Y MOTOS'),
    ('06-halogeno-1073-1156', 'f3-1073-1156.jpg', 0, 0.55, 0.55, 0.85, 'BOMBILLO HALÓGENO', ['1073/1156', 'ÁMBAR'], '12V  ·  21W  ·  CARROS Y MOTOS'),
    ('07-cargador-usb', 'f4-cargador-usb.jpg', 0, 0.55, 0.5, 1.0, 'ACCESORIOS', ['CARGADOR USB', 'UNIVERSAL'], 'PARA EL TABLERO DE TU CARRO'),
    ('08-ambientador-black-odor', 'frame-v7.jpg', 0, 0.5, 0.62, 1.0, 'AMBIENTADOR PARA CARRO', ['BLACK ODOR'], 'CAR FRAGRANCE  ·  SCORPIONS'),
    ('09-aditivo-gas-oil', 'frame-v8.jpg', 0, 0.5, 0.33, 1.0, 'ADITIVOS', ['GAS OIL', 'INYECTORES'], 'ACONDICIONADOR PARA DIÉSEL'),
]
Y0, Y1 = 460, 1240  # zona de la foto

def sh(d, xy, t, f, fill, sp=0):
    x, y = xy
    for c in t:
        d.text((x + 3, y + 4), c, font=f, fill=(0, 0, 0, 170)); d.text((x, y), c, font=f, fill=fill)
        x += d.textlength(c, font=f) + sp
def tw(d, t, f, sp=0): return sum(d.textlength(c, font=f) for c in t) + sp * (len(t) - 1)
def ct(d, y, t, f, fill, sp=0): sh(d, ((W - tw(d, t, f, sp)) / 2, y), t, f, fill, sp)

def foto(path, rot, cx, cy, wf):
    im = Image.open(path).convert('RGB')
    if rot: im = im.rotate(rot, expand=True)
    ar = W / (Y1 - Y0)
    cw = im.width * wf; ch = cw / ar
    if ch > im.height: ch = im.height; cw = ch * ar
    x = min(max(cx * im.width - cw / 2, 0), im.width - cw); y = min(max(cy * im.height - ch / 2, 0), im.height - ch)
    im = im.crop((round(x), round(y), round(x + cw), round(y + ch))).resize((W, Y1 - Y0), Image.LANCZOS)
    return ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.05)).enhance(1.10)

def grad(im, y0, y1, a0, a1):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for y in range(y0, y1):
        a = a0 + (a1 - a0) * (y - y0) / max(1, y1 - y0)
        d.line((0, y, W, y), fill=(11, 11, 11, int(a)))
    im.alpha_composite(g)

def pieza(n, src, rot, cx, cy, wf, ante, tit, dato):
    ft = foto(f'{S}/{src}', rot, cx, cy, wf)
    im = Image.new('RGBA', (W, H), (11, 11, 11, 255))
    glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse((-200, -300, 900, 500), fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(140))
    im.alpha_composite(Image.composite(Image.new('RGBA', (W, H), NAR + (255,)), Image.new('RGBA', (W, H), (0, 0, 0, 0)), glow))
    im.paste(ft, (0, Y0))
    grad(im, Y0, Y0 + 110, 255, 0); grad(im, 1060, Y1, 0, 230)
    d = ImageDraw.Draw(im)
    d.rectangle((0, Y1, W, H), fill=(0, 0, 0))
    lg = LOGO.copy(); lg.thumbnail((150, 150)); im.alpha_composite(lg, (44, 18))
    tn = '¡LLEGÓ NUEVO!'; f = I8(30); w = tw(d, tn, f, 2)
    d.rounded_rectangle((W - 60 - w - 40, 56, W - 60, 114), 29, fill=NAR)
    sh(d, (W - 60 - w - 20, 66), tn, f, (255, 255, 255), sp=2)
    th = 100 if len(tit) == 2 else 120
    y = 214 if len(tit) == 2 else 230
    sh(d, (60, y - 34), ante, I8(26), NARC, sp=5)
    for t in tit:
        f = A(th)
        while tw(d, t, f) > W - 120: f = A(f.size - 4)
        sh(d, (56, y), t, f, (255, 255, 255)); y += th + 8
    y += 22
    d.rectangle((60, y + 8, 200, y + 18), fill=NAR)
    sh(d, (220, y - 4), dato, I8(26), (235, 235, 235), sp=1)
    ct(d, 1180, 'TÚ LO COMPRAS, NOSOTROS LO INSTALAMOS', I7(30), NARC, sp=1)
    sh(d, (60, 1258), '0416-676 83 93', A(52), (255, 255, 255), sp=1)
    t1 = 'TOVAR · PUEBLO LLANO'; t2 = 'ENVÍOS A TODO EL PAÍS'
    sh(d, (W - 60 - tw(d, t1, I8(24), 2), 1262), t1, I8(24), NARC, sp=2)
    sh(d, (W - 60 - tw(d, t2, I7(22), 1), 1296), t2, I7(22), (220, 220, 220), sp=1)
    d.rectangle((0, H - 12, W, H), fill=NAR)
    im.convert('RGB').save(f'{D}/alexmar-mercancia-{n}.jpg', quality=92)

for p in P: pieza(*p)
print('ok', len(P))
