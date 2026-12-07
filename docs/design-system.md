# Design system

A restrained take on the International Typographic Style. The values below live in `kit/style.css` and `kit/engine.js`.

## Colour

| Role | Light scene | Dark scene |
| --- | --- | --- |
| Canvas | `#F5F5F7` | `#111111` |
| Text | `#1D1D1F` | `#F5F5F7` |
| Labels and secondary text | `#6E6E73` | `#8E8E93` |
| Accent | `#D9381E` | `#D9381E` |

Nine tenths of every frame is canvas and text. The accent marks one thing per scene: the equals sign in a claim, an unverified status, the active date on a timeline.

## Type

Inter, with optical sizing on.

| Class | Size | Use |
| --- | --- | --- |
| `mega` | 380 px, light | one figure or one short claim |
| `h1` | 148 px, light | questions and verdicts on dark scenes |
| `h2` | 104 px, light | scene headlines, dates, big values |
| `h3` | 72 px, light | sub-headlines |
| `quote` | 56 px | exact excerpts |
| `lead` | 48 px | key statements |
| `body` | 36 px | row values |
| `cap`, `small` | 26 px | captions and table text |
| `meta` | 20 px, medium, uppercase, tracked +0.08em | labels |
| `micro` | 20 px | links and fine print |

Display sizes are tracked tight (about -0.04em). Everything is flush left. Digit runs use tabular figures.

## Grid

1920x1080, 120 px side margins, 12 columns at a 142 px pitch with 24 px gutters. `X(i)` gives the left edge of column `i` and `Wc(n)` the width of `n` columns.

- Labels sit in columns 0 and 1.
- Content starts on the column 2 axis.
- Two-column comparisons use columns 2 to 6 and 7 to 11.
- The header sits at y 62 and the source footer at y 1000.
- Dark statement scenes set their type from column 0.

There are no divider lines.

## Diagrams

Thin 1.5 px strokes, small solid dots, labels placed directly on the thing they name. No legends, no axes unless the axis is the data, no icons.

## Motion

| Effect | What it does | Duration |
| --- | --- | --- |
| `up` | fades in while rising 10 px | 0.85 s |
| `mask` | a line of type rises out of its own mask | 1.0 s |
| `fade` | opacity only | 0.5 s |
| `draw` | a stroke draws along its length | 1.4 s |
| `pop` | a dot scales from half size | 0.7 s |

All use `cubic-bezier(0.16, 1, 0.3, 1)`. Exits are a 0.22 second fade. Nothing flies in, bounces or spins. A reveal starts 0.1 seconds before its word.

## Scene patterns

`kit/scenes.py` holds the patterns that recur. The template uses each of them; `videos/p-bqp-p256/build.py` shows them in context alongside one-off scenes.

| Pattern | Use |
| --- | --- |
| `disclaimer()` | the opening card, cued to beat 0 |
| `question(bid, parts)` | a dark card with one large question |
| `verdict(bid, label, claim, status, cue, note)` | a dark card closing one claim |
| `pair(bid, label, left, right)` | two statements side by side |
| `timeline(y, start, end, points)` | a dated line with dots, placed inside a scene |
| `bottom_line(bid, rows, close)` | the closing summary |
| `row(y, key, value, cue)` (in `kit/page.py`) | the labelled record row most scenes are built from |
| `source_sheets(SRC, ORDER, sheets)` (in `kit/page.py`) | the end credits |

## What was tried and rejected

A Vox-style explainer look, and a Mondo 2000 and David Carson collage. Both are described in `lessons.md`.
