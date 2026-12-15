# Láminas BM Essence sobre fotos de estudio (IA). Uso: python3 estudio.py
exec(open('/tmp/bm/scripts/carrusel.py').read().split('TOT=10')[0].split('def realzar')[0]) if False else None
import sys
src=open('/tmp/bm/scripts/carrusel.py').read()
exec(src.split("def realzar")[0])
D='/tmp/bm/ps/out/'
def subir(im,dy=120):
    c=Image.new('RGB',(W,H)); c.paste(im,(0,-dy)); tira=im.crop((0,H-dy,W,H)).transpose(Image.FLIP_TOP_BOTTOM); c.paste(tira,(0,H-dy)); return c
def estudio(path,ante,titulo,sub,n,tot,cu=False):
    im=Image.open(path).convert('RGB'); w,h=im.size; ch=int(w*H/W); y0=(h-ch)//2
    im=subir(im.crop((0,y0,w,y0+ch)).resize((W,H),Image.LANCZOS)).convert('RGBA')
    grad(im,True,240,150); grad(im,False,430,225)
    logo(im,220,44,36); precio(im,W-150,150,112,cu)
    d=ImageDraw.Draw(im)
    espaciado(d,(56,H-330),ante,font('Montserrat.ttf',30,700),ORO,7)
    fo=font('Playfair.ttf',92,600)
    while d.textlength(titulo,font=fo)>W-110: fo=font('Playfair.ttf',fo.size-4,600)
    sombra_txt(d,(52,H-285),titulo,fo,CREMA)
    d.rectangle((56,H-165,56+120,H-162),fill=ORO)
    if sub: d.text((56,H-140),sub,font=font('Montserrat.ttf',27,500),fill=NUDE)
    pie(im,n,tot); return im.convert('RGB')
OUT='/tmp/bm/carrusel2/'; os.makedirs(OUT,exist_ok=True)
for f in os.listdir(OUT): os.remove(OUT+f)
TOT=14
L=[('SPLASH · COLECCIÓN BRÛLÉE','Love Spell Brûlée','Fragrance mist · 250 ml'),
('SPLASH · COLECCIÓN BRÛLÉE','Coconut Passion Brûlée','Fragrance mist · 250 ml'),
('SPLASH · COLECCIÓN BRÛLÉE','Pure Seduction Brûlée','Fragrance mist · 250 ml'),
('SPLASH · 250 ML','Pure Seduction','Fragrance mist'),
('SPLASH · 250 ML','Love Spell','Fragrance mist'),
('SPLASH · 250 ML','Amber Romance','Fragrance mist'),
('SPLASH SHIMMER · 250 ML','Velvet Petals Joy','Con destellos brillantes'),
('SPLASH · 250 ML','Glazed Petals & Berries','Pétalos y frutos rojos'),
('CREMA CORPORAL · 236 ML','Pure Seduction','Fragrance lotion'),
('CREMA SHIMMER · 236 ML','Velvet Petals','Con destellos brillantes'),
('CREMA CORPORAL · 236 ML','Amber Romance','Fragrance lotion'),
('CREMA CORPORAL · 236 ML','Bare Vanilla','Fragrance lotion')]
for i,(a,t,s) in enumerate(L):
    estudio(D+f'{i}.png',a,t,s,i+2,TOT).save(OUT+f'bm-essence-carrusel-{i+2:02d}.jpg',quality=93)
def base(i):
    im=Image.open(D+f'{i}.png').convert('RGB'); w,h=im.size; ch=int(w*H/W); y0=(h-ch)//2
    return subir(im.crop((0,y0,w,y0+ch)).resize((W,H),Image.LANCZOS)).convert('RGBA')
# portada: 4 productos en fila sobre el fondo de estudio
im=base(1).crop((0,0,180,H)).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(6))
im.alpha_composite(Image.new('RGBA',(W,H),OSC+(60,)))
picks=[0,4,8,11]; tw=W//4
for k,i in enumerate(picks):
    t=base(i).crop((W//2-200,0,W//2+200,910)).resize((tw-30,round((tw-30)*910/400)),Image.LANCZOS)
    m=Image.new('L',t.size,0); a=np.ones((t.height,t.width)); xr=np.arange(t.width)
    a*=np.clip(np.minimum(xr,t.width-1-xr)/40,0,1)[None,:]; yr=np.arange(t.height); a*=np.clip(np.minimum(yr*3,t.height-1-yr)/60,0,1)[:,None]
    t.putalpha(Image.fromarray((a*255).astype('uint8'))); im.alpha_composite(t,(k*tw+15,235))
grad(im,False,700,250); grad(im,True,230,170)
d=ImageDraw.Draw(im)
yb=logo(im,340,0,int(H*0.585),centro=True)
sombra_txt(d,(W//2,yb+45),'Splash y Cremas',font('GreatVibes.ttf',92),ORO_CL,'mm')
fm=font('Montserrat.ttf',28,700); tx="VICTORIA'S SECRET · 100% ORIGINALES"
espaciado(d,(W//2-(d.textlength(tx,font=fm)+7*len(tx))//2,yb+95),tx,fm,CREMA,7)
precio(im,W-140,135,105,True)
bw=330; x0=(W-bw)//2; yy=yb+150
d.rounded_rectangle((x0,yy,x0+bw,yy+66),radius=33,outline=ORO,width=3)
d.text((W//2,yy+33),'DESLIZA >>',font=font('Montserrat.ttf',30,800),fill=ORO_CL,anchor='mm')
pie(im,1,TOT); im.convert('RGB').save(OUT+'bm-essence-carrusel-01.jpg',quality=93)
# cierre
im=base(5).filter(ImageFilter.GaussianBlur(16)); im.alpha_composite(Image.new('RGBA',(W,H),OSC+(150,)))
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
fs=sorted(f for f in os.listdir(OUT) if f.startswith('bm-essence-carrusel'))
s=Image.new('RGB',(7*270+80,2*338+30),(20,18,16))
for k,f in enumerate(fs): s.paste(Image.open(OUT+f).resize((270,338)),(10+(k%7)*280,10+(k//7)*348))
s.save(OUT+'vista-previa-carrusel.jpg',quality=90)
