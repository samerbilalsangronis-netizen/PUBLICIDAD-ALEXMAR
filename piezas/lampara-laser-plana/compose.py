import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageEnhance
S=sys.argv[1]; OUT=sys.argv[2]
W,H=1080,1350
CREMA=(245,240,232); NAR=(217,119,87); NARC=(240,165,126)
A=lambda s: ImageFont.truetype(f'{S}/Anton.ttf',s)
I7=lambda s: ImageFont.truetype(f'{S}/Inter-700.ttf',s)
I8=lambda s: ImageFont.truetype(f'{S}/Inter-800.ttf',s)
# fondo carbón con resplandor naranja
bg=Image.new('RGB',(W,H),(26,26,26))
g=Image.new('L',(W,H),0); ImageDraw.Draw(g).ellipse((90,330,990,1000),fill=255)
g=g.filter(ImageFilter.GaussianBlur(170))
bg=Image.composite(Image.new('RGB',(W,H),(74,40,28)),bg,g)
v=Image.new('L',(W,H),0); ImageDraw.Draw(v).rectangle((0,0,W,H),fill=0); ImageDraw.Draw(v).ellipse((-200,-150,W+200,H+150),fill=255)
v=v.filter(ImageFilter.GaussianBlur(160)); bg=Image.composite(bg,Image.new('RGB',(W,H),(12,12,12)),v)
# marca de agua diagonal
wm=Image.new('RGBA',(1800,1800),(0,0,0,0)); d=ImageDraw.Draw(wm)
for y in range(0,1800,260):
    for x in range(-200,1800,620): d.text((x+(y//260%2)*300,y),'ALEXMAR',font=A(120),fill=(255,255,255,5))
wm=wm.rotate(28,resample=Image.BICUBIC); bg.paste(wm,(-360,-225),wm)
# producto
p=Image.open(f'{S}/cut-isnet-general-use.png').convert('RGBA'); p=p.crop(p.getbbox())
al=p.split()[3].point(lambda a: 0 if a<40 else a); p.putalpha(al); p=p.crop(p.getbbox())
p=ImageEnhance.Contrast(p).enhance(1.06)
sc=min(900/p.width,610/p.height); p=p.resize((int(p.width*sc),int(p.height*sc)),Image.LANCZOS)
px=(W-p.width)//2; py=375
# sombra
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).ellipse((px+60,py+p.height-40,px+p.width-40,py+p.height+30),fill=190)
sh=sh.filter(ImageFilter.GaussianBlur(28)); bg=Image.composite(Image.new('RGB',(W,H),(5,5,5)),bg,sh)
# reflejo
r=p.transpose(Image.FLIP_TOP_BOTTOM); ra=r.split()[3]
grad=Image.linear_gradient('L').resize(r.size).point(lambda x: max(0,60-x*0.5)); grad=ImageChops.invert(Image.linear_gradient('L').resize(r.size)).point(lambda x: int(x*0.22))
grad=Image.linear_gradient('L').resize(r.size); grad=grad.point(lambda x: int(max(0,(1-x/110))*60) if x<110 else 0)
r.putalpha(ImageChops.multiply(ra,grad)); bg.paste(r,(px,py+p.height-6),r)
# luz de borde naranja
rim=p.split()[3].filter(ImageFilter.GaussianBlur(22)); rimimg=Image.new('RGBA',p.size,NAR+(0,)); rimimg.putalpha(rim.point(lambda a:int(a*0.38)))
canvas=bg.convert('RGBA'); canvas.alpha_composite(rimimg,(px-8,py-6)); canvas.alpha_composite(p,(px,py))
d=ImageDraw.Draw(canvas)
def ctext(y,t,f,fill,sp=0):
    if sp:
        w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1); x=(W-w)/2
        for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
    else:
        w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
# encabezado
ctext(70,'ILUMINACIÓN LED',I8(26),NARC,sp=7)
d.rectangle((W/2-70,118,W/2+70,124),fill=NAR)
t='LÁMPARA LÁSER PLANA'; fs=118
while d.textlength(t,font=A(fs))>980: fs-=2
ctext(140+(118-fs)//2,t,A(fs),CREMA)
ctext(290,'CON BASE TEXAS',A(54),NARC,sp=4)
# especificaciones visibles
ctext(1055,'Base metálica pulida  ·  Diseño TEXAS calado',I7(30),CREMA)
# logo
lg=Image.open('/home/user/PUBLICIDAD-ALEXMAR/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA'); lg.thumbnail((150,150)); canvas.alpha_composite(lg,(W-lg.width-28,1102-lg.height))
# barra inferior
d.rectangle((0,1150,W,H),fill=NAR)
ctext(1170,'0416-676 83 93',A(86),(255,255,255))
ctext(1282,'TOVAR · PUEBLO LLANO   |   LUNES A SÁBADO 8 AM A 6 PM',I8(25),(30,18,12),sp=1)
canvas.convert('RGB').save(OUT,quality=95)
