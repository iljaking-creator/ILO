set -e
cd /tmp/claude-0/s/907327951145/scratchpad/f1
FIT="scale=1080:1920:flags=lanczos"
seg(){ ffmpeg -v error -y -ss $3 -i $2 -t $4 -filter_complex "[0:v]$FIT,$5,crop=1080:1920,fps=24,format=yuv420p,setsar=1[v];[0:a]aresample=48000,aformat=channel_layouts=stereo[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 14 -preset fast -c:a pcm_s16le -t $4 $1.mkv; }
SH="scale=1160:-2,crop=1080:1920:'40+28*sin(t*90)*max(0\,1-t/0.7)':'70+28*cos(t*110)*max(0\,1-t/0.7)'"
seg h0 c3.mp4 7.6 0.8 null
seg a1 c1.mp4 1.0 1.0 null
seg a2 c1.mp4 2.0 1.0 null
seg a3 c1.mp4 3.0 1.2 null
seg a4 c1.mp4 4.5 1.0 null
seg a5 c1.mp4 6.0 1.0 null
seg a6 c1.mp4 7.0 3.0 null
seg b1 c2.mp4 0.0 6.0 null
seg b2 c2.mp4 6.0 2.0 "$SH"
seg b3 c2.mp4 8.0 1.3 null
seg d1 c3.mp4 0.5 1.0 null
seg d2 c3.mp4 1.7 1.2 null
seg d3 c3.mp4 3.0 1.4 null
seg d4 c3.mp4 4.5 3.0 null
seg d5 c3.mp4 7.5 2.5 "$SH"
seg e1 c4.mp4 0.0 2.0 null
seg e2 c4.mp4 2.0 2.5 "$SH"
seg e3 c4.mp4 4.5 1.3 null
seg e4 c4.mp4 6.5 3.5 null
printf "file %s.mkv\n" h0 a1 a2 a3 a4 a5 a6 b1 b2 b3 d1 d2 d3 d4 d5 e1 e2 e3 e4 > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy roh.mkv
M=../cut/musik.mp3
ffmpeg -v error -y -i roh.mkv -i $M -i $M -filter_complex "\
[0:v]curves=all='0/0 0.12/0.06 0.5/0.52 0.85/0.93 1/1',eq=saturation=1.2,cas=strength=0.6,format=yuv420p[v];\
[1:a]atrim=0:21.5,asetpts=PTS-STARTPTS,volume=0.45,afade=t=out:st=20.3:d=1.2[m1];\
[2:a]atrim=start=2,asetpts=PTS-STARTPTS,volume=0.45,afade=t=in:d=1.0,adelay=21000|21000[m2];\
[0:a]volume=1.1[ca];[ca][m1][m2]amix=inputs=3:duration=first:normalize=0,afade=t=out:st=35.0:d=1.0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5[a]" \
-map "[v]" -map "[a]" -c:v libx264 -crf 17 -preset slow -c:a aac -b:a 192k -movflags +faststart folge1_entwurf.mp4
f=folge1_entwurf.mp4; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
cuts=$(ffmpeg -i $f -vf "scale=320:-2,scdet=threshold=12" -an -f null - 2>&1 | grep -c "lavfi.scd.time")
ffmpeg -i $f -vf "scale=320:-2,signalstats,metadata=print:key=lavfi.signalstats.YDIF" -an -f null - 2>&1 | grep -o "YDIF=[0-9.]*" | cut -d= -f2 | awk -v d=$d -v c=$cuts '{s+=$1;n++; if($1>15)h++} END{printf "dur=%.1f cuts=%d shot_avg=%.2f motion=%.2f fast=%.1f%%\n", d, c, d/(c+1), s/n, 100*h/n}'
ffmpeg -v error -y -i $f -vf "fps=1,scale=120:-2,tile=12x3" -frames:v 1 grid_final.jpg
cp $f /home/user/ILO/entwuerfe/video/folge1_entwurf_480p.mp4
