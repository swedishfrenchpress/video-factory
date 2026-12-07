"""P = BQP and P-256: scene definitions. Run: python3 examples/p-bqp-p256/build.py"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..")); sys.path.insert(0, HERE)
from kit.page import *
from sources import S as SRC, ORDER

T = load_timing(os.path.join(HERE, "voice", "timing.json"))
CR, END = end_times(T, sheets=3)

def curve(a, b, cx, cy, sx, sy, xmax, n=140):
    """SVG path for y^2 = x^3 + ax + b over the reals (single-component curves), one continuous stroke."""
    f = lambda x: x ** 3 + a * x + b
    lo, hi = -6.0, xmax
    xs = [lo + i * (hi - lo) / 4000 for i in range(4001)]
    r = next(x for x in xs if f(x) >= 0)
    lo2, hi2 = r - (hi - lo) / 4000, r
    for _ in range(60):
        m = (lo2 + hi2) / 2
        if f(m) >= 0: hi2 = m
        else: lo2 = m
    r = hi2
    pts = []
    for i in range(n + 1):
        u = (i / n) ** 2
        x = r + (xmax - r) * u
        pts.append((x, math.sqrt(max(0, f(x)))))
    top = [(cx + x * sx, cy - y * sy) for x, y in reversed(pts)]
    bot = [(cx + x * sx, cy + y * sy) for x, y in pts[1:]]
    return "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in top + bot)

def plot(a, b, cx, cy, sx, sy, xmax, at, x0, x1, y0, y1, cls="s-ink", out=None):
    return f'<path class="{cls}" pathLength="1" d="{curve(a, b, cx, cy, sx, sy, xmax)}"{attrs(at, out, "draw", 1.8)}/>'

PX, PYc = 1457, 318
def p256_plot(at):
    return (svg(plot(-3, 3, PX, PYc, 105, 44, 2.4, at, X(7), 1800, 170, 466))
            + el("cap ink", X(7), 160, "y² = x³ − 3x + b", f"{at}+0.3") + el("micro", X(7), 440, "Sketch over the real numbers", f"{at}+0.5"))
def verdict(bid, label, claim, status, cue="unproven", note=None):
    b = el("meta", X(0), 176, label, f"b{bid}")
    b += lines("h1", X(0), 236, [(claim, f"b{bid}-0.1"), (f'<span class="slate">{status}</span>', f"b{bid}:{cue}")])
    if note: b += el("lead slate", X(0), 600, note[0], note[1], w=Wc(9))
    return scene("dark", f"b{bid}-0.12", b)
def rule(*args, **kwargs): return ""
def vrule(*args, **kwargs): return ""
scenes = []

# ================================================================== 00 disclaimer
b = lines("h2", X(2), 150, [("This video was", "0.25"), ("generated with AI.", "0.37")])
b += row(420, "How it was made", "It was prompted to cite accurate sources and to clearly label anything speculative.", "b0:prompted", vw=Wc(9))
b += row(556, "What can go wrong", "AI can still get things wrong: misattributions, misread sources, or made-up details.", "b0:can", vw=Wc(9))
b += row(692, "How to use it", "Treat this as a study guide and a starting point for your own research, not as an authoritative or accurate account.", "b0:treat", vw=Wc(9))
b += row(828, "Sources", "On screen throughout, and in full at the end.", "b0:check", vw=Wc(9))
b += rule(X(0), 912, RULE_FULL, "b0:check+0.1")
scenes.append(scene("light", "0", b))

# ================================================================== opening: the question, then the three threads
b = lines("h1", X(0), 236, [("Did someone just", "b1-0.15"), ("break the internet’s", "b1:break"), ("encryption?", "b1:encryption")])
scenes.append(scene("dark", "b1-0.12", b))

b = el("meta", X(0), 176, "4 Dec 2026", "bh2")
b += el("lead", X(2), 164, "This week, crypto Twitter caught fire over two claims.", "bh2:crypto", w=Wc(9))
for i, (k, t, at, cls) in enumerate((("Claim 1", "P = BQP", "bh2:p", ""), ("Claim 2", "P-256 is broken", "bh2:and", ""),
                                     ("Older suspicion", "The NSA backdoored P-256", "bh3:older", "slate"))):
    y = 290 + i * 170
    b += rule(X(0), y, RULE_FULL, at) + el("meta", X(0), y + 34, k, at)
    b += lines("h2", X(2), y + 26, [(f'<span class="{cls}">{t}</span>', at)])
b += rule(X(0), 800, RULE_FULL, "bh3:older")
b += el("lead slate", X(2), 836, "One at a time.", "bh3:let's")
scenes.append(scene("dark", "bh2-0.12", b))

# ================================================================== 01 claim 1: who said it
b = row(160, "Author", "@MartinShkreli", "b8:martin", cls="lead", vy=14)
b += el("cap", X(2), 232, "Founder/CEO of Godel Terminal, according to his X bio", "b8:company")
b += row(292, "Posted", "4 Dec 2026, 19:54 UTC", "b8:posted")
b += row(376, "Excerpt", Q("**OPENAI DISCLOSES P=BQP TO INTELLIGENCE COMMUNITY, SOURCES"), "b8:quoting", cls="quote", vy=20)
b += row(556, "Link", "x.com/MartinShkreli/status/2128941103760220336", "b8:quoting+0.5", cls="body slate")
b += row(640, "Attribution", "Headlines from Godel Terminal, credited only to unnamed sources.", "b9:credited")
b += row(724, "Status", DOT + "Unverified", "b9:unnamed+0.3")
b += row(808, "Also claimed", "The algorithm is described as galactic, meaning too slow to use.", "b9:galactic")
b += rule(X(0), 892, RULE_FULL, "b9:galactic")
scenes.append(scene("light", "b8-0.12", b))

# ================================================================== 01 claim 1: what it would mean
b = lines("h1", X(0), 236, [("So what would", "bm-0.15"), ("P = BQP mean?", "bm:p")])
scenes.append(scene("dark", "bm-0.12", b))

CXD, BY, BR, PY, PR = 1380, 540, 340, 670, 160
o = "b6-0.08"
b = row(160, "Definition", "", "b3", o, w=Wc(6), vw=Wc(4))
b += lines("h2", X(2), 176, [("P", "b3:p")], out=o)
b += el("body", X(2), 304, "Every problem a normal computer can solve fast.", "b3:every", o, w=Wc(4))
b += row(440, "Definition", "", "b4", o, w=Wc(6), vw=Wc(4))
b += lines("h2", X(2), 456, [("BQP", "b4:b")], out=o)
b += el("body", X(2), 584, "Every problem a quantum computer can solve fast.", "b4:every", o, w=Wc(4))
b += el("cap", X(0), 506, "Contains P.<br>Proven, 1997.", "b4:fast", o, w=Wc(2))
b += row(720, "Open question", "Most experts think BQP is bigger.", "b5:most", o, w=Wc(6), vw=Wc(4))
b += el("body slate", X(2), 788, "Nobody has proven it either way.", "b5:nobody", o, w=Wc(4))
b += rule(X(0), 872, Wc(6), "b5:nobody", o)
o7 = "b7-0.08"
b += row(160, "RSA and elliptic curves", "", "b6", o7, w=Wc(6), vw=Wc(4))
b += el("lead", X(2), 180, "Their encryption relies on puzzles that seem to live only in the outer ring.", "b6:rely", o7, w=Wc(4))
b += el("body slate", X(2), 500, "Hard for a normal computer. Fast for a quantum one.", "b6:live", o7, w=Wc(4))
b += row(160, "If the claim holds", "", "b7", None, w=Wc(6), vw=Wc(4))
b += el("lead", X(2), 180, "If P = BQP, the rings merge.", "b7:if", w=Wc(4))
b += el("body", X(2), 330, "In theory, a normal laptop could break those puzzles too.", "b7:laptop", w=Wc(4))
d = f'<circle class="s-ink" pathLength="1" cx="{CXD}" cy="{PY}" r="{PR}" data-at="b3:p" data-fx="draw" data-dur="1.5" data-anim=\'{{"at":"b7:merge","dur":1.6,"attr":{{"r":[{PR},{BR}],"cy":[{PY},{BY}]}}}}\'/>'
d += f'<circle class="s-ink" pathLength="1" cx="{CXD}" cy="{BY}" r="{BR}" transform="rotate(-90 {CXD} {BY})" data-at="b4:b" data-fx="draw" data-dur="1.8"/>'
d += f'<circle class="f-acc" cx="{CXD - 170}" cy="{BY - 196}" r="8" data-at="b6:puzzles" data-fx="pop"/>'
b += svg(d)
b += el("dlabel", CXD - 13, PY - 26, "P", "b3:p+0.5", "b7:merge+0.2")
b += el("dlabel", CXD - 38, BY - BR + 44, "BQP", "b4:b+0.6", "b7:merge+0.2")
b += el("dlabel", CXD - 76, BY - 26, "P = BQP", "b7:merge+0.9")
b += el("cap ink", CXD - 170 + 22, BY - 196 - 18, "Factoring, discrete logarithms", "b6:puzzles+0.15")
scenes.append(scene("light", "b3-0.12", b))

# ================================================================== 01 claim 1: the response, then the verdict
b = rule(X(0), 160, RULE_FULL, "b22") + el("meta", X(0), 188, "OpenAI responds", "b22")
b += vrule(X(7) - G, 160, 470, "b22:mark-0.2")
for x, who, q, meta, link, at in ((X(2), "Dan Roberts, OpenAI", "Can confirm we do not have this result.", "@danintheory on X, 4 Dec 2026, 23:33 UTC", "x.com/danintheory/status/2128996152158904401", "b22:dan"),
                                   (X(7), "Mark Chen, OpenAI", "@OpenAI hasn’t proved P=BQP.", "@markchen90 on X, 5 Dec 2026, 01:57 UTC", "x.com/markchen90/status/2129032404861907422", "b22:mark")):
    b += el("meta", x, 188, who, at)
    b += el("quote", x, 236, Q(q), f"{at}+0.1", w=Wc(4) + 40)
    b += el("cap ink", x, 470, meta, f"{at}+0.25", w=Wc(5))
    b += el("micro", x, 516, link, f"{at}+0.3", w=Wc(5))
b += rule(X(0), 630, RULE_FULL, "b22:mark")
scenes.append(scene("light", "b22-0.12", b))
scenes.append(verdict("v1", "Claim 1", "P = BQP", "Unproven"))

# ================================================================== 02 claim 2: the post
x1, x2, ly = X(2), X(2) + 900, 362
b = row(160, "Interval", "", "b10")
b += lines("h2", X(2), 172, [("8 min 33 s later", "b10:nine")])
d = f'<line class="s-ink" pathLength="1" x1="{x1}" y1="{ly}" x2="{x2}" y2="{ly}" data-at="b10:nine+0.2" data-fx="draw" data-dur="1.4"/>'
d += f'<circle class="f-ink" cx="{x1}" cy="{ly}" r="6" data-at="b10:nine+0.2" data-fx="pop"/>'
d += f'<circle class="f-acc" cx="{x2}" cy="{ly}" r="8" data-at="b10:nine+1.2" data-fx="pop"/>'
b += svg(d)
b += el("cap ink", x1, ly + 20, "19:54:47 UTC<br><span class='slate'>First post</span>", "b10:nine+0.3")
b += el("cap ink", x2, ly + 20, "20:03:20 UTC<br><span class='slate'>Second post</span>", "b10:nine+1.25")
b += row(486, "Author", "@MartinShkreli", "b10:later")
b += row(570, "Full text", Q("** P-256 CURVE HAS PRACTICAL BREAK, SOURCES"), "b10:p", cls="quote", vy=20)
b += row(686, "Status", DOT + "Unverified. Again citing unnamed sources.", "b10:again")
b += row(770, "Link", "x.com/MartinShkreli/status/2128943255794630676", "b10:again+0.3", cls="body slate")
b += rule(X(0), 854, RULE_FULL, "b10:again+0.3")
scenes.append(scene("light", "b10-0.12", b))

# ================================================================== 02 claim 2: what P-256 is
b = lines("h2 pnum", X(2), 150, [("P-256", "bw:p")])
b += row(300, "What it is", "An elliptic curve.", "bw:elliptic", w=Wc(7), vw=Wc(5))
b += row(384, "Published", "27 Jan 2000, NIST FIPS 186-2", "bw:published", w=Wc(7), vw=Wc(5))
b += row(468, "Used in", "The certificates that secure websites.", "bw:used", w=Wc(7), vw=Wc(5))
b += rule(X(0), 552, Wc(7), "bw:used")
b += p256_plot("bw:elliptic")
scenes.append(scene("light", "bw-0.12", b))

# ================================================================== 02 claim 2: the evidence, then the verdict
b = lines("h2", X(2), 150, [("No practical break", "b19:no"), ("of P-256 has been", "b19:of"), ("publicly shown.", "b19:publicly")])
b += row(540, "The 4 Dec claim", "No one has publicly demonstrated a break, as of 5 Dec 2026.", "b19:shown")
b += rule(X(0), 624, RULE_FULL, "b19:shown")
scenes.append(scene("light", "b19-0.12", b))

x0, L, ty = X(2), X(9) - X(2), 262
tx = lambda yr: x0 + (yr - 2000) / 27 * L
b = el("meta", X(0), 176, "Signal 1", "b23")
d = f'<line class="s-ink" pathLength="1" x1="{x0}" y1="{ty}" x2="{x0 + L}" y2="{ty}" data-at="b23" data-fx="draw" data-dur="1.6"/>'
for yr, t in ((2000, "b23+0.1"), (2013, "b23+0.5"), (2026, "b23+0.9")):
    d += f'<circle class="f-ink" cx="{tx(yr):.1f}" cy="{ty}" r="5" data-at="{t}" data-fx="pop"/>'
d += f'<circle class="f-acc" cx="{tx(2027):.1f}" cy="{ty}" r="8" data-at="b23:march" data-fx="pop"/>'
b += svg(d)
b += el("cap ink", tx(2000), ty + 22, "2000<br><span class='slate'>P-256 published</span>", "b23+0.15")
b += el("cap ink", tx(2013), ty + 22, "2013<br><span class='slate'>Dual EC reporting</span>", "b23+0.55")
b += el("cap ink", tx(2026), ty - 92, "2026<br><span class='slate'>This week’s claims</span>", "b23+0.95")
b += el("cap ink", tx(2027), ty + 22, "2027<br><span class='slate'>Chrome’s date</span>", "b23:march")
b += row(420, "Google Chrome", "", "b23:google")
b += lines("h2", X(2), 432, [("15 Mar 2027", "b23:march")])
b += row(580, "Excerpt", Q("Chrome intends to stop trusting Certification Authority (CA) keys using ECDSA P-256"), "b23:chrome", cls="lead", vy=20)
b += row(744, "Context", "The post refers to emerging attacks but does not describe them.", "b23:citing")
b += row(828, "Published", "Chrome Security Team, Google blog, 3 Dec 2026", "b23:citing+0.3", cls="body slate")
b += rule(X(0), 912, RULE_FULL, "b23:citing+0.3")
scenes.append(scene("light", "b23-0.12", b))
# ---- claim 2: the NSA advisory list
b = el("meta", X(0), 176, "Signal 2", "bn1")
b += row(160, "", "NSA cybersecurity advisory", "bn1:nsa", cls="lead", vy=14)
b += el("cap", X(2), 232, "Immediate Actions to Push Toward Post-Quantum, December 2026", "bn1:advisory")
b += row(292, "Addressed to", "National security systems.", "bn1:national")
b += row(376, "Step 1", "Inventory cryptography, checking for algorithms not approved in the NSA’s CNSA suites.", "bn1:check")
b += row(512, "Listed example", Q("elliptic curves other than P-384 or P-521"), "bn1:elliptic", cls="quote", vy=20)
b += row(644, "What that covers", DOT + "P-256, by exclusion. The list does not name it.", "bn1:covers")
b += row(728, "Wording", "As quoted by Bruce Schneier and in press coverage of the advisory.", "bn1:covers+0.5", cls="body slate")
scenes.append(scene("light", "bn1-0.12", b))

# ---- claim 2: Schneier's reading and his report
b = row(160, "Author", "Bruce Schneier", "bn2:bruce", cls="lead", vy=14)
b += el("cap", X(2), 232, "Cryptographer. Blog post on Schneier on Security.", "bn2:bruce+0.3")
b += row(292, "Posted", "3 Dec 2026, the day before the X posts.", "bn2:december")
b += row(376, "His reading", "The NSA list points to a break in elliptic curve systems.", "bn2:list")
b += row(460, "Added in an edit", Q("I just heard from a reliable source that ECC P-256 was broken."), "bn2:edit", cls="quote", vy=20)
b += row(724, "His caveats", "Cryptographers use the word “broken” differently. He does not know the details.", "bn2:cryptographers")
b += row(640, "Status", DOT + "One expert relaying an unnamed source. The edit is undated.", "bn2:reliable")
b += row(808, "Link", "schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html", "bn2:word", cls="body slate")
scenes.append(scene("light", "bn2-0.12", b))
scenes.append(verdict("v2", "Claim 2", "P-256 is broken", "Reported, not shown", cue="reported",
                      note=("Reported by one cryptographer, relaying an unnamed source. No public demonstration.", "bv2:shown")))

# ================================================================== 03 older suspicion: the seeds
b = lines("h2", X(2), 150, [("The seeds", "b11:older")])
b += row(300, "Curve", "P-256, NIST, 2000", "b11:p", w=Wc(7), vw=Wc(5))
b += row(384, "Seeds", "Supplied by the NSA, with no explanation.", "b11:seeds", w=Wc(7), vw=Wc(5))
b += rule(X(0), 468, Wc(7), "b11:seeds")
b += p256_plot("b11:p")
yl = 610
b += row(520, "Derivation", "", "b12", w=RULE_FULL)
b += el("meta", X(2), 548, "Seed" + ' <span class="dot sm" data-at="b13:seeds" data-fx="fade"></span>', "b12:seeds")
b += el("small", X(2), 590, "c49d3608 86e70493 6a6678e1 139d26b7 819f7e90", "b12:seeds")
b += el("meta", X(8), 548, "Hash", "b12:hashed")
b += el("body", X(8), 584, "SHA-1", "b12:hashed")
b += el("meta", X(10), 548, "Output", "b12:numbers")
b += el("body", X(10), 584, "Constant b", "b12:numbers")
d = f'<line class="s-ink" pathLength="1" x1="{X(7) - 16}" y1="{yl}" x2="{X(8) - 24}" y2="{yl}" data-at="b12:hashed-0.2" data-fx="draw" data-dur="0.9"/>'
d += f'<line class="s-ink" pathLength="1" x1="{X(9) - 12}" y1="{yl}" x2="{X(10) - 24}" y2="{yl}" data-at="b12:numbers-0.2" data-fx="draw" data-dur="0.9"/>'
b += svg(d)
b += rule(X(0), 668, RULE_FULL, "b12:meant")
b += el("lead", X(2), 696, "Hashing was meant to show that nobody picked the curve’s numbers on purpose.", "b12:meant", "b13-0.08", w=Wc(9))
b += lines("h3", X(2), 692, [("Where did the seeds come from?", "b13:nobody")], out="b14-0.08")
b += el("body slate", X(2), 800, "For decades, nobody knew.", "b13:nobody+0.4", "b14-0.08")
b += el("meta", X(0), 696, "The fear", "b14:feared")
b += el("body", X(2), 686, "That the NSA tried seed after seed until one hid a secret weakness.", "b14:feared", w=Wc(10))
b += row(770, "Assessment", "Cryptographers Koblitz and Menezes called that " + Q("highly implausible") + " (2015).", "b14:koblitz")
b += rule(X(0), 854, RULE_FULL, "b14:koblitz")
scenes.append(scene("light", "b11-0.12", b))

# ================================================================== 03 older suspicion: why the fear exists (Dual EC)
f = lambda x: math.sqrt(x ** 3 - 3 * x + 3)
p1 = (PX - 1.2 * 105, PYc - f(-1.2) * 44); p2 = (PX + 1.6 * 105, PYc + f(1.6) * 44)
def dual_plot(at, dot_at, cls):
    d = plot(-3, 3, PX, PYc, 105, 44, 2.4, at, X(7), 1800, 170, 466)
    for i, p in enumerate((p1, p2)):
        d += f'<circle class="{cls}" cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="8" data-at="{dot_at}+{i * 0.25}" data-fx="pop"/>'
    return (svg(d) + el("dlabel", p1[0] + 18, p1[1] - 56, "P", f"{dot_at}+0.1") + el("dlabel", p2[0] + 16, p2[1] - 58, "Q", f"{dot_at}+0.35")
            + el("micro", X(7), 440, "Sketch over the real numbers", f"{at}+0.5"))
b = lines("h2", X(2), 150, [("Dual EC", "b15:dual")])
b += row(300, "What it is", "A NIST random number generator built on curves including P-256.", "b15:nist", w=Wc(7), vw=Wc(5))
b += row(436, "Fixed points", "Two, called P and Q. They came with no explanation.", "b16:two", w=Wc(7), vw=Wc(5))
b += row(572, "Naming", "P and Q are points on the curve. They are unrelated to the P in P = BQP.", "b16:came", w=Wc(7), vw=Wc(5), cls="body slate")
b += rule(X(0), 708, Wc(7), "b16:came")
b += dual_plot("b15:curves", "b16:two", "f-ink")
scenes.append(scene("light", "b15-0.12", b))

REC = [("2007", "Shumow and Ferguson, Microsoft", "Showed that whoever chose P and Q could predict the generator’s output.", "b16:in+0.25"),
       ("2007", "Bruce Schneier, Wired", "Advised " + Q("not to use Dual_EC_DRBG under any circumstances") + ".", "b16:bruce"),
       ("2013", "ProPublica, The New York Times, The Guardian", "Snowden documents describe Bullrun, an NSA effort that included covertly weakening encryption standards.", "b17:reporting"),
       ("2013", "The New York Times", "Leaked memos suggest the NSA built the backdoor into Dual EC.", "b17:new"),
       ("2013", "NIST", "Strongly recommended that Dual EC no longer be used, and reopened the standard for review.", "b17:nist"),
       ("2013", "Reuters", "Reported that the NSA paid RSA $10 million to make Dual EC a default.", "b17:using"),
       ("2013", "RSA", "Denied entering a secret contract.", "b17:using+0.4"),
       ("2014", "NIST", "Removed Dual EC from its random number generator recommendations.", "b17:removed")]
b = el("meta", X(0), 178, "On the record", "b16:in")
for j, (yr, who, what, at) in enumerate(REC):
    y = 150 + j * 96
    b += rule(X(2), y, RULE_FULL - 2 * C, at) + el("small slate", X(2), y + 20, yr, at)
    b += el("small", X(3), y + 20, who, at, w=Wc(3)) + el("small", X(6), y + 20, what, at, w=Wc(6))
b += rule(X(2), 150 + 8 * 96, RULE_FULL - 2 * C, "b17:removed")
scenes.append(scene("light", "b16:in-0.12", b))

b = el("meta", X(0), 178, "What that shows", "b18")
b += lines("h3", X(2), 150, [("The backdoor lived", "b18:that"), ("in the generator’s", "b18:that+0.08"), ("points, P and Q.", "b18:points"),
                              ('<span class="slate">The curve itself was</span>', "b18:curve"), ('<span class="slate">never shown to be weak.</span>', "b18:never")])
b += dual_plot("b18", "b18:points", "f-acc")
b += row(620, "Basis", "Reporting on leaked Snowden memos, 2013.", "b18:curve")
b += row(704, "Aftermath", "NIST removed Dual EC from its recommendations in 2014.", "b18:weak")
b += row(788, "Naming", "P and Q are points on the curve. They are unrelated to the P in P = BQP.", "b18:and")
b += rule(X(0), 872, RULE_FULL, "b18:and")
scenes.append(scene("light", "b18-0.12", b))

# ================================================================== 03 older suspicion: the newest evidence, then the verdict
b = row(160, "16 Oct 2026", "Anthropic", "b20:anthropic", cls="lead", vy=14)
b += el("body", X(2), 236, "Says its AI traced the P-256 seed to a 1997 random number generator.", "b20:traced")
b += row(318, "Reproduced", Q("I reimplemented the algorithm in Go to verify the claim."), "b20:filippo")
b += el("cap", X(2), 388, "Filippo Valsorda, cryptographer, 16 Oct 2026", "b20:filippo+0.15")
b += row(452, "Anthropic’s view", Q("this makes us more confident the curves were chosen without any backdoors"), "b21:confident", cls="quote", vy=20)
b += row(630, "Still unexplained", "Why this seed was picked over another valid one.", "b21:why")
b += rule(X(0), 714, RULE_FULL, "b21:why")
scenes.append(scene("light", "b20-0.12", b))
scenes.append(verdict("v3", "Older suspicion", "A P-256 backdoor", "Unproven"))

# ================================================================== 04 what the NSA said
b = lines("h1", X(0), 236, [("So what did the NSA", "b31-0.15"), ("actually say?", "b31:actually")])
scenes.append(scene("dark", "b31-0.12", b))

b = el("meta", X(0), 176, "Date", "b32")
b += lines("h2", X(2), 150, [("2 Dec 2026", "b32:december")])
b += rule(X(0), 300, RULE_FULL, "b32:it")
b += vrule(X(7) - G, 300, 612, "b33-0.2")
b += el("meta", X(0), 328, "Two statements, one day", "b32:it", w=Wc(2))
b += el("meta", X(2), 328, "NSA press release", "b32:it")
b += el("body slate", X(2), 372, "AI companies disclosed discoveries that impact some cryptography in use.", "b32:ai", w=Wc(4) + 60)
b += el("lead", X(2), 500, Q("presents a <b>significant threat</b> to cryptographic systems protecting sensitive information"), "b32:impact", w=Wc(4) + 80)
b += el("body slate", X(2), 756, "National security systems are told to speed up their move to post-quantum.", "b32:told", w=Wc(4) + 60)
b += el("micro", X(2), 884, "nsa.gov/Press-Room/Press-Releases-Statements/<br>Press-Release-View/Article/4662430", "b32:told+0.3")
b += el("meta", X(7), 328, "Joint statement: ONCD, NSA, CISA", "b33")
b += el("body slate", X(7), 372, "The NSA, CISA and the White House cyber office, on the same advances.", "b33:nsa", w=Wc(4) + 60)
b += el("lead", X(7), 500, Q("do not present an <b>immediate and widespread threat</b> to that cryptography"), "b33:these", w=Wc(4) + 80)
b += el("micro", X(7), 884, "nsa.gov/Press-Room/Press-Releases-Statements/<br>Press-Release-View/Article/4662453", "b33:threat")
scenes.append(scene("light", "b32-0.12", b))

# ================================================================== 05 bottom line
b = el("meta", X(0), 176, "Bottom line", "b34")
for i, (t, s, a1, a2) in enumerate((("P = BQP", "Unproven", "b34:p", "b34:unproven"), ("A P-256 break", "Reported, not shown", "b34:break", "b34:reported"),
                                    ("A P-256 backdoor", "Unproven", "b34:backdoor", "b34:unproven#2"))):
    y = 236 + i * 150
    b += rule(X(0), y, RULE_FULL, a1) + lines("h3", X(0), y + 34, [(t, a1)]) + lines("h3", X(6), y + 34, [(f'<span class="slate">{s}</span>', a2)])
b += rule(X(0), 686, RULE_FULL, "b35")
b += el("lead", X(0), 720, "That is where the evidence stands today.", "b35:that")
b += el("lead slate", X(0), 786, "The sources follow.", "b35:sources")
scenes.append(scene("dark", "b34-0.12", b))

scenes += source_sheets(SRC, ORDER)

# ================================================================== persistent header and source footer
HEAD = [("0", "00", "Before we start"), ("b1-0.12", "", "P = BQP and P-256"),
        ("b8-0.12", "01", "Claim 1: P = BQP"), ("b10-0.12", "02", "Claim 2: P-256 is broken"),
        ("b11-0.12", "03", "Older suspicion: a backdoor"), ("b31-0.12", "04", "What the NSA said"),
        ("b34-0.12", "05", "Bottom line"), ("cr", "", "Sources")]
AN = "Anthropic Frontier Red Team, 16 Oct 2026"
FOOT = [("bh2", "X, @MartinShkreli, 4 Dec 2026, 19:54 and 20:03 UTC"),
        ("b8-0.12", "X, @MartinShkreli, 4 Dec 2026, 19:54 UTC" + SEP + "His X profile bio"),
        ("b9", "X, @MartinShkreli, 4 Dec 2026, 19:54 UTC" + SEP + "Galactic algorithms: Lipton and Regan, 2010"),
        ("bm-0.12", ""),
        ("b4", "Bernstein and Vazirani, Quantum Complexity Theory, SIAM J. Comput., 1997"),
        ("b5", "R. de Wolf, Quantum Computing: Lecture Notes"), ("b6", "P. Shor, SIAM J. Comput., 1997"),
        ("b22-0.12", "X, @danintheory, 4 Dec 2026" + SEP + "X, @markchen90, 5 Dec 2026"),
        ("bv1-0.12", ""),
        ("b10-0.12", "X, @MartinShkreli, 4 Dec 2026, 20:03 UTC"),
        ("bw-0.12", "NIST FIPS 186-2, 27 Jan 2000" + SEP + "Chrome Security Team, Google blog, 3 Dec 2026"),
        ("b19-0.12", "OfficeChai and Nacionale reporting, 4 to 5 Dec 2026"),
        ("b23-0.12", "Chrome Security Team, Google blog, 3 Dec 2026"),
        ("bn1-0.12", "NSA cybersecurity advisory, Dec 2026, as quoted by B. Schneier, 3 Dec 2026"),
        ("bn2-0.12", "B. Schneier, Schneier on Security, 3 Dec 2026"), ("bv2-0.12", ""),
        ("b11", "NIST FIPS 186-2, 27 Jan 2000" + SEP + AN), ("b12", AN),
        ("b13", AN + SEP + "F. Valsorda, seeds bounty, 2023"), ("b14", "Koblitz and Menezes, IACR ePrint 2015/1018"),
        ("b15-0.12", "M. Green, The Many Flaws of Dual_EC_DRBG, 2013"), ("b16", "B. Schneier, Wired, 15 Nov 2007"),
        ("b17", "ProPublica, NYT and The Guardian, 5 Sep 2013" + SEP + "NYT, 10 Sep 2013"),
        ("b17:nist", "NIST bulletin, Sep 2013" + SEP + "Reuters, 20 Dec 2013" + SEP + "RSA statement, 22 Dec 2013" + SEP + "NIST, 21 Apr 2014"),
        ("b18", "M. Green, The Many Flaws of Dual_EC_DRBG, 2013" + SEP + "NIST, 21 Apr 2014"),
        ("b20-0.12", AN + SEP + "F. Valsorda, 16 Oct 2026"), ("b21", AN), ("bv3-0.12", ""),
        ("b32", "NSA press release, 2 Dec 2026"), ("b33", "Joint statement from ONCD, NSA and CISA, 2 Dec 2026"),
        ("b34-0.12", ""), ("cr", "")]
write_page(os.path.join(HERE, "build"), T, scenes, chrome(HEAD, FOOT, right_label="AI-generated study guide"), CR, END, accent="#D9381E")
