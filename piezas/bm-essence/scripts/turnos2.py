# Turnos disponibles con horarios (paleta crema/dorado)
exec(open('/tmp/bm/scripts/turnos.py').read().split("def pieza")[0])
DIAS=[('LUNES','28',['3:00 pm','4:00 pm','5:00 pm']),('MARTES','29',['10:00 am','11:00 am','1:30 pm','2:30 pm']),('MIÉRCOLES','30',['11:00 am','4:00 pm'])]
def hora(im,x,y,w,h,t,f):
    d=ImageDraw.Draw(im); d.rounded_rectangle((x,y,x+w,y+h),radius=h//2,fill=(255,250,246,255),outline=ORO_MED,width=3)
    d.text((x+w//2,y+h//2),t,font=f,fill=MARRON,anchor='mm')
def fila(im,x,y,W_,dia,num,horas,s):
    cw,ch=int(150*s),int(170*s)
    tarjeta_dia(im,x,y,cw,ch,dia[:3],num)
    d=ImageDraw.Draw(im); tx=x+cw+int(36*s)
    d.text((tx,y+int(8*s)),f'{dia.capitalize()} {num} de diciembre',font=font('Playfair.ttf',int(38*s),700),fill=MARRON,anchor='la')
    fh=font('Montserrat.ttf',int(27*s),700); hw,hh,g=int(170*s),int(56*s),int(14*s)
    yy=y+int(72*s); xx=tx
    for t in horas:
        if xx+hw>W_-int(40*s): xx=tx; yy+=hh+g
        hora(im,xx,yy,hw,hh,t,fh); xx+=hw+g
def pieza(W_,H_,seed,out,s,ylogo,ytit,yfilas,paso,ycta):
    im=fondo_marmol(W_,H_,seed); arcos(im)
    hoja(im,W_-90,110,170,35); hoja(im,W_-45,200,120,70); hoja(im,70,H_-80,170,120); hoja(im,25,H_-170,130,80)
    logo_c(im,int(190*s),ylogo); d=ImageDraw.Draw(im)
    oro_texto(im,(W_//2,ytit),'Turnos disponibles',font('GreatVibes.ttf',int(120*s)),'mm')
    d=ImageDraw.Draw(im); fm=font('Montserrat.ttf',int(26*s),700); t='DISEÑO DE CEJAS'
    x=W_//2-(d.textlength(t,font=fm)+7*len(t))//2
    for c in t: d.text((x,ytit+int(80*s)),c,font=fm,fill=MARRON); x+=d.textlength(c,font=fm)+7
    for k,(dia,n,hs) in enumerate(DIAS): fila(im,int(70*s),yfilas+k*paso,W_,dia,n,hs,s)
    d=ImageDraw.Draw(im)
    d.text((W_//2,ycta),'¡Aparta el tuyo antes de que se acaben!',font=font('Playfair.ttf',int(34*s),600),fill=MARRON,anchor='mm')
    pastilla(im,(W_//2-int(350*s),ycta+int(45*s),W_//2+int(350*s),ycta+int(45*s)+int(74*s)),'Escríbeme al  0414-751 43 00',font('Playfair.ttf',int(34*s),700))
    im.convert('RGB').save(out,quality=93)
pieza(1080,1350,12,'/tmp/bm/cejas/bm-essence-turnos2-post.jpg',1.0,22,250,390,250,1170)
pieza(1080,1920,11,'/tmp/bm/cejas/bm-essence-turnos2-historia.jpg',1.12,120,420,600,330,1640)
