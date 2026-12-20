# Plantilla BM Essence CREMA (paleta aprobada 20 dic): marfil/rubor + dorado metálico + marrón
src=open('/tmp/bm/scripts/carrusel.py').read(); exec(src.split("def realzar")[0])
import random, math
CREMA_BG=(251,242,237); RUBOR=(244,219,214); MARRON=(72,32,22); ORO_OSC=(168,108,24); ORO_MED=(206,152,58); ORO_LUZ=(246,218,150)
U2='/mnt/user-data/uploads/'
def oro_grad(w,h,horiz=False):
    t=np.linspace(0,1,w if horiz else h)
    stops=[(0,ORO_OSC),(0.35,ORO_LUZ),(0.6,ORO_MED),(1,ORO_OSC)]
    cols=np.zeros((len(t),3))
    for i,x in enumerate(t):
        for (a,ca),(b,cb) in zip(stops,stops[1:]):
            if a<=x<=b: k=(x-a)/(b-a); cols[i]=np.array(ca)*(1-k)+np.array(cb)*k
    arr=np.repeat(cols[None,:,:],h,0) if horiz else np.repeat(cols[:,None,:],w,1)
    return Image.fromarray(arr.astype('uint8')).convert('RGBA')
def fondo_marmol(w,h,seed=2):
    y=np.linspace(0,1,h)[:,None]; x=np.linspace(0,1,w)[None,:]
    base=np.array(CREMA_BG)[None,None,:]*(1-0.5*(1-y)*x)[...,None]*0+np.array(CREMA_BG)
    mix=np.clip(0.55-np.sqrt((x-0.5)**2+(y-0.55)**2),0,1)[...,None]
    arr=base*(1-mix*0.0)+0; arr=np.array(CREMA_BG)*(1-mix*0.6)+np.array((255,251,248))*mix*0.6
    arr=arr*(1-0.25*np.clip(np.abs(x-0.5)*2-0.4,0,1)[...,None]*0.3)
    im=Image.fromarray(np.clip(arr,0,255).astype('uint8')).convert('RGBA')
    rnd=random.Random(seed); v=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(v)
    for _ in range(9):  # vetas de mármol
        x0,y0=rnd.uniform(-0.2,1.0)*w,rnd.uniform(0,1)*h; ang=rnd.uniform(-0.9,-0.3); pts=[]
        for k in range(40):
            x0+=math.cos(ang)*w/40; y0+=math.sin(ang)*w/40+rnd.uniform(-6,6); pts.append((x0,y0))
        d.line(pts,fill=(214,190,175,rnd.randint(40,90)),width=rnd.choice([1,2,2,3]))
    im.alpha_composite(v.filter(ImageFilter.GaussianBlur(1.2)))
    g=Image.new('RGBA',(w,h),(0,0,0,0)); dg=ImageDraw.Draw(g)  # vetas doradas
    for _ in range(3):
        x0,y0=rnd.uniform(0,1)*w,rnd.uniform(0,1)*h; ang=rnd.uniform(-1.1,-0.4); pts=[]
        for k in range(25): x0+=math.cos(ang)*w/40; y0+=math.sin(ang)*w/40+rnd.uniform(-4,4); pts.append((x0,y0))
        dg.line(pts,fill=ORO_MED+(110,),width=2)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(0.8)))
    return im
