# Lessons

What went wrong or got redirected while making the first video (`examples/p-bqp-p256`), so every next video starts ahead.

## Direction and look

- **Generic explainer style was rejected.** The first cut looked like a Vox explainer. A Mondo 2000 and David Carson direction was tried next and judged too chaotic. A plain International Typographic Style, minimal and Apple-like, was kept. That became the pure black-and-white default here.
- **Lines read as AI slop.** Hairlines, dividers, boxes, gradients, and rails were all removed. Spacing and the column-2 axis carry the structure.
- **"Thumbnails" meant scene previews.** Low-res stills of the scenes, used to ask questions before building. The contact sheet does this now.
- **Claim by claim beats a scorecard.** For fact-check explainers, one claim at a time, each ending on a dark verdict card, was easier to follow than a running tally.

## Content (Sourced / Fact-Check preset)

- **No recommendations.** An ending that told viewers to move to post-quantum cryptography was cut; the video reports what the NSA advised and stops.
- **Stay on the subject.** A Bitcoin section was removed as only related.
- **Reported is not shown.** When a respected cryptographer relayed an unnamed source saying P-256 was broken, the verdict became "Reported, not shown" and the "no one has backed it up" wording was changed.
- **Check the timeline.** Schneier's post predated the claim it seemed to echo by a day. Dates change the story.

## Build and render

- **Stills taken during fades look blank.** Scenes start 0.12 seconds before their beat and fade out in 0.22 seconds; the contact sheet samples 0.3 seconds before each scene ends.
- **A row cued near the end of a beat barely shows.** Cue rows to early words. The contact sheet shows the problem as a missing row.
- **Tabular figures widen hyphens in Inter.** `tn()` applies them to digit runs only.
- **An SVG transform on an animated circle moved it sideways.** Do not combine `transform` with animated `cx`, `cy`, or `r`.
- **Hanging quote marks crossed the left column.** Quotes are set flush.
- **Long citations were cut off in the credits.** Check the last sheets in the finished file.
- **Loudness drops after AAC.** The mux adds 0.9 dB through a limiter.

## Process

- **Re-recording moves everything.** After a voice change, rebuild and look at a new contact sheet before rendering.
- **Additions cost more time than expected.** The NSA and Schneier lines were estimated at 20 to 25 seconds and added 38. Estimate at 2.8 words per second plus pauses.
- **Names leak.** The director's name went into the licence and README once and had to be removed with a history rewrite. Authors stay generic.
