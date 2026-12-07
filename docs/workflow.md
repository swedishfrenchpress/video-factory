# Workflow

Each stage ends at a checkpoint where the director says yes before the next, more expensive stage starts.

| Stage | Output | Checkpoint | Cost of a redo |
| --- | --- | --- | --- |
| 1. Brief | `brief.md` answered | Angle, audience, length, what to leave out | none |
| 2. Sources | `sources.py` filled, each one read | Anything doubtful flagged | minutes |
| 3. Script | `script.py` beats, drafted in the reply first | Approve the lines word for word | minutes |
| 4. Voice | `voice/vo.wav`, `voice/timing.json` | Check phonemes for names | a few minutes |
| 5. Contact sheet | `build/contact-sheet.jpg` | Approve layout and order | seconds |
| 6. Review copy | `<slug>-review.mp4`, 640x360 | Approve the whole cut | about a minute |
| 7. Final | `<slug>.mp4`, 1920x1080 | Pull stills from the file and check | tens of minutes |
| 8. Ship | `SOURCES.md`, `sources-explained.md`, `README.md`, push | | |

## 1. Brief

`scripts/new_video.sh <slug>` copies the template, including `brief.md`. Ask its questions before writing anything. Ask in rounds of two to four multiple-choice questions, and show low-res stills when the question is about the look.

## 2. Sources

Read `docs/sourcing.md`. Add a source to `sources.py` before writing the line that relies on it.

## 3. Script

- One beat per idea, ids that will not change (`"v2"`, `"n1"`). Scenes cue off beat ids and spoken words.
- Structure: disclaimer, hook question, agenda, then claim by claim with a verdict each, then what the authorities said, then the bottom line and sources.
- The narration runs at about 2.8 words per second. Thirty new words add about eleven seconds.
- Draft new or changed lines in the reply, both the written and the spoken form. Write the spoken form for the voice (`docs/voice.md`).

## 4. Voice

`python3 kit/tts.py videos/<slug>`. Re-recording redoes every beat, so word timings can shift across the whole video. After any re-record, rebuild and look at a new contact sheet.

## 5. Contact sheet

`scripts/preview.sh videos/<slug>` builds the page and takes one still per scene, just before the scene leaves, so everything cued in it is visible. Missing rows on the sheet mean a cue lands too late in its beat. Add times after the folder to get full-size stills of specific moments.

## 6. Review copy

`scripts/review.sh videos/<slug>`. Send it with the timestamps of what changed. This is where the director hears the voice; Claude cannot.

## 7. Final

`scripts/make_video.sh videos/<slug>`. Then pull four or five frames from the finished file with ffmpeg and look at them, especially the end credits for cut-off citations.

To change one part of a finished video, re-render only the affected frame range and join the parts again (`-c copy`). New audio alone: `-map 0:v -map 1:a -c:v copy`.

## 8. Ship

- `python3 kit/sources_md.py videos/<slug> "Title" "<date>"`, then add by hand the exact excerpts shown and a "what is reported and what is not" section.
- `sources-explained.md`: one sentence per source on why it is in the video, grouped by section.
- The video's `README.md`: length, the thread, how accuracy was handled, known limits, how it got here.
- Add a row to the table in the root `README.md`.
- Commit without the director's name. If the cut may still change, commit the review copy and say in the README which version the full-size file is.
