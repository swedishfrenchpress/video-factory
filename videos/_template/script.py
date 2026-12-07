"""Narration. One entry per beat: (id, text as written, text as spoken).

Keep ids stable once scenes refer to them. Spell things for the voice in the third field:
"P two fifty-six", "B Q P", "Nist", "two thousand seven". Write "AI", not "A I" (read as "uh eye").
See docs/voice.md. The narration runs at about 2.8 words per second.
"""
BEATS = [
    ("0", "Before we start: this video was made with AI, prompted to cite accurate sources and flag speculation. It can still contain errors, so treat it as a study guide and check the sources yourself.",
          "Before we start: this video was made with AI, prompted to cite accurate sources and flag speculation. It can still contain errors, so treat it as a study guide, and check the sources yourself."),
    ("q", "What is the question this video answers?", "What is the question this video answers?"),
    ("a", "State the first claim plainly, then show where it comes from.", "State the first claim plainly, then show where it comes from."),
    ("r", "Then show the answer, with who said it and when.", "Then show the answer, with who said it and when."),
    ("v1", "So claim one is unproven.", "So claim one is unproven."),
    ("z", "Bottom line: claim one is unproven. The sources follow.", "Bottom line: claim one is unproven. The sources follow."),
]

VOICE, SPEED = "am_michael", 1.10
FIX = {}                 # phoneme replacements, e.g. {"wrong phonemes": "right phonemes"}

MUSIC_SECTIONS = ["q", "z"]   # beat ids where the pad changes chord
MUSIC_CHORDS = ["Dm", "Bb", "Dm"]
