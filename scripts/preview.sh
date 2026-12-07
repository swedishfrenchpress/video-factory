#!/bin/sh
# Builds the page and writes a contact sheet, one still per scene, without recording or rendering anything.
# Usage: scripts/preview.sh videos/<name> [t ...]     extra times also get full-size stills in build/dbg/
# Needs voice/timing.json. Before the voice exists, run kit/tts.py first: it takes a few minutes, a render takes far longer.
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; V="$(cd "$1" && pwd)"; shift
[ -f "$ROOT/kit/fonts/Inter.ttf" ] || "$ROOT/scripts/fetch_fonts.sh"
python3 "$V/build.py"
python3 "$ROOT/kit/render.py" "$V" sheet
[ $# -gt 0 ] && python3 "$ROOT/kit/render.py" "$V" shots "$@"
exit 0
