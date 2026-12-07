# Video factory

A kit, a rule set, and a template for making minimal, typography-led videos (essays, product stories, briefings, and explainers) with an AI agent, plus an optional Sourced / Fact-Check preset.

Each video is a deterministic web page filmed with headless Chrome. Narration is synthetic, and every visual reveal cues directly to a spoken word. Every new video starts from a pure black-and-white minimal default, with a short 1-step discovery at kickoff so the director chooses any extra design elements (illustrations, generated fine-ink art, video clips, embeds, an accent color, or fact-check citations).

## Reference example

| Video | Length | Preset | Folder |
| --- | --- | --- | --- |
| P = BQP and P-256 | 5:12 (v4 source + preview) | Sourced / Fact-Check + red accent | [`examples/p-bqp-p256`](examples/p-bqp-p256) |

## How a video is built

```
videos/<name>/script.py          the narration, one entry per beat
        |
kit/tts.py                       speaks each beat (Kokoro), estimates when each word starts
        |
videos/<name>/voice/timing.json
        |
videos/<name>/build.py           lays out the scenes on a 12-column grid, using kit/page.py
        |
videos/<name>/build/index.html   the whole video as one page with seek(t) (kit/engine.js, kit/style.css)
        |
kit/render.py                    Chrome screenshots the page 30 times a second, piped to ffmpeg
        |
kit/audio.py                     voice plus a quiet synthesized pad, normalized to -14 LUFS
        |
videos/<name>/<name>.mp4
```

Three core ideas carry the pipeline:

- **The picture follows the voice.** An element's cue looks like `ba:detail`: appear when the word *detail* is spoken in beat `a`. Re-recording the narration moves the visuals with it.
- **The page is deterministic.** `seek(t)` sets every element for time `t` and returns a signature. The renderer only takes a new screenshot when the signature changes, so held frames cost nothing.
- **Minimal by default, opt-in by discovery.** Pure black, white, and grays with Inter typography and generous whitespace out of the box; illustrations, video clips, embeds, color, and fact-check scaffolding are opted in per video.

## Start a new video

```sh
pip install -r requirements.txt
scripts/fetch_fonts.sh                     # Inter, about 2 MB, into kit/fonts/
scripts/fetch_voice_model.sh               # Kokoro model and voices, about 340 MB, into models/

scripts/new_video.sh my-video              # copies videos/_template, including brief.md
# run 1-step soft discovery (brief.md), then fill in script.py and build.py

python3 kit/tts.py videos/my-video         # record the narration, a few minutes
scripts/preview.sh videos/my-video         # contact sheet, one still per scene: build/contact-sheet.jpg
scripts/review.sh videos/my-video          # 640x360 review copy with sound, about a minute
scripts/make_video.sh videos/my-video      # final 1080p render, after approval
```

You need Python 3, Google Chrome or Chromium, and ffmpeg. If Chrome is not on your path, set `CHROME=/path/to/chrome`.

Working with an AI agent: open this repo in your agent session and describe what the next video is about. [`AGENTS.md`](AGENTS.md), [`.agents/rules/default-style-and-discovery.md`](.agents/rules/default-style-and-discovery.md), and [`CLAUDE.md`](CLAUDE.md) give any agent the default style, soft discovery kickoff, checkpoints, and commands.

## Share or install as an agent skill

This repo ships a cross-agent skill at [`skills/video-factory/SKILL.md`](skills/video-factory/SKILL.md).

Install with the Skills CLI (Claude Code, Codex, Cursor, Antigravity, and compatible agents):

```sh
npx skills add swedishfrenchpress/video-factory
```

Update to the latest version whenever this repo changes:

```sh
npx skills update
```

Or install and update directly with Git:

```sh
git clone https://github.com/swedishfrenchpress/video-factory.git ~/.agents/skills/video-factory
git -C ~/.agents/skills/video-factory pull --ff-only
```

## What is in here

```
AGENTS.md         agent-agnostic rules, checkpoints, and commands
CLAUDE.md         pointer to AGENTS.md plus Claude session notes
.agents/rules/    always-on default style and 1-step soft discovery rule
skills/           shareable Agent Skill package (skills/video-factory/SKILL.md)
kit/              page helpers, scene patterns, timeline engine, styles, renderer, voice, audio
videos/           one folder per video, plus _template (brief, script, build, optional sources)
examples/         worked reference examples (p-bqp-p256)
docs/             workflow, design system, playbook, voice, sourcing preset, lessons
scripts/          new video, contact sheet, review copy, final render, font and model downloads
```

Start with [`docs/workflow.md`](docs/workflow.md) for the stages and approval gates, and [`docs/design-system.md`](docs/design-system.md) for the monochrome default and house illustration style.

## Third-party pieces

- [Inter](https://github.com/rsms/inter) by Rasmus Andersson, SIL Open Font License. Downloaded by script, not committed.
- [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) text-to-speech. Model downloaded by script, not committed.
- Playwright and ffmpeg for filming and encoding.

## Licence

MIT. See [`LICENSE`](LICENSE). The font and the voice model are downloaded separately and keep their own licences.
