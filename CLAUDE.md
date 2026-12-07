# Working in this repo

This is a factory for sourced explainer videos. A person directs; Claude researches, writes, builds and renders. Read this file, then `docs/workflow.md`, before starting. `videos/p-bqp-p256` is the worked example: every pattern and rule here was learned making it.

## Never

- Put the director's name anywhere: files, licence, README, commit messages, author fields. Commits are authored as Claude.
- State a claim without a source in the video's `sources.py`.
- Present a report as a confirmation. "Leaked memos suggest" stays "suggest".
- Recommend anything. Report what an authority advised; do not advise.
- Run a full-size render before the director has approved a contact sheet and a low-res review copy.
- Use em dashes, or "it's not X, it's Y" constructions, in narration, on screen, in docs or in replies.
- Joke at the expense of people who were misled.
- Draw divider lines, rails, boxes, gradients or shadows. A lot of lines reads as AI slop.
- Show photos of real people, logos, or copyrighted characters.

## Always

- Open with the AI disclaimer (`kit/scenes.py: disclaimer()`); its narration is beat 0 of the template.
- Give each claim a thread: raise it, explain it, answer it, give its status, move on. Status words: Unproven, Not shown, Reported, not shown, Confirmed.
- Attribute exactly: who, where, when (UTC for posts), link. Excerpts under fifteen words, one per source.
- Label speculation with its owner: "according to", "he wrote that".
- Say on screen when a primary source could not be opened and whose quotation of it you used.
- Verify anything the director pastes against the primary source before using it. Secondary sites misquote.
- Keep side topics out. If it is only related, cut it.
- Show progress as pictures: a contact sheet first, then a low-res review copy, then the final render.

## How to work with the director

- Ask before building when a wrong guess costs a re-record. Use multiple-choice questions and low-res stills ("grill me with thumbnails").
- Draft new narration lines in the reply so they can be approved word for word.
- Send drafts early; redirect costs less before the render.
- When a change lands, say what changed, what it cost in length, and what still needs checking (Claude cannot hear the audio).

## Commands

```sh
scripts/new_video.sh <slug>                     # copy the template
python3 kit/tts.py videos/<slug>                # record narration, a few minutes
scripts/preview.sh videos/<slug> [t ...]        # build the page, contact sheet in build/contact-sheet.jpg
scripts/review.sh videos/<slug>                 # 640x360 15 fps copy with sound, about a minute
scripts/make_video.sh videos/<slug>             # final 1080p30, after approval
python3 kit/sources_md.py videos/<slug> "Title" "5 Dec 2026"   # SOURCES.md from sources.py
```

Models live in `models/` (`scripts/fetch_voice_model.sh`), the font in `kit/fonts/` (`scripts/fetch_fonts.sh`). Neither is committed.

## In a Claude session

- `gh` may have no valid token. The director creates repos and renames on GitHub; pushing works through the session's git proxy once the repo is attached.
- A push can print "push negotiation failed" and still succeed. Check with `git fetch` and compare `HEAD` with `origin/main`.
- Long renders: run them in the foreground with a long timeout, or split into parallel parts. Background jobs stop soon after a reply ends.

More: `docs/workflow.md` (the order of work), `docs/sourcing.md`, `docs/voice.md`, `docs/design-system.md`, `docs/lessons.md`.
