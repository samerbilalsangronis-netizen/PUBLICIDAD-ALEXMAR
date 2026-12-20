import sys
src=open('/tmp/bm/scripts/carrusel.py').read(); exec(src.split("def realzar")[0])
from PIL import ImageOps
exec(open('/tmp/bm/scripts/indiv2.py').read().split('def tarjeta')[0].split("import random")[1].join(["import random",""]) if False else "")
import random
U2='/mnt/user-data/uploads/'
def fondo(w,h,seed=5):
    y=np.linspace(0,1,h)[:,None]; x=np.linspace(-1,1,w)[None,:]
    r=np.sqrt(x**2+(y-0.45)**2*1.6)
    base=np.array([58,38,28])*(1-0.75*np.clip(r,0,1))[...,None]+np.array([14,10,9])*0.6
    im=Image.fromarray(np.clip(base,0,255).astype('uint8')).convert('RGBA')
    rnd=random.Random(seed); lay=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for _ in range(40):
        cx,cy,rr=rnd.randint(0,w),rnd.randint(0,h),rnd.randint(14,60)
        d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=(235,190,105,rnd.randint(25,80)))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6))); return im
def suave(im):
    im=ImageOps.autocontrast(im,cutoff=0.3); im=ImageEnhance.Contrast(im).enhance(1.05)
    return ImageEnhance.Color(im).enhance(1.05).filter(ImageFilter.UnsharpMask(2,50,2))
def recorte(f,cx,cy,fw,tw,th):
    im=ImageOps.exif_transpose(Image.open(U2+f)).convert('RGB'); w,h=im.size
    cw=int(w*fw); ch=int(cw*th/tw); x0=int(min(max(cx*w-cw/2,0),w-cw)); y0=int(min(max(cy*h-ch/2,0),h-ch))
    return suave(im.crop((x0,y0,x0+cw,y0+ch)).resize((tw,th),Image.LANCZOS))
A='cb465c1f-ceja_antes.jpeg'; D='3700fe0d-cejas.jpeg'
def marco(im,foto,x,y,et):
    m=Image.new('L',foto.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,foto.width-1,foto.height-1),radius=28,fill=255)
    f=foto.convert('RGBA'); f.putalpha(m)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x+6,y+12,x+foto.width+6,y+foto.height+12),radius=28,fill=(0,0,0,170)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    im.alpha_composite(f,(x,y)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((x-1,y-1,x+foto.width,y+foto.height),radius=29,outline=ORO,width=3)
    fo=font('Montserrat.ttf',30,800); tw_=d.textlength(et,font=fo)+8*len(et)+50; bx=x+(foto.width-tw_)//2; by=y+foto.height-30
    d.rounded_rectangle((bx,by,bx+tw_,by+60),radius=30,fill=OSC+(235,),outline=ORO,width=2)
    espaciado(d,(bx+25,by+13),et,fo,ORO_CL,8)
def titulo(im,yt,Wd):
    d=ImageDraw.Draw(im)
    sombra_txt(d,(Wd//2,yt),'Antes y Después',font('GreatVibes.ttf',104),ORO_CL,'mm')
    fm=font('Montserrat.ttf',28,700); t='DISEÑO DE CEJAS'
    espaciado(d,(Wd//2-(d.textlength(t,font=fm)+7*len(t))//2,yt+62),t,fm,CREMA,7)
# POST 1080x1350
im=fondo(1080,1350)
logo(im,240,0,34,centro=True)
titulo(im,250,1080)
fw,fh=468,800
marco(im,recorte(A,0.50,0.37,0.56,fw,fh),48,390,'ANTES')
marco(im,recorte(D,0.50,0.37,0.56,fw,fh),564,390,'DESPUÉS')
d=ImageDraw.Draw(im); d.rectangle((0,1350-12,1080,1350),fill=ORO)
d.text((1080//2,1350-48),'Agenda tu cita · WhatsApp 0414-751 43 00',font=font('Montserrat.ttf',30,600),fill=CREMA,anchor='ms')
im.convert('RGB').save('/tmp/bm/cejas/bm-essence-cejas-antes-despues.jpg',quality=93)
# HISTORIA 1080x1920
H2=1920; im=fondo(1080,H2,9)
logo(im,260,0,60,centro=True)
titulo(im,300,1080)
fw,fh=980,600
marco(im,recorte(A,0.50,0.38,0.78,fw,fh),50,430,'ANTES')
marco(im,recorte(D,0.50,0.38,0.78,fw,fh),50,1090,'DESPUÉS')
d=ImageDraw.Draw(im); d.rectangle((0,H2-12,1080,H2),fill=ORO)
bw,bh=760,96; x0=(1080-bw)//2; y=H2-160
d.rounded_rectangle((x0,y,x0+bw,y+bh),radius=48,outline=ORO,width=3)
d.text((540,y+bh//2),'Agenda tu cita: 0414-751 43 00',font=font('Montserrat.ttf',38,700),fill=CREMA,anchor='mm')
im.convert('RGB').save('/tmp/bm/cejas/bm-essence-cejas-historia.jpg',quality=93)
