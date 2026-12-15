import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
R='/home/user/PUBLICIDAD-ALEXMAR'; F=R+'/produccion/assets/fuentes-ttf'; D=sys.argv[1]
A=lambda s: ImageFont.truetype(f'{F}/Anton.ttf',s); I8=lambda s: ImageFont.truetype(f'{F}/Inter-800.ttf',s)
W,H=1080,1350; NAR=(232,93,36); NARC=(255,170,120)
LOGO=Image.open(R+'/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA')
def sh(d,xy,t,f,fill,sp=0):
    x,y=xy
    for c in t: d.text((x+3,y+4),c,font=f,fill=(0,0,0,170)); d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
def tw(d,t,f,sp=0): return sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1)
bg=Image.new('RGBA',(W,H),(11,11,11,255))
# camion
t=Image.open(f'{D}/t1.png').convert('RGB'); t=ImageEnhance.Contrast(t).enhance(1.05)
t=t.resize((1080,round(1080*t.height/t.width)),Image.LANCZOS)
ty=200; m=Image.new('L',t.size,255); md=ImageDraw.Draw(m)
for j in range(80): md.line((0,j,t.width,j),fill=int(255*j/80)); md.line((0,t.height-1-j,t.width,t.height-1-j),fill=int(255*(j/80)**1.5))
bg.paste(t,(0,ty),m)
d=ImageDraw.Draw(bg)
# piso
p=Image.open(f'{D}/cut.png').convert('RGBA'); p=p.crop(p.getchannel('A').getbbox()); p=p.rotate(90,expand=True,resample=Image.BICUBIC)
p=ImageEnhance.Contrast(ImageEnhance.Color(p).enhance(0.55)).enhance(1.12)
pw=1000; p=p.resize((pw,round(pw*p.height/p.width)),Image.LANCZOS)
px,py=(W-pw)//2,790
s=Image.new('RGBA',(W,H),(0,0,0,0)); s.paste((0,0,0,200),(px+10,py+22),p.getchannel('A')); bg.alpha_composite(s.filter(ImageFilter.GaussianBlur(16)))
gl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gl).ellipse((px-40,py-30,px+pw+40,py+p.height+40),fill=(232,93,36,40)); bg.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40)))
bg.alpha_composite(p,(px,py))
d=ImageDraw.Draw(bg)
lg=LOGO.copy(); lg.thumbnail((200,200)); bg.alpha_composite(lg,(40,30))
x=W-60
tt='PARA CHEVROLET NPR'; f=I8(34); sh(d,(x-tw(d,tt,f,6),55),tt,f,NARC,6)
tt='PISO EN LONA'; f=A(132); sh(d,(x-tw(d,tt,f),92),tt,f,(255,255,255))
d.rectangle((x-220,280,x,292),fill=NAR)
yb=py+p.height+38
tt='A LA MEDIDA  ·  TALONERA DE GOMA  ·  BORDE COSIDO'; f=I8(28); sh(d,((W-tw(d,tt,f,1))/2,yb),tt,f,(255,255,255),1)
tt='TÚ LO COMPRAS, NOSOTROS LO INSTALAMOS'; f=A(54); sh(d,((W-tw(d,tt,f))/2,yb+48),tt,f,NARC)
d.rectangle((0,H-12,W,H),fill=NAR)
sh(d,(60,H-82),'0416-676 83 93',I8(38),(255,255,255),1)
tt='TOVAR · PUEBLO LLANO'; f=I8(28); sh(d,(W-60-tw(d,tt,f,2),H-76),tt,f,NARC,2)
bg.convert('RGB').save(sys.argv[2],quality=93)
