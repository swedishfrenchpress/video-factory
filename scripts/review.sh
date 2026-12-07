#!/bin/sh
# A quick low-res copy with sound, for review before the full render: 640x360, 15 fps, three parts in parallel.
# A five-minute video takes about a minute.   Usage: scripts/review.sh videos/<name>    writes videos/<name>/<name>-review.mp4
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; V="$(cd "$1" && pwd)"; NAME="$(basename "$V")"
[ -f "$ROOT/kit/fonts/Inter.ttf" ] || "$ROOT/scripts/fetch_fonts.sh"
python3 "$V/build.py" > /dev/null
N=$(python3 -c "import re;print(int(float(re.search(r'const END=([\d.]+);',open('$V/build/index.html').read()).group(1))*15)+1)")
A=$((N / 3)); B=$((2 * N / 3))
export FPS=15 DSF=0.33334 CRF=24 PRESET=veryfast
python3 "$ROOT/kit/render.py" "$V" seg 0 "$A" r0.mp4 > /dev/null &
python3 "$ROOT/kit/render.py" "$V" seg "$A" "$B" r1.mp4 > /dev/null &
python3 "$ROOT/kit/render.py" "$V" seg "$B" "$N" r2.mp4 > /dev/null &
python3 "$ROOT/kit/audio.py" "$V" > /dev/null &
wait
cd "$V/build" && printf "file 'r0.mp4'\nfile 'r1.mp4'\nfile 'r2.mp4'\n" > review.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i review.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 96k \
  -af "volume=0.9dB,alimiter=limit=0.89:level=false" -shortest -movflags +faststart "$V/$NAME-review.mp4"
echo "wrote $V/$NAME-review.mp4"
