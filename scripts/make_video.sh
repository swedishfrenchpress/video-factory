#!/bin/sh
# Films one video and adds its audio.   Usage: scripts/make_video.sh videos/<name>
# Needs voice/vo.wav and voice/timing.json in that folder (run kit/tts.py first), Chrome or Chromium, and ffmpeg.
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; V="$(cd "$1" && pwd)"; NAME="$(basename "$V")"
[ -f "$ROOT/kit/fonts/Inter.ttf" ] || "$ROOT/scripts/fetch_fonts.sh"
N=$(python3 "$V/build.py" | sed -n 's/.*frames \([0-9]*\).*/\1/p'); H=$((N / 2))
python3 "$ROOT/kit/render.py" "$V" seg 0 "$H" seg0.mp4 &        # two halves in parallel
python3 "$ROOT/kit/render.py" "$V" seg "$H" "$N" seg1.mp4 &
wait
python3 "$ROOT/kit/audio.py" "$V"
cd "$V/build" && printf "file 'seg0.mp4'\nfile 'seg1.mp4'\n" > segs.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i segs.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k \
  -af "volume=0.9dB,alimiter=limit=0.89:level=false" -shortest -movflags +faststart "$V/$NAME.mp4"
echo "wrote $V/$NAME.mp4"
