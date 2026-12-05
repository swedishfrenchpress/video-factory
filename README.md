# Explainers

A small library for making sourced explainer videos, and the videos made with it.

Each video is a web page that is filmed with headless Chrome. The narration is synthetic, and every reveal on screen is cued to a spoken word. Every factual claim maps to a listed source.

**These videos are generated with AI**, directed by a person in conversation with Claude (Anthropic). They are prompted to cite accurate sources and to label speculation, and they can still contain errors. Treat each one as a study guide and check the sources yourself.

## Videos

| Video | Length | Folder |
| --- | --- | --- |
| P = BQP and P-256 | 4:34 | [`videos/p-bqp-p256`](videos/p-bqp-p256) |

## How a video is built

```
videos/<name>/script.py      the narration, one entry per beat
        |
kit/tts.py                   speaks each beat (Kokoro), estimates when each word starts
        |
videos/<name>/voice/timing.json
        |
videos/<name>/build.py       lays out the scenes on a 12-column grid, using kit/page.py
        |
videos/<name>/build/index.html   the whole video as one page with seek(t)  (kit/engine.js, kit/style.css)
        |
kit/render.py                Chrome screenshots the page 30 times a second, piped to ffmpeg
        |
kit/audio.py                 voice plus a quiet synthesized pad, normalized to -14 LUFS
        |
videos/<name>/<name>.mp4
```

Three ideas do most of the work.

- **The picture follows the voice.** An element's cue looks like `b17:nist`: appear when the word *nist* is spoken in beat 17. Re-recording the narration moves the visuals with it.
- **The page is deterministic.** `seek(t)` sets every element for time `t` and returns a signature. The renderer only takes a new screenshot when the signature changes, so held frames cost nothing.
- **Sources are data.** Each video has a `sources.py` registry. The footer names the source for what is being said, and the end credits list them all.

## Start a new video

```sh
pip install -r requirements.txt
scripts/fetch_fonts.sh                 # Inter, about 2 MB, into kit/fonts/
scripts/fetch_voice_model.sh           # Kokoro model and voices, about 340 MB, into models/

cp -r videos/_template videos/my-video
# edit videos/my-video/script.py, sources.py and build.py

python3 kit/tts.py videos/my-video                 # record the narration
python3 videos/my-video/build.py                   # build the page
python3 kit/render.py videos/my-video shots 5 12   # look at stills before rendering, in build/dbg/
scripts/make_video.sh videos/my-video              # film it and add audio
```

You need Python 3, Google Chrome or Chromium, and ffmpeg. If Chrome is not on your path, set `CHROME=/path/to/chrome`.

## What is in here

```
kit/        the reusable parts: page helpers, timeline engine, styles, renderer, voice, audio
videos/     one folder per video, plus _template to copy
docs/       the playbook (how we work) and the design system
scripts/    font and voice-model downloads, one-command render
```

Read [`docs/playbook.md`](docs/playbook.md) before starting a video. It holds the process and the rules that came out of making the first one. [`docs/design-system.md`](docs/design-system.md) describes the look.

## Third-party pieces

- [Inter](https://github.com/rsms/inter) by Rasmus Andersson, SIL Open Font License. Downloaded by script, not committed.
- [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) text-to-speech. Model downloaded by script, not committed.
- Playwright and ffmpeg for filming and encoding.

## Licence

MIT. See [`LICENSE`](LICENSE). The font and the voice model are downloaded separately and keep their own licences.
