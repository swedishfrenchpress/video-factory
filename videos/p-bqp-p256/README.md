# P = BQP and P-256

An explainer about the December 2026 claims that P = BQP and that the NIST P-256 curve is broken, plus the older suspicion that P-256 carries an NSA backdoor.

- Current cut, v4 (5:12): [`p-bqp-p256-v4-review-lowres.mp4`](p-bqp-p256-v4-review-lowres.mp4), a 640x360, 15 fps review copy. The full-size render is not done yet, and more changes may follow.
- Previous cut, v3 (4:34): [`p-bqp-p256.mp4`](p-bqp-p256.mp4) (1920x1080, 30 fps). It does not include the NSA advisory list or the Schneier report.
- The script, scenes, sources and timings in this folder are v4.
- Sources: [`SOURCES.md`](SOURCES.md), with a one-sentence explanation of each in [`sources-explained.md`](sources-explained.md)

![One still per scene](preview.jpg)

The preview image shows v3.

## Read this first

The video was generated with AI. It was prompted to cite accurate sources and to label speculation. It can still contain errors, misattributions or hallucinations. Treat it as a study guide and check each source yourself.

## The thread

1. **Opening.** Two claims and one older suspicion.
2. **Claim 1, P = BQP.** Who posted it, what it would mean, OpenAI's denial. Status: unproven.
3. **Claim 2, P-256 is broken.** The second post, what P-256 is, no break shown, Chrome's 2027 date, the NSA advisory's list, Bruce Schneier's report from an unnamed source. Status: reported, not shown.
4. **Older suspicion, a backdoor.** The unexplained seeds, the Dual EC history, Anthropic's tracing of the seed. Status: unproven.
5. **Close.** What the NSA said, then the bottom line.

## How accuracy was handled

- Every factual claim on screen maps to an entry in `SOURCES.md`.
- Attributions were tightened after review. The first post is described as relaying Godel Terminal headlines credited to unnamed sources, and the gap between the two posts is given as 8 minutes 33 seconds.
- Post times come from the post IDs. For X, the time in milliseconds is `(id >> 22) + 1288834974657`.
- Quotations are short exact excerpts, one per source, shown with the author, the time and the link.
- Reported claims stay reported. The video says leaked memos suggest the NSA built the Dual EC backdoor. It does not say the NSA has confirmed it.
- The video gives no recommendation. The NSA's own advice appears only as a sourced account of what the NSA said.

## Known limits

- Word timings are estimates, so a reveal can land a fraction of a second early or late.
- Nobody listened to the narration during production. One error was found by ear later and fixed ("AI" was being read as "uh eye").
- Some sources were read from cached copies.
- The NSA advisory PDF could not be opened directly. Its wording comes from Bruce Schneier's quotation of it and matching press coverage, and the video says so on screen.
- The line that P-256 is "used in the certificates that secure websites" is an inference from Google's Chrome post about certificate authority keys.
- "Two Microsoft researchers" refers to Dan Shumow and Niels Ferguson. Their CRYPTO 2007 rump session slides are the primary source. The video cites Bruce Schneier's Wired essay about the talk instead.
- The curve drawings are sketches over the real numbers. The real curve lives over a finite field.

## How it got here

1. **Collage cut.** A paper-collage look drawn frame by frame in Python: one large diagram board, a moving camera, a yellow accent. Three versions. Not in this repo.
2. **Sourcing pass.** Every claim was re-checked, evidence cards and a disclaimer were added, and the NSA statements became the ending.
3. **Swiss cut.** Rebuilt as a web page in the International Typographic Style and filmed with headless Chrome. This became the kit.
4. **Edits.** The Dual EC history was expanded and spoken. The Bitcoin section was removed. The order became claim by claim, each with a verdict. The closing recommendation and all divider lines were removed.
5. **v4.** The NSA advisory's list and Bruce Schneier's 3 Dec 2026 post were added to claim 2, and its verdict changed from "Not shown" to "Reported, not shown". The whole narration was re-recorded.

## Rebuild it

From the repo root, after the setup in the main README:

```sh
python3 kit/tts.py videos/p-bqp-p256
scripts/make_video.sh videos/p-bqp-p256
```
