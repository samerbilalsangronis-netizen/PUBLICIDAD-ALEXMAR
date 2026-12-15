import subprocess, sys, os
sys.path.insert(0,'/tmp/bm/scripts')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/tmp/bm/fonts/'; ED='/tmp/bm/ed/'; IA='/tmp/bm/ia/'; FOT='/home/user/PUBLICIDAD-ALEXMAR/piezas/bm-essence/fotos-productos/'
ORO=(222,184,98); ORO_CL=(245,222,160); CREMA=(246,238,226); NUDE=(214,190,170)
LOGO=Image.open('/tmp/bm/logo-bm-essence-dorado.png')
W,H=1080,1920
def font(n,s,w=None):
    f=ImageFont.truetype(F+n,s)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
def ct(d,y,t,f,fill,sp=0):
    ws=[d.textlength(c,font=f) for c in t] if sp else None
    tw=(sum(ws)+sp*(len(t)-1)) if sp else d.textlength(t,font=f)
    while tw>W-80 and not sp:
        f=ImageFont.truetype(f.path,int(f.size*0.92)); tw=d.textlength(t,font=f)
    x=(W-tw)/2
    if sp:
        for c,w in zip(t,ws):
            d.text((x+2,y+3),c,font=f,fill=(0,0,0,160)); d.text((x,y),c,font=f,fill=fill); x+=w+sp
    else:
        d.text((x+3,y+4),t,font=f,fill=(0,0,0,170)); d.text((x,y),t,font=f,fill=fill)
def grad(im,top,alto,maxa=210):
    g=Image.new('L',(1,alto))
    for i in range(alto): g.putpixel((0,i),int(maxa*(1-i/alto)**1.5))
    g=g.resize((W,alto))
    if not top: g=g.transpose(Image.FLIP_TOP_BOTTOM)
    c=Image.new('RGBA',(W,alto),(8,6,5,255)); c.putalpha(g); im.alpha_composite(c,(0,0 if top else H-alto))
def logo(im,ancho,y):
    l=LOGO.resize((ancho,round(LOGO.height*ancho/LOGO.width)),Image.LANCZOS)
    sh=Image.new('RGBA',l.size,(0,0,0,0)); sh.putalpha(l.getchannel('A').point(lambda v:v*0.7)); sh=sh.filter(ImageFilter.GaussianBlur(6))
    x=(W-ancho)//2; im.alpha_composite(sh,(x+3,y+5)); im.alpha_composite(l,(x,y)); return y+l.height
def linea(d,y,w=140): d.rectangle(((W-w)//2,y,(W+w)//2,y+3),fill=ORO)
def ov_logo(im): grad(im,True,420,170); logo(im,250,80)
def ov_prod(name,ante,titulo,sub=None):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); ov_logo(im); grad(im,False,820); d=ImageDraw.Draw(im)
    ct(d,1440,ante,font('Montserrat.ttf',42,700),ORO,sp=12)
    ct(d,1500,titulo,font('Playfair.ttf',118,600),CREMA)
    linea(d,1670)
    if sub: ct(d,1705,sub,font('Montserrat.ttf',32,600),NUDE,sp=5)
    im.save(ED+name+'.png')
# overlays
im=Image.new('RGBA',(W,H),(0,0,0,0)); ov_logo(im); grad(im,False,900); d=ImageDraw.Draw(im)
ct(d,1230,'Nueva',font('GreatVibes.ttf',170),ORO_CL); ct(d,1420,'MERCANCÍA',font('Playfair.ttf',150,800),CREMA); linea(d,1610); ct(d,1650,'100% ORIGINALES',font('Montserrat.ttf',40,700),ORO,sp=10)
im.save(ED+'o1.png')
im=Image.new('RGBA',(W,H),(0,0,0,0)); ov_logo(im); im.save(ED+'o2.png')
ov_prod('o3','VICTORIA\'S SECRET','Splash y Cremas','ORIGINALES · RECIÉN LLEGADOS')
ov_prod('o4','SPLASH','Pure Seduction')
ov_prod('o5','CREMA CORPORAL','Amber Romance')
ov_prod('o6','SPLASH · COLECCIÓN','Brûlée','LOVE SPELL · COCONUT · PURE SEDUCTION')
ov_prod('o7','CREMA CORPORAL','Bare Vanilla')
ov_prod('o8','SPLASH SHIMMER','Velvet Petals Joy')
ov_prod('o9','SPLASH','Glazed Petals & Berries')
# cierre
im=Image.new('RGBA',(W,H),(8,6,5,170)); d=ImageDraw.Draw(im)
yb=logo(im,640,430)
ct(d,yb+90,'Pide el tuyo',font('GreatVibes.ttf',130),ORO_CL)
y=yb+300; bw,bh=780,130; x0=(W-bw)//2
d.rounded_rectangle((x0,y,x0+bw,y+bh),radius=65,outline=ORO,width=4)
ct(d,y+30,'WhatsApp 0414-751 43 00',font('Montserrat.ttf',50,700),CREMA)
ct(d,y+200,'Sector El Arado, edificio Mario',font('Montserrat.ttf',36,500),NUDE)
ct(d,y+250,'metros abajo del CC BimoCenter',font('Montserrat.ttf',36,500),NUDE)
im.save(ED+'o10.png')
