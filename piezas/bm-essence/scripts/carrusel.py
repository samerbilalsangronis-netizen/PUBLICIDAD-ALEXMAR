from PIL import Image, ImageOps, ImageEnhance, ImageFilter, ImageDraw, ImageFont
import numpy as np, os
F='/tmp/bm/fonts/'; OUT='/tmp/bm/carrusel/'; os.makedirs(OUT,exist_ok=True)
ORO=(222,184,98); ORO_CL=(245,222,160); CREMA=(246,238,226); NUDE=(214,190,170); OSC=(14,10,9)
W,H=1080,1350
LOGO=Image.open('/tmp/bm/logo-bm-essence-dorado.png')
U='/mnt/user-data/uploads/'
def font(n,s,w=None):
    f=ImageFont.truetype(F+n,s)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
def mejorar(path, cy=0.5):
    im=ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    w,h=im.size; ch=int(w*H/W); y0=int((h-ch)*cy); im=im.crop((0,y0,w,y0+ch)).resize((W,H),Image.LANCZOS)
    im=ImageOps.autocontrast(im,cutoff=0.5)
    a=np.array(im).astype(float)/255
    a=a**0.92                       # levanta medios tonos
    a=np.clip((a-0.5)*1.10+0.5,0,1)  # contraste
    a[...,0]*=1.03; a[...,2]*=0.97   # cálido
    im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
    im=ImageEnhance.Color(im).enhance(1.10)
    im=im.filter(ImageFilter.UnsharpMask(radius=2,percent=70,threshold=2))
    # viñeta suave
    y=np.linspace(-1,1,H)[:,None]; x=np.linspace(-1,1,W)[None,:]
    v=1-0.28*np.clip((x**2+y**2)-0.35,0,1)
    im=Image.fromarray((np.array(im)*v[...,None]).astype('uint8'))
    return im.convert('RGBA')
def grad(im,top,alto,maxa=225):
    g=Image.new('L',(1,alto))
    for i in range(alto): g.putpixel((0,i),int(maxa*(1-i/alto)**1.4))
    g=g.resize((W,alto))
    if not top: g=g.transpose(Image.FLIP_TOP_BOTTOM)
    c=Image.new('RGBA',(W,alto),OSC+(255,)); c.putalpha(g); im.alpha_composite(c,(0,0 if top else H-alto))
def sombra_txt(d,xy,t,f,fill,anchor='la'):
    d.text((xy[0]+2,xy[1]+3),t,font=f,fill=(0,0,0,170),anchor=anchor); d.text(xy,t,font=f,fill=fill,anchor=anchor)
def logo(im,ancho,x,y,centro=False):
    l=LOGO.resize((ancho,round(LOGO.height*ancho/LOGO.width)),Image.LANCZOS)
    sh=Image.new('RGBA',l.size,(0,0,0,0)); sh.putalpha(l.getchannel('A').point(lambda v:v*0.75)); sh=sh.filter(ImageFilter.GaussianBlur(5))
    if centro: x=(W-ancho)//2
    im.alpha_composite(sh,(x+3,y+4)); im.alpha_composite(l,(x,y)); return y+l.height
def espaciado(d,xy,t,f,fill,sp):
    x,y=xy
    for c in t:
        d.text((x+2,y+2),c,font=f,fill=(0,0,0,150)); d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
