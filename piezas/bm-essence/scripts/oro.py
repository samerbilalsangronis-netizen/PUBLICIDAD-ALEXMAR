from PIL import Image, ImageFilter, ImageChops
import numpy as np
A=Image.open('/tmp/bm/logo-alpha.png')
W=1600; A=A.resize((W,round(A.height*W/A.width)),Image.LANCZOS)
w,h=A.size
y=np.linspace(0,1,h)[:,None]; x=np.linspace(0,1,w)[None,:]
# gradiente metálico vertical con varias bandas
stops=[(0,(122,88,28)),(0.18,(214,170,72)),(0.36,(255,236,160)),(0.5,(196,146,52)),(0.66,(240,206,112)),(0.82,(255,244,190)),(1,(150,108,34))]
def grad(t):
    out=np.zeros(t.shape+(3,))
    for (p0,c0),(p1,c1) in zip(stops,stops[1:]):
        m=(t>=p0)&(t<=p1); f=((t-p0)/(p1-p0))[...,None]
        out=np.where(m[...,None],np.array(c0)*(1-f)+np.array(c1)*f,out)
    return out
t=np.clip(y*0.85+x*0.15,0,1)*np.ones((h,w))
rgb=grad(t)
# destello diagonal
d=(x*0.6+y*0.4); sheen=np.exp(-((d-0.42)/0.05)**2)*0.35
rgb=rgb+(255-rgb)*sheen[...,None]
# bisel: luz arriba-izquierda
a=np.array(A.filter(ImageFilter.GaussianBlur(3))).astype(float)/255
gy,gx=np.gradient(a); bev=(-gx-gy)*6
rgb=np.clip(rgb*(1+np.clip(bev,-0.35,0.35))[...,None],0,255)
out=Image.fromarray(rgb.astype('uint8')).convert('RGBA'); out.putalpha(A)
out.save('/tmp/bm/logo-bm-essence-dorado.png')
for nombre,bg in [('negro',(12,10,9)),('nude',(232,221,207))]:
    c=Image.new('RGB',(w+160,h+160),bg); c.paste(out,(80,80),out); c.save(f'/tmp/bm/prev-{nombre}.jpg',quality=92)
print(out.size)
