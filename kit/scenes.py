"""Scene patterns that recur across explainers. Each function returns one <section> (or, for timeline, a
block to place inside a scene). Use them as they are, or copy one into a video's build.py and change it.

Cue words must be words spoken in that beat, lower case, punctuation removed: "bv2:reported".
"""
from .page import *


def disclaimer(beat="0", words=("prompted", "can", "treat", "check")):
    """The opening card. The template's beat 0 contains all four cue words."""
    w = [f"b{beat}:{x}" for x in words]
    b = lines("h2", X(2), 150, [("This video was", "0.25"), ("generated with AI.", "0.37")])
    b += row(420, "How it was made", "It was prompted to cite accurate sources and to clearly label anything speculative.", w[0], vw=Wc(9))
    b += row(556, "What can go wrong", "AI can still get things wrong: misattributions, misread sources, or made-up details.", w[1], vw=Wc(9))
    b += row(692, "How to use it", "Treat this as a study guide and a starting point for your own research, not as an authoritative or accurate account.", w[2], vw=Wc(9))
    b += row(828, "Sources", "On screen throughout, and in full at the end.", w[3], vw=Wc(9))
    return scene("light", "0", b)


def question(bid, parts):
    """A dark card with one large question. parts = [(line, cue word or None for the first line)]."""
    items = [(t, f"b{bid}-0.15" if w is None else f"b{bid}:{w}") for t, w in parts]
    return scene("dark", f"b{bid}-0.12", lines("h1", X(0), 236, items), rail=False)


def verdict(bid, label, claim, status, cue="unproven", note=None):
    """A dark card that closes one claim: the claim, then its status in slate.
    note = (text, cue) adds one line underneath, for example who reported it."""
    b = el("meta", X(0), 176, label, f"b{bid}")
    b += lines("h1", X(0), 236, [(claim, f"b{bid}-0.1"), (f'<span class="slate">{status}</span>', f"b{bid}:{cue}")])
    if note: b += el("lead slate", X(0), 600, note[0], note[1], w=Wc(9))
    return scene("dark", f"b{bid}-0.12", b, rail=False)


def pair(bid, label, left, right, theme="light"):
    """Two statements side by side, for a claim and its answer, or two agencies on the same day.
    left and right = (who, quote, where and when, link, cue)."""
    b = el("meta", X(0), 188, label, f"b{bid}")
    for x, (who, q, meta, link, at) in ((X(2), left), (X(7), right)):
        b += el("meta", x, 188, who, at)
        b += el("quote", x, 236, Q(q), f"{at}+0.1", w=Wc(4) + 40)
        b += el("cap ink", x, 470, meta, f"{at}+0.25", w=Wc(5))
        b += el("micro", x, 516, link, f"{at}+0.3", w=Wc(5))
    return scene(theme, f"b{bid}-0.12", b)


def timeline(y, start, end, points, x0=X(2), x1=X(9), at=None):
    """A thin line with dated dots, to place inside a scene. points = [(value, title, caption, cue, accent)].
    The line draws at `at` (default: the first point's cue). Captions sit below each dot, so keep points
    far enough apart that captions do not collide; check a still."""
    pos = lambda v: x0 + (v - start) / (end - start) * (x1 - x0)
    at = at or points[0][3]
    d = f'<line class="s-ink" pathLength="1" x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" data-at="{at}" data-fx="draw" data-dur="1.6"/>'
    out = ""
    for v, title, cap, cue_, accent in points:
        d += f'<circle class="{"f-acc" if accent else "f-ink"}" cx="{pos(v):.1f}" cy="{y}" r="{8 if accent else 5}" data-at="{cue_}" data-fx="pop"/>'
        out += el("cap ink", pos(v), y + 22, f"{title}<br><span class='slate'>{cap}</span>", f"{cue_}+0.05")
    return svg(d) + out


def bottom_line(bid, rows, close=()):
    """The closing summary. rows = [(thing, status, thing cue, status cue)], close = [(text, cue, extra class)]."""
    b = el("meta", X(0), 176, "Bottom line", f"b{bid}")
    for i, (t, s, a1, a2) in enumerate(rows):
        y = 236 + i * 150
        b += lines("h3", X(0), y + 34, [(t, a1)]) + lines("h3", X(6), y + 34, [(f'<span class="slate">{s}</span>', a2)])
    for j, (text, at, cls) in enumerate(close):
        b += el(f"lead {cls}".strip(), X(0), 720 + 66 * j, text, at)
    return scene("dark", f"b{bid}-0.12", b, rail=False)
