#!/bin/sh
# Starts a new video from the template.   Usage: scripts/new_video.sh <slug>      e.g. scripts/new_video.sh quantum-wallets
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; SLUG="$1"
[ -n "$SLUG" ] || { echo "usage: scripts/new_video.sh <slug>"; exit 1; }
[ -e "$ROOT/videos/$SLUG" ] && { echo "videos/$SLUG already exists"; exit 1; }
cp -r "$ROOT/videos/_template" "$ROOT/videos/$SLUG"
rm -rf "$ROOT/videos/$SLUG/build" "$ROOT/videos/$SLUG/voice" "$ROOT/videos/$SLUG/__pycache__"
echo "created videos/$SLUG"
echo "next: fill in brief.md, then sources.py, then script.py (docs/workflow.md has the order)"
