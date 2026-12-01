"""Section 4, Module 13 - Graphs of Trigonometric Functions."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

import sympy as sp

from ..core.problem import Fill, Spec, generator
from .graphs import int_ticks, panels, pi_ticks, plot
from .trig import L

PI = sp.pi
FN = {"sin": math.sin, "cos": math.cos, "tan": math.tan,
      "cot": lambda t: math.cos(t) / math.sin(t), "sec": lambda t: 1 / math.cos(t), "csc": lambda t: 1 / math.sin(t)}


# ---------------------------------------------------------------- the model


@dataclass(frozen=True)
class Wave:
    """f(x) = A * fn(B x - C) + D, with the shift h = C / B stored directly."""

    fn: str
    A: sp.Expr
    B: sp.Expr
    h: sp.Expr  # phase shift C/B: positive means right
    D: sp.Expr

    @property
    def C(self) -> sp.Expr:
        return sp.nsimplify(self.B * self.h)

    @property
    def period(self) -> sp.Expr:
        base = PI if self.fn in ("tan", "cot") else 2 * PI
        return sp.nsimplify(base / abs(self.B))

    def __post_init__(self):
        # sympy arithmetic is slow; plotting calls this hundreds of times
        object.__setattr__(self, "_num", (float(self.A), float(self.B), float(self.B * self.h), float(self.D)))

    def __call__(self, x: float) -> float:
        a, b, c, d = self._num
        return a * FN[self.fn](b * x - c) + d

    def tex(self, name: str = "f(x)", var: str = "x") -> str:
        a = "" if self.A == 1 else "-" if self.A == -1 else L(self.A)
        b = "" if self.B == 1 else L(self.B)
        inner = f"{b}{var}"
        if self.C != 0:
            inner += f" - {L(self.C)}" if self.C > 0 else f" + {L(-self.C)}"
        d = "" if self.D == 0 else f" + {L(self.D)}" if self.D > 0 else f" - {L(-self.D)}"
        return f"{name} = {a}\\{self.fn}\\left({inner}\\right){d}"

    def same_as(self, other: Wave) -> bool:
        for i in range(29):
            x = -7.3 + 0.61 * i
            try:
                if abs(self(x) - other(x)) > 1e-6:
                    return False
            except (ZeroDivisionError, ValueError):
                continue
        return True

    def asymptotes(self, lo: float, hi: float) -> list[float]:
        if self.fn in ("sin", "cos"):
            return []
        T = float(self.period)
        if self.fn in ("sec", "csc"):  # asymptotes every half period
            start = float(self.h) + (T / 4 if self.fn == "sec" else 0)
            T = T / 2
        else:
            start = float(self.h) + (T / 2 if self.fn == "tan" else 0)
        k = math.ceil((lo - start) / T)
        out = []
        while start + k * T <= hi:
            out.append(start + k * T)
            k += 1
        return out


def int_wave(rng: random.Random, fn: str | None = None) -> Wave:
    """A sinusoid on an integer grid, like the course's graphs: period 4-12, whole-number shifts."""
    T = rng.choice([4, 6, 8, 10, 12])
    h = rng.choice([0, 0] + [v for v in range(-T // 2 + 1, T // 2) if v != 0])
    A = rng.choice([1, 2, 3, 4, 5]) * rng.choice([1, 1, -1])
    D = rng.randint(-4, 4)
    return Wave(fn or rng.choice(["sin", "cos"]), sp.Integer(A), 2 * PI / T, sp.Integer(h), sp.Integer(D))


def pi_wave(rng: random.Random, fn: str | None = None) -> Wave:
    """A sinusoid with a period that's a multiple of pi and a shift that's a fraction of pi."""
    B = rng.choice([sp.Integer(1), sp.Integer(1), sp.Integer(2), sp.Rational(1, 2), sp.Integer(3)])
    T = 2 * PI / B
    # keep the shift under half a period, so the simplest equation is the expected one
    h = rng.choice([v for v in [0, 0, PI / 4, -PI / 4, PI / 2, -PI / 2, PI / 3, -PI / 6, PI / 6, PI] if abs(v) < T / 2])
    A = rng.choice([1, 2, 3, sp.Rational(1, 2)]) * rng.choice([1, 1, -1])
    D = rng.randint(-3, 3)
    return Wave(fn or rng.choice(["sin", "cos"]), sp.nsimplify(A), B, sp.nsimplify(h), sp.Integer(D))


def tan_wave(rng: random.Random, fn: str | None = None) -> Wave:
    T = rng.choice([2, 4, 6, 8, 10, 12])
    h = rng.choice([0] + [v for v in range(-T // 2 + 1, T // 2) if v != 0])
    D = rng.randint(-6, 6)
    return Wave(fn or rng.choice(["tan", "cot"]), sp.Integer(1), PI / T, sp.Integer(h), sp.Integer(D))


def draw(waves: list[Wave], label: str = "Graph", integer: bool | None = None, like: Wave | None = None) -> str:
    """Graph the waves. Pass like= to frame the graph for that wave (so a set of choices shares one frame)."""
    w = like or waves[0]
    waves_for_frame = [w] if like else waves
    if integer is None:
        integer = not w.period.has(PI)
    T = float(w.period)
    frame = waves_for_frame + ([] if not like else [v for v in waves])
    lo_y = min(float(v.D) - abs(float(v.A)) for v in frame)
    hi_y = max(float(v.D) + abs(float(v.A)) for v in frame)
    if w.fn in ("tan", "cot", "sec", "csc"):
        lo_y, hi_y = min(float(v.D) for v in frame) - 5, max(float(v.D) for v in frame) + 5
    lo_y, hi_y = min(lo_y, 0) - 1, max(hi_y, 0) + 1
    if integer:
        reach = max(T * 1.25, abs(float(w.h)) + T, 6)
        x_range = (-reach, reach)
        x_t = int_ticks(*x_range, every=1, label_every=2 if reach < 14 else 4)
    else:
        reach = min(max(T * 1.5, math.pi), 4 * math.pi)
        x_range = (-reach, reach)
        if T < math.pi:
            step = T / 2
        else:
            step = math.pi / 2 if reach <= 2.1 * math.pi else math.pi
        x_t = pi_ticks(*x_range, step=step)
    y_t = int_ticks(lo_y, hi_y, every=1, label_every=1 if hi_y - lo_y <= 10 else 2)
    asym = w.asymptotes(*x_range) if len(waves) == 1 else []
    return plot(waves, x_range, (lo_y, hi_y), x_t, y_t, asymptotes=asym, label=label)


def shift_text(h) -> str:
    if h == 0:
        return "no phase shift"
    return f"${L(abs(h))}$ unit{'s' if abs(h) != 1 else ''} to the {'right' if h > 0 else 'left'}"


def unique_waves(answer: Wave, candidates: list[Wave], need: int = 3) -> list[Wave]:
    out: list[Wave] = []
    for c in candidates:
        if c.A == 0 or c.B == 0 or c.same_as(answer) or any(c.same_as(o) for o in out):
            continue
        out.append(c)
        if len(out) == need:
            break
    return out


def wave_mistakes(w: Wave) -> list[Wave]:
    """Graphs a student gets by making one common mistake."""
    other = {"sin": "cos", "cos": "sin", "tan": "cot", "cot": "tan"}[w.fn]
    return [
        Wave(other, w.A, w.B, w.h, w.D),  # wrong function
        Wave(w.fn, -w.A, w.B, w.h, w.D),  # missed the reflection
        Wave(w.fn, w.A, w.B, -w.h, w.D) if w.h != 0 else Wave(w.fn, w.A, w.B, w.period / 4, w.D),  # shift the wrong way
        Wave(w.fn, w.A, w.B, w.h, -w.D) if w.D != 0 else Wave(w.fn, w.A, w.B, w.h, w.D + 2),  # midline sign
        Wave(w.fn, w.A, w.B * 2, w.h, w.D),  # period off by a factor of 2
        Wave(w.fn, w.A, w.B / 2, w.h, w.D),
        Wave(w.fn, w.A * 2 if abs(w.A) < 3 else w.A / 2, w.B, w.h, w.D),  # full height instead of amplitude
        Wave(w.fn, w.D if w.D not in (0, w.A) else w.A + 1, w.B, w.h, w.A),  # A and D swapped
    ]


# ---------------------------------------------------------------- 1. the six graphs

PARENT_FACTS = {
    #        period      range                                       asymptotes                    x-intercepts                 y-intercept
    "sin": ("$2\\pi$", "$[-1, 1]$", "none", "$x = \\pi k$", "$0$"),
    "cos": ("$2\\pi$", "$[-1, 1]$", "none", "$x = \\frac{\\pi}{2} + \\pi k$", "$1$"),
    "tan": ("$\\pi$", "$(-\\infty, \\infty)$", "$x = \\frac{\\pi}{2} + \\pi k$", "$x = \\pi k$", "$0$"),
    "cot": ("$\\pi$", "$(-\\infty, \\infty)$", "$x = \\pi k$", "$x = \\frac{\\pi}{2} + \\pi k$", "none"),
    "sec": ("$2\\pi$", "$(-\\infty, -1] \\cup [1, \\infty)$", "$x = \\frac{\\pi}{2} + \\pi k$", "none", "$1$"),
    "csc": ("$2\\pi$", "$(-\\infty, -1] \\cup [1, \\infty)$", "$x = \\pi k$", "none", "none"),
}
NAMES = {"sin": "sine", "cos": "cosine", "tan": "tangent", "cot": "cotangent", "sec": "secant", "csc": "cosecant"}
LOOKS = {
    "sin": "Smooth wave through the origin, rising first, between $-1$ and $1$.",
    "cos": "Smooth wave starting at its maximum $(0, 1)$, between $-1$ and $1$.",
    "tan": "Rising S-curves through the origin, with asymptotes at $\\pm\\frac{\\pi}{2}$.",
    "cot": "Falling curves, with asymptotes at $0$ and $\\pi$ - no $y$-intercept.",
    "sec": "U-shapes opening up and down, touching $y = 1$ at $x = 0$; asymptotes where $\\cos x = 0$.",
    "csc": "U-shapes opening up and down, asymptotes at multiples of $\\pi$ (where $\\sin x = 0$).",
}


@generator("trig-graph-identify", "Recognizing the six trig graphs")
def trig_graph_identify(rng: random.Random) -> Spec:
    fn = rng.choice(list(NAMES))
    w = Wave(fn, sp.Integer(1), sp.Integer(1), sp.Integer(0), sp.Integer(0))
    lo = -2 * math.pi - 0.3
    svg = plot([w], (lo, -lo), (-3.5, 3.5), pi_ticks(lo, -lo, math.pi / 2), int_ticks(-3.5, 3.5, 1, 1), asymptotes=w.asymptotes(lo, -lo), label="Graph of a trig function")
    return Spec(
        prompt="Which function is graphed? Dashed red lines are vertical asymptotes.",
        answer=f"$y = \\{fn} x$",
        kind="choice",
        choices=[f"$y = \\{f} x$" for f in NAMES],
        figure=svg,
        explanation=LOOKS[fn] + " "
        + {"sin": "Cosine looks the same but starts at its max.", "cos": "Sine looks the same but starts at the origin.",
           "tan": "Cotangent's curves fall instead, and its asymptotes are at multiples of $\\pi$.", "cot": "Tangent's curves rise, and pass through the origin.",
           "sec": "Cosecant has the same U-shapes, but its asymptotes are at $0, \\pi, \\dots$ (where sine is 0).", "csc": "Secant has the same U-shapes, but touches $(0, 1)$ - its asymptotes are where cosine is 0."}[fn],
    )


@generator("trig-graph-features", "Features of the six trig graphs")
def trig_graph_features(rng: random.Random) -> Spec:
    variant = rng.choice(["chart", "chart", "which"])
    order = rng.sample(list(NAMES), 6)
    if variant == "chart":
        cols = rng.choice([(0, 1), (2, 3), (0, 2)])
        heads = ["Period", "Range", "Vertical asymptotes", "$x$-intercepts", "$y$-intercept"]
        rows = [[f"$y = \\{f} x$", None, None] for f in order]
        answers = [PARENT_FACTS[f][c] for f in order for c in cols]
        return Spec(
            prompt="Fill in the chart for the six parent trig functions. (Tiles can be used more than once.)",
            answer="",
            kind="fill",
            fill=Fill(["Function", heads[cols[0]], heads[cols[1]]], rows, answers, reusable=True, extras=["$4\\pi$", "$[0, 1]$", "$x = 2\\pi k$"]),
            explanation="Sine, cosine, secant, and cosecant repeat every $2\\pi$; tangent and cotangent every $\\pi$. "
            "Sine and cosine stay in $[-1, 1]$, so their reciprocals secant and cosecant never get *inside* $(-1, 1)$. "
            "A function has a vertical asymptote where it divides by zero: $\\tan$ and $\\sec$ divide by $\\cos x$ (zero at $\\frac{\\pi}{2} + \\pi k$); $\\cot$ and $\\csc$ divide by $\\sin x$ (zero at $\\pi k$).",
        )
    props = [
        ("has vertical asymptotes at $x = 0, \\pm\\pi, \\pm 2\\pi, \\dots$", {"cot", "csc"}),
        ("has vertical asymptotes at $x = \\pm\\frac{\\pi}{2}, \\pm\\frac{3\\pi}{2}, \\dots$", {"tan", "sec"}),
        ("has $x$-intercepts at $0, \\pm\\pi, \\pm 2\\pi, \\dots$", {"sin", "tan"}),
        ("has period $\\pi$", {"tan", "cot"}),
        ("has range $[-1, 1]$", {"sin", "cos"}),
        ("never takes a value between $-1$ and $1$", {"sec", "csc"}),
        ("passes through $(0, 1)$", {"cos", "sec"}),
        ("has no $x$-intercepts", {"sec", "csc"}),
        ("decreases between each pair of asymptotes", {"cot"}),
        ("increases between each pair of asymptotes", {"tan"}),
    ]
    text, yes = rng.choice(props)
    answer = rng.choice(sorted(yes))
    wrong = [f for f in NAMES if f not in yes]
    picks = rng.sample(wrong, 3)
    return Spec(
        prompt=f"Which function {text}?",
        answer=NAMES[answer].capitalize(),
        kind="choice",
        distractors=[NAMES[f].capitalize() for f in picks],
        explanation="Of the six, " + " and ".join(NAMES[f] for f in sorted(yes)) + f" {'have' if len(yes) > 1 else 'has'} this. "
        + "Vertical asymptotes come from dividing by zero: $\\tan, \\sec$ divide by $\\cos x$; $\\cot, \\csc$ divide by $\\sin x$.",
    )


# ---------------------------------------------------------------- 2. amplitude, period, shift, midline


@generator("sinusoid-features", "Amplitude, period, phase shift, midline")
def sinusoid_features(rng: random.Random) -> Spec:
    w = int_wave(rng) if rng.random() < 0.55 else pi_wave(rng)
    ask = rng.choice(["amplitude", "period", "shift", "shift", "midline", "max"])
    eq = f"${w.tex()}$"
    if ask == "amplitude":
        val = abs(w.A)
        return Spec(
            prompt=f"What is the amplitude of {eq}?",
            answer=f"${L(val)}$",
            kind="numbers",
            expected=[val],
            distractors=[f"${L(v)}$" for v in dict.fromkeys([2 * val, w.A if w.A < 0 else val + abs(w.D) if w.D else val + 1, abs(w.D) if w.D not in (0, val) else val + 2, w.period]) if v != val],
            input_hint="e.g. 3",
            explanation=f"The amplitude is $|A| = |{L(w.A)}| = {L(val)}$ - the distance from the midline up to a peak. It's never negative; a negative $A$ just flips the graph.",
        )
    if ask == "period":
        val = w.period
        return Spec(
            prompt=f"What is the period of {eq}?",
            answer=f"${L(val)}$",
            kind="numbers",
            expected=[val],
            distractors=[f"${L(v)}$" for v in dict.fromkeys([sp.nsimplify(w.B), sp.nsimplify(PI / w.B), sp.nsimplify(2 * PI * w.B), sp.nsimplify(val * 2)]) if sp.simplify(v - val) != 0],
            input_hint="e.g. 8 or pi",
            explanation=f"$T = \\frac{{2\\pi}}{{|B|}} = \\frac{{2\\pi}}{{{L(w.B)}}} = {L(val)}$.",
        )
    if ask == "shift":
        right = shift_text(w.h)
        wrong = [shift_text(-w.h), shift_text(w.C) if w.C != w.h else shift_text(w.h * 2), shift_text(-w.C) if w.C != w.h else shift_text(-2 * w.h), "no phase shift",
                 shift_text(w.D) if w.D else shift_text(w.h + 1), shift_text(w.period / 4), shift_text(-w.period / 4)]
        return Spec(
            prompt=f"Describe the phase shift of {eq}.",
            answer=right,
            kind="choice",
            distractors=[t for t in dict.fromkeys(wrong) if t != right][:4],
            explanation=(f"Write the inside as $Bx - C$: $B = {L(w.B)}$ and $C = {L(w.C)}$. The phase shift is $\\frac{{C}}{{B}} = {L(w.h)}$"
                         + (f": {'positive, so right' if w.h > 0 else 'negative, so left'}." if w.h != 0 else ", so there's no shift.")
                         + (" Watch out: $x + c$ inside means $C$ is negative, so the shift is to the left." if w.h < 0 else "")),
        )
    if ask == "midline":
        return Spec(
            prompt=f"What is the midline of {eq}?",
            answer=f"$y = {L(w.D)}$",
            kind="numbers",
            expected=[w.D],
            distractors=[f"$y = {L(v)}$" for v in dict.fromkeys([-w.D, w.A, w.D + abs(w.A), w.D - abs(w.A)]) if v != w.D],
            input_hint="y = -3",
            explanation=f"The midline is $y = D = {L(w.D)}$: the horizontal line the wave is centered on.",
        )
    top = w.D + abs(w.A)
    bottom = w.D - abs(w.A)
    want_max = rng.random() < 0.5
    val = top if want_max else bottom
    return Spec(
        prompt=f"What is the {'maximum' if want_max else 'minimum'} value of {eq}?",
        answer=f"${L(val)}$",
        kind="numbers",
        expected=[val],
        distractors=[f"${L(v)}$" for v in dict.fromkeys([bottom if want_max else top, w.D + w.A if w.A < 0 and want_max else abs(w.A), w.D, 1 if want_max else -1]) if v != val],
        input_hint="e.g. 7",
        explanation=f"The wave goes $|A| = {L(abs(w.A))}$ above and below the midline $y = {L(w.D)}$: maximum ${L(top)}$, minimum ${L(bottom)}$."
        + (" (A negative $A$ doesn't change the max and min - it only changes where the wave starts.)" if w.A < 0 else ""),
    )


@generator("transformation-chart", "Reading a transformed function")
def transformation_chart(rng: random.Random) -> Spec:
    if rng.random() < 0.35:
        rows = [["Amplitude", None], ["Period of $\\sin$, $\\cos$", None], ["Period of $\\tan$, $\\cot$", None], ["Phase shift", None], ["Midline", None]]
        answers = ["$|A|$", "$\\frac{2\\pi}{|B|}$", "$\\frac{\\pi}{|B|}$", "$\\frac{C}{B}$", "$y = D$"]
        return Spec(
            prompt="For $f(x) = A\\sin(Bx - C) + D$ and its cousins, fill in what each feature comes from.",
            answer="",
            kind="fill",
            fill=Fill(["Feature", "Formula"], rows, answers, extras=["$\\frac{B}{C}$", "$2\\pi B$", "$C$", "$|D|$"]),
            explanation="$A$ stretches vertically (amplitude $|A|$, and a negative $A$ reflects). $B$ squeezes horizontally: a full cycle takes $\\frac{2\\pi}{|B|}$ for sine and cosine, $\\frac{\\pi}{|B|}$ for tangent and cotangent. "
            "The phase shift is $\\frac{C}{B}$ (right when positive). $D$ moves the midline to $y = D$.",
        )
    w = int_wave(rng) if rng.random() < 0.6 else pi_wave(rng)
    rows = [["Amplitude", None], ["Period", None], ["Phase shift", None], ["Midline", None], ["Range", None]]
    lo, hi = w.D - abs(w.A), w.D + abs(w.A)
    answers = [f"${L(abs(w.A))}$", f"${L(w.period)}$", shift_text(w.h).replace(" units", "").replace(" unit", "") if w.h else "none", f"$y = {L(w.D)}$", f"$[{L(lo)}, {L(hi)}]$"]
    extras = [f"${L(sp.nsimplify(w.B))}$" if sp.nsimplify(w.B) != abs(w.A) else f"${L(w.period * 2)}$",
              (shift_text(-w.h) if w.h else shift_text(1)).replace(" units", "").replace(" unit", ""),
              f"$y = {L(-w.D)}$" if w.D else f"$y = {L(w.A)}$",
              f"$[{L(-1)}, {L(1)}]$" if (lo, hi) != (-1, 1) else "$[0, 2]$"]
    extras = [e for e in extras if e not in answers]
    return Spec(
        prompt=f"Fill in the features of ${w.tex()}$.",
        answer="",
        kind="fill",
        fill=Fill(["Feature", "Value"], rows, answers, extras=extras),
        explanation=f"$A = {L(w.A)}$, $B = {L(w.B)}$, $C = {L(w.C)}$, $D = {L(w.D)}$. Amplitude $|A| = {L(abs(w.A))}$; period $\\frac{{2\\pi}}{{|B|}} = {L(w.period)}$; "
        f"phase shift $\\frac{{C}}{{B}} = {L(w.h)}$; midline $y = {L(w.D)}$; range $[D - |A|, D + |A|] = [{L(lo)}, {L(hi)}]$.",
    )


# ---------------------------------------------------------------- 3-4. graphs <-> equations

LETTERS = ["Graph A", "Graph B", "Graph C", "Graph D"]


@generator("sinusoid-graph-match", "Matching equations to graphs")
def sinusoid_graph_match(rng: random.Random) -> Spec:
    w = int_wave(rng) if rng.random() < 0.6 else pi_wave(rng)
    others = unique_waves(w, rng.sample(wave_mistakes(w), len(wave_mistakes(w))))
    waves = [w, *others]
    rng.shuffle(waves)
    integer = not w.period.has(PI)
    figure = panels([draw([v], label=name, integer=integer, like=w) for v, name in zip(waves, LETTERS)], LETTERS[: len(waves)])
    right = LETTERS[waves.index(w)]
    return Spec(
        prompt=f"Which graph shows ${w.tex()}$?",
        answer=right,
        kind="choice",
        choices=LETTERS[: len(waves)],
        figure=figure,
        explanation=f"Check one feature at a time. Midline $y = {L(w.D)}$; amplitude ${L(abs(w.A))}$, so it runs from ${L(w.D - abs(w.A))}$ to ${L(w.D + abs(w.A))}$; "
        f"period ${L(w.period)}$; {'no phase shift' if w.h == 0 else f'shifted ${L(abs(w.h))}$ to the ' + ('right' if w.h > 0 else 'left')}. "
        + ("Cosine starts a cycle at a peak" if w.fn == "cos" else "Sine starts a cycle on the midline going up")
        + (" - but $A < 0$ flips it, so it starts at a low point." if w.A < 0 and w.fn == "cos" else " - but $A < 0$ flips it, so it starts going down." if w.A < 0 else ".")
        + f" Only {right} has all of these.",
    )


def from_graph_steps(w: Wave) -> str:
    top, bottom = w.D + abs(w.A), w.D - abs(w.A)
    start = {
        ("sin", 1): "crossing the midline going up", ("sin", -1): "crossing the midline going down",
        ("cos", 1): "at a maximum", ("cos", -1): "at a minimum",
    }[(w.fn, 1 if w.A > 0 else -1)]
    return (
        f"Midline: halfway between the max ${L(top)}$ and min ${L(bottom)}$, so $D = {L(w.D)}$. "
        f"Amplitude: ${L(top)} - {L(w.D)} = {L(abs(w.A))}$. "
        f"Period: one full cycle takes ${L(w.period)}$, so $B = \\frac{{2\\pi}}{{{L(w.period)}}} = {L(w.B)}$. "
        f"A cycle starts {start} at $x = {L(w.h)}$, so this is {'a' if w.A > 0 else 'a reflected'} {NAMES[w.fn]} with phase shift $\\frac{{C}}{{B}} = {L(w.h)}$"
        + (f" and $C = B \\cdot {L(w.h)} = {L(w.C)}$." if w.h != 0 else ".")
    )


@generator("sinusoid-from-graph", "Finding a sinusoid's equation from its graph")
def sinusoid_from_graph(rng: random.Random) -> Spec:
    w = int_wave(rng) if rng.random() < 0.7 else pi_wave(rng)
    figure = draw([w], label="Graph of a sinusoid")
    ask = rng.choice(["equation", "equation", "equation", "amplitude", "period", "midline"])
    if ask == "equation":
        others = unique_waves(w, wave_mistakes(w))
        return Spec(
            prompt="Which equation matches this graph?",
            answer=f"${w.tex()}$",
            kind="choice",
            distractors=[f"${o.tex()}$" for o in others],
            figure=figure,
            explanation=from_graph_steps(w) + f" So ${w.tex()}$.",
        )
    if ask == "amplitude":
        val = abs(w.A)
        return Spec(
            prompt="What is the amplitude of the graphed function?",
            answer=f"${L(val)}$", kind="numbers", expected=[val],
            distractors=[f"${L(v)}$" for v in dict.fromkeys([2 * val, w.D + val, val + 1]) if v != val and v > 0],
            figure=figure, input_hint="e.g. 3",
            explanation=f"The max is ${L(w.D + val)}$ and the min is ${L(w.D - val)}$. Amplitude is half the distance: $\\frac{{{L(w.D + val)} - ({L(w.D - val)})}}{{2}} = {L(val)}$.",
        )
    if ask == "period":
        val = w.period
        return Spec(
            prompt="What is the period of the graphed function?",
            answer=f"${L(val)}$", kind="numbers", expected=[val],
            distractors=[f"${L(v)}$" for v in dict.fromkeys([val / 2, val * 2, sp.nsimplify(w.B)]) if sp.simplify(v - val) != 0],
            figure=figure, input_hint="e.g. 8 or 2pi",
            explanation=f"Measure from one peak to the next (or any point to where the pattern repeats): ${L(val)}$. Peak to trough is only half a period.",
        )
    return Spec(
        prompt="What is the midline of the graphed function?",
        answer=f"$y = {L(w.D)}$", kind="numbers", expected=[w.D],
        distractors=[f"$y = {L(v)}$" for v in dict.fromkeys([w.D + abs(w.A), w.D - abs(w.A), -w.D if w.D else 1]) if v != w.D],
        figure=figure, input_hint="y = 2",
        explanation=f"The midline is halfway between the max ${L(w.D + abs(w.A))}$ and the min ${L(w.D - abs(w.A))}$: $y = {L(w.D)}$.",
    )


# ---------------------------------------------------------------- 5. domain and range


@generator("sinusoid-range", "Domain and range of sinusoids")
def sinusoid_range(rng: random.Random) -> Spec:
    w = int_wave(rng) if rng.random() < 0.6 else pi_wave(rng)
    if rng.random() < 0.2:
        return Spec(
            prompt=f"What is the domain of ${w.tex()}$?",
            answer="$(-\\infty, \\infty)$",
            kind="choice",
            distractors=list(dict.fromkeys([f"$[{L(w.D - abs(w.A))}, {L(w.D + abs(w.A))}]$", f"$[0, {L(w.period)}]$", "$[-1, 1]$", "$[0, \\infty)$"])),
            explanation="Sine and cosine accept any input, and stretching or shifting doesn't change that: the domain is all real numbers.",
        )
    lo, hi = w.D - abs(w.A), w.D + abs(w.A)
    wrong = [(w.D - w.A, w.D + w.A) if w.A < 0 else (w.A - w.D, w.A + w.D), (-1, 1), (lo - abs(w.A), hi + abs(w.A)), (w.D, hi)]
    return Spec(
        prompt=f"What is the range of ${w.tex()}$? Use interval notation.",
        answer=f"$[{L(lo)}, {L(hi)}]$",
        kind="numbers",
        expected=[lo, hi],
        ordered=True,
        distractors=[f"$[{L(a)}, {L(b)}]$" for a, b in dict.fromkeys(wrong) if (a, b) != (lo, hi) and a <= b],
        input_hint="[low, high], e.g. [4, 12]",
        explanation=f"Midline $D = {L(w.D)}$, amplitude $|A| = {L(abs(w.A))}$. Lowest: $D - |A| = {L(lo)}$. Highest: $D + |A| = {L(hi)}$. Range: $[{L(lo)}, {L(hi)}]$."
        + (" Use $|A|$, not $A$ - with a negative $A$, $D + A$ would be the minimum." if w.A < 0 else ""),
    )


# ---------------------------------------------------------------- 6. models


@generator("sinusoid-applications", "Sinusoidal models")
def sinusoid_applications(rng: random.Random) -> Spec:
    story = rng.choice(["wheel", "spring", "swing", "ripples", "tide"])
    if story == "wheel":
        r, c, T = rng.choice([(20, 25, 4), (30, 35, 6), (40, 45, 8), (25, 28, 5), (50, 54, 10)])
        A, D, B, fn = sp.Integer(-r), sp.Integer(c), 2 * PI / T, "cos"
        var = "t"
        text = f"A Ferris wheel has radius {r} m, its center is {c} m above the ground, and it makes one full turn every {T} minutes. A rider boards at the bottom at $t = 0$. Model their height $h(t)$ in meters."
        why = f"Lowest ${c - r}$, highest ${c + r}$: amplitude ${r}$, midline $D = {c}$. One turn takes {T} minutes, so $B = \\frac{{2\\pi}}{{{T}}} = {L(B)}$. Starting at the bottom means a cosine flipped upside down: $A = -{r}$."
    elif story == "spring":
        top, bottom, s = rng.choice([(-1, -7, 2), (-2, -10, 3), (-3, -9, 1), (-1, -5, 2), (-4, -12, 4)])
        A = sp.Rational(top - bottom, 2)
        D = sp.Rational(top + bottom, 2)
        B, fn, var = 2 * PI / (2 * s), "cos", "t"
        text = f"A weight on a spring bobs between {top} in and {bottom} in relative to its board. It starts at the top ({top} in) at $t = 0$ and first reaches the bottom at $t = {s}$ s. Model its position $y(t)$."
        why = f"Amplitude $\\frac{{{top} - ({bottom})}}{{2}} = {L(A)}$; midline $\\frac{{{top} + ({bottom})}}{{2}} = {L(D)}$. Top to bottom is half a cycle, so the period is ${2 * s}$ s and $B = {L(B)}$. It starts at the top, so use cosine with $A > 0$."
    elif story == "swing":
        low, high, n = rng.choice([(3, 8, 15), (2, 7, 20), (2, 6, 12), (3, 9, 10), (1, 5, 30)])
        A, D = sp.Rational(high - low, 2), sp.Rational(high + low, 2)
        T = sp.Rational(60, n)
        B, fn, var = 2 * PI / T, "cos", "t"
        text = f"A child on a swing is {low} ft off the ground at the lowest point and {high} ft at the highest. The swing makes {n} full cycles per minute, and the child is released from the highest point at $t = 0$ (seconds). Model the height $h(t)$."
        why = f"Amplitude $\\frac{{{high} - {low}}}{{2}} = {L(A)}$; midline $\\frac{{{high} + {low}}}{{2}} = {L(D)}$. Period $\\frac{{60}}{{{n}}} = {L(T)}$ s, so $B = \\frac{{2\\pi}}{{{L(T)}}} = {L(B)}$. Released at the top: cosine, $A > 0$."
    elif story == "ripples":
        a, L_ = rng.choice([(4, 7), (3, 5), (2, 9), (5, 12), (6, 8)])
        A, D, B, fn, var = sp.Integer(a), sp.Integer(0), 2 * PI / L_, "sin", "x"
        text = f"Sand ripples rise {a} cm above the flat sand and dip {a} cm below it, with {L_} cm from one crest to the next. Starting at a point on the level sand where the ripple is rising, model the height $h(x)$."
        why = f"Amplitude ${a}$, midline $0$ (level sand). Crest to crest is the period, {L_} cm, so $B = {L(B)}$. Starting on the midline going up: sine with $A > 0$."
    else:
        high, low, t0 = rng.choice([(9, 1, 2), (11, 3, 4), (8, 2, 1), (10, 4, 3), (12, 2, 5)])
        A, D = sp.Rational(high - low, 2), sp.Rational(high + low, 2)
        B, fn, var = PI / 6, "cos", "t"
        text = f"High tide is {high} ft at {t0}:00 a.m. and the next low tide, 6 hours later, is {low} ft. Let $t$ be hours after midnight. Model the depth $d(t)$."
        why = f"Amplitude $\\frac{{{high} - {low}}}{{2}} = {L(A)}$; midline ${L(D)}$. High to low is half a cycle, so the period is 12 hours and $B = \\frac{{2\\pi}}{{12}} = \\frac{{\\pi}}{{6}}$. A high point at $t = {t0}$: cosine shifted right ${t0}$, so $C = \\frac{{\\pi}}{{6}} \\cdot {t0} = {L(PI / 6 * t0)}$."
        w = Wave(fn, A, B, sp.Integer(t0), D)
    if story != "tide":
        w = Wave(fn, A, B, sp.Integer(0), D)
    name = {"wheel": "h(t)", "spring": "y(t)", "swing": "h(t)", "ripples": "h(x)", "tide": "d(t)"}[story]
    tex = w.tex(name, var)
    ask = rng.choice(["equation", "equation", "amplitude", "midline", "period"])
    if ask == "equation":
        others = unique_waves(w, wave_mistakes(w) + [Wave(fn, w.A, w.period, w.h, w.D)])

        return Spec(prompt=text, answer=f"${tex}$", kind="choice", distractors=[f"${o.tex(name, var)}$" for o in others], explanation=why)
    if ask == "amplitude":
        return Spec(prompt=text.rsplit(".", 1)[0] + ". What is the amplitude?", answer=f"${L(abs(w.A))}$", kind="numbers", expected=[abs(w.A)],
                    distractors=[f"${L(v)}$" for v in dict.fromkeys([2 * abs(w.A), w.D, abs(w.A) + 1]) if v != abs(w.A) and v != 0], input_hint="e.g. 2.5", explanation=why)
    if ask == "midline":
        return Spec(prompt=text.rsplit(".", 1)[0] + ". What is the midline (vertical shift $D$)?", answer=f"${L(w.D)}$", kind="numbers", expected=[w.D],
                    distractors=[f"${L(v)}$" for v in dict.fromkeys([w.D + abs(w.A), abs(w.A), w.D - abs(w.A), w.D + 1]) if v != w.D], input_hint="e.g. 5.5", explanation=why)
    return Spec(prompt=text.rsplit(".", 1)[0] + ". What is $B$?", answer=f"${L(w.B)}$", kind="numbers", expected=[w.B],
                distractors=[f"${L(v)}$" for v in dict.fromkeys([w.period, sp.nsimplify(PI / w.period), sp.nsimplify(4 * PI / w.period)]) if sp.simplify(v - w.B) != 0],
                input_hint="e.g. pi/2", explanation=why + " (B is $\\frac{2\\pi}{\\text{period}}$, not the period itself.)")


# ---------------------------------------------------------------- 7-8. tangent and cotangent


def tan_asymptote(w: Wave) -> sp.Expr:
    return w.h + (w.period / 2 if w.fn == "tan" else 0)


def domain_text(a, T) -> str:
    return f"$x \\neq {L(a)} + {L(T)}k$" if a != 0 else f"$x \\neq {L(T)}k$"


@generator("tan-cot-features", "Tangent and cotangent transformations")
def tan_cot_features(rng: random.Random) -> Spec:
    w = tan_wave(rng)
    ask = rng.choice(["period", "shift", "asymptote"])
    eq = f"${w.tex()}$"
    if ask == "period":
        return Spec(
            prompt=f"What is the period of {eq}?",
            answer=f"${L(w.period)}$", kind="numbers", expected=[w.period],
            distractors=[f"${L(v)}$" for v in dict.fromkeys([2 * w.period, w.period / 2, sp.nsimplify(w.B)]) if v != w.period],
            input_hint="e.g. 6",
            explanation=f"Tangent and cotangent repeat every $\\pi$, so $T = \\frac{{\\pi}}{{|B|}} = \\frac{{\\pi}}{{{L(w.B)}}} = {L(w.period)}$. (Using $2\\pi$ here is the classic mistake - that's for sine and cosine.)",
        )
    if ask == "shift":
        return Spec(
            prompt=f"What is the phase shift $\\frac{{C}}{{B}}$ of {eq}? (Positive means right.)",
            answer=f"${L(w.h)}$", kind="numbers", expected=[w.h],
            distractors=[f"${L(v)}$" for v in dict.fromkeys([-w.h, w.C, w.h + w.period / 2, w.D]) if v != w.h],
            input_hint="e.g. -4",
            explanation=f"$B = {L(w.B)}$ and $C = {L(w.C)}$, so $\\frac{{C}}{{B}} = {L(w.h)}$.",
        )
    a = tan_asymptote(w)
    T = w.period
    right = domain_text(a, T)
    other = domain_text(w.h + (T / 2 if w.fn == "cot" else 0), T)
    wrong = [other, domain_text(a, 2 * T), domain_text(-a, T) if a % T != (-a) % T else domain_text(a + T / 4, T), domain_text(a + w.D, T) if w.D and (w.D % T) else domain_text(a, T / 2)]
    return Spec(
        prompt=f"Where are the vertical asymptotes of {eq}? ($k$ is any integer.)",
        answer=right.replace("\\neq", "="),
        kind="choice",
        distractors=[t.replace("\\neq", "=") for t in dict.fromkeys(wrong) if t != right],
        explanation=f"Phase shift $\\frac{{C}}{{B}} = {L(w.h)}$, period $\\frac{{\\pi}}{{{L(w.B)}}} = {L(T)}$. "
        + (f"Tangent's asymptotes sit half a period from the center of each curve: ${L(w.h)} + \\frac{{{L(T)}}}{{2}} = {L(a)}$, then every ${L(T)}$."
           if w.fn == "tan" else f"Cotangent's asymptotes are at the start of each cycle: $x = {L(w.h)}$, then every ${L(T)}$.")
        + " The vertical shift doesn't move asymptotes.",
    )


def tan_mistakes(w: Wave) -> list[Wave]:
    other = "cot" if w.fn == "tan" else "tan"
    return [
        Wave(other, w.A, w.B, w.h, w.D),
        Wave(w.fn, w.A, w.B, -w.h, w.D) if w.h else Wave(w.fn, w.A, w.B, w.period / 2 if w.period % 2 == 0 else sp.Integer(1), w.D),
        Wave(w.fn, w.A, w.B, w.h, -w.D) if w.D else Wave(w.fn, w.A, w.B, w.h, sp.Integer(2)),
        Wave(w.fn, w.A, w.B / 2, w.h, w.D),
        Wave(w.fn, w.A, w.B * 2, w.h, w.D),
    ]


@generator("tan-cot-from-graph", "Tangent and cotangent from a graph")
def tan_cot_from_graph(rng: random.Random) -> Spec:
    w = tan_wave(rng)
    figure = draw([w], label="Graph of a tangent or cotangent function")
    others = unique_waves(w, tan_mistakes(w))
    T = w.period
    first = tan_asymptote(w)
    return Spec(
        prompt="Which equation matches this graph? Dashed red lines are the vertical asymptotes.",
        answer=f"${w.tex()}$",
        kind="choice",
        distractors=[f"${o.tex()}$" for o in others],
        figure=figure,
        explanation=f"The curves {'rise' if w.fn == 'tan' else 'fall'} from left to right, so it's {NAMES[w.fn]}. "
        f"Asymptotes are ${L(T)}$ apart, so the period is ${L(T)}$ and $B = \\frac{{\\pi}}{{\\text{{period}}}} = {L(w.B)}$. "
        f"The center line is $y = {L(w.D)}$, so $D = {L(w.D)}$. "
        + (f"A tangent curve's center (where it crosses the midline) is at $x = {L(w.h)}$, so that's the phase shift."
           if w.fn == "tan" else f"A cotangent cycle starts at an asymptote, $x = {L(first)}$, so that's the phase shift.")
        + (f" $C = B \\cdot {L(w.h)} = {L(w.C)}$." if w.h else ""),
    )


@generator("tan-cot-domain", "Domain and range of tangent and cotangent")
def tan_cot_domain(rng: random.Random) -> Spec:
    w = tan_wave(rng)
    if rng.random() < 0.2:
        return Spec(
            prompt=f"What is the range of ${w.tex()}$?",
            answer="$(-\\infty, \\infty)$",
            kind="choice",
            distractors=list(dict.fromkeys([f"$[{L(w.D - 1)}, {L(w.D + 1)}]$", f"$({L(w.D)}, \\infty)$", "$[-1, 1]$", "$\\left(-\\frac{\\pi}{2}, \\frac{\\pi}{2}\\right)$"])),
            explanation="Tangent and cotangent take every real value between each pair of asymptotes, and shifting or stretching doesn't change that.",
        )
    a = tan_asymptote(w)
    T = w.period
    right = domain_text(a, T)
    wrong = [domain_text(w.h + (T / 2 if w.fn == "cot" else 0), T), domain_text(a, 2 * T), domain_text(a + 1, T) if (a + 1) % T else domain_text(a + 2, T), domain_text(a, T / 2)]
    steps = f"Phase shift $\\frac{{C}}{{B}} = {L(w.h)}$; period $T = \\frac{{\\pi}}{{|B|}} = {L(T)}$. "
    steps += (f"For tangent, the first asymptote is half a period past the shift: $x = {L(w.h)} + \\frac{{{L(T)}}}{{2}} = {L(a)}$."
              if w.fn == "tan" else f"For cotangent, the asymptotes start right at the shift: $x = {L(a)}$.")
    return Spec(
        prompt=f"What is the domain of ${w.tex()}$? ($k$ is any integer.)",
        answer=f"All real $x$ with {right}",
        kind="choice",
        distractors=[f"All real $x$ with {t}" for t in dict.fromkeys(wrong) if t != right],
        explanation=steps + f" Then every period: the domain leaves out {right.replace('$x \\neq', '$x =')}. The range is $(-\\infty, \\infty)$.",
    )
