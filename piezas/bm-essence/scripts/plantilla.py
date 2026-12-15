from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, random, sys
F='/tmp/bm/fonts/'; OUT=sys.argv[1]
ORO=(222,184,98); ORO_CL=(245,222,160); CREMA=(246,238,226); NUDE=(214,190,170)
def font(name,size,w=None):
    f=ImageFont.truetype(F+name,size)
    if w: 
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
LOGO=Image.open('/tmp/bm/logo-bm-essence-dorado.png')
def fondo(W,H,seed=1):
    y=np.linspace(0,1,H)[:,None]; x=np.linspace(0,1,W)[None,:]
    r=np.sqrt((x-0.5)**2+(y-0.45)**2)
    base=np.array([58,42,36])*(1-r*1.3)[...,None]+np.array([12,9,8])*(r*1.3)[...,None]
    img=Image.fromarray(np.clip(base,8,255).astype('uint8'))
    bok=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(bok); random.seed(seed)
    for _ in range(26):
        cx,cy,rr=random.randint(0,W),random.randint(0,H),random.randint(20,90)
        d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=(230,190,110,random.randint(18,55)))
    bok=bok.filter(ImageFilter.GaussianBlur(14)); img=img.convert('RGBA'); img.alpha_composite(bok)
    return img
def grad_neg(img,top=True,alto=520):
    W,H=img.size; g=Image.new('L',(1,alto))
    for i in range(alto): g.putpixel((0,i),int(200*(1-i/alto)**1.6))
    g=g.resize((W,alto)); 
    if not top: g=g.transpose(Image.FLIP_TOP_BOTTOM)
    capa=Image.new('RGBA',(W,alto),(8,6,5,255)); capa.putalpha(g)
    img.alpha_composite(capa,(0,0 if top else H-alto))
def ct(d,y,txt,f,fill,W=1080,sp=0,sombra=True):
    if sp:
        ws=[d.textlength(c,font=f) for c in txt]; tw=sum(ws)+sp*(len(txt)-1); x=(W-tw)/2
        for c,w in zip(txt,ws):
            if sombra: d.text((x+2,y+3),c,font=f,fill=(0,0,0,150))
            d.text((x,y),c,font=f,fill=fill); x+=w+sp
    else:
        tw=d.textlength(txt,font=f); x=(W-tw)/2
        if sombra: d.text((x+2,y+3),txt,font=f,fill=(0,0,0,150))
        d.text((x,y),txt,font=f,fill=fill)
def logo(img,ancho,y):
    l=LOGO.resize((ancho,round(LOGO.height*ancho/LOGO.width)),Image.LANCZOS)
    sh=Image.new('RGBA',l.size,(0,0,0,0)); sh.putalpha(l.getchannel('A').point(lambda v:v*0.6)); sh=sh.filter(ImageFilter.GaussianBlur(6))
    x=(img.width-ancho)//2; img.alpha_composite(sh,(x+3,y+5)); img.alpha_composite(l,(x,y)); return y+l.height
def linea(d,y,w=140,W=1080): d.rectangle(((W-w)//2,y,(W+w)//2,y+3),fill=ORO)
def nota(d,W,H):
    f=font('Montserrat.ttf',26,500); ct(d,H//2-20,'( aquí va tu video )',f,(255,255,255,70),W,sombra=False)

# 1. Gancho
W,H=1080,1920; im=fondo(W,H,1); grad_neg(im); grad_neg(im,False); d=ImageDraw.Draw(im)
nota(d,W,H); logo(im,300,110)
ct(d,1180,'Nueva',font('GreatVibes.ttf',170),ORO_CL)
ct(d,1370,'MERCANCÍA',font('Playfair.ttf',150,800),CREMA)
linea(d,1560)
ct(d,1600,'100% ORIGINALES',font('Montserrat.ttf',40,700),ORO,sp=10)
im.convert('RGB').save(OUT+'/muestra-1-gancho.jpg',quality=93)

# 2. Producto
im=fondo(W,H,2); grad_neg(im,alto=420); grad_neg(im,False,alto=760); d=ImageDraw.Draw(im)
nota(d,W,H); logo(im,240,90)
ct(d,1360,'BODY SPLASH',font('Montserrat.ttf',42,700),ORO,sp=12)
ct(d,1420,'Bare Vanilla',font('Playfair.ttf',130,600),CREMA)
linea(d,1610)
ct(d,1650,'VICTORIA\'S SECRET · ORIGINAL',font('Montserrat.ttf',32,600),NUDE,sp=6)
im.convert('RGB').save(OUT+'/muestra-2-producto.jpg',quality=93)

# 3. Cierre
im=fondo(W,H,3); ov=Image.new('RGBA',(W,H),(8,6,5,150)); im.alpha_composite(ov); d=ImageDraw.Draw(im)
yb=logo(im,640,420)
ct(d,yb+90,'Pide el tuyo',font('GreatVibes.ttf',130),ORO_CL)
y=yb+300; bw,bh=760,130; x0=(W-bw)//2
d.rounded_rectangle((x0,y,x0+bw,y+bh),radius=65,outline=ORO,width=4)
ct(d,y+30,'WhatsApp 0414-751 43 00',font('Montserrat.ttf',50,700),CREMA,sombra=False)
ct(d,y+200,'Sector El Arado, edificio Mario',font('Montserrat.ttf',36,500),NUDE)
ct(d,y+250,'metros abajo del CC BimoCenter',font('Montserrat.ttf',36,500),NUDE)
im.convert('RGB').save(OUT+'/muestra-3-cierre.jpg',quality=93)

# hoja de contacto
ims=[Image.open(OUT+f'/muestra-{i}.jpg') for i in ['1-gancho','2-producto','3-cierre']]
s=Image.new('RGB',(3*540+4*30,960+60),(20,18,16))
for i,m in enumerate(ims): s.paste(m.resize((540,960),Image.LANCZOS),(30+i*570,30))
s.save(OUT+'/plantilla-bm-essence-muestra.jpg',quality=92)
