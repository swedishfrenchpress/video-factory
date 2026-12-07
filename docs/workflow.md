# Workflow

Each stage ends at a checkpoint where the director says yes before the next, more expensive stage starts.

| Stage | Output | Checkpoint | Cost of a redo |
| --- | --- | --- | --- |
| 1. Discovery & brief | `brief.md` answered | Topic, length, optional visual elements / preset | none |
| 2. Sources *(optional)* | `sources.py` filled, each one read | Anything doubtful flagged (fact-check / sourced videos) | minutes |
| 3. Script | `script.py` beats, drafted in the reply first | Approve the lines word for word | minutes |
| 4. Voice | `voice/vo.wav`, `voice/timing.json` | Check phonemes for names | a few minutes |
| 5. Contact sheet | `build/contact-sheet.jpg` | Approve layout, media placement, and order | seconds |
| 6. Review copy | `<slug>-review.mp4`, 640x360 | Approve the whole cut and listen to audio | about a minute |
| 7. Final | `<slug>.mp4`, 1920x1080 | Pull stills from the file and check | tens of minutes |
| 8. Ship | `README.md` (plus `SOURCES.md` if sourced), push | | |

## 1. Soft discovery & brief

`scripts/new_video.sh <slug>` copies `videos/_template`, including `brief.md`.

Before writing a script or building scenes, run the **1-step soft discovery** defined in `.agents/rules/default-style-and-discovery.md`:
- Confirm the topic, angle, audience, and rough target length.
- Offer the quick opt-in checklist for v1: existing illustrations/images, newly generated illustrations in our fine black ink house style, video clips/links, embedded links/cards/screenshots, an optional single accent color, or the Sourced / Fact-Check preset.
- If the director skips the checklist or says "just go", start straight in the pure black-and-white default (typography and minimal diagrams).
- If the director opts into media that `kit/` does not yet support (for example, frame-synced video clips or web embeds), add the minimal clean primitive to `kit/` for that video.

## 2. Sources (optional)

Use this stage when the video relies on external citations or enables the Sourced / Fact-Check preset. Read `docs/sourcing.md`, verify primary sources directly, and record them in `sources.py` before writing the lines that rely on them. Delete `sources.py` if the video does not use sources.

## 3. Script

- One beat per idea, with ids that stay stable (`"open"`, `"a"`, `"b"`). Scenes cue off beat ids and spoken words.
- Narration runs at about 2.8 words per second. Thirty new words add about eleven seconds.
- Draft new or changed lines in the reply, both written and spoken forms. Write the spoken form for the voice (`docs/voice.md`).
- Keep sentences short. Never use em dashes or "it's not X, it's Y" constructions.

## 4. Voice

`python3 kit/tts.py videos/<slug>`. Re-recording redoes every beat, so word timings can shift across the whole video. After any re-record, rebuild and check a new contact sheet.

## 5. Contact sheet

`scripts/preview.sh videos/<slug>` builds the page and takes one still per scene, just before each scene leaves, so every cued element is visible. Missing rows on the sheet mean a cue lands too late in its beat. Pass extra timestamps after the folder to capture full-size stills of specific moments.

## 6. Review copy

`scripts/review.sh videos/<slug>`. Share it with the timestamps of what changed. This is where the director hears the voice; the agent cannot hear audio.

## 7. Final

`scripts/make_video.sh videos/<slug>`. Pull four or five frames from the finished file with ffmpeg and inspect them, especially any dense scenes or end credits for clipped text.

To change one part of a finished video, re-render only the affected frame range and join the parts again (`-c copy`). New audio alone: `-map 0:v -map 1:a -c:v copy`.

## 8. Ship

- Write a short `README.md` in `videos/<slug>/` noting length, premise, and any known limits.
- If using the Sourced / Fact-Check preset: run `python3 kit/sources_md.py videos/<slug> "Title" "<date>"`, add exact excerpts and a "what is reported and what is not" section, and write `sources-explained.md`.
- Commit without the director's name. Keep large rendered `.mp4` files out of git unless the director asks to commit them.
