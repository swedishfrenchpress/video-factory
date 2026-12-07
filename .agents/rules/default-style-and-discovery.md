---
trigger: always_on
description: Default minimal black-and-white visual style, house illustration style, and 1-step soft discovery kickoff for new videos.
---

# Default Style and Soft Discovery

## 1. Always start from the monochrome default

Every new video begins from the default look defined in `docs/design-system.md`:

- **Palette:** Pure black, white, and grays only (`#F5F5F7` canvas with `#1D1D1F` ink and `#6E6E73` labels on light scenes; `#111111` canvas with `#F5F5F7` ink and `#8E8E93` labels on dark contrast scenes). No accent color by default.
- **Typography and layout:** Inter on a 1920x1080 12-column grid, generous whitespace, flush-left alignment, tabular figures on digit runs.
- **Restraint:** Zero divider lines, rails, boxes, gradients, or shadows. Calm, deliberate motion (`cubic-bezier(0.16, 1, 0.3, 1)`).
- **Clean chrome:** No mandatory AI disclaimer, source footer, or study-guide label unless the user opts into the Sourced / Fact-Check preset.

## 2. Run a 1-step soft discovery at kickoff

The user owns what extra design elements belong in a video. Before writing a script or designing scenes for a new video, launch into one brief, low-friction discovery step:

1. Confirm the **topic, angle, and rough target length** (skip whatever the user already gave).
2. Offer one quick checklist of optional visual elements and presets to include in v1:
   - **Existing illustrations or images** you want to drop in
   - **New illustrations generated in our house style** (fine black ink editorial line art)
   - **Video clips or video links** to include
   - **Embedded links, cards, or screenshots**
   - **A single accent color** (default: pure black and white)
   - **Sourced / Fact-Check preset** (opening AI disclaimer, claim/verdict cards, source footers, end-credit source sheets, `SOURCES.md`)

Keep this light and optional. If the user skips the checklist or says "just go", proceed immediately with the pure black-and-white default (typography and minimal vector diagrams) for v1.

## 3. House style for newly generated illustrations

Whenever the user opts into generating new illustrations in our style, generate them to sit natively on the minimal monochrome canvas:

- **Medium:** Fine black ink editorial line art on a clean `#F5F5F7` off-white (or pure white) background, or inverted light ink on `#111111` for dark scenes.
- **Aesthetic:** Minimal architectural or New Yorker editorial diagram sensibility, crisp uniform line weights, high negative space, clean silhouette.
- **Avoid:** Heavy cross-hatching, noisy textures, gradients, drop shadows, frames/borders, watermarks, or color (unless the user opted into a single accent color).

## 4. Add media primitives only when needed

Keep `kit/` lean. Today `kit/` handles HTML typography and inline SVG diagrams. When a video requests images, generated illustrations, video clips, or web embeds during discovery, add the smallest clean primitive needed to `kit/` for that video rather than building speculative pipelines upfront.
