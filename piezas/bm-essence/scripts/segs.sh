set -e
ED=/tmp/bm/ed; IA=/tmp/bm/ia; FOT=/home/user/PUBLICIDAD-ALEXMAR/piezas/bm-essence/fotos-productos
V="-c:v libx264 -crf 16 -pix_fmt yuv420p -r 30"
clip(){ # n src ss dur overlay
 ffmpeg -v error -y -ss $3 -t $4 -i $IA/$2 -loop 1 -t $4 -i $ED/$5.png -filter_complex "[0:v]scale=1080:1920:flags=lanczos,eq=contrast=1.04:saturation=1.06,setsar=1[v];[1:v]format=rgba,fade=in:st=0:d=0.35:alpha=1[o];[v][o]overlay=0:0,fps=30[out]" -map "[out]" -map 0:a -c:a aac -ar 48000 -ac 2 $V $ED/s$1.mp4; }
foto(){ # n img dur overlay
 ffmpeg -v error -y -loop 1 -t $3 -i $FOT/$2 -loop 1 -t $3 -i $ED/$4.png -f lavfi -t $3 -i anullsrc=r=48000:cl=stereo -filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=contrast=1.05:saturation=1.08,scale=2160:3840,zoompan=z='1+0.0016*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30[v];[1:v]format=rgba,fade=in:st=0:d=0.3:alpha=1[o];[v][o]overlay=0:0[out]" -map "[out]" -map 2:a -c:a aac $V -t $3 $ED/s$1.mp4; }
clip 1 t1.mp4 0.0 2.6 o1
clip 2 t2.mp4 0.8 2.6 o2
clip 3 t5.mp4 1.2 3.4 o3
clip 4 t6.mp4 2.0 3.0 o4
clip 5 t7.mp4 2.0 3.0 o5
foto 6 p5.jpg 1.6 o6
foto 7 p3.jpg 1.6 o7
foto 8 p6.jpg 1.6 o8
foto 9 p7.jpg 1.6 o9
# cierre: último frame de t5 desenfocado
ffmpeg -v error -y -sseof -0.1 -i $IA/t5.mp4 -frames:v 1 $ED/bg10.png
ffmpeg -v error -y -loop 1 -t 4.2 -i $ED/bg10.png -loop 1 -t 4.2 -i $ED/o10.png -f lavfi -t 4.2 -i anullsrc=r=48000:cl=stereo -filter_complex "[0:v]scale=1080:1920,gblur=sigma=18,zoompan=z='1.05+0.0008*on':d=1:s=1080x1920:fps=30[v];[1:v]format=rgba,fade=in:st=0:d=0.5:alpha=1[o];[v][o]overlay=0:0[out]" -map "[out]" -map 2:a -c:a aac $V -t 4.2 $ED/s10.mp4
for i in 1 2 3 4 5 6 7 8 9 10; do echo -n "s$i "; ffprobe -v error -show_entries format=duration -of csv=p=0 $ED/s$i.mp4; done
