import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps
F, D = sys.argv[1], sys.argv[2]
A=lambda s: ImageFont.truetype(f'{F}/Anton.ttf',s); I8=lambda s: ImageFont.truetype(f'{F}/Inter-800.ttf',s)
BL=(255,255,255); NAR=(232,93,36); NARC=(255,170,120)
src=ImageOps.exif_transpose(Image.open(f'{D}/foto-original.jpg')).convert('RGB')
src=ImageEnhance.Contrast(ImageEnhance.Color(src).enhance(1.12)).enhance(1.06)
logo=Image.open('/home/user/PUBLICIDAD-ALEXMAR/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA')
def make(W,H,out):
    s=max(W/src.width,H/src.height); im=src.resize((round(src.width*s),round(src.height*s)),Image.LANCZOS)
    x=(im.width-W)//2; y=0 if H<1500 else (im.height-H)//2; im=im.crop((x,y,x+W,y+H)).convert('RGBA')
    g=Image.new('L',(1,H))
    for j in range(H):
        t=j/H; a=max(0,1-t/(0.30 if H<1500 else 0.30))*200+max(0,(t-0.62)/0.38)**1.3*225; g.putpixel((0,j),int(min(255,a)))
    im.alpha_composite(Image.composite(Image.new('RGBA',(W,H),(0,0,0,255)),Image.new('RGBA',(W,H),(0,0,0,0)),g.resize((W,H))))
    d=ImageDraw.Draw(im); k=W/1080
    def ct(y,t,f,fill,sp=0):
        w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1); x=(W-w)/2
        for c in t: d.text((x+3,y+4),c,font=f,fill=(0,0,0,150)); d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
    top=int(H*0.05)
    ct(top,'¡FELIZ Y BENDECIDO',A(int(112*k)),BL)
    ct(top+int(140*k),'INICIO DE SEMANA!',A(int(112*k)),NARC)
    yb=H-int(400*k)
    if H>1500: lg=logo.copy(); lg.thumbnail((int(200*k),int(200*k))); im.alpha_composite(lg,(W-lg.width-int(30*k),yb-lg.height-int(30*k))) if H>1500 else None
    t='¡ABIERTOS PARA TI!'; f=A(int(84*k)); w=d.textlength(t,font=f); px=int(36*k)
    d.rectangle(((W-w)/2-px,yb,(W+w)/2+px,yb+int(122*k)),fill=NAR); d.text(((W-w)/2,yb+int(6*k)),t,font=f,fill=BL)
    ct(yb+int(160*k),'AUTOPERIQUITOS Y ROTULADOS ALEXMAR',I8(int(34*k)),BL,sp=1)
    ct(yb+int(215*k),'TOVAR · MÉRIDA  ·  0416-676 83 93',I8(int(34*k)),NARC,sp=1)
    im.convert('RGB').save(out,quality=94)
make(1080,1920,f'{D}/alexmar-inicio-semana-historia.jpg')
make(1080,1350,f'{D}/alexmar-inicio-semana-post.jpg')
