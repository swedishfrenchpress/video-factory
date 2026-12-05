# Playbook

How these videos get made, and the rules that came out of making the first one. Read it before starting a new video.

## The order of work

1. **Ask before building.** Start with questions about angle, audience, length and what to leave out. Keep asking at each fork. A wrong guess costs a re-record and a re-render.
2. **Sources first.** Add each source to `sources.py` before writing the line that relies on it. If a claim has no source, it does not go in.
3. **Script.** Write the narration as short beats. Make the thread explicit: raise one claim, explain it, answer it, give its status, then move to the next.
4. **Low-res previews.** Show stills of every scene and get a yes before any full render. `kit/render.py <video> shots <times>` makes them in seconds.
5. **Record the voice.** Read the phoneme output for names and acronyms, since nobody hears the audio until the end.
6. **Render once.** Film, mix, then pull stills from the finished file and check them.
7. **Hand over with the sources.** Every video ships with `SOURCES.md`.

## Rules for content

- **Open with the disclaimer.** The video is AI-generated, it was prompted to cite sources and label speculation, it can be wrong, and it is a study guide.
- **Every claim is sourced on screen.** The footer names the source while the claim is spoken. The credits list all of them with links.
- **Attribute precisely.** Say who said it, where, and when. "He relayed headlines from his own company, credited to unnamed sources" is different from "he claimed".
- **Show the evidence.** For a post or article: a short exact excerpt, the author, the time in UTC and the link. Keep excerpts under fifteen words and use one per source.
- **Speculation is allowed when labelled.** Say "according to" or "reporting suggests". Never present a report as a confirmation.
- **Give each claim a status.** Unproven, not shown, reported, confirmed.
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

## Things that went wrong, so they do not again

- **"A I" is read as "uh eye".** Write "AI" in the spoken text. Check phonemes for every spelled-out name.
- **Tabular figures widen hyphens in Inter.** Apply them to digit runs only. `kit/page.py` does this in `tn()`.
- **Scene changes belong in the pauses.** A scene starts 0.12 seconds before its beat, so the previous one never fades under the last word.
- **Word timings are estimates.** They come from silence detection and syllable counts. When pauses do not match punctuation, words are spread over the spoken stretches only.
- **A cue names a spoken word.** After editing the narration, make sure every word a cue names still exists. The page throws an error on load if one does not.
- **Check where a status row lands.** A row cued to the last word of a beat is on screen for a fraction of a second.
- **Long citations get cut off.** Check the credits for truncation before rendering.
- **Hanging quote marks collide with a left column.** Set quotes flush.
- **Verify what gets pasted in.** Secondary sites misquote. Check wording against the primary source before it goes on screen.

## Rendering notes

- 1920x1080 at 30 fps. JPEG screenshots at quality 92, piped to ffmpeg. Two halves in parallel, joined without re-encoding.
- Screenshots are full-range BT.601. The encode converts to limited-range BT.709 and tags it.
- Audio is normalized in two passes to -14 LUFS, then nudged after AAC encoding.
- To change one section of a finished video, re-render only the frames that changed and join again.
