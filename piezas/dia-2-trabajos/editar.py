import sys, numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageEnhance, ImageDraw
D=sys.argv[1]
LOGO=Image.open('/home/user/PUBLICIDAD-ALEXMAR/produccion/video-remotion/public/logo-alexmar.png').convert('RGBA')
PLACAS={1:[(1560,1700,1810,1840)],2:[(1495,1690,1675,1845)],3:[(435,2050,520,2115)],4:[],5:[(895,645,940,670)],6:[],7:[(120,565,225,605)]}
OFFSET={1:0.5,2:0.0,3:0.0,4:0.35,5:0.43,6:0.2,7:0.5}
LUT4=[0,0.20,0.56,0.88,0.985]
x=np.linspace(0,1,256); lut=np.interp(x,[0,0.12,0.5,0.85,1],[0,0.16,0.53,0.87,0.985])
for i in [int(a) for a in sys.argv[2:]] or (1,2,3):
    im=ImageOps.exif_transpose(Image.open(f'{D}/trabajo{i}-original.jpg')).convert('RGB')
    for b in PLACAS[i]: im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(24)),b)
    a=np.asarray(im).astype(np.float32)/255
    a=np.interp(a,x,np.interp(x,[0,0.12,0.5,0.85,1],LUT4) if i==4 else lut)
    a[...,0]*=1.015; a[...,2]*=0.985
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
    im=ImageEnhance.Color(im).enhance(1.08); im=im.filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=3))
    W,H=im.size
    if W*5>H*4: w=int(H*4/5); x0=int((W-w)*OFFSET[i]); im=im.crop((x0,0,x0+w,H))
    else: h=int(W*5/4); y=int((H-h)*OFFSET[i]); im=im.crop((0,y,W,y+h))
    im=im.resize((1080,1350),Image.LANCZOS).convert('RGBA')
    g=Image.new('L',(1,1350))
    for j in range(1350): g.putpixel((0,j),int(max(0,1-j/380)**1.6*120))
    im.alpha_composite(Image.composite(Image.new('RGBA',(1080,1350),(0,0,0,255)),Image.new('RGBA',(1080,1350),(0,0,0,0)),g.resize((1080,1350))))
    lg=LOGO.copy(); lg.thumbnail((300,300)); im.alpha_composite(lg,(40,36))
    ImageDraw.Draw(im).rectangle((0,1338,1080,1350),fill=(232,93,36))
    im.convert('RGB').save(f'{D}/alexmar-trabajo-{i}.jpg',quality=94)
print('ok')
