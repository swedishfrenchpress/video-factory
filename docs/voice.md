# Voice

Narration is Kokoro (kokoro-onnx), voice `am_michael` at speed 1.10, with 0.18 seconds between beats. `kit/tts.py` records each beat, trims it, joins them, and estimates word times.

## Writing the spoken form

Each beat has a written form (on screen and in the docs) and a spoken form (what the engine reads).

| Written | Spoken | Why |
| --- | --- | --- |
| AI | AI | "A I" is read as "uh eye" |
| P-256 | P two fifty-six | otherwise "P minus" or digit by digit |
| P = BQP | P equals B Q P | |
| NIST | Nist | said as a word |
| Dual EC | Dual E C | |
| 2007 | two thousand seven | years read more naturally spelled out |
| December 3 | December third | |
| Godel | Gerdel, plus a phoneme fix | |

Commas in the spoken form make pauses, and pauses help the word timing. "Then, Bruce Schneier." times better than "Then Bruce Schneier."

## Fixing a name

Print the phonemes for the spoken text (`Kokoro.tokenizer.phonemize(text, "en-us")`), find the wrong part, and add a replacement to `FIX` in `script.py`. The first video fixed Shkreli, Godel and CISA this way.

## Word timing

The engine gives no timestamps. `tts.py` finds the silences, splits the beat at its punctuation, and spreads words by syllable count. When the pauses do not match the punctuation, it spreads words over the spoken stretches only. Expect a reveal to land up to a few tenths of a second off. A reveal starts 0.1 seconds before its word.

Cue words are lower case with punctuation removed, as the spoken form has them: "fifty-six", "shkreli's", "doesn't". A cue to a missing word stops the page with an error, which is how renamed words get caught.

## Sound

A quiet synthesized pad sits under the voice, ducked while it speaks, and changes chord at the beats listed in `MUSIC_SECTIONS`. The mix is normalized in two passes to -14 LUFS; AAC encoding loses about 0.9 dB, which the mux adds back. No sound effects.

Nobody hears the audio until the review copy. Ask the director to listen to the names and to any line that changed.