def precio(im,cx,cy,r=118,cu=False):
    d=ImageDraw.Draw(im)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).ellipse((cx-r+4,cy-r+8,cx+r+4,cy+r+8),fill=(0,0,0,140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    # disco dorado con degradado
    disco=Image.new('RGBA',(2*r,2*r),(0,0,0,0)); dd=ImageDraw.Draw(disco)
    for i in range(r,0,-1):
        t=i/r; c=tuple(int(a*(t)+b*(1-t)) for a,b in zip((176,132,52),(250,226,150)))
        dd.ellipse((r-i,r-i,r+i,r+i),fill=c+(255,))
    im.alpha_composite(disco,(cx-r,cy-r))
    d.ellipse((cx-r+8,cy-r+8,cx+r-8,cy+r-8),outline=(255,244,200),width=2)
    f=font('Playfair.ttf',96,800); d.text((cx,cy-(14 if cu else 4)),'$20',font=f,fill=OSC,anchor='mm')
    if cu: d.text((cx,cy+52),'C/U',font=font('Montserrat.ttf',26,800),fill=OSC,anchor='mm')
def pie(im,n,tot):
    d=ImageDraw.Draw(im)
    d.rectangle((0,H-12,W,H),fill=ORO)
    f=font('Montserrat.ttf',28,600)
    d.text((48,H-52),'WhatsApp 0414-751 43 00',font=f,fill=CREMA,anchor='ls')
    d.text((W-48,H-52),f'{n}/{tot}',font=f,fill=NUDE,anchor='rs')
def producto(src,cy,ante,titulo,sub,n,tot,cu=False,tsize=92):
    im=mejorar(U+src,cy); grad(im,True,300,200); grad(im,False,520,235)
    logo(im,220,44,36)
    precio(im,W-150,150,112,cu)
    d=ImageDraw.Draw(im)
    espaciado(d,(56,H-330),ante,font('Montserrat.ttf',30,700),ORO,7)
    f=font('Playfair.ttf',tsize,600)
    while d.textlength(titulo,font=f)>W-110: f=font('Playfair.ttf',f.size-4,600)
    sombra_txt(d,(52,H-285),titulo,f,CREMA)
    d.rectangle((56,H-165,56+120,H-162),fill=ORO)
    if sub: d.text((56,H-140),sub,font=font('Montserrat.ttf',27,500),fill=NUDE)
    pie(im,n,tot); return im.convert('RGB')
TOT=10
items=[
 ('27595cce',0.45,'SPLASH · COLECCIÓN BRÛLÉE','Brûlée','Love Spell · Coconut Passion · Pure Seduction',True),
 ('a76d27ea',0.45,'SPLASH · 250 ML','Clásicos','Pure Seduction · Love Spell · Amber Romance',True),
 ('ebd48f5e',0.45,'SPLASH SHIMMER · 250 ML','Velvet Petals Joy','Con destellos brillantes',False),
 ('f02dd214',0.45,'SPLASH · 250 ML','Glazed Petals & Berries','Pétalos y frutos rojos',False),
 ('c8b808c1',0.40,'CREMA CORPORAL · 236 ML','Pure Seduction','Fragrance lotion',False),
 ('5ffb0d71',0.40,'CREMA SHIMMER · 236 ML','Velvet Petals','Con destellos brillantes',False),
 ('8eb36ac6',0.40,'CREMA CORPORAL · 236 ML','Amber Romance','Fragrance lotion',False),
 ('bb85b584',0.40,'CREMAS CORPORALES · 236 ML','Bare Vanilla','y Amber Romance',True),
]
for i,(s,cy,a,t,sub,cu) in enumerate(items):
    producto(s+'-image.jpg',cy,a,t,sub,i+2,TOT,cu).save(OUT+f'bm-essence-carrusel-{i+2:02d}.jpg',quality=93)
# portada: collage 2x2
im=Image.new('RGBA',(W,H),OSC+(255,))
tiles=['8eb36ac6','27595cce','a76d27ea','c8b808c1']; tw,th=W//2,int(H*0.78)//2
for k,s in enumerate(tiles):
    t=mejorar(U+s+'-image.jpg',0.45).resize((W,H)).crop((0,int(H*0.1),W,int(H*0.1)+int(W*th/tw))).resize((tw,th),Image.LANCZOS)
    im.alpha_composite(t,((k%2)*tw,(k//2)*th+0))
grad(im,False,760,250); grad(im,True,260,170)
d=ImageDraw.Draw(im)
for x in (tw,): d.rectangle((x-2,0,x+2,2*th),fill=OSC)
d.rectangle((0,th-2,W,th+2),fill=OSC)
yb=logo(im,430,0,int(H*0.50),centro=True)
f=font('GreatVibes.ttf',96); sombra_txt(d,(W//2,yb+60),'Splash y Cremas',f,ORO_CL,'mm')
espaciado(d,(W//2-d.textlength("VICTORIA'S SECRET · 100% ORIGINALES",font=font('Montserrat.ttf',30,700))//2-120,yb+125),"VICTORIA'S SECRET · 100% ORIGINALES",font('Montserrat.ttf',30,700),CREMA,7)
precio(im,W-150,150,112,True)
bw=330; x0=(W-bw)//2; yy=yb+200
d.rounded_rectangle((x0,yy,x0+bw,yy+70),radius=35,outline=ORO,width=3)
d.text((W//2,yy+35),'DESLIZA >>',font=font('Montserrat.ttf',30,800),fill=ORO_CL,anchor='mm')
pie(im,1,TOT); im.convert('RGB').save(OUT+'bm-essence-carrusel-01.jpg',quality=93)
# cierre
im=mejorar(U+'a76d27ea-image.jpg',0.45).filter(ImageFilter.GaussianBlur(14)); im.alpha_composite(Image.new('RGBA',(W,H),OSC+(185,)))
d=ImageDraw.Draw(im); yb=logo(im,560,0,190,centro=True)
sombra_txt(d,(W//2,yb+80),'Pide el tuyo',font('GreatVibes.ttf',120),ORO_CL,'mm')
d.text((W//2,yb+175),'Todos a $20 c/u · 100% originales',font=font('Montserrat.ttf',36,600),fill=CREMA,anchor='mm')
y=yb+250; bw,bh=780,120; x0=(W-bw)//2
d.rounded_rectangle((x0,y,x0+bw,y+bh),radius=60,outline=ORO,width=4)
d.text((W//2,y+bh//2),'WhatsApp 0414-751 43 00',font=font('Montserrat.ttf',48,700),fill=CREMA,anchor='mm')
d.text((W//2,y+200),'Sector El Arado, edificio Mario',font=font('Montserrat.ttf',34,500),fill=NUDE,anchor='mm')
d.text((W//2,y+248),'metros abajo del CC BimoCenter',font=font('Montserrat.ttf',34,500),fill=NUDE,anchor='mm')
d.rectangle((0,H-12,W,H),fill=ORO)
d.text((W-48,H-52),f'{TOT}/{TOT}',font=font('Montserrat.ttf',28,600),fill=NUDE,anchor='rs')
im.convert('RGB').save(OUT+f'bm-essence-carrusel-{TOT:02d}.jpg',quality=93)
# hoja
fs=sorted(os.listdir(OUT)); fs=[f for f in fs if f.startswith('bm-essence-carrusel')]
s=Image.new('RGB',(5*270+60,2*338+30),(20,18,16))
for k,f in enumerate(fs): s.paste(Image.open(OUT+f).resize((270,338)),(10+(k%5)*280,10+(k//5)*348))
s.save('/tmp/bm/hoja-carrusel.jpg',quality=90)
