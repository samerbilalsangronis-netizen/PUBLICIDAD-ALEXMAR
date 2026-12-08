import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps, ImageFilter
F, D = sys.argv[1], sys.argv[2]
A=lambda s: ImageFont.truetype(f'{F}/Anton.ttf',s); I8=lambda s: ImageFont.truetype(f'{F}/Inter-800.ttf',s)
W,H=1080,1350; NAR=(232,93,36); NARC=(255,170,120)
LOGO=Image.open('/home/user/PUBLICIDAD-ALEXMAR/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA')
def foto(n, cx=0.5, cy=0.5, rot=0):
    im=ImageOps.exif_transpose(Image.open(f'{D}/fotos/f{n}.jpg')).convert('RGB')
    if rot: im=im.rotate(rot,expand=True)
    im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.1)).enhance(1.05)
    s=max(W/im.width,H/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=int(min(max(im.width*cx-W/2,0),im.width-W)); y=int(min(max(im.height*cy-H/2,0),im.height-H))
    return im.crop((x,y,x+W,y+H)).convert('RGBA')
def grad(im, top=0.18, bot=0.55, a_top=150, a_bot=235):
    g=Image.new('L',(1,H))
    for j in range(H):
        t=j/H; a=max(0,1-t/top)*a_top+max(0,(t-bot)/(1-bot))**1.3*a_bot; g.putpixel((0,j),int(min(255,a)))
    im.alpha_composite(Image.composite(Image.new('RGBA',(W,H),(0,0,0,255)),Image.new('RGBA',(W,H),(0,0,0,0)),g.resize((W,H))))
def sh(d,xy,t,f,fill,sp=0):
    x,y=xy
    for c in t: d.text((x+3,y+4),c,font=f,fill=(0,0,0,160)); d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
def ct(d,y,t,f,fill,sp=0):
    w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1); sh(d,((W-w)/2,y),t,f,fill,sp)
def pie(im,d,n,total):
    d.rectangle((0,H-12,W,H),fill=NAR)
    sh(d,(60,H-70),'0416-676 83 93',I8(32),(255,255,255),sp=1)
    t=f'{n}/{total}'; f=I8(28); sh(d,(W-60-d.textlength(t,font=f),H-66),t,f,NARC)
def producto(out, n, cat, modelo, idx, total, **kw):
    im=foto(n,**kw); grad(im); d=ImageDraw.Draw(im)
    lg=LOGO.copy(); lg.thumbnail((220,220)); im.alpha_composite(lg,(40,30))
    f=A(124 if len(cat)<=14 else 104)
    sh(d,(60,H-390),modelo.upper(),I8(34),NARC,sp=2)
    sh(d,(56,H-340),cat,f,(255,255,255))
    d.rectangle((60,H-170,280,H-158),fill=NAR)
    pie(im,d,idx,total); im.convert('RGB').save(f'{D}/{out}',quality=93)
def portada(out,total):
    base=Image.new('RGBA',(W,H))
    for k,(n,box) in enumerate([(3,(0,0)),(2,(540,0)),(9,(0,675)),(7,(540,675))]):
        im=ImageOps.exif_transpose(Image.open(f'{D}/fotos/f{n}.jpg')).convert('RGB')
        im=ImageOps.fit(im,(540,675),Image.LANCZOS,centering=(0.5,0.45)); base.paste(im,box)
    base=base.convert('RGBA'); base.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,150)))
    d=ImageDraw.Draw(base)
    lg=LOGO.copy(); lg.thumbnail((420,420)); base.alpha_composite(lg,((W-lg.width)//2,150))
    ct(d,610,'TODO EN',A(150),(255,255,255)); ct(d,780,'SONIDO',A(190),NARC)
    t='RADIOS · PANTALLAS · CORNETAS · PLANTAS · BAJOS'; ct(d,1010,t,I8(30),(255,255,255),sp=1)
    t='DESLIZA >>'; f=A(64); w=d.textlength(t,font=f); d.rectangle(((W-w)/2-34,1085,(W+w)/2+34,1185),fill=NAR); d.text(((W-w)/2,1090),t,font=f,fill='white')
    pie(base,d,1,total); base.convert('RGB').save(f'{D}/{out}',quality=93)
def cierre(out,idx,total):
    im=foto(7).filter(ImageFilter.GaussianBlur(14)); im.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,170))); d=ImageDraw.Draw(im)
    lg=LOGO.copy(); lg.thumbnail((460,460)); im.alpha_composite(lg,((W-lg.width)//2,110))
    ct(d,600,'TÚ LO COMPRAS,',A(100),(255,255,255)); ct(d,720,'NOSOTROS LO INSTALAMOS',A(84),NARC)
    t='0416-676 83 93'; f=A(96); w=d.textlength(t,font=f); d.rectangle(((W-w)/2-36,870,(W+w)/2+36,995),fill=NAR); d.text(((W-w)/2,876),t,font=f,fill='white')
    ct(d,1040,'TOVAR: CARRERA 4TA, EL LLANO, DIAGONAL A LM MARKET',I8(27),(255,255,255),sp=1)
    ct(d,1085,'PUEBLO LLANO: C-9, SECTOR LA CURVA DE LOS LUISES',I8(27),(255,255,255),sp=1)
    ct(d,1150,'LUNES A SÁBADO · 8 AM A 6 PM · ENVÍOS A TODO EL PAÍS',I8(27),NARC,sp=1)
    pie(im,d,idx,total); im.convert('RGB').save(f'{D}/{out}',quality=93)
P=[(3,'RADIOS BLUETOOTH','Pioneer MVH-S325BT',{}),(1,'RADIOS BLUETOOTH','Pioneer MVH-X700BT',{}),
   (2,'PANTALLAS ANDROID','Pioneer AVH-7012A · CarPlay · Android Auto',{'cy':0.42}),
   (4,'CORNETAS','Star Audio',{}),(5,'MEDIOS Y TWEETERS','Star Audio 6.5"',{'rot':-90}),
   (6,'MEDIOS 8"','Star Audio MS-BA-8',{}),(11,'MEDIOS','Power SU',{'cy':0.45}),
   (9,'PLANTAS','Star Audio BA-800.4 · 800 W RMS',{}),(10,'PLANTAS PARA BAJO','Stetsom HL400.1 Bass · 400 W RMS',{'cy':0.4}),
   (7,'CAJONES DE BAJO','Star Audio · 400 W',{}),(8,'CONTROLES REMOTOS','Stetsom SX2 · alcance hasta 500 m',{'cy':0.45})]
total=len(P)+2
portada('s01-portada.jpg',total)
for k,(n,c,m,kw) in enumerate(P): producto(f's{k+2:02d}.jpg',n,c,m,k+2,total,**kw)
cierre(f's{total:02d}-cierre.jpg',total,total)
