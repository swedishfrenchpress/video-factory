"""Scene patterns that recur across minimal videos. Each function returns one <section> (or, for timeline, a
block to place inside a scene). Use them as they are, or copy one into a video's build.py and change it.

Cue words must be words spoken in that beat, lower case, punctuation removed: "bv2:reported".
"""
from .page import *


# ================================================================== general-purpose patterns

def title_card(bid, parts, meta=None, theme="dark"):
    """Opening or chapter card with large type. parts = [(line, cue word or None for the first line)]."""
    items = [(t, f"b{bid}-0.15" if w is None else f"b{bid}:{w}") for t, w in parts]
    b = el("meta", X(0), 176, meta, f"b{bid}") if meta else ""
    b += lines("h1", X(0), 236, items)
    return scene(theme, f"b{bid}-0.12", b)


def question(bid, parts):
    """A dark card with one large question. parts = [(line, cue word or None for the first line)]."""
    return title_card(bid, parts, theme="dark")


def statement(bid, label, parts, note=None, theme="dark"):
    """A high-contrast card with a small label, large lines, and an optional note underneath.
    parts = [(line, cue word or None)], note = (text, cue)."""
    items = [(t, f"b{bid}-0.1" if w is None else f"b{bid}:{w}") for t, w in parts]
    b = el("meta", X(0), 176, label, f"b{bid}") if label else ""
    b += lines("h1", X(0), 236, items)
    if note: b += el("lead slate", X(0), 600, note[0], note[1], w=Wc(9))
    return scene(theme, f"b{bid}-0.12", b)


def pair(bid, label, left, right, theme="light"):
    """Two statements or ideas side by side.
    left and right = (heading, quote_or_point, meta, link_or_detail, cue)."""
    b = el("meta", X(0), 188, label, f"b{bid}")
    for x, (who, q, meta, link, at) in ((X(2), left), (X(7), right)):
        b += el("meta", x, 188, who, at)
        b += el("quote", x, 236, Q(q), f"{at}+0.1", w=Wc(4) + 40)
        b += el("cap ink", x, 470, meta, f"{at}+0.25", w=Wc(5))
        if link: b += el("micro", x, 516, link, f"{at}+0.3", w=Wc(5))
    return scene(theme, f"b{bid}-0.12", b)


def timeline(y, start, end, points, x0=X(2), x1=X(9), at=None):
    """A thin line with dated dots, to place inside a scene. points = [(value, title, caption, cue, highlight)].
    The line draws at `at` (default: the first point's cue). Captions sit below each dot, so keep points
    far enough apart that captions do not collide; check a still."""
    pos = lambda v: x0 + (v - start) / (end - start) * (x1 - x0)
    at = at or points[0][3]
    d = f'<line class="s-ink" pathLength="1" x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" data-at="{at}" data-fx="draw" data-dur="1.6"/>'
    out = ""
    for v, title, cap, cue_, highlight in points:
        d += f'<circle class="{"f-acc" if highlight else "f-ink"}" cx="{pos(v):.1f}" cy="{y}" r="{8 if highlight else 5}" data-at="{cue_}" data-fx="pop"/>'
        out += el("cap ink", pos(v), y + 22, f"{title}<br><span class='slate'>{cap}</span>", f"{cue_}+0.05")
    return svg(d) + out


def summary(bid, label, rows, close=()):
    """Closing summary card. rows = [(left_text, right_text, left_cue, right_cue)], close = [(text, cue, extra_class)]."""
    b = el("meta", X(0), 176, label, f"b{bid}") if label else ""
    for i, (t, s, a1, a2) in enumerate(rows):
        y = 236 + i * 150
        b += lines("h3", X(0), y + 34, [(t, a1)]) + lines("h3", X(6), y + 34, [(f'<span class="slate">{s}</span>', a2)])
    for j, (text, at, cls) in enumerate(close):
        b += el(f"lead {cls}".strip(), X(0), 720 + 66 * j, text, at)
    return scene("dark", f"b{bid}-0.12", b)


# ================================================================== optional fact-check / sourced preset patterns

def disclaimer(beat="0", words=("prompted", "can", "treat", "check")):
    """Optional AI disclaimer opening card for sourced fact-check videos."""
    w = [f"b{beat}:{x}" for x in words]
    b = lines("h2", X(2), 150, [("This video was", "0.25"), ("generated with AI.", "0.37")])
    b += row(420, "How it was made", "It was prompted to cite accurate sources and to clearly label anything speculative.", w[0], vw=Wc(9))
    b += row(556, "What can go wrong", "AI can still get things wrong: misattributions, misread sources, or made-up details.", w[1], vw=Wc(9))
    b += row(692, "How to use it", "Treat this as a study guide and a starting point for your own research, not as an authoritative or accurate account.", w[2], vw=Wc(9))
    b += row(828, "Sources", "On screen throughout, and in full at the end.", w[3], vw=Wc(9))
    return scene("light", "0", b)


def verdict(bid, label, claim, status, cue="unproven", note=None):
    """A dark card that closes one claim: the claim, then its status in slate.
    note = (text, cue) adds one line underneath, for example who reported it."""
    return statement(bid, label, [(claim, None), (f'<span class="slate">{status}</span>', cue)], note=note, theme="dark")


def bottom_line(bid, rows, close=()):
    """Fact-check closing summary card."""
    return summary(bid, "Bottom line", rows, close=close)
