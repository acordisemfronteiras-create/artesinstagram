#!/bin/sh
# Refaz o vídeo: sh montar.sh   (depois de voz.py)
set -e
P=$(cd "$(dirname "$0")" && pwd); LIB=$HOME/lemo-opuscar; cd "$LIB"
node core/render/events.mjs "$P" --size 1080x1920
node core/render/video.mjs "$P" --size 1080x1920 --fps 30 --workers 2 --out "$P/video_mudo.mp4"
"$LIB/.venv/bin/python" "$P/mix.py"
ffmpeg -v error -y -i "$P/video_mudo.mp4" -i "$P/mix.wav" -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p \
  -af loudnorm=I=-14.5:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart "$P/reels.mp4"
rm "$P/video_mudo.mp4" "$P/mix.wav"