def arcos(im):
    w,h=im.size; m=Image.new('L',(w,h),0); d=ImageDraw.Draw(m)
    d.arc((-int(w*0.15),int(h*0.55),int(w*1.55),int(h*1.6)),190,250,fill=255,width=6)
    d.arc((int(w*0.1),-int(h*0.6),int(w*1.6),int(h*0.35)),20,90,fill=255,width=5)
    o=oro_grad(w,h,True); o.putalpha(m); sh=Image.new('RGBA',(w,h),(120,80,40,0)); sh.putalpha(m.point(lambda v:v*0.35)); 
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)),(0,0)); im.alpha_composite(o)
def hoja(im,cx,cy,L,ang,flip=False):
    s=Image.new('RGBA',(L,L//2),(0,0,0,0)); m=Image.new('L',s.size,0); d=ImageDraw.Draw(m)
    pts=[(math.cos(t)*0, 0) for t in range(1)]
    top=[(x, L//4 - (L//4-4)*math.sin(math.pi*x/L)) for x in range(0,L,4)]; bot=[(x, L//4 + (L//4-4)*math.sin(math.pi*x/L)*0.85) for x in range(L-1,-1,-4)]
    d.polygon(top+bot,fill=255)
    o=oro_grad(L,L//2,False); o.putalpha(m); dd=ImageDraw.Draw(o); dd.line((6,L//4,L-6,L//4),fill=ORO_OSC+(200,),width=2)
    for k in range(1,6): x=k*L//6; dd.line((x,L//4,x+L//12,L//4-L//10),fill=ORO_OSC+(150,),width=1); dd.line((x,L//4,x+L//12,L//4+L//10),fill=ORO_OSC+(150,),width=1)
    o=o.rotate(ang,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',o.size,(90,60,30,0)); sh.putalpha(o.getchannel('A').point(lambda v:v*0.35))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)),(cx-o.width//2+6,cy-o.height//2+8)); im.alpha_composite(o,(cx-o.width//2,cy-o.height//2))
def pastilla(im,box,texto,f,dorada=True,col=MARRON):
    x0,y0,x1,y1=box; w,h=x1-x0,y1-y0; r=h//2
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0+3,y0+6,x1+3,y1+6),radius=r,fill=(110,70,30,90)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=r,fill=255)
    if dorada: p=oro_grad(w,h,False)
    else: p=Image.new('RGBA',(w,h),(255,250,245,255))
    p.putalpha(m); im.alpha_composite(p,(x0,y0))
    d=ImageDraw.Draw(im); d.rounded_rectangle((x0,y0,x1,y1),radius=r,outline=ORO_MED,width=3)
    d.text(((x0+x1)//2,(y0+y1)//2),texto,font=f,fill=col,anchor='mm')
def foto_marco(im,img,box,et):
    x0,y0,x1,y1=box; w,h=x1-x0,y1-y0
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0+4,y0+10,x1+4,y1+10),radius=44,fill=(100,60,30,110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    o=oro_grad(w+16,h+16,True); m=Image.new('L',o.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,w+15,h+15),radius=50,fill=255); o.putalpha(m); im.alpha_composite(o,(x0-8,y0-8))
    f=img.resize((w,h),Image.LANCZOS).convert('RGBA'); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=42,fill=255); f.putalpha(m); im.alpha_composite(f,(x0,y0))
    fo=font('Playfair.ttf',40,600); tw=int(ImageDraw.Draw(im).textlength(et,font=fo))+70
    pastilla(im,(x0+28,y1-96,x0+28+tw,y1-30),et,fo)
def recorte(f,box):
    im=ImageOps.exif_transpose(Image.open(U2+f)).convert('RGB')
    im=im.crop(box); im=ImageOps.autocontrast(im,cutoff=0.3); im=ImageEnhance.Color(im).enhance(1.05)
    return im.filter(ImageFilter.UnsharpMask(2,50,2))
LOGO_G=LOGO
def logo_c(im,ancho,y):
    l=LOGO_G.resize((ancho,round(LOGO_G.height*ancho/LOGO_G.width)),Image.LANCZOS)
    a=np.array(l).astype(np.int16); a[...,:3]=np.clip(a[...,:3]*0.80,0,255); l=Image.fromarray(a.astype('uint8'))  # dorado más profundo sobre crema
    sh=Image.new('RGBA',l.size,(120,80,40,0)); sh.putalpha(l.getchannel('A').point(lambda v:v*0.45))
    x=(im.width-ancho)//2; im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)),(x+3,y+5)); im.alpha_composite(l,(x,y)); return y+l.height
def oro_texto(im,xy,t,f,anchor='la'):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).text(xy,t,font=f,fill=255,anchor=anchor)
    bb=m.getbbox(); o=oro_grad(im.width,im.height,False)
    if bb:
        g=oro_grad(bb[2]-bb[0],bb[3]-bb[1],False); o=Image.new('RGBA',im.size,(0,0,0,0)); o.paste(g,(bb[0],bb[1]))
    o.putalpha(m); sh=Image.new('RGBA',im.size,(110,70,30,0)); sh.putalpha(m.point(lambda v:v*0.4))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)),(2,4)); im.alpha_composite(o)
