# Diseño 1 de cejas (lado a lado + historia) con la paleta crema/dorado
exec(open('/tmp/bm/scripts/cejas_crema.py').read().split("# ---------- POST")[0])
def rec(f,cx,cy,fw,tw,th):
    im=ImageOps.exif_transpose(Image.open(U2+f)).convert('RGB'); w,h=im.size
    cw=int(w*fw); ch=int(cw*th/tw); x0=int(min(max(cx*w-cw/2,0),w-cw)); y0=int(min(max(cy*h-ch/2,0),h-ch))
    im=im.crop((x0,y0,x0+cw,y0+ch)); im=ImageOps.autocontrast(im,cutoff=0.3); im=ImageEnhance.Color(im).enhance(1.05)
    return im.filter(ImageFilter.UnsharpMask(2,50,2))
def marco(im,img,x,y,w,h,et):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x+4,y+10,x+w+4,y+h+10),radius=34,fill=(100,60,30,110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    o=oro_grad(w+14,h+14,True); m=Image.new('L',o.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,w+13,h+13),radius=40,fill=255); o.putalpha(m); im.alpha_composite(o,(x-7,y-7))
    f=img.resize((w,h),Image.LANCZOS).convert('RGBA'); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=32,fill=255); f.putalpha(m); im.alpha_composite(f,(x,y))
    fo=font('Playfair.ttf',36,700); tw=int(ImageDraw.Draw(im).textlength(et,font=fo))+70
    pastilla(im,(x+(w-tw)//2,y+h-34,x+(w+tw)//2,y+h+30),et,fo)
def cabecera(im,ylogo,ancho,yt):
    yb=logo_c(im,ancho,ylogo)
    oro_texto(im,(im.width//2,yt),'Antes y Después',font('GreatVibes.ttf',104),'mm')
    d=ImageDraw.Draw(im); fm=font('Montserrat.ttf',28,700); t='DISEÑO DE CEJAS'
    x=im.width//2-(d.textlength(t,font=fm)+7*len(t))//2
    for c in t: d.text((x,yt+52),c,font=fm,fill=MARRON); x+=d.textlength(c,font=fm)+7
A='cb465c1f-ceja_antes.jpeg'; D='3700fe0d-cejas.jpeg'
# POST
im=fondo_marmol(1080,1350); arcos(im)
hoja(im,980,120,170,35); hoja(im,1030,210,130,70); hoja(im,60,1270,170,120)
cabecera(im,26,240,262)
marco(im,rec(A,0.50,0.37,0.56,468,780),48,400,468,780,'ANTES')
marco(im,rec(D,0.50,0.37,0.56,468,780),564,400,468,780,'DESPUÉS')
pastilla(im,(190,1350-92,890,1350-28),'¡Agenda tu cita!  ·  0414-751 43 00',font('Playfair.ttf',34,700))
im.convert('RGB').save('/tmp/bm/cejas/bm-essence-cejas-antes-despues-crema.jpg',quality=93)
# HISTORIA
H2=1920; im=fondo_marmol(1080,H2,4); arcos(im)
hoja(im,990,150,190,35); hoja(im,1035,250,140,70); hoja(im,60,1820,180,120)
cabecera(im,60,260,320)
marco(im,rec(A,0.50,0.38,0.78,980,600),50,450,980,600,'ANTES')
marco(im,rec(D,0.50,0.38,0.78,980,600),50,1110,980,600,'DESPUÉS')
pastilla(im,(160,H2-150,920,H2-66),'¡Agenda tu cita!  ·  0414-751 43 00',font('Playfair.ttf',38,700))
im.convert('RGB').save('/tmp/bm/cejas/bm-essence-cejas-historia-crema.jpg',quality=93)
