set -e
cd /tmp/claude-0/s/907327951145/scratchpad/v4v
FIT="scale=1080:1920:flags=lanczos"
seg(){ ffmpeg -v error -y -ss $3 -i $2.mp4 -t $4 -filter_complex "[0:v]$FIT,$5,crop=1080:1920,fps=24,format=yuv420p,setsar=1[v];[0:a]aresample=48000,aformat=channel_layouts=stereo[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 14 -preset fast -c:a pcm_s16le -t $4 s_$1.mkv; }
SH="scale=1160:-2,crop=1080:1920:'40+28*sin(t*90)*max(0\,1-t/0.7)':'70+28*cos(t*110)*max(0\,1-t/0.7)'"
IMP="negate,hue=s=0,eq=contrast=2.2"
seg 01 v01 0.3 2.3 null
seg 02 v03 0.4 1.5 null
seg 03 v04 0.8 2.2 null
seg 04 v05 0.8 0.8 null
seg 05 v05 1.6 2.4 "$SH"
seg 06 v06 0.0 1.3 null
seg 07 v06 1.3 0.084 "$IMP"
seg 08 v06 1.38 2.6 "$SH"
seg 09 v08 0.0 1.25 null
seg 10 v08 1.25 0.084 "$IMP"
seg 11 v08 1.33 2.7 "$SH"
seg 12 v09 0.0 3.0 null
seg 13 v10 0.0 1.15 null
seg 14 v10 1.15 0.084 "$IMP"
seg 15 v10 1.23 1.8 "$SH"
seg 16 v11 0.0 2.4 null
seg 17 v12 0.0 0.95 null
seg 18 v12 0.95 0.084 "$IMP"
seg 19 v12 1.03 1.9 "$SH"
seg 20 v13 0.0 2.6 "$SH"
seg 21 v14 0.0 2.5 null
seg 22 v15 0.0 2.2 null
seg 23 v15 2.2 1.8 "$SH"
ls s_*.mkv | sed 's/^/file /' > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy roh.mkv
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 roh.mkv)
M=../cut/musik.mp3
ffmpeg -v error -y -i roh.mkv -i $M -filter_complex "\
[0:v]curves=all='0/0 0.12/0.06 0.5/0.52 0.85/0.93 1/1',eq=saturation=1.15,cas=strength=0.6,format=yuv420p[v];\
[1:a]aloop=loop=1:size=2e6,atrim=0:$D,asetpts=PTS-STARTPTS,volume=0.35[m];\
[0:a]volume=1.2[ca];[ca][m]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=$(echo "$D-1"|bc):d=1,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5[a]" \
-map "[v]" -map "[a]" -c:v libx264 -crf 17 -preset slow -c:a aac -b:a 192k -movflags +faststart folge1_v4_entwurf.mp4
f=folge1_v4_entwurf.mp4; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
cuts=$(ffmpeg -i $f -vf "scale=320:-2,scdet=threshold=12" -an -f null - 2>&1 | grep -c "lavfi.scd.time")
ffmpeg -i $f -vf "scale=320:-2,signalstats,metadata=print:key=lavfi.signalstats.YDIF" -an -f null - 2>&1 | grep -o "YDIF=[0-9.]*" | cut -d= -f2 | awk -v d=$d -v c=$cuts '{s+=$1;n++; if($1>15)h++} END{printf "dur=%.1f cuts=%d shot_avg=%.2f motion=%.2f fast=%.1f%%\n", d, c, d/(c+1), s/n, 100*h/n}'
ffmpeg -v error -y -i $f -vf "fps=1,scale=120:-2,tile=13x3" -frames:v 1 grid_final.jpg
