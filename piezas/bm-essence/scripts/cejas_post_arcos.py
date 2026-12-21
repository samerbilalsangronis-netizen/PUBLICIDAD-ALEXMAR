# Post antes/después con marcos en arco (paleta crema/dorado)
exec(open('/tmp/bm/scripts/cejas_crema.py').read().split("# ---------- POST")[0])
W2,H2=1080,1350
A='cb465c1f-ceja_antes.jpeg'; D='3700fe0d-cejas.jpeg'
def cargar(f): return ImageOps.exif_transpose(Image.open(U2+f)).convert('RGB')
def rec(f,cx,cy,cw,ratio,luz=1.0):
    i=cargar(f); ch=int(cw*ratio); i=i.crop((cx-cw//2,cy-ch//2,cx+cw//2,cy+ch//2)); i=ImageOps.autocontrast(i,cutoff=0.3)
    if luz!=1.0:
        a=np.array(i).astype(np.float32)/255; i=Image.fromarray(((a**(1/luz))*255).astype('uint8')); i=ImageEnhance.Contrast(i).enhance(1.06)
    return ImageEnhance.Color(i).enhance(1.05).filter(ImageFilter.UnsharpMask(2,60,2))
def mascara_arco(w,h):
    m=Image.new('L',(w,h),0); d=ImageDraw.Draw(m); d.ellipse((0,0,w-1,w-1),fill=255); d.rectangle((0,w//2,w-1,h-1),fill=255); return m
def arco(im,img,x,y,w,h):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); s=mascara_arco(w,h); shc=Image.new('RGBA',(w,h),(100,60,30,120)); shc.putalpha(s.point(lambda v:v*0.5))
    sh.alpha_composite(shc,(x+8,y+16)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    b=10; o=oro_grad(w+2*b,h+2*b,True); o.putalpha(mascara_arco(w+2*b,h+2*b)); im.alpha_composite(o,(x-b,y-b))
    # filete crema interior
    c=Image.new('RGBA',(w,h),CREMA_BG+(255,)); c.putalpha(mascara_arco(w,h)); im.alpha_composite(c,(x,y))
    i=6; f=img.resize((w-2*i,h-2*i),Image.LANCZOS).convert('RGBA'); f.putalpha(mascara_arco(w-2*i,h-2*i)); im.alpha_composite(f,(x+i,y+i))
im=fondo_marmol(W2,H2,7); arcos(im)
# franja rubor detrás de los arcos
st=Image.new('RGBA',(W2,H2),(0,0,0,0)); ImageDraw.Draw(st).rounded_rectangle((0,560,W2,1080),radius=0,fill=RUBOR+(120,)); im.alpha_composite(st.filter(ImageFilter.GaussianBlur(30)))
hoja(im,1000,90,150,35); hoja(im,1040,170,110,70); hoja(im,50,1290,150,120); hoja(im,25,1200,120,80)
yb=logo_c(im,190,22)
d=ImageDraw.Draw(im)
d.text((W2//2,yb+50),'Diseño de',font=font('Playfair.ttf',64,700),fill=MARRON,anchor='mm')
oro_texto(im,(W2//2,yb+150),'Cejas',font('GreatVibes.ttf',150),'mm')
aw,ah=440,640; y0=yb+250
arco(im,rec(A,575,640,560,ah/aw,1.15),70,y0,aw,ah)
arco(im,rec(D,560,650,560,ah/aw),W2-70-aw,y0,aw,ah)
# etiquetas en cursiva sobre pastilla crema
for x,t in [(70,'Antes'),(W2-70-aw,'Después')]:
    cx=x+aw//2; cy=y0+ah
    pastilla(im,(cx-120,cy-34,cx+120,cy+34),'',font('Playfair.ttf',30,700))
    ImageDraw.Draw(im).text((cx,cy-2),t,font=font('Playfair.ttf',40,700),fill=MARRON,anchor='mm')
# flecha/corazón entre arcos
d=ImageDraw.Draw(im); cx,cy=W2//2,y0+ah//2
hp=[]
for k in range(0,361,6):
    t=math.radians(k); x=16*math.sin(t)**3; y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t); hp.append((cx+x*2.3,cy-y*2.3))
d.ellipse((cx-52,cy-52,cx+52,cy+52),fill=CREMA_BG+(255,),outline=ORO_MED,width=4); d.polygon(hp,fill=ORO_MED)
ImageDraw.Draw(im).text((W2//2,y0+ah+95),'Definidas, naturales y a la medida de tu rostro',font=font('Playfair.ttf',34,600),fill=MARRON,anchor='mm')
pastilla(im,(170,H2-100,910,H2-30),'¡Agenda tu cita!  ·  0414-751 43 00',font('Playfair.ttf',34,700))
im.convert('RGB').save('/tmp/bm/cejas/bm-essence-post-arcos.jpg',quality=93)
