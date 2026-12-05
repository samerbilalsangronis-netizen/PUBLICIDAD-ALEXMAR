import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
F, D = sys.argv[1], sys.argv[2]
A=lambda s: ImageFont.truetype(f'{F}/Anton.ttf',s); I8=lambda s: ImageFont.truetype(f'{F}/Inter-800.ttf',s)
CREMA=(255,255,255); NAR=(232,93,36); NARC=(255,170,120)
src=ImageOps.exif_transpose(Image.open(f'{D}/foto-original.jpg')).convert('RGB'); print(src.size)
# difuminar placa
r=src.width/1500; box=tuple(int(v*r) for v in (1240,1172,1340,1228)); src.paste(src.crop(box).filter(ImageFilter.GaussianBlur(22)),box)
src=ImageEnhance.Contrast(ImageEnhance.Color(src).enhance(1.1)).enhance(1.05)
logo=Image.open('/home/user/PUBLICIDAD-ALEXMAR/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA')
def make(W,H,out,cx=0.52):
    s=max(W/src.width,H/src.height); im=src.resize((round(src.width*s),round(src.height*s)),Image.LANCZOS)
    x=int(min(max(im.width*cx-W/2,0),im.width-W)); y=(im.height-H)//2; im=im.crop((x,y,x+W,y+H)).convert('RGBA')
    g=Image.new('L',(1,H)); 
    for j in range(H):
        t=j/H; a=max(0,1-t/0.30)*170 + max(0,(t-0.55)/0.45)**1.2*235; g.putpixel((0,j),int(min(255,a)))
    im.alpha_composite(Image.composite(Image.new('RGBA',(W,H),(0,0,0,255)),Image.new('RGBA',(W,H),(0,0,0,0)),g.resize((W,H))))
    d=ImageDraw.Draw(im)
    def ct(y,t,f,fill,sp=0,shadow=True):
        w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1); x=(W-w)/2
        for c in t:
            if shadow: d.text((x+3,y+4),c,font=f,fill=(0,0,0,150))
            d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
        return w
    k=W/1080; top=int(H*0.045)
    ct(top,'¡YA ABRIMOS!',A(int(150*k)),CREMA)
    ct(top+int(185*k),'PUEBLO LLANO',A(int(96*k)),NARC,sp=int(4*k))
    yb=H-int(560*k) if H>1500 else H-int(470*k)
    lg=logo.copy(); lg.thumbnail((int(190*k),int(190*k))); im.alpha_composite(lg,(W-lg.width-int(30*k),yb-lg.height-int(24*k)))
    # etiqueta naranja
    t='DÍA 2 · VIERNES NEGRO'; f=A(int(84*k)); w=d.textlength(t,font=f); px=int(34*k)
    d.rectangle(((W-w)/2-px,yb,(W+w)/2+px,yb+int(120*k)),fill=NAR); d.text(((W-w)/2,yb+int(6*k)),t,font=f,fill=CREMA)
    ct(yb+int(150*k),'APROVECHA NUESTRAS',I8(int(46*k)),CREMA,sp=int(3*k))
    ct(yb+int(210*k),'PROMOCIONES',A(int(110*k)),CREMA)
    ct(H-int(120*k),'0416-676 83 93  ·  AUTOPERIQUITOS Y ROTULADOS ALEXMAR',I8(int(26*k)),NARC,sp=1)
    im.convert('RGB').save(out,quality=94)
make(1080,1920,f'{D}/alexmar-dia2-historia.jpg')
make(1080,1350,f'{D}/alexmar-dia2-post.jpg')
