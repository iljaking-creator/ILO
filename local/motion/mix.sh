#!/usr/bin/env bash
# Schritt 4: Stimme veredeln, Musik unter der Stimme absenken, auf -14 LUFS
# mastern, mit dem Bild zusammenfuegen -> out/final.mp4
set -euo pipefail
cd "$(dirname "$0")/out"
ff() { ffmpeg -hide_banner -loglevel error -y "$@"; }

# Stimme: Rumpeln weg, Mulm raus, Praesenz rein, Zischen zaehmen, verdichten
VOICE="aresample=48000:resampler=soxr,highpass=f=75,equalizer=f=280:t=q:w=1.1:g=-2.5,equalizer=f=3200:t=q:w=1:g=2.5,highshelf=f=8500:g=2,deesser=i=0.25,acompressor=threshold=-21dB:ratio=3:attack=6:release=110:makeup=2,aformat=channel_layouts=stereo,volume=-1dB"
MIX="[0:a]${VOICE},asplit=2[v][key];[1:a]volume=-9dB,equalizer=f=2500:t=q:w=0.9:g=-3[m];[m][key]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=380[duck];[2:a]volume=-6dB[s];[v][duck][s]amix=inputs=3:normalize=0,alimiter=limit=0.8:level=false[mix]"
ff -i voice.wav -i music.wav -i sfx.wav -filter_complex "$MIX" -map "[mix]" -c:a pcm_s24le premaster.wav

# Lautheit in zwei Durchgaengen: messen, dann linear anpassen
J=$(ffmpeg -hide_banner -i premaster.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
g() { echo "$J" | sed -n "s/.*\"$1\" : \"\(.*\)\".*/\1/p"; }
ff -i premaster.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset),aresample=48000" -c:a pcm_s24le master.wav

# Feines Korn verhindert Streifen in Verlaeufen; bt709 sauber kennzeichnen
ff -i picture.mp4 -i master.wav -map 0:v -map 1:a \
  -vf "noise=alls=3:allf=t,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" \
  -c:v libx264 -preset fast -crf 17 -maxrate 14M -bufsize 28M -profile:v high -g 60 \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest final.mp4
