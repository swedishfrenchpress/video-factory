"""Scene definitions. Run: python3 videos/<name>/build.py  (after kit/tts.py has written voice/timing.json)

Cues: "bq" is the start of beat q. "bq:question" is when the word "question" is spoken in beat q.
"bq:question+0.3" adds seconds. "cr" is the start of the source sheets.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..")); sys.path.insert(0, HERE)
from kit.page import *
from sources import S as SRC, ORDER

T = load_timing(os.path.join(HERE, "voice", "timing.json"))
CR, END = end_times(T, sheets=1)
scenes = []

# disclaimer: light scene, labels in the left column, content on the column-2 axis
b = lines("h2", X(2), 150, [("This video was", "0.25"), ("generated with AI.", "0.37")])
b += row(420, "How to use it", "Treat this as a study guide and check the sources yourself.", "b0:treat", vw=Wc(9))
scenes.append(scene("light", "0", b))

# a question: dark scene, large type, no label column
b = lines("h1", X(0), 236, [("What is the question", "bq-0.15"), ("this video answers?", "bq:this")])
scenes.append(scene("dark", "bq-0.12", b, rail=False))

# evidence: a labelled record
b = row(160, "Claim", "State the first claim plainly.", "ba:state", cls="lead", vy=14)
b += row(292, "Excerpt", Q("A short exact excerpt, under fifteen words."), "ba:show", cls="quote", vy=20)
b += row(430, "Status", DOT + "Unverified", "ba:comes")
scenes.append(scene("light", "ba-0.12", b))

scenes += source_sheets(SRC, ORDER, sheets=1)

HEAD = [("0", "00", "Before we start"), ("bq-0.12", "", "Working title"), ("ba-0.12", "01", "First claim"), ("cr", "", "Sources")]
FOOT = [("ba", "Author, Publisher, 1 Jan 2026"), ("cr", "")]
write_page(os.path.join(HERE, "build"), T, scenes, chrome(HEAD, FOOT), CR, END)
