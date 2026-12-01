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
) -> str:
    """One graph as a single-line SVG string."""
    pad_l, pad_r, pad_t, pad_b = 34, 12, 12, 26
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
