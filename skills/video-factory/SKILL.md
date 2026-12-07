---
name: video-factory
description: >-
  Create minimal, typography-led videos (essays, product stories, briefings, and
  explainers) rendered deterministically via HTML/SVG, Kokoro TTS, and headless
  Chrome. Starts from a pure black-and-white default with a 1-step soft discovery
  checklist for optional illustrations, generated fine-ink art, video clips,
  embeds, accent color, or a Sourced / Fact-Check preset. Use when asked to
  create, script, design, edit, or render a minimal video or explainer.
---

# Video Factory

Build minimal, typography-led videos rendered from a single deterministic 1920x1080 HTML page filmed with headless Chrome, with Kokoro narration cuing every visual reveal to a spoken word.

## 1. Bootstrap or update the workspace

1. Check if the current working directory is already a checkout of `video-factory` (look for `kit/page.py` and `scripts/new_video.sh`).
2. If not, clone the repository (or pull updates if an existing checkout is present):
   ```sh
   git clone https://github.com/swedishfrenchpress/video-factory.git video-factory
   # or inside an existing checkout:
   git pull --ff-only
   ```
3. Before the first render on a machine, verify prerequisites (Python 3, Chrome/Chromium, and `ffmpeg`) and run one-time setup if `kit/fonts/Inter.ttf` or `models/` are missing:
   ```sh
   pip install -r requirements.txt
   scripts/fetch_fonts.sh
   scripts/fetch_voice_model.sh
   ```

## 2. Run 1-step soft discovery at kickoff

Before writing a script or designing scenes for a new video, run one light, low-friction discovery step:

1. Confirm the **topic, angle, audience, and rough target length** (skip anything the user already supplied).
2. Offer one quick opt-in checklist of extra visual elements and presets for v1:
   - **Existing illustrations or images** to drop in
   - **New illustrations generated in our house style** (fine black ink editorial line art)
   - **Video clips or video links** to include
   - **Embedded links, cards, or screenshots**
   - **A single accent color** (default is pure black, white, and grays)
   - **Sourced / Fact-Check preset** (opening AI disclaimer, claim/verdict cards, source footers, end-credit source sheets, `SOURCES.md`)

If the user skips the checklist or says "just go", proceed immediately with the pure black-and-white default (typography and minimal vector diagrams) for v1.

## 3. Default visual style and house illustration style

Read `docs/design-system.md` in the checkout for exact tokens and scene patterns:

- **Palette (monochrome default):** Light scenes use `#F5F5F7` canvas, `#1D1D1F` ink, `#6E6E73` labels. Dark contrast scenes use `#111111` canvas, `#F5F5F7` ink, `#8E8E93` labels. Pass `accent="#HEX"` to `write_page()` only if the user opted into an accent color.
- **Typography and grid:** Inter on a 1920x1080 12-column grid (`X(i)`, `Wc(n)`), flush left, tabular figures on digit runs (`tn()`), generous whitespace.
- **Restraint:** Zero divider lines, rails, boxes, gradients, or shadows. Calm motion (`cubic-bezier(0.16, 1, 0.3, 1)`), no bouncy or spinning entrances.
- **House style for newly generated illustrations:** Fine black ink editorial line art on a clean `#F5F5F7` or white background (or inverted light ink on `#111111` for dark scenes). Minimal architectural or New Yorker editorial diagram sensibility, crisp uniform line weights, high negative space. Avoid heavy cross-hatching, textures, gradients, drop shadows, borders, or unrequested color.
- **Lean media primitives:** Today `kit/` handles HTML typography and inline SVG diagrams. When a video requests images, generated art, video clips, or embeds during discovery, add the smallest clean primitive needed to `kit/` for that video.

## 4. Always-on rules and approval gates

### Never

- Put the director's personal name anywhere: files, license, README, commit messages, or author fields. Keep authorship generic.
- Run a full-size 1080p render before the director has approved a contact sheet and a low-res review copy.
- Use em dashes, or "it's not X, it's Y" constructions, in narration, on screen, in docs, or in replies.
- Draw divider lines, rails, boxes, gradients, or shadows.

### Always

- Draft new or changed narration lines in the reply (both written and spoken forms; see `docs/voice.md`) for word-for-word approval before recording TTS.
- Show visual progress at every gate: contact sheet (`build/contact-sheet.jpg`), then low-res 640x360 review copy, then final 1080p30 render.
- Report what changed, what it cost in runtime, and what still needs checking by ear (agents cannot hear audio).
- If motion or design skills are available in the environment (`animate`, `choreograph`, `apple-design`, `emil-design-eng`, `remove-animations`, `animation-performance`), use them while staying within the calm motion grammar.

## 5. Optional preset: Sourced / Fact-Check mode

Activate only when requested during discovery or when making a sourced fact-check explainer. Read `docs/sourcing.md`, `docs/playbook.md`, and `examples/p-bqp-p256/` first:

- Open with `disclaimer()` from `kit/scenes.py` as beat `0`.
- Verify primary sources directly and register them in `sources.py`; show the source footer and end-credit `source_sheets()`.
- Close each claim with `verdict()` and a clear status (`Unproven`, `Not shown`, `Reported, not shown`, `Confirmed`).
- Label speculation with its owner, report what authorities advised instead of giving recommendations, and keep real-person photos, logos, and side topics out.

## 6. Commands

Run all commands from the `video-factory` repo root:

```sh
scripts/new_video.sh <slug>                                     # copy videos/_template
python3 kit/tts.py videos/<slug>                                # record narration and word timings
scripts/preview.sh videos/<slug> [t ...]                        # build page + contact sheet (build/contact-sheet.jpg)
scripts/review.sh videos/<slug>                                 # 640x360 15 fps review copy with audio
scripts/make_video.sh videos/<slug>                             # final 1080p30 render, after approval
python3 kit/sources_md.py videos/<slug> "Title" "5 Dec 2026"    # optional: SOURCES.md (fact-check preset)
```

Read `docs/workflow.md`, `docs/voice.md`, and `docs/lessons.md` inside the repo for full stage details and known pitfalls.
