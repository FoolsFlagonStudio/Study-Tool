"""Small SVG plotter for graph questions.

Graphs are drawn on the server so a problem's picture is part of the problem
(same seed, same graph) and needs no plotting library in the browser. Colors
come from CSS classes, so graphs follow the page's theme.
"""

from __future__ import annotations

import hashlib
import math
from collections.abc import Callable, Sequence

Tick = tuple[float, str]


def pi_ticks(lo: float, hi: float, step: float = math.pi / 2) -> list[Tick]:
    """Ticks at multiples of step (a fraction of pi), labeled like 3π/2."""
    from fractions import Fraction

    ticks = []
    k = math.ceil(lo / step - 1e-9)
    while k * step <= hi + 1e-9:
        frac = Fraction(step / math.pi).limit_denominator(12) * k
        if frac != 0:
            num, den = frac.numerator, frac.denominator
            top = ("-" if num < 0 else "") + ("" if abs(num) == 1 else str(abs(num))) + "π"
            ticks.append((k * step, top if den == 1 else f"{top}/{den}"))
        k += 1
    return ticks


def int_ticks(lo: float, hi: float, every: int = 1, label_every: int = 2) -> list[Tick]:
    out = []
    for v in range(math.ceil(lo), math.floor(hi) + 1):
        if v != 0 and v % every == 0:
            out.append((v, str(v) if v % label_every == 0 else ""))
    return out


def nice_ticks(lo: float, hi: float, target: int = 6) -> list[Tick]:
    """Evenly spaced ticks at a round step (1, 2, 2.5 or 5 times a power of ten),
    labeled with thousands separators."""
    span = (hi - lo) / target
    power = 10 ** math.floor(math.log10(span))
    step = next(m * power for m in (1, 2, 2.5, 5, 10) if m * power >= span)
    ticks, k = [], math.ceil(lo / step - 1e-9)
    while k * step <= hi + 1e-9:
        v = k * step
        if abs(v) > 1e-9:
            ticks.append((v, f"{v:,.0f}" if abs(v - round(v)) < 1e-9 else f"{v:g}"))
        k += 1
    return ticks


def _fmt(v: float) -> str:
    return f"{v:.1f}".rstrip("0").rstrip(".")


def plot(
    curves: Sequence[Callable[[float], float]],
    x_range: tuple[float, float],
    y_range: tuple[float, float],
    x_ticks: Sequence[Tick],
    y_ticks: Sequence[Tick],
    asymptotes: Sequence[float] = (),
    width: int = 440,
    height: int = 260,
    label: str = "Graph",
    x_title: str = "",
    y_title: str = "",
) -> str:
    """One graph as a single-line SVG string. Axis titles, when given, are
    printed along the bottom and up the left side."""
    pad_l, pad_r, pad_t, pad_b = 34, 12, 12, 26
    if y_title:  # room for the title plus the widest tick label beside it
        widest = max((len(text) for _, text in y_ticks), default=2)
        pad_l = max(pad_l, 10 + int(6.5 * widest)) + 18
    if x_title:
        pad_b += 14
    (x0, x1), (y0, y1) = x_range, y_range
    plot_w, plot_h = width - pad_l - pad_r, height - pad_t - pad_b

    def px(x):
        return pad_l + (x - x0) / (x1 - x0) * plot_w

    def py(y):
        return pad_t + (y1 - y) / (y1 - y0) * plot_h

    clip = "c" + hashlib.md5(f"{label}{x_range}{y_range}{len(curves)}{[c(0.37) if _safe(c, 0.37) else 0 for c in curves]}".encode()).hexdigest()[:8]
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">',
        f'<defs><clipPath id="{clip}"><rect x="{pad_l}" y="{pad_t}" width="{plot_w}" height="{plot_h}"/></clipPath></defs>',
    ]
    # grid and tick labels
    for x, text in x_ticks:
        if x0 < x < x1:
            parts.append(f'<line class="grid" x1="{_fmt(px(x))}" y1="{pad_t}" x2="{_fmt(px(x))}" y2="{pad_t + plot_h}"/>')
            if text:
                ty = min(max(py(0) + 14, pad_t + 12), pad_t + plot_h + 16)
                parts.append(f'<text class="tick" x="{_fmt(px(x))}" y="{_fmt(ty)}" text-anchor="middle">{text}</text>')
    for y, text in y_ticks:
        if y0 < y < y1:
            parts.append(f'<line class="grid" x1="{pad_l}" y1="{_fmt(py(y))}" x2="{pad_l + plot_w}" y2="{_fmt(py(y))}"/>')
            if text:
                tx = max(px(0) - 5, pad_l - 4) if x0 < 0 < x1 else pad_l - 4
                parts.append(f'<text class="tick" x="{_fmt(tx)}" y="{_fmt(py(y) + 4)}" text-anchor="end">{text}</text>')
    # axes
    if y0 <= 0 <= y1:
        parts.append(f'<line class="axis" x1="{pad_l}" y1="{_fmt(py(0))}" x2="{pad_l + plot_w}" y2="{_fmt(py(0))}"/>')
    if x0 <= 0 <= x1:
        parts.append(f'<line class="axis" x1="{_fmt(px(0))}" y1="{pad_t}" x2="{_fmt(px(0))}" y2="{pad_t + plot_h}"/>')
    if x_title:
        parts.append(f'<text class="axis-title" x="{_fmt(pad_l + plot_w / 2)}" y="{height - 4}" text-anchor="middle">{x_title}</text>')
    if y_title:
        cy = pad_t + plot_h / 2
        parts.append(f'<text class="axis-title" x="12" y="{_fmt(cy)}" text-anchor="middle" transform="rotate(-90 12 {_fmt(cy)})">{y_title}</text>')
    for a in asymptotes:
        if x0 < a < x1:
            parts.append(f'<line class="asym" x1="{_fmt(px(a))}" y1="{pad_t}" x2="{_fmt(px(a))}" y2="{pad_t + plot_h}"/>')
    # curves, broken at asymptotes and off-scale jumps
    span = y1 - y0
    n = 400
    for f in curves:
        segments, current, prev, prev_x = [], [], None, None
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            y = f(x) if _safe(f, x) else None
            if y is None or abs(y - (y0 + y1) / 2) > span * 4:
                if len(current) > 1:
                    segments.append(current)
                current, prev = [], None
                continue
            crossed = prev_x is not None and any(prev_x < a <= x for a in asymptotes)
            if prev is not None and (abs(y - prev) > span * 1.5 or crossed):
                if len(current) > 1:
                    segments.append(current)
                current = []
            current.append((px(x), py(y)))
            prev, prev_x = y, x
        if len(current) > 1:
            segments.append(current)
        for seg in segments:
            pts = " ".join(f"{_fmt(a)},{_fmt(b)}" for a, b in seg)
            parts.append(f'<polyline class="curve" clip-path="url(#{clip})" points="{pts}"/>')
    parts.append("</svg>")
    return "".join(parts)


