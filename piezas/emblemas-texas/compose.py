# Láminas 4:5 de los emblemas Texas Edition: portada con los 5 modelos + una lámina por modelo.
# Uso: python3 compose.py <carpeta-fuentes-ttf> <carpeta-fotos (videos-a-editar/emblemas-texas)> <salida>
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps, ImageFilter
F, S, D = sys.argv[1], sys.argv[2], sys.argv[3]
A=lambda s: ImageFont.truetype(f'{F}/Anton.ttf',s); I8=lambda s: ImageFont.truetype(f'{F}/Inter-800.ttf',s)
W,H=1080,1350; NAR=(232,93,36); NARC=(255,170,120)
LOGO=Image.open('/home/user/PUBLICIDAD-ALEXMAR/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA')
def sh(d,xy,t,f,fill,sp=0):
    x,y=xy
    for c in t: d.text((x+3,y+4),c,font=f,fill=(0,0,0,160)); d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
def ct(d,y,t,f,fill,sp=0):
    w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1); sh(d,((W-w)/2,y),t,f,fill,sp)
def pie(d,n,total):
    d.rectangle((0,H-12,W,H),fill=NAR)
    sh(d,(60,H-70),'0416-676 83 93',I8(32),(255,255,255),sp=1)
    t=f'{n}/{total}'; f=I8(28); sh(d,(W-60-d.textlength(t,font=f),H-66),t,f,NARC)
def fondo(n):
    im=Image.open(f'{S}/f{n}.jpg').convert('RGB'); im=ImageOps.fit(im,(W,H),Image.LANCZOS)
    im=im.filter(ImageFilter.GaussianBlur(30)); im=ImageEnhance.Brightness(im).enhance(0.4).convert('RGBA')
    g=Image.new('L',(1,H))
    for j in range(H): t=j/H; g.putpixel((0,j),int(min(255,max(0,(t-0.5)/0.5)**1.3*200)))
    im.alpha_composite(Image.composite(Image.new('RGBA',(W,H),(0,0,0,255)),Image.new('RGBA',(W,H),(0,0,0,0)),g.resize((W,H))))
    return im
def tarjeta(k,w):
    im=Image.open(f'{S}/emblema-{k}.jpg').convert('RGB')
    im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.1)).enhance(1.05)
    im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    b=max(3,w//250); c=Image.new('RGBA',(w+2*b,im.height+2*b),NAR+(255,)); c.paste(im,(b,b))
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.width-1,c.height-1),radius=w//40,fill=255); c.putalpha(m)
    s=Image.new('RGBA',(c.width+80,c.height+80),(0,0,0,0)); ImageDraw.Draw(s).rounded_rectangle((40,55,40+c.width,55+c.height),radius=w//40,fill=(0,0,0,200))
    s=s.filter(ImageFilter.GaussianBlur(22)); s.alpha_composite(c,(40,40)); return s
M=[('bandera',6,'BANDERA USA','Letras cromadas + barra con bandera'),
   ('rojo',5,'CROMADO Y ROJO','Letras cromadas + barra roja'),
   ('negro-cromado',4,'CROMADO Y NEGRO','Letras cromadas + barra negra'),
   ('bandera-bn',4,'BANDERA NEGRA','Bandera en blanco y negro'),
   ('negro-total',3,'NEGRO TOTAL','Todo en negro brillante')]
total=len(M)+1
def lamina(i,k,n,tit,sub):
    im=fondo(n); d=ImageDraw.Draw(im)
    lg=LOGO.copy(); lg.thumbnail((220,220)); im.alpha_composite(lg,(40,30))
    t=tarjeta(k,1000); im.alpha_composite(t,((W-t.width)//2,330))
    sh(d,(60,780),f'EMBLEMA TEXAS EDITION · MODELO {i} DE {len(M)}',I8(32),NARC,sp=2)
    sh(d,(56,825),tit,A(140),(255,255,255))
    d.rectangle((60,1010,280,1022),fill=NAR)
    f=I8(40); w=d.textlength(sub,font=f); d.rectangle((60,1060,60+w+44,1130),fill=(0,0,0,170)); d.rectangle((60,1060,68,1130),fill=NAR)
    d.text((82,1070),sub,font=f,fill='white')
    pie(d,i+1,total); im.convert('RGB').save(f'{D}/emblema-texas-{i+1:02d}-{k}.jpg',quality=93)
def portada():
    im=fondo(1); d=ImageDraw.Draw(im)
    lg=LOGO.copy(); lg.thumbnail((250,250)); im.alpha_composite(lg,((W-lg.width)//2,24))
    ct(d,270,'¡LLEGARON!',I8(38),NARC,sp=4)
    ct(d,318,'EMBLEMAS TEXAS EDITION',A(104),(255,255,255))
    pos=[(40,490),(560,490),(40,700),(560,700),(300,910)]
    for (k,_,_,_),(x,y) in zip(M,pos):
        t=tarjeta(k,480); im.alpha_composite(t,(x-30,y-40))
    t='5 MODELOS · DESLIZA >>'; f=A(58); w=d.textlength(t,font=f); d.rectangle(((W-w)/2-34,1150,(W+w)/2+34,1240),fill=NAR); d.text(((W-w)/2,1155),t,font=f,fill='white')
    pie(d,1,total); im.convert('RGB').save(f'{D}/emblema-texas-01-todos.jpg',quality=93)
portada()
for i,(k,n,tit,sub) in enumerate(M,1): lamina(i,k,n,tit,sub)
