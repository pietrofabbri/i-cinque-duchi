#!/bin/sh
# voci → suono → fotogrammi → mp4. Esce in /tmp/film/tappa-1-01.mp4
set -e; cd "$(dirname "$0")"; rm -rf /tmp/film/f
python3 suono.py
for i in 0 1 2 3; do node fotogrammi.js tutti /tmp/film/f $i 4 & done; wait
ffmpeg -v error -y -framerate 24 -i /tmp/film/f/%05d.jpg -i /tmp/film/audio.wav -af loudnorm=I=-18:TP=-2 -ar 48000 -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest /tmp/film/tappa-1-01.mp4
