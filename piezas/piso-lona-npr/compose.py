import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps, ImageFilter
R='/home/user/PUBLICIDAD-ALEXMAR'; F=R+'/produccion/assets/fuentes-ttf'; D=sys.argv[1]
A=lambda s: ImageFont.truetype(f'{F}/Anton.ttf',s); I8=lambda s: ImageFont.truetype(f'{F}/Inter-800.ttf',s); I7=lambda s: ImageFont.truetype(f'{F}/Inter-700.ttf',s)
W,H=1080,1350; NAR=(232,93,36); NARC=(255,170,120)
LOGO=Image.open(R+'/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA')
def sh(d,xy,t,f,fill,sp=0):
    x,y=xy
    for c in t: d.text((x+3,y+4),c,font=f,fill=(0,0,0,170)); d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
def tw(d,t,f,sp=0): return sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1)
bg=Image.open(f'{D}/ia2.png').convert('RGB').resize((W,H),Image.LANCZOS)
bg=ImageEnhance.Contrast(ImageEnhance.Color(bg).enhance(1.08)).enhance(1.05).convert('RGBA')
g=Image.new('L',(1,H))
for j in range(H):
    t=j/H; a=max(0,1-t/0.30)**1.2*215+max(0,(t-0.70)/0.30)**1.3*240; g.putpixel((0,j),int(min(255,a)))
bg.alpha_composite(Image.composite(Image.new('RGBA',(W,H),(0,0,0,255)),Image.new('RGBA',(W,H),(0,0,0,0)),g.resize((W,H))))
d=ImageDraw.Draw(bg)
lg=LOGO.copy(); lg.thumbnail((200,200)); bg.alpha_composite(lg,(40,30))
x=W-60
t='PARA CHEVROLET NPR'; f=I8(34); sh(d,(x-tw(d,t,f,6),62),t,f,NARC,6)
t='PISO EN LONA'; f=A(132); sh(d,(x-tw(d,t,f),100),t,f,(255,255,255))
d.rectangle((x-220,288,x,300),fill=NAR)
# tarjeta foto real
p=ImageOps.exif_transpose(Image.open(f'{D}/piso.jpg')).convert('RGB')
p=p.crop((340,40,880,1440)); p=ImageEnhance.Contrast(ImageEnhance.Color(p).enhance(1.05)).enhance(1.05)
cw=190; ch=round(cw*p.height/p.width); p=p.resize((cw,ch),Image.LANCZOS)
cx,cy=40,H-ch-300
sd=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sd).rounded_rectangle((cx-6+8,cy-6+10,cx+cw+6+8,cy+ch+6+10),18,fill=(0,0,0,170)); bg.alpha_composite(sd.filter(ImageFilter.GaussianBlur(10)))
d.rounded_rectangle((cx-6,cy-6,cx+cw+6,cy+ch+6),16,fill=NAR)
m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),12,fill=255); bg.paste(p,(cx,cy),m)
t='FOTO REAL'; f=I8(22); w=tw(d,t,f,3); d.rounded_rectangle((cx+cw/2-w/2-14,cy+ch-10,cx+cw/2+w/2+14,cy+ch+28),10,fill=(11,11,11)); sh(d,(cx+cw/2-w/2,cy+ch-6),t,f,NARC,3)
# bajo
t='A LA MEDIDA · FÁCIL DE LIMPIAR · CON LOGO NPR'; f=I8(28); sh(d,((W-tw(d,t,f,1))/2,H-238),t,f,(255,255,255),1)
t='TÚ LO COMPRAS, NOSOTROS LO INSTALAMOS'; f=A(54); sh(d,((W-tw(d,t,f))/2,H-190),t,f,NARC)
d.rectangle((0,H-12,W,H),fill=NAR)
sh(d,(60,H-82),'0416-676 83 93',I8(38),(255,255,255),1)
t='TOVAR · PUEBLO LLANO'; f=I8(28); sh(d,(W-60-tw(d,t,f,2),H-76),t,f,NARC,2)
bg.convert('RGB').save(sys.argv[2],quality=93)
