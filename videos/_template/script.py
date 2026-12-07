"""Narration. One entry per beat: (id, text as written, text as spoken).

Keep ids stable once scenes refer to them. Spell tricky terms for the voice in the third field:
"P two fifty-six", "Nist", "two thousand twenty-six". Write "AI", not "A I" (read as "uh eye").
See docs/voice.md. Narration runs at about 2.8 words per second.

If using the optional Sourced / Fact-Check preset, add beat "0" for the opening AI disclaimer
(see examples/p-bqp-p256/script.py).
"""
BEATS = [
    ("open", "State the central question or idea cleanly.", "State the central question or idea cleanly."),
    ("a", "Lay out the first key point with concrete detail.", "Lay out the first key point with concrete detail."),
    ("b", "Contrast two perspectives, options, or moments side by side.", "Contrast two perspectives, options, or moments side by side."),
    ("close", "Bring it together with one clear takeaway.", "Bring it together with one clear takeaway."),
]

VOICE, SPEED = "am_michael", 1.10
FIX = {}                 # phoneme replacements, e.g. {"wrong phonemes": "right phonemes"}

MUSIC_SECTIONS = ["open", "close"]   # beat ids where the pad changes chord
MUSIC_CHORDS = ["Dm", "Bb", "Dm"]
