# Turnos disponibles 28, 29 y 30 dic (paleta crema/dorado)
exec(open('/tmp/bm/scripts/cejas_crema.py').read().split("# ---------- POST")[0])
def ct(d,y,t,f,fill,W_): d.text((W_//2,y),t,font=f,fill=fill,anchor='mm')
def tarjeta_dia(im,x,y,w,h,dia,num):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x+4,y+10,x+w+4,y+h+10),radius=30,fill=(110,70,30,100)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    o=oro_grad(w+12,h+12,True); m=Image.new('L',o.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,w+11,h+11),radius=34,fill=255); o.putalpha(m); im.alpha_composite(o,(x-6,y-6))
    d=ImageDraw.Draw(im); d.rounded_rectangle((x,y,x+w,y+h),radius=30,fill=(255,250,246,255))
    # cabecera dorada
    hb=int(h*0.26); c=oro_grad(w,hb,False); m=Image.new('L',(w,hb),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,hb+30),radius=30,fill=255); c.putalpha(m); im.alpha_composite(c,(x,y))
    d=ImageDraw.Draw(im)
    d.text((x+w//2,y+hb//2),dia,font=font('Montserrat.ttf',int(hb*0.42),800),fill=MARRON,anchor='mm')
    d.text((x+w//2,y+hb+(h-hb)*0.42),num,font=font('Playfair.ttf',int(h*0.42),700),fill=MARRON,anchor='mm')
    d.text((x+w//2,y+h-int(h*0.12)),'DIC',font=font('Montserrat.ttf',int(h*0.09),700),fill=ORO_OSC,anchor='mm')
def pieza(W_,H_,seed,out):
    im=fondo_marmol(W_,H_,seed); arcos(im)
    hoja(im,W_-90,110,170,35); hoja(im,W_-45,200,120,70); hoja(im,70,H_-80,170,120); hoja(im,25,H_-170,130,80)
    st=W_ if H_<1500 else W_
    s=1.0 if H_<1500 else 1.16
    y=26 if H_<1500 else 190
    yb=logo_c(im,int(200*s),y)
    d=ImageDraw.Draw(im)
    y1=yb+int(70*s) if H_<1500 else yb+150
    ct(d,y1,'Me quedan algunos',font('Playfair.ttf',int(62*s),700),MARRON,W_)
    oro_texto(im,(W_//2,y1+int(115*s)),'turnos disponibles',font('GreatVibes.ttf',int(130*s)),'mm')
    d=ImageDraw.Draw(im); fm=font('Montserrat.ttf',int(28*s),700); t='DISEÑO DE CEJAS'
    x=W_//2-(d.textlength(t,font=fm)+7*len(t))//2; yy=y1+int(215*s)
    for c in t: d.text((x,yy),c,font=fm,fill=MARRON); x+=d.textlength(c,font=fm)+7
    k_=min(s,1.06); cw,chh=int(270*k_),int(330*k_); gap=int(45*k_); x0=(W_-(3*cw+2*gap))//2
    yc=yy+int(110*s) if H_<1500 else yy+250
    for k,(dd,n) in enumerate([('LUN','28'),('MAR','29'),('MIÉ','30')]): tarjeta_dia(im,x0+k*(cw+gap),yc,cw,chh,dd,n)
    yb2=yc+chh+(int(80*s) if H_<1500 else 230)
    d=ImageDraw.Draw(im)
    ct(d,yb2,'¡Aparta el tuyo antes de que se acaben!',font('Playfair.ttf',int(36*s),600),MARRON,W_)
    by=yb2+(int(70*s) if H_<1500 else 120)
    pastilla(im,(W_//2-int(360*s),by,W_//2+int(360*s),by+int(76*s)),'Escríbeme al  0414-751 43 00',font('Playfair.ttf',int(36*s),700))
    im.convert('RGB').save(out,quality=93)
pieza(1080,1920,11,'/tmp/bm/cejas/bm-essence-turnos-historia.jpg')
pieza(1080,1350,12,'/tmp/bm/cejas/bm-essence-turnos-post.jpg')
