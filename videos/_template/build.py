"""Scene definitions. Run: python3 videos/<name>/build.py  (after kit/tts.py has written voice/timing.json)

Cues: "bq" is the start of beat q. "bq:question" is when the word "question" is spoken in beat q.
"bq:question+0.3" adds seconds. "ba:the#2" is the second "the" in beat a. "cr" is the start of the source sheets.
Ready-made patterns live in kit/scenes.py. videos/p-bqp-p256/build.py shows every pattern in use.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..")); sys.path.insert(0, HERE)
from kit.page import *
from kit.scenes import *
from sources import S as SRC, ORDER

T = load_timing(os.path.join(HERE, "voice", "timing.json"))
SHEETS = 1                                   # source sheets at the end; about 10 sources fit on one
CR, END = end_times(T, sheets=SHEETS)
scenes = [disclaimer()]

# a question: dark card, large type
scenes.append(question("q", [("What is the question", None), ("this video answers?", "this")]))

# evidence: a labelled record. Labels in columns 0 and 1, values on the column 2 axis.
b = row(160, "Claim", "State the first claim plainly.", "ba:state", cls="lead", vy=14)
b += row(292, "Posted", "1 Jan 2026, 12:00 UTC", "ba:show")
b += row(376, "Excerpt", Q("A short exact excerpt, under fifteen words."), "ba:then", cls="quote", vy=20)
b += row(512, "Status", DOT + "Unverified", "ba:where")      # cue early words: a row cued near a beat's end barely shows
scenes.append(scene("light", "ba-0.12", b))

# the answer: two statements side by side
scenes.append(pair("r", "The answer",
                   ("Person A, Publisher", "A short exact excerpt.", "On X, 1 Jan 2026, 13:00 UTC", "example.com/a", "br:answer"),
                   ("Person B, Publisher", "Another short excerpt.", "On X, 1 Jan 2026, 14:00 UTC", "example.com/b", "br:who")))

# the verdict for claim one
scenes.append(verdict("v1", "Claim 1", "The first claim", "Unproven"))

# bottom line, then the sources
scenes.append(bottom_line("z", [("Claim one", "Unproven", "bz:claim", "bz:unproven")],
                          close=[("The sources follow.", "bz:sources", "slate")]))
scenes += source_sheets(SRC, ORDER, sheets=SHEETS)

HEAD = [("0", "00", "Before we start"), ("bq-0.12", "", "Working title"), ("ba-0.12", "01", "First claim"),
        ("bz-0.12", "02", "Bottom line"), ("cr", "", "Sources")]
FOOT = [("ba-0.12", "Author, Publisher, 1 Jan 2026"), ("br-0.12", "Person A and Person B, 1 Jan 2026"), ("bv1-0.12", ""), ("cr", "")]
write_page(os.path.join(HERE, "build"), T, scenes, chrome(HEAD, FOOT), CR, END)
