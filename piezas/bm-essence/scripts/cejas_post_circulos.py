# Historia estilo "círculos" (antes/después) con paleta crema/dorado
exec(open('/tmp/bm/scripts/cejas_crema.py').read().split("# ---------- POST")[0])
W2,H2=1080,1350
A='cb465c1f-ceja_antes.jpeg'; D='3700fe0d-cejas.jpeg'
def cargar(f): return ImageOps.exif_transpose(Image.open(U2+f)).convert('RGB')
# fondo: foto del después en B/N cálido, desenfocada y lavada en crema
bg=cargar(D); w,h=bg.size; ch=int(w*H2/W2)
if ch>h: cw=int(h*W2/H2); bg=bg.crop(((w-cw)//2,0,(w+cw)//2,h))
else: bg=bg.crop((0,(h-ch)//2,w,(h+ch)//2))
bg=bg.resize((W2,H2),Image.LANCZOS).filter(ImageFilter.GaussianBlur(10))
g=np.array(ImageOps.grayscale(bg)).astype(np.float32)/255
tono=np.array(CREMA_BG)/255; osc=np.array((120,84,62))/255
arr=(osc[None,None,:]*(1-g[...,None])+tono[None,None,:]*g[...,None])
arr=arr*0.55+np.array(CREMA_BG)/255*0.45
im=Image.fromarray((np.clip(arr,0,1)*255).astype('uint8')).convert('RGBA')
# viñeta crema arriba/abajo
v=np.zeros((H2,1)); yy=np.linspace(0,1,H2)
a=(np.clip(0.30-yy,0,1)/0.30*200+np.clip(yy-0.78,0,1)/0.22*190).astype('uint8')
cap=Image.new('RGBA',(1,H2)); 
for i in range(H2): cap.putpixel((0,i),CREMA_BG+(int(a[i]),))
im.alpha_composite(cap.resize((W2,H2)))
arcos(im); hoja(im,990,110,160,35); hoja(im,1035,200,120,70); hoja(im,60,1270,160,120); hoja(im,20,1180,130,80)
logo_c(im,200,26)
# título: "antes" cursiva dorada con trazo y corazón + "y después"
oro_texto(im,(270,300),'antes',font('GreatVibes.ttf',165),'lm')
d=ImageDraw.Draw(im)
pts=[(530,330),(600,320),(670,330),(715,318)]
hm=Image.new('L',im.size,0); hd=ImageDraw.Draw(hm); hd.line(pts,fill=255,width=4,joint='curve')
hp=[]
for k in range(0,361,6):
    t=math.radians(k); x=16*math.sin(t)**3; y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t); hp.append((752+x*2.2,295-y*2.2))
hd.line(hp+[hp[0]],fill=255,width=5,joint='curve')
o=oro_grad(W2,H2,True); o.putalpha(hm); im.alpha_composite(o)
d=ImageDraw.Draw(im); f=font('Montserrat.ttf',88,500)
d.text((W2//2+70+3,405+4),'y después',font=f,fill=(255,255,255,140),anchor='mm'); d.text((W2//2+70,405),'y después',font=f,fill=MARRON,anchor='mm')
# círculos
def circulo(img,c,r,ring=12):
    cx,cy=c; s=2*r
    t=img.resize((s,s),Image.LANCZOS).convert('RGBA'); m=Image.new('L',(s,s),0); ImageDraw.Draw(m).ellipse((0,0,s-1,s-1),fill=255); t.putalpha(m)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse((cx-r+8,cy-r+18,cx+r+8,cy+r+18),fill=(90,55,30,140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    o=oro_grad(s+2*ring,s+2*ring,False); m2=Image.new('L',o.size,0); ImageDraw.Draw(m2).ellipse((0,0,o.width-1,o.height-1),fill=255); o.putalpha(m2)
    im.alpha_composite(o,(cx-r-ring,cy-r-ring)); im.alpha_composite(t,(cx-r,cy-r))
def cuad(f,cx,cy,r,luz=1.0):
    i=cargar(f); i=i.crop((cx-r,cy-r,cx+r,cy+r)); i=ImageOps.autocontrast(i,cutoff=0.3)
    if luz!=1.0:
        a=np.array(i).astype(np.float32)/255; a=a**(1/luz); i=Image.fromarray((a*255).astype('uint8'))
        i=ImageEnhance.Contrast(i).enhance(1.06)
    return ImageEnhance.Color(i).enhance(1.05).filter(ImageFilter.UnsharpMask(2,60,2))
circulo(cuad(D,560,650,330),(755,875),240)
circulo(cuad(A,575,610,320,1.15),(330,700),240)
fo=font('Playfair.ttf',30,700)
pastilla(im,(95,880,295,932),'ANTES',fo)
pastilla(im,(820,1080,1040,1132),'DESPUÉS',fo)
d=ImageDraw.Draw(im); fm=font('Montserrat.ttf',30,700); t='DISEÑO DE CEJAS'
x=W2//2-(d.textlength(t,font=fm)+8*len(t))//2
for c in t: d.text((x,1160),c,font=fm,fill=MARRON); x+=d.textlength(c,font=fm)+8
pastilla(im,(170,1225,910,1300),'¡Agenda tu cita!  ·  0414-751 43 00',font('Playfair.ttf',36,700))
im.convert('RGB').save('/tmp/bm/cejas/bm-essence-post-circulos.jpg',quality=93)
