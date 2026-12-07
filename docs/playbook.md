# Playbook

The rules that came out of making the first video.

The order of work, with its checkpoints, is in [`workflow.md`](workflow.md). The short version for Claude sessions is the root [`CLAUDE.md`](../CLAUDE.md).

## Rules for content

- **Open with the disclaimer.** The video is AI-generated, it was prompted to cite sources and label speculation, it can be wrong, and it is a study guide.
- **Every claim is sourced on screen.** The footer names the source while the claim is spoken. The credits list all of them with links.
- **Attribute precisely.** Say who said it, where, and when. "He relayed headlines from his own company, credited to unnamed sources" is different from "he claimed".
- **Show the evidence.** For a post or article: a short exact excerpt, the author, the time in UTC and the link. Keep excerpts under fifteen words and use one per source.
- **Speculation is allowed when labelled.** Say "according to" or "reporting suggests". Never present a report as a confirmation.
- **Give each claim a status.** Unproven, not shown, reported but not shown, confirmed.
- **No recommendations.** Report what an authority advised. Do not advise.
- **Stay on the subject.** Side topics that are only related get cut.
- **No photos or likenesses of real people, and no logos.**

## Rules for writing

- No em dashes.
- No "it's not X, it's Y" constructions.
- No jokes at the expense of people who were misled.
- Short sentences. Cut what a viewer would not miss.

## Rules for the look

- Follow `docs/design-system.md`.
- No divider lines, rails or boxes. Spacing and the two-column axis carry the structure.
- One accent colour, used for one thing per scene.
- Dark screens only where the structure changes: a question, a verdict, the bottom line.
- Nothing decorative. Every word and mark on screen is content.

## What went wrong last time

See [`lessons.md`](lessons.md), plus [`sourcing.md`](sourcing.md) and [`voice.md`](voice.md) for the details of each stage.

## Rendering notes

- 1920x1080 at 30 fps. JPEG screenshots at quality 92, piped to ffmpeg. Parts rendered in parallel, joined without re-encoding.
- Screenshots are full-range BT.601. The encode converts to limited-range BT.709 and tags it.
- Audio is normalized in two passes to -14 LUFS, then nudged after AAC encoding.
- To change one section of a finished video, re-render only the frames that changed and join again.
- Review copies use the same renderer at 640x360 and 15 fps (`scripts/review.sh`).
