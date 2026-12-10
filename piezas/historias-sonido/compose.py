import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps, ImageFilter
F,D,R=sys.argv[1],sys.argv[2],sys.argv[3]
A=lambda s: ImageFont.truetype(f'{F}/Anton.ttf',s); I8=lambda s: ImageFont.truetype(f'{F}/Inter-800.ttf',s)
W,H=1080,1920; NAR=(232,93,36); NARC=(255,170,120)
LOGO=Image.open(f'{R}/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA')
def lienzo(src=None):
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    if src:
        s=ImageOps.exif_transpose(Image.open(src)).convert('RGB'); s=ImageEnhance.Color(s).enhance(1.1)
        im=ImageOps.fit(s,(W,H),Image.LANCZOS,centering=(0.5,0.45)).convert('RGBA')
    g=Image.new('L',(1,H))
    for j in range(H):
        t=j/H; a=max(0,1-t/0.38)*210+max(0,(t-0.66)/0.34)**1.3*225; g.putpixel((0,j),int(min(255,a)))
    im.alpha_composite(Image.composite(Image.new('RGBA',(W,H),(0,0,0,255)),Image.new('RGBA',(W,H),(0,0,0,0)),g.resize((W,H))))
    return im
def ct(d,y,t,f,fill,sp=0):
    w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1); x=(W-w)/2
    for c in t: d.text((x+3,y+4),c,font=f,fill=(0,0,0,160)); d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
def tag(d,y,t,size=88):
    f=A(size); w=d.textlength(t,font=f); d.rectangle(((W-w)/2-38,y,(W+w)/2+38,y+int(size*1.42)),fill=NAR); d.text(((W-w)/2,y+6),t,font=f,fill='white')
def pie(d):
    ct(d,H-230,'AUTOPERIQUITOS Y ROTULADOS ALEXMAR',I8(32),(255,255,255),sp=1)
    ct(d,H-175,'TOVAR · PUEBLO LLANO  ·  0416-676 83 93',I8(32),NARC,sp=1)
def logo(im,y=110,s=240):
    lg=LOGO.copy(); lg.thumbnail((s,s)); im.alpha_composite(lg,((W-lg.width)//2,y))
# 1: overlay transparente para el video del carro
im=lienzo(); d=ImageDraw.Draw(im); logo(im)
ct(d,400,'¿TU CARRO NECESITA',A(104),(255,255,255)); ct(d,535,'MÁS SONIDO? 🔊'.replace(' 🔊',''),A(140),NARC)
tag(d,H-420,'ESCRÍBENOS "SONIDO"',72); pie(d); im.save(f'{D}/overlay-historia1.png')
# 2: producto estrella
im=lienzo(f'{D}/../carrusel-sonido/fotos/f2.jpg'); d=ImageDraw.Draw(im); logo(im)
ct(d,400,'PANTALLA ANDROID 7"',A(110),(255,255,255)); ct(d,540,'CARPLAY · ANDROID AUTO · GPS',I8(40),NARC,sp=2)
tag(d,H-440,'¡DISPONIBLE YA!',84); pie(d); im.convert('RGB').save(f'{D}/alexmar-historia-sonido-2.jpg',quality=94)
# 3: whatsapp
im=lienzo(f'{D}/../carrusel-sonido/fotos/f7.jpg'); d=ImageDraw.Draw(im); logo(im,s=300)
ct(d,470,'TÚ LO COMPRAS,',A(110),(255,255,255)); ct(d,610,'NOSOTROS LO INSTALAMOS',A(92),NARC)
ct(d,H-560,'ESCRÍBENOS POR WHATSAPP',A(76),(255,255,255)); tag(d,H-450,'0416-676 83 93',96); pie(d)
im.convert('RGB').save(f'{D}/alexmar-historia-sonido-3.jpg',quality=94)
