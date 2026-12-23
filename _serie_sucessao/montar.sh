#!/bin/sh
# Refaz o vídeo de um episódio: sh _serie_sucessao/montar.sh <pasta>   (depois de voz.py)
set -e
BASE=$(cd "$(dirname "$0")" && pwd); P=$(cd "$1" && pwd); LIB=$HOME/lemo-opuscar; cd "$LIB"
node core/render/events.mjs "$P" --size 1080x1920 | grep -v WebGL
node core/render/video.mjs "$P" --size 1080x1920 --fps 30 --workers 2 --out "$P/video_mudo.mp4" >/dev/null
cd "$P"; "$LIB/.venv/bin/python" "$BASE/mix.py"
ffmpeg -v error -y -i video_mudo.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p \
  -af loudnorm=I=-14.5:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart reels.mp4
rm video_mudo.mp4 mix.wav
