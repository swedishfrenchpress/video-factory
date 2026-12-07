"""Scene definitions. Run: python3 videos/<name>/build.py  (after kit/tts.py has written voice/timing.json)

Cues: "ba" is the start of beat a. "ba:detail" is when the word "detail" is spoken in beat a.
"ba:detail+0.3" adds seconds. "ba:the#2" is the second "the" in beat a.
Default palette is pure black, white, and grays. Pass accent="#HEX" to write_page() only if opted in.
Ready-made patterns live in kit/scenes.py. See examples/p-bqp-p256/build.py for the optional fact-check preset.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..")); sys.path.insert(0, HERE)
from kit.page import *
from kit.scenes import *

T = load_timing(os.path.join(HERE, "voice", "timing.json"))
CR, END = end_times(T)
scenes = []

# opening card: dark canvas, large minimal type
scenes.append(title_card("open", [("State the central", None), ("question or idea.", "idea")]))

# key point: labels in columns 0 and 1, content on the column 2 axis
b = row(160, "Overview", "Lay out the first key point cleanly.", "ba:lay", cls="lead", vy=14)
b += row(320, "Detail", "Keep each beat focused on one idea with generous whitespace.", "ba:concrete")
b += row(440, "Note", DOT + "Cue early words so rows have time to settle on screen.", "ba:detail")
scenes.append(scene("light", "ba-0.12", b))

# side-by-side comparison
scenes.append(pair("b", "Comparison",
                   ("Perspective A", "One crisp statement or example.", "Supporting detail", "", "bb:contrast"),
                   ("Perspective B", "The contrasting point beside it.", "Supporting detail", "", "bb:side")))

# closing summary card
scenes.append(summary("close", "Takeaway",
                      [("Key point", "Clear summary", "bclose:bring", "bclose:clear")],
                      close=[("One closing line.", "bclose:takeaway", "slate")]))

HEAD = [("bopen-0.12", "", "Working title"), ("ba-0.12", "01", "First point"),
        ("bb-0.12", "02", "Comparison"), ("bclose-0.12", "03", "Takeaway")]
write_page(os.path.join(HERE, "build"), T, scenes, chrome(HEAD), CR, END)
