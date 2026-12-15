import subprocess
ED='/tmp/bm/ed/'; T=0.3
d=[2.6,2.633333,3.4,2.966667,2.966667,1.6,1.6,1.6,1.6,4.2]
tr=['fade','fade','fadewhite','slideleft','slideright','fade','fade','fade','fade','fade']
inp=[]; 
for i in range(10): inp+=['-i',f'{ED}s{i+1}.mp4']
fc=[]; prev='0:v'; preva='0:a'; off=0; acc=d[0]
for i in range(1,10):
    off=acc-T
    fc.append(f'[{prev}][{i}:v]xfade=transition={tr[i]}:duration={T}:offset={off:.3f}[v{i}]')
    fc.append(f'[{preva}][{i}:a]acrossfade=d={T}[a{i}]')
    prev=f'v{i}'; preva=f'a{i}'; acc=off+d[i]
print('total',acc)
cmd=['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map',f'[{prev}]','-map',f'[{preva}]','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',ED+'unido.mp4']
subprocess.run(cmd,check=True)
