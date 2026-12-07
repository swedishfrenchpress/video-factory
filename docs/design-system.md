# Design system

A minimal, black-and-white take on the International Typographic Style. The default values live in `kit/style.css` and `kit/engine.js`.

## Colour (monochrome default)

| Role | Light scene | Dark scene |
| --- | --- | --- |
| Canvas | `#F5F5F7` | `#111111` |
| Text and primary marks | `#1D1D1F` | `#F5F5F7` |
| Labels and secondary text | `#6E6E73` | `#8E8E93` |
| Accent (`--accent`) | Matches text by default | Matches text by default |

Every new video starts in pure black, white, and grays. Nine tenths of every frame is canvas and text, with dark scenes reserved for structural shifts (openings, big questions, key statements, closing summaries).

**Opt-in accent color:** If the director asks for a single accent color during discovery, pass `accent="#HEX"` to `write_page()` in `build.py` (for example, `examples/p-bqp-p256` uses `#D9381E`). Use an opted-in accent sparingly for one highlight per scene.

## Type

Inter, with optical sizing on.

| Class | Size | Use |
| --- | --- | --- |
| `mega` | 380 px, light | one figure or one short statement |
| `h1` | 148 px, light | openings, questions, and statements on dark scenes |
| `h2` | 104 px, light | scene headlines, dates, big values |
| `h3` | 72 px, light | sub-headlines |
| `quote` | 56 px | exact excerpts or pull quotes |
| `lead` | 48 px | key statements |
| `body` | 36 px | row values |
| `cap`, `small` | 26 px | captions and table text |
| `meta` | 20 px, medium, uppercase, tracked +0.08em | labels |
| `micro` | 20 px | links and fine print |

Display sizes are tracked tight (about -0.04em). Everything is flush left. Digit runs use tabular figures via `tn()`.

## Grid

1920x1080, 120 px side margins, 12 columns at a 142 px pitch with 24 px gutters. `X(i)` gives the left edge of column `i` and `Wc(n)` the width of `n` columns.

- Labels sit in columns 0 and 1.
- Content starts on the column 2 axis.
- Two-column comparisons use columns 2 to 6 and 7 to 11.
- The header sits at y 62 and the optional footer at y 1000.
- Dark statement scenes set their type from column 0.

There are no divider lines, rails, boxes, gradients, or shadows. Spacing and the column-2 axis carry the structure.

## Diagrams

Thin 1.5 px strokes, small solid dots, labels placed directly on the thing they name. No legends, no axes unless the axis is the data, no decorative chrome.

## House illustration style (when opted in)

When the director asks to generate new illustrations in our style during discovery, keep them native to the monochrome canvas:

- **Medium:** Fine black ink editorial line art on a clean `#F5F5F7` off-white (or pure white) background, or inverted light ink on `#111111` for dark scenes.
- **Feel:** Minimal architectural or New Yorker editorial diagram sensibility, clean uniform line weights, generous negative space.
- **Avoid:** Heavy shading, noisy cross-hatching, textures, gradients, drop shadows, borders/frames, or color (unless an accent color was opted into).

## Motion

| Effect | What it does | Duration |
| --- | --- | --- |
| `up` | fades in while rising 10 px | 0.85 s |
| `mask` | a line of type rises out of its own mask | 1.0 s |
| `fade` | opacity only | 0.5 s |
| `draw` | a stroke draws along its length | 1.4 s |
| `pop` | a dot scales from half size | 0.7 s |

All use `cubic-bezier(0.16, 1, 0.3, 1)`. Exits are a 0.22 second fade. Nothing flies in, bounces, or spins. A reveal starts 0.1 seconds before its spoken word.

## Scene patterns

`kit/scenes.py` holds reusable scene patterns.

### General-purpose patterns

| Pattern | Use |
| --- | --- |
| `title_card(bid, parts, meta, theme)` | opening or chapter card |
| `question(bid, parts)` | dark card with one large question |
| `statement(bid, label, parts, note, theme)` | high-contrast statement card |
| `pair(bid, label, left, right)` | two statements or ideas side by side |
| `timeline(y, start, end, points)` | dated line with dots, placed inside a scene |
| `summary(bid, label, rows, close)` | closing summary card |
| `row(y, key, value, cue)` (in `kit/page.py`) | labelled record row for light scenes |

### Optional Sourced / Fact-Check preset patterns

| Pattern | Use |
| --- | --- |
| `disclaimer()` | opening AI disclaimer card, cued to beat 0 |
| `verdict(bid, label, claim, status, cue, note)` | dark card closing one claim |
| `bottom_line(bid, rows, close)` | fact-check closing summary |
| `source_sheets(SRC, ORDER, sheets)` (in `kit/page.py`) | end-credit source sheets |

## What was tried and rejected

A Vox-style explainer look, and a Mondo 2000 and David Carson collage. Both are described in `docs/lessons.md`.
