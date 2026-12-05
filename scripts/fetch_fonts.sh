#!/bin/sh
# Inter (SIL Open Font License) is not committed. This fetches it from the Google Fonts repository into kit/fonts/.
set -e
cd "$(dirname "$0")/../kit" && mkdir -p fonts
B=https://raw.githubusercontent.com/google/fonts/main/ofl/inter
curl -fsSL -o fonts/Inter.ttf "$B/Inter%5Bopsz%2Cwght%5D.ttf"
curl -fsSL -o fonts/Inter-Italic.ttf "$B/Inter-Italic%5Bopsz%2Cwght%5D.ttf"
ls -la fonts
