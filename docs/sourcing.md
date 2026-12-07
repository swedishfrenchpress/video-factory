# Sourcing (optional Fact-Check preset)

Use these rules when the director opts into the **Sourced / Fact-Check preset** during discovery (or whenever a video makes factual claims that need on-screen citations). See `examples/p-bqp-p256` for a complete worked example.

## What counts

- **Primary first.** The post itself, the agency's own release, the paper, the standard. News and blogs are for what they report, credited to them.
- **Read it.** Fetch the page and confirm the wording before it goes on screen. A source known only from memory or a search snippet is not a source yet.
- **Verify what gets pasted in.** In the first video a quote pasted from a conspiracy-theory site turned out to be from Bruce Schneier's 2007 Wired essay; the video cites Wired. A "Confirmed" in a pasted summary turned into "leaked memos suggest" once the reporting was read.
- **When the primary will not open**, use a named secondary that quotes it, and say so on screen and in `SOURCES.md` ("wording as quoted by B. Schneier").

## Recording a source

`sources.py` holds `key: (short label, full citation, URL without https://)`. `ORDER` is the credits order. The footer of each scene names the sources behind what is being said at that moment, and `chrome(HEAD, FOOT, right_label="AI-generated study guide")` enables the study-guide header label.

For posts on X, take the time from the post ID: milliseconds since 1970 = `(id >> 22) + 1288834974657`. Give times in UTC.

## Putting a claim on screen

- Show who, where, when and the link, plus an excerpt under fifteen words. One excerpt per source.
- Give the status: Unverified, Unproven, Not shown, Reported, not shown, Confirmed.
- Credit unnamed sources as unnamed: "credited only to unnamed sources", "a source he calls reliable".
- Say when a detail is unknown: "The edit is undated." "He does not know the details."
- If two things share a name, say they are unrelated (Dual EC's points P and Q have nothing to do with the P in P = BQP).
- Inferences are labelled as inferences, with who drew them: "The list does not name it."

## What stays out

- Unverified side remarks, even from a good source ("OpenAI is telling its researchers to stop doing cryptography" was left out).
- A source's opinion on a different question.
- Recommendations, including ones implied by the order of scenes.
- Anything only loosely related to the subject (the Bitcoin section was cut from the first video for this reason).
- Photos or likenesses of real people, logos, and copyrighted characters.

## After the video

`SOURCES.md` lists every source, the exact excerpts shown, and a short "what is reported and what is not" section for each contested point. `sources-explained.md` gives one sentence per source on why it is there.
