#!/bin/sh
# Kokoro v1.0 ONNX model and voices, used by voice/tts.py. About 340 MB. Not committed.
# These were the release URLs when the video was made; check the kokoro-onnx project if they have moved.
set -e
cd "$(dirname "$0")/.." && mkdir -p models
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
curl -fL -o models/kokoro-v1.0.onnx "$B/kokoro-v1.0.onnx"
curl -fL -o models/voices-v1.0.bin "$B/voices-v1.0.bin"
