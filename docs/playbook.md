# Playbook

Core writing, visual, and rendering rules for the video factory, plus the optional Sourced / Fact-Check preset extracted from the first video (`examples/p-bqp-p256`).

The order of work and checkpoints live in [`workflow.md`](workflow.md). The default monochrome style and soft discovery kickoff live in [`.agents/rules/default-style-and-discovery.md`](../.agents/rules/default-style-and-discovery.md).

## Always-on rules for writing

- No em dashes.
- No "it's not X, it's Y" constructions.
- Short sentences. Cut anything a viewer would not miss.
- Draft narration lines in the reply so they can be approved word for word before recording TTS.

## Always-on rules for the look

- Start every video from the pure black-and-white default in [`design-system.md`](design-system.md).
- No divider lines, rails, boxes, gradients, or shadows. Spacing and the column-2 axis carry the structure.
- Use dark screens where the structure shifts: openings, major questions, key statements, and closing summaries.
- Let the director decide in soft discovery whether to add existing images, generated house-style illustrations (fine black ink line art), video clips/links, embeds, or a single accent color.
- Keep motion calm and purposeful (`cubic-bezier(0.16, 1, 0.3, 1)`). Avoid decorative clutter or bouncy transitions.

## Rendering notes

- 1920x1080 at 30 fps. JPEG screenshots at quality 92, piped to ffmpeg. Parts rendered in parallel, joined without re-encoding.
- Screenshots are full-range BT.601. The encode converts to limited-range BT.709 and tags it.
- Audio is normalized in two passes to -14 LUFS, then nudged after AAC encoding (+0.9 dB through a limiter).
- To change one section of a finished video, re-render only the frames that changed and join again.
- Review copies use the same renderer at 640x360 and 15 fps (`scripts/review.sh`).

## Optional preset: Sourced / Fact-Check mode

Enable these rules only when requested in discovery (or when producing a sourced fact-check explainer). Full details live in [`sourcing.md`](sourcing.md):

- **Open with the AI disclaimer (`disclaimer()` as beat 0).** State that the video is AI-generated, prompted to cite sources and label speculation, can still contain errors, and serves as a study guide.
- **Source every claim on screen.** The footer names the source while the claim is spoken; end-credit `source_sheets()` list every source with its link.
- **Attribute precisely.** Say who said it, where, and when (UTC for posts). Show exact excerpts under fifteen words, one per source.
- **Label speculation and status.** Use "according to" or "reporting suggests". Close each claim with a `verdict()` card and status (`Unproven`, `Not shown`, `Reported, not shown`, `Confirmed`).
- **No recommendations and no side topics.** Report what an authority advised instead of giving advice. Cut loosely related tangents.
- **Respectful tone and clean media.** Never joke at the expense of people who were misled. Keep real-person photos, logos, and copyrighted characters out.

## What went wrong on the first video

See [`lessons.md`](lessons.md), plus [`sourcing.md`](sourcing.md) and [`voice.md`](voice.md) for stage details.