def _safe(f, x) -> bool:
    try:
        v = f(x)
        return v is not None and math.isfinite(v)
    except (ValueError, ZeroDivisionError, OverflowError):
        return False


def panels(svgs: Sequence[str], names: Sequence[str]) -> str:
    """Several graphs side by side, each captioned (Graph A, Graph B, ...)."""
    cells = "".join(f'<div class="graph-panel"><span class="graph-name">{name}</span>{svg}</div>' for name, svg in zip(names, svgs))
    return f'<div class="graph-grid">{cells}</div>'


def triangle(
    angles: tuple[float, float, float],
    labels: dict[str, str],
    width: int = 380,
    height: int = 230,
    label: str = "Triangle ABC",
) -> str:
    """A triangle drawn to shape from its angles (degrees at A, B, C).

    labels maps "A", "B", "C" (angle values) and "a", "b", "c" (side lengths) to
    text; "?" marks what's being asked and is drawn in red pen. Side c is the base.
    """
    A, B, _ = (math.radians(t) for t in angles)
    c = 1.0
    b = c * math.sin(B) / math.sin(A + B)
    pts = {"A": (0.0, 0.0), "B": (c, 0.0), "C": (b * math.cos(A), b * math.sin(A))}
    xs = [p[0] for p in pts.values()]
    ys = [p[1] for p in pts.values()]
    pad = 44
    scale = min((width - 2 * pad) / (max(xs) - min(xs)), (height - 2 * pad) / max(max(ys), 1e-6))
    off_x = (width - scale * (max(xs) - min(xs))) / 2 - scale * min(xs)
    off_y = (height + scale * max(ys)) / 2

    def P(name):
        x, y = pts[name]
        return off_x + scale * x, off_y - scale * y

    cx = sum(P(n)[0] for n in "ABC") / 3
    cy = sum(P(n)[1] for n in "ABC") / 3
    parts = [f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">']
    poly = " ".join(f"{_fmt(P(n)[0])},{_fmt(P(n)[1])}" for n in "ABC")
    parts.append(f'<polygon class="tri" points="{poly}"/>')

    def text(x, y, body, cls, anchor="middle"):
        return f'<text class="{cls}" x="{_fmt(x)}" y="{_fmt(y)}" text-anchor="{anchor}" dominant-baseline="middle">{body}</text>'

    for n in "ABC":
        x, y = P(n)
        dx, dy = x - cx, y - cy
        norm = math.hypot(dx, dy) or 1
        parts.append(text(x + dx / norm * 16, y + dy / norm * 16, n, "vertex"))
        if labels.get(n):
            parts.append(text(x - dx / norm * 30, y - dy / norm * 30, labels[n], "ask" if labels[n] == "?" else "given"))
    for side, (p, q) in {"a": ("B", "C"), "b": ("A", "C"), "c": ("A", "B")}.items():
        if not labels.get(side):
            continue
        (x1, y1), (x2, y2) = P(p), P(q)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = mx - cx, my - cy
        norm = math.hypot(dx, dy) or 1
        parts.append(text(mx + dx / norm * 15, my + dy / norm * 15, labels[side], "ask" if labels[side] == "?" else "given"))
    parts.append("</svg>")
    return "".join(parts)
