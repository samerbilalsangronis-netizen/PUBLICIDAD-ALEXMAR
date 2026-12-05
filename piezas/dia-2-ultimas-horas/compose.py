import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
F, D = sys.argv[1], sys.argv[2]
V2=len(sys.argv)>3
A=lambda s: ImageFont.truetype(f'{F}/Anton.ttf',s); I8=lambda s: ImageFont.truetype(f'{F}/Inter-800.ttf',s)
BL=(255,255,255); NAR=(232,93,36); NARC=(255,170,120)
src=ImageOps.exif_transpose(Image.open(f'{D}/foto-original-2.jpg' if V2 else f'{D}/foto-original.jpg')).convert('RGB')
if not V2: box=(120,565,225,605); src.paste(src.crop(box).filter(ImageFilter.GaussianBlur(20)),box)  # placa
src=ImageEnhance.Contrast(ImageEnhance.Color(src).enhance(1.12)).enhance(1.06)
logo=Image.open('/home/user/PUBLICIDAD-ALEXMAR/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA')
def make(W,H,out):
    s=max(W/src.width,H/src.height); im=src.resize((round(src.width*s),round(src.height*s)),Image.LANCZOS)
    x=(im.width-W)//2; y=(im.height-H)//2; im=im.crop((x,y,x+W,y+H)).convert('RGBA')
    g=Image.new('L',(1,H))
    for j in range(H):
        t=j/H; a=max(0,1-t/0.42)*215+max(0,(t-0.70)/0.30)**1.3*200; g.putpixel((0,j),int(min(255,a)))
    im.alpha_composite(Image.composite(Image.new('RGBA',(W,H),(0,0,0,255)),Image.new('RGBA',(W,H),(0,0,0,0)),g.resize((W,H))))
    d=ImageDraw.Draw(im); k=W/1080
    def ct(y,t,f,fill,sp=0):
        w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1); x=(W-w)/2
        for c in t: d.text((x+3,y+4),c,font=f,fill=(0,0,0,150)); d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
    top=int(H*0.06)
    lg=logo.copy(); lg.thumbnail((int(230*k),int(230*k))); im.alpha_composite(lg,((W-lg.width)//2,top))
    y0=top+lg.height+int(30*k)
    ct(y0,'¡ÚLTIMAS HORAS!',A(int(150*k)),BL)
    ct(y0+int(190*k),'DE DESCUENTOS',A(int(112*k)),NARC,sp=int(3*k))
    t='APROVECHA'; f=A(int(96*k)); w=d.textlength(t,font=f); px=int(40*k); yb=y0+int(355*k)
    d.rectangle(((W-w)/2-px,yb,(W+w)/2+px,yb+int(138*k)),fill=NAR); d.text(((W-w)/2,yb+int(8*k)),t,font=f,fill=BL)
    if V2:
        ct(H-int(300*k),'SEDE PUEBLO LLANO',A(int(84*k)),BL,sp=int(2*k))
        ct(H-int(195*k),'C-9, SECTOR LA CURVA DE LOS LUISES',I8(int(32*k)),NARC,sp=1)
    else:
        ct(H-int(300*k),'HOY CERRAMOS A LAS 4 PM',A(int(72*k)),BL)
        ct(H-int(200*k),'SEDE PUEBLO LLANO · C-9, LA CURVA DE LOS LUISES',I8(int(28*k)),NARC,sp=1)
    ct(H-int(140*k),'0416-676 83 93',I8(int(40*k)),BL,sp=2)
    im.convert('RGB').save(out,quality=94)
make(1080,1920,f'{D}/alexmar-ultimas-horas-historia-v2.jpg' if V2 else f'{D}/alexmar-ultimas-horas-historia.jpg')
