"""Layout helpers and page assembly for explainer videos.

A video is one HTML page, 1920x1080, laid out on a 12-column grid. Every element carries a cue
(data-at) that the timeline engine in engine.js resolves against the narration's word timings.
A video's build.py imports these helpers, describes its scenes, and calls write_page().
"""
import json, math, os, re

KIT = os.path.dirname(os.path.abspath(__file__))
M, C, G = 120, 142, 24                      # side margin, column pitch, gutter
def X(i): return M + C * i                  # left edge of column i (0..11)
def Wc(n): return C * n - G                 # width of n columns
RULE_FULL = 1920 - 2 * M
SHEET = 3.6                                 # seconds each source sheet holds at the end

def attrs(at=None, out=None, fx=None, dur=None):
    s = ""
    if at is not None: s += f' data-at="{at}"'
    if out is not None: s += f' data-out="{out}"'
    if fx: s += f' data-fx="{fx}"'
    if dur: s += f' data-dur="{dur}"'
    return s

def el(cls, x, y, html, at=None, out=None, fx="up", w=None, style=""):
    """One absolutely placed block. cls is a type class from style.css (meta, cap, body, lead, quote, h1..h3, mega)."""
    ws = f"width:{w}px;" if w else ""
    return f'<div class="abs {cls}" style="left:{x}px;top:{y}px;{ws}{style}"{attrs(at, out, fx)}>{html}</div>\n'

def rule(x, y, w, at, out=None, cls=""):
    return ""        # no divider lines: spacing and the two-column axis carry the structure

def vrule(x, y, h, at, out=None):
    return ""

def lines(cls, x, y, items, out=None, w=None, style=""):
    """Headline set line by line; each line rises out of its own mask. items = [(text, cue), ...]"""
    ws = f"width:{w}px;" if w else ""
    h = f'<div class="abs {cls}" style="left:{x}px;top:{y}px;{ws}{style}"{attrs(None, out)}>'
    for text, at in items:
        h += f'<div class="ln"><span{attrs(at, None, "mask")}>{text}</span></div>'
    return h + "</div>\n"

def row(y, key, html, at, out=None, cls="body", x=X(0), xv=X(2), w=RULE_FULL, vw=None, ky=28, vy=18, key_at=None):
    """A labelled row: key in the label column, value on the content axis."""
    vw = vw or (x + w - xv)
    return (rule(x, y, w, key_at or at, out)
            + el("meta", x, y + ky, key, key_at or at, out, w=xv - x - G)
            + el(cls, xv, y + vy, html, at, out, w=vw))

def scene(theme, t_in, body, rail=True):
    """theme is "light" or "dark". t_in is a cue; the scene ends when the next one starts."""
    r = vrule(X(2) - G, 112, 856, f"{t_in}+0.05") if rail else ""
    return f'<section class="scene {theme}" data-in="{t_in}">\n{r}{body}</section>\n'

def svg(body, out=None):
    return f'<svg class="abs" style="left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080"{attrs(None, out)}>{body}</svg>\n'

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
    return (f'<path class="{cls}" pathLength="1" d="{curve(a, b, cx, cy, sx, sy, xmax)}"{attrs(at, out, "draw", 1.8)}/>')

DOT = '<span class="dot"></span>'
Q = lambda s: f"“{s}”"

def load_timing(path):
    return json.load(open(path))

def end_times(T, sheets=3, tail=1.25):
    """(time the source sheets start, total length) from the last spoken word."""
    cr = round(T["beats"][-1]["words"][-1]["t1"] + tail, 3)
    return cr, round(cr + sheets * SHEET + 0.5, 3)

def source_sheets(SRC, ORDER, sheets=3, note="AI-generated study guide.<br>Verify before relying on it."):
    """End credits: every source with its link, split over a few sheets."""
    out, per = [], math.ceil(len(ORDER) / sheets)
    for k in range(sheets):
        t0 = f"cr+{k * SHEET:.2f}" if k else "cr"
        b = el("meta", X(0), 176, f"Sources {k + 1} of {sheets}", t0)
        b += el("micro", X(0), 216, note, t0, w=Wc(2))
        for j, key in enumerate(ORDER[k * per:(k + 1) * per]):
            y = 150 + j * 84; at = f"{t0}+{0.04 * j:.2f}"
            b += rule(X(2), y, RULE_FULL - 2 * C, at)
            b += el("cite slate", X(2), y + 14, f"{k * per + j + 1:02d}", at, fx="fade")
            b += el("cite", X(2) + 56, y + 14, SRC[key][1], at, fx="fade", w=RULE_FULL - 2 * C - 56)
            b += el("micro", X(2) + 56, y + 46, SRC[key][2], at, fx="fade", w=RULE_FULL - 2 * C - 56)
        out.append(scene("light", t0, b))
    return out

SEP = ' <span class="sep">/</span> '
def chrome(HEAD, FOOT, right_label="AI-generated study guide"):
    """Persistent header and source footer. HEAD = [(cue, number, name)], FOOT = [(cue, source text or "")], both in time order."""
    h = f'<div class="abs gmeta" style="left:{X(9)}px;top:62px">{right_label}</div>\n'
    for i, (t, no, name) in enumerate(HEAD):
        nxt = HEAD[i + 1][0] if i + 1 < len(HEAD) else None
        h += f'<div class="abs ghead" style="left:{X(0)}px;top:62px"{attrs(t, nxt, "fade")}><span class="no">{no}</span>{name}</div>\n'
    for i, (t, txt) in enumerate(FOOT):
        if not txt: continue
        nxt = FOOT[i + 1][0] if i + 1 < len(FOOT) else None
        h += f'<div class="abs gfoot" style="left:{X(0)}px;top:1000px"{attrs(t, nxt, "fade")}><span class="lab">Source</span>{txt}</div>\n'
    return h

def tn(h):
    """Tabular figures on digit runs only, so hyphens and punctuation keep their natural spacing."""
    parts = re.split(r"(<[^>]+>)", h)
    return "".join(p if p.startswith("<") else re.sub(r"\d+(?:[:.]\d+)*", lambda m: f'<span class="tn">{m.group(0)}</span>', p) for p in parts)

def write_page(out_dir, T, scenes, chrome_html, CR, END, fps=30):
    """Writes out_dir/index.html: the whole video as one page with seek(t)."""
    os.makedirs(out_dir, exist_ok=True)
    fonts = os.path.relpath(os.path.join(KIT, "fonts"), out_dir).replace(os.sep, "/")
    css = open(os.path.join(KIT, "style.css")).read().replace("url(fonts/", f"url({fonts}/")
    js = open(os.path.join(KIT, "engine.js")).read()
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div id="stage">{tn('<div id="chrome">' + chrome_html + '</div>' + ''.join(scenes))}</div>
<script>const T={json.dumps(T)};const CR={CR};const END={END};
{js}</script></body></html>"""
    open(os.path.join(out_dir, "index.html"), "w").write(html)
    frames = int(END * fps) + 1
    print("scenes", len(scenes), "CR", CR, "END", END, "frames", frames)
    return frames
