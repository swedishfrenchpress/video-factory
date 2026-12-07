# Working in this repo

This is a general-purpose factory for minimal videos (essays, product stories, briefings, and explainers), with an optional Sourced / Fact-Check preset. A person directs; the agent drafts, builds, and renders.

Read `.agents/rules/default-style-and-discovery.md` and `docs/workflow.md` before starting a new video. `examples/p-bqp-p256` is the worked reference example showing the optional Sourced / Fact-Check preset with a single accent color.

## Always-on rules

### Never

- Put the director's name anywhere: files, license, README, commit messages, or author fields. Keep authorship generic.
- Run a full-size 1080p render before the director has approved a contact sheet and a low-res review copy.
- Use em dashes, or "it's not X, it's Y" constructions, in narration, on screen, in docs, or in replies.
- Draw divider lines, rails, boxes, gradients, or shadows. Clutter and hairlines read as AI slop.

### Always

- Start every new video in the default pure black-and-white minimal style (`docs/design-system.md`) and run the 1-step soft discovery checklist (`.agents/rules/default-style-and-discovery.md`) before designing scenes.
- Draft new or changed narration lines in the reply so they can be approved word for word before recording TTS.
- Show progress visually: contact sheet first, then low-res review copy, then final 1080p render.
- When a change lands, report what changed, what it cost in length, and what still needs checking by ear (agents cannot hear audio).
- Keep the environment's motion and design skills (`animate`, `choreograph`, `apple-design`, `emil-design-eng`, `remove-animations`, `animation-performance`) in play when crafting custom transitions or layouts, staying inside the calm motion grammar.

## Optional preset: Sourced / Fact-Check mode

Activate only when requested during discovery (or when the video is a sourced fact-check explainer). Full rules live in `docs/sourcing.md` and `docs/playbook.md`:

- Open with the AI disclaimer (`kit/scenes.py: disclaimer()`) as beat 0.
- Back every claim with a primary source in `sources.py`; show the source footer and end-credit `source_sheets()`.
- Give each claim a clear thread and status (`Unproven`, `Not shown`, `Reported, not shown`, `Confirmed`).
- Label speculation with its owner; report what authorities advised instead of giving recommendations; keep real-person photos, logos, and side topics out.

## How to work with the director

- Ask before building when a wrong guess costs a re-record. Use short multiple-choice questions and low-res stills ("grill me with thumbnails").
- Send drafts early; redirecting before a render costs almost nothing.

## Commands

```sh
scripts/new_video.sh <slug>                                     # copy videos/_template
python3 kit/tts.py videos/<slug>                                # record narration, a few minutes
scripts/preview.sh videos/<slug> [t ...]                        # build page + contact sheet in build/contact-sheet.jpg
scripts/review.sh videos/<slug>                                 # 640x360 15 fps review copy with sound, about a minute
scripts/make_video.sh videos/<slug>                             # final 1080p30 render, after approval
python3 kit/sources_md.py videos/<slug> "Title" "5 Dec 2026"    # optional: SOURCES.md from sources.py (fact-check preset)
```

Models live in `models/` (`scripts/fetch_voice_model.sh`), and the font lives in `kit/fonts/` (`scripts/fetch_fonts.sh`). Neither is committed.

## Docs map

- `.agents/rules/default-style-and-discovery.md` (default monochrome style, house illustration style, 1-step soft discovery)
- `docs/workflow.md` (stages, checkpoints, and order of work)
- `docs/design-system.md` (monochrome palette, type scale, 12-column grid, motion, scene patterns)
- `docs/playbook.md` (writing, look, rendering notes, and optional fact-check preset rules)
- `docs/voice.md` (Kokoro TTS, spoken forms, phoneme fixes, word timing, audio mix)
- `docs/sourcing.md` (optional Sourced / Fact-Check preset rules)
- `docs/lessons.md` (lessons learned from building the first video)
