import sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
F, D = sys.argv[1], sys.argv[2]
A=lambda s: ImageFont.truetype(f'{F}/Anton.ttf',s); I8=lambda s: ImageFont.truetype(f'{F}/Inter-800.ttf',s)
im=cv2.imread(f'{D}/original.jpg')
m=np.zeros(im.shape[:2],np.uint8); m[8:200,1000:1246]=255   # logo de la marca del carro
im=cv2.inpaint(im,m,9,cv2.INPAINT_TELEA)
im=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)).resize((1080,1080),Image.LANCZOS).convert('RGBA')
logo=Image.open('/home/user/PUBLICIDAD-ALEXMAR/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA')
lg=logo.copy(); lg.thumbnail((230,230)); im.alpha_composite(lg,(1080-lg.width-18,10))
out=Image.new('RGBA',(1080,1350),(12,12,12,255)); out.alpha_composite(im,(0,0))
d=ImageDraw.Draw(out); NAR=(232,93,36)
d.rectangle((0,1080,1080,1092),fill=NAR)
def ct(y,t,f,fill,sp=0):
    w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1); x=(1080-w)/2
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
ct(1110,'¡DISPONIBLE YA!  ·  TÚ LA COMPRAS, NOSOTROS LA INSTALAMOS',I8(30),(255,170,120),sp=1)
t='0416-676 83 93'; f=A(92); w=d.textlength(t,font=f); d.rectangle(((1080-w)/2-34,1160,(1080+w)/2+34,1278),fill=NAR); d.text(((1080-w)/2,1164),t,font=f,fill='white')
ct(1298,'AUTOPERIQUITOS Y ROTULADOS ALEXMAR  ·  TOVAR · MÉRIDA',I8(28),'white',sp=1)
out.convert('RGB').save(f'{D}/alexmar-antena-land-cruiser.jpg',quality=94)