def icono(im,cx,cy,tipo):
    d=ImageDraw.Draw(im); r=58
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RUBOR+(255,))
    c=ORO_OSC
    if tipo=='ceja':
        d.arc((cx-52,cy-20,cx+52,cy+50),200,330,fill=MARRON,width=10)
    elif tipo=='brillo':
        def estrella(x,y,s):
            d.polygon([(x,y-s),(x+s*0.25,y-s*0.25),(x+s,y),(x+s*0.25,y+s*0.25),(x,y+s),(x-s*0.25,y+s*0.25),(x-s,y),(x-s*0.25,y-s*0.25)],outline=c,width=4)
        estrella(cx-8,cy-6,34); estrella(cx+30,cy-34,16); estrella(cx+26,cy+30,14)
    else:
        hp=[]
        for k in range(0,361,6):
            t=math.radians(k); x=16*math.sin(t)**3; y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t); hp.append((cx+x*2.4,cy-y*2.4+4))
        d.line(hp+[hp[0]],fill=c,width=5,joint='curve')
def piso(im,y0,y1):
    pass
# ---------- POST 1086x1448 (4:5 aprox) -> usamos 1080x1350 ----------
def post():
    W_,H_=1080,1350; im=fondo_marmol(W_,H_); arcos(im)
    hoja(im,960,170,190,35); hoja(im,1010,250,150,70); hoja(im,70,1060,200,110); hoja(im,120,1240,180,150); hoja(im,40,1180,160,80)
    yb=logo_c(im,290,22)
    A=recorte('cb465c1f-ceja_antes.jpeg',(int(1127*0.08),int(1600*0.27),int(1127*0.98),int(1600*0.56)))
    D=recorte('3700fe0d-cejas.jpeg',(int(1096*0.04),int(1600*0.28),int(1096*0.98),int(1600*0.56)))
    foto_marco(im,A,(60,yb+20,1020,yb+20+300),'ANTES')
    foto_marco(im,D,(60,yb+345,1020,yb+345+300),'DESPUÉS')
    d=ImageDraw.Draw(im); yt=yb+720
    f1=font('Playfair.ttf',50,700)
    # franja rubor detrás del título
    st=Image.new('RGBA',(W_,H_),(0,0,0,0)); ImageDraw.Draw(st).rounded_rectangle((60,yt-32,650,yt+36),radius=30,fill=RUBOR+(150,)); im.alpha_composite(st.filter(ImageFilter.GaussianBlur(10)))
    d.text((80,yt),'Diseño y Epilación de',font=f1,fill=MARRON,anchor='lm')
    oro_texto(im,(655,yt-2),'Cejas',font('GreatVibes.ttf',130),'lm')
    d=ImageDraw.Draw(im); d.line((80,yt+52,640,yt+52),fill=ORO_MED,width=2)
    yi=yt+130; fi=font('Playfair.ttf',28,600)
    for k,(t,l1,l2) in enumerate([('ceja','Define','tu mirada'),('brillo','Resalta tu','belleza natural'),('loto','Acabado','limpio y armonioso')]):
        cx=200+k*340; icono(im,cx,yi,t); d=ImageDraw.Draw(im)
        d.text((cx,yi+82),l1,font=fi,fill=MARRON,anchor='mm'); d.text((cx,yi+114),l2,font=fi,fill=MARRON,anchor='mm')
        if k<2: d.line((cx+170,yi-40,cx+170,yi+125),fill=ORO_MED,width=2)
    pastilla(im,(190,H_-96,890,H_-28),'¡Agenda tu cita!  ·  0414-751 43 00',font('Playfair.ttf',36,700))
    return im.convert('RGB')
post().save('/tmp/bm/cejas/crema-post.jpg',quality=93)
