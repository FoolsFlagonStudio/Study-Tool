"""Section 4, Module 12 - Trigonometric Functions and Identities.

Two kinds of practice live here. Fill-in charts (kind "fill") drill the things
that have to be memorized: the unit circle, reference angle rules, quadrant
signs, reciprocal pairs and the identities. Regular problems put them to use.
"""

from __future__ import annotations

import math
import random

import sympy as sp

from ..core.problem import Fill, Spec, generator
from .angles import rad_tex
from .exponentials import dec, dec_options, rounded

SPECIAL = [0, 30, 45, 60, 90, 120, 135, 150, 180, 210, 225, 240, 270, 300, 315, 330]
NON_AXIS = [d for d in SPECIAL if d % 90]
FIRST_QUADRANT = [0, 30, 45, 60, 90]
FUNCS = ["sin", "cos", "tan", "csc", "sec", "cot"]
SYMPY_FUNC = {"sin": sp.sin, "cos": sp.cos, "tan": sp.tan, "csc": sp.csc, "sec": sp.sec, "cot": sp.cot}
RECIPROCAL = {"sin": "csc", "csc": "sin", "cos": "sec", "sec": "cos", "tan": "cot", "cot": "tan"}
RECIPE = {"sin": "y", "cos": "x", "tan": "\\frac{y}{x}", "csc": "\\frac{1}{y}", "sec": "\\frac{1}{x}", "cot": "\\frac{x}{y}"}
TRIANGLE = {
    "sin": ("opp", "hyp"), "cos": ("adj", "hyp"), "tan": ("opp", "adj"),
    "csc": ("hyp", "opp"), "sec": ("hyp", "adj"), "cot": ("adj", "opp"),
}
QUAD_NAMES = ["QI", "QII", "QIII", "QIV"]
UNDEFINED = "undefined"


# ---------------------------------------------------------------- helpers


def L(val) -> str:
    """LaTeX for an exact value, with 'undefined' for division by zero."""
    if val is UNDEFINED or (isinstance(val, sp.Basic) and val.has(sp.zoo)):
        return "\\text{undefined}"
    return sp.latex(sp.nsimplify(val)).replace("- ", "-")


def m(val) -> str:
    return f"${L(val)}$"


def trig(fn: str, deg) -> sp.Expr | str:
    val = SYMPY_FUNC[fn](sp.pi * sp.Rational(deg, 180))
    return UNDEFINED if val.has(sp.zoo) else sp.nsimplify(val)


def point(deg) -> tuple[sp.Expr, sp.Expr]:
    return trig("cos", deg), trig("sin", deg)


def point_tex(deg) -> str:
    x, y = point(deg)
    return f"$\\left({L(x)}, {L(y)}\\right)$"


def pair_tex(x, y) -> str:
    return f"$\\left({L(x)}, {L(y)}\\right)$"


def angle_tex(deg, radians: bool = True) -> str:
    return rad_tex(deg) if radians else f"{deg}°"


def quadrant(deg) -> int | None:
    d = deg % 360
    return None if d % 90 == 0 else int(d // 90) + 1


def reference(deg) -> int:
    d = deg % 360
    return [d, 180 - d, d - 180, 360 - d][int(d // 90)] if d % 90 else (0 if d % 180 == 0 else 90)


def ref_steps(deg, radians: bool) -> str:
    """Explanation of a reference angle: reduce, find the quadrant, subtract."""
    d = deg % 360
    show = (lambda v: rad_tex(v)) if radians else (lambda v: f"{v}°")
    lines = []
    if d != deg:
        lines.append(f"${show(deg)}$ is coterminal with ${show(d)}$.")
    q = quadrant(d)
    if q is None:
        lines.append(f"${show(d)}$ is on an axis, so it's quadrantal: its reference angle is ${show(reference(d))}$.")
        return " ".join(lines)
    full = show(360) if radians else "360°"
    half = show(180) if radians else "180°"
    rule = [
        f"it's in QI, so the reference angle is the angle itself: ${show(d)}$",
        f"it's in QII, so subtract it from ${half}$: ${half} - {show(d)} = {show(reference(d))}$",
        f"it's in QIII, so subtract ${half}$ from it: ${show(d)} - {half} = {show(reference(d))}$",
        f"it's in QIV, so subtract it from ${full}$: ${full} - {show(d)} = {show(reference(d))}$",
    ][q - 1]
    lines.append(f"${show(d)}$: {rule}.")
    return " ".join(lines)


def big_angle(rng: random.Random, base: int) -> int:
    """The base angle, or a coterminal one past a full turn or below zero."""
    return base + 360 * rng.choice([0, 0, 0, 1, 2, -1, -2, 3])


def signs_note(deg) -> str:
    q = quadrant(deg)
    if q is None:
        return ""
    return {
        1: "In QI both coordinates are positive.",
        2: "In QII, $x < 0$ and $y > 0$.",
        3: "In QIII, $x < 0$ and $y < 0$.",
        4: "In QIV, $x > 0$ and $y < 0$.",
    }[q]


def value_options(correct, candidates) -> list[str]:
    out = []
    for c in candidates:
        if c is UNDEFINED:
            text = "undefined"
        else:
            text = m(c)
        if (correct is UNDEFINED and text == "undefined") or (correct is not UNDEFINED and c is not UNDEFINED and sp.simplify(c - correct) == 0):
            continue
        if text not in out:
            out.append(text)
    return out


def answer_text(val) -> str:
    return "undefined" if val is UNDEFINED else m(val)


SPECIAL_VALUES = [sp.Integer(0), sp.Rational(1, 2), sp.sqrt(2) / 2, sp.sqrt(3) / 2, sp.Integer(1), sp.sqrt(3), sp.sqrt(3) / 3, sp.Integer(2), 2 * sp.sqrt(3) / 3, sp.sqrt(2)]


# ---------------------------------------------------------------- 1. the unit circle


@generator("unit-circle-chart", "Fill in the unit circle")
def unit_circle_chart(rng: random.Random) -> Spec:
    variant = rng.choice(["quadrant-one", "quadrant-one", "circle-points", "circle-angles", "circle-blank", "quadrant", "deg-rad"])

    if variant == "quadrant-one":
        cols = rng.choice([("cos", "sin"), ("point",)])
        rows, answers = [], []
        for deg in FIRST_QUADRANT:
            if cols == ("point",):
                rows.append([f"${rad_tex(deg)}$", f"${deg}°$", None])
                answers.append(point_tex(deg))
            else:
                rows.append([f"${rad_tex(deg)}$", f"${deg}°$", None, None])
                answers += [m(trig("cos", deg)), m(trig("sin", deg))]
        if cols == ("point",):
            fill = Fill(["Radians", "Degrees", "Point $(x, y)$"], rows, answers, extras=[pair_tex(1, 1), pair_tex(sp.sqrt(3) / 3, sp.Rational(1, 2))])
        else:
            fill = Fill(["Radians", "Degrees", "$\\cos\\theta = x$", "$\\sin\\theta = y$"], rows, answers, reusable=True, extras=[m(sp.sqrt(3) / 3), m(2), m(-sp.Rational(1, 2))])
        return Spec(
            prompt="Complete the first quadrant of the unit circle.",
            answer="",
            kind="fill",
            fill=fill,
            explanation="Count the pattern: going from $0$ to $\\frac{\\pi}{2}$, $\\cos\\theta$ runs $1, \\frac{\\sqrt{3}}{2}, \\frac{\\sqrt{2}}{2}, \\frac{1}{2}, 0$ and $\\sin\\theta$ runs the same list backwards. "
            "At $45°$ both coordinates are equal. At $30°$ the point is wide and low, so $x$ gets the bigger value $\\frac{\\sqrt{3}}{2}$; at $60°$ it's tall and narrow, so $y$ does.",
        )

    if variant == "deg-rad":
        degs = sorted(rng.sample(SPECIAL, 7))
        rows, answers = [], []
        for deg in degs:
            if rng.random() < 0.5:
                rows.append([f"${deg}°$", None])
                answers.append(f"${rad_tex(deg)}$")
            else:
                rows.append([None, f"${rad_tex(deg)}$"])
                answers.append(f"${deg}°$")
        extras = [f"${rad_tex(d)}$" for d in rng.sample([d for d in SPECIAL if d not in degs], 2)] + [f"${d}°$" for d in rng.sample([d for d in SPECIAL if d not in degs], 2)]
        return Spec(
            prompt="Match each special angle to its other measure.",
            answer="",
            kind="fill",
            fill=Fill(["Degrees", "Radians"], rows, answers, extras=extras),
            explanation="Count in slices: $30° = \\frac{\\pi}{6}$, $45° = \\frac{\\pi}{4}$, $60° = \\frac{\\pi}{3}$, $90° = \\frac{\\pi}{2}$, $180° = \\pi$. "
            "So $210°$ is seven $30°$ slices: $\\frac{7\\pi}{6}$, and $315°$ is seven $45°$ slices: $\\frac{7\\pi}{4}$.",
        )

    if variant == "quadrant":
        q = rng.randint(2, 4)
        degs = [90 * (q - 1)] + [90 * (q - 1) + r for r in (30, 45, 60)] + [90 * q]
        degs = [d % 360 for d in degs]
        blank_angles = rng.random() < 0.4
        rows, answers = [], []
        for deg in degs:
            if blank_angles and deg % 90:
                rows.append([None, point_tex(deg)])
                answers.append(f"${rad_tex(deg)}$")
            else:
                rows.append([f"${rad_tex(deg)}$", None if deg % 90 else point_tex(deg)])
                if deg % 90:
                    answers.append(point_tex(deg))
        if blank_angles:
            extras = [f"${rad_tex(d)}$" for d in rng.sample([d for d in NON_AXIS if quadrant(d) != q], 3)]
        else:
            x, y = point(degs[1])
            extras = [pair_tex(-x, y), pair_tex(x, -y), pair_tex(y, x) if x != y else pair_tex(-y, -x)]
        return Spec(
            prompt=f"Fill in the special angles of Quadrant {['I', 'II', 'III', 'IV'][q - 1]}.",
            answer="",
            kind="fill",
            fill=Fill(["Angle", "Point $(x, y)$"], rows, answers, extras=extras),
            explanation=f"Every point here uses the same numbers as Quadrant I - only the signs change. {signs_note(degs[1])} "
            "Match denominators to reference angles: $\\frac{\\pi}{6}$-family angles use the QI point for $30°$, "
            "$\\frac{\\pi}{4}$-family use $45°$, and $\\frac{\\pi}{3}$-family use $60°$.",
        )

    # the whole circle
    blank_points = variant in ("circle-points", "circle-blank")
    blank_angles = variant in ("circle-angles", "circle-blank")
    hide = set(SPECIAL) if variant == "circle-blank" else set(rng.sample(SPECIAL, 10))
    rows, answers = [], []
    for deg in SPECIAL:
        hidden = deg in hide
        a_cell = None if (blank_angles and hidden) else f"${rad_tex(deg)}$"
        p_cell = None if (blank_points and hidden) else point_tex(deg)
        if variant == "circle-blank" and deg in (0, 90, 180, 270):
            a_cell = f"${rad_tex(deg)}$"  # anchor the axes so the chart reads
            p_cell = point_tex(deg)
        rows.append([a_cell, p_cell])
        answers += [t for t, cell in ((f"${rad_tex(deg)}$", a_cell), (point_tex(deg), p_cell)) if cell is None]
    extras = [pair_tex(sp.sqrt(3) / 2, sp.sqrt(2) / 2), pair_tex(sp.Rational(1, 2), sp.Rational(1, 2))] if blank_points else [f"${rad_tex(d)}$" for d in (20, 100)]
    what = {"circle-points": "the point for each angle", "circle-angles": "the angle for each point", "circle-blank": "every angle and point from memory"}[variant]
    return Spec(
        prompt=f"Fill in {what} on the unit circle.",
        answer="",
        kind="fill",
        fill=Fill(["Angle", "Point $(x, y)$"], rows, answers, extras=extras, layout="circle", positions=list(SPECIAL)),
        explanation="Build it from Quadrant I: $\\frac{\\pi}{6} \\to \\left(\\frac{\\sqrt{3}}{2}, \\frac{1}{2}\\right)$, "
        "$\\frac{\\pi}{4} \\to \\left(\\frac{\\sqrt{2}}{2}, \\frac{\\sqrt{2}}{2}\\right)$, $\\frac{\\pi}{3} \\to \\left(\\frac{1}{2}, \\frac{\\sqrt{3}}{2}\\right)$. "
        "Every other point reuses one of these by reference angle, with signs from the quadrant: QII $(-, +)$, QIII $(-, -)$, QIV $(+, -)$. "
        "Angles that share a denominator share a reference angle: $\\frac{5\\pi}{6}, \\frac{7\\pi}{6}, \\frac{11\\pi}{6}$ all use the $\\frac{\\pi}{6}$ point.",
    )


@generator("unit-circle-points", "Points on the unit circle")
def unit_circle_points(rng: random.Random) -> Spec:
    radians = rng.random() < 0.75
    base = rng.choice(SPECIAL)
    if rng.random() < 0.65:
        deg = big_angle(rng, base) if rng.random() < 0.3 else base
        x, y = point(base)
        wrong = [pair_tex(y, x), pair_tex(-x, y), pair_tex(x, -y), pair_tex(-x, -y), pair_tex(-y, x)]
        steps = ref_steps(deg, radians)
        return Spec(
            prompt=f"What point on the unit circle does the angle ${angle_tex(deg, radians)}$ land on?",
            answer=point_tex(base),
            kind="numbers",
            expected=[x, y],
            ordered=True,
            distractors=[w for w in dict.fromkeys(wrong) if w != point_tex(base)],
            input_hint="(x, y), e.g. (-sqrt(3)/2, 1/2)",
            explanation=steps + " " + (f"Its point uses the Quadrant I values for ${angle_tex(reference(base), radians)}$, with signs from the quadrant. {signs_note(base)} " if base % 90 else "")
            + f"So the point is {point_tex(base)}.",
        )
    x, y = point(base)
    others = [d for d in SPECIAL if d != base and reference(d) == reference(base)] + [d for d in SPECIAL if d != base]
    return Spec(
        prompt=f"Which angle in $[0, 2\\pi)$ lands on the point {point_tex(base)}?",
        answer=f"${rad_tex(base)}$",
        kind="numbers",
        expected=[sp.pi * sp.Rational(base, 180)],
        distractors=[f"${rad_tex(d)}$" for d in others[:6]],
        input_hint="e.g. 7pi/6",
        explanation=(
            f"The numbers $\\left|x\\right| = {L(abs(x))}$, $\\left|y\\right| = {L(abs(y))}$ belong to the reference angle ${rad_tex(reference(base))}$. "
            f"{signs_note(base)} The angle in that quadrant with reference angle ${rad_tex(reference(base))}$ is ${rad_tex(base)}$."
            if base % 90
            else f"The point is on an axis: ${rad_tex(base)}$."
        ),
    )


# ---------------------------------------------------------------- 2. reference angles and signs


@generator("reference-angles", "Reference angles")
def reference_angles(rng: random.Random) -> Spec:
    radians = rng.random() < 0.5
    if radians:
        base = rng.choice(NON_AXIS)
    else:
        base = rng.choice([d for d in range(5, 360, 5) if d % 90])
    deg = big_angle(rng, base) if rng.random() < 0.35 else base
    ref = reference(base)
    q = quadrant(base)
    d = base
    wrong = [d - 180, 180 - d, 360 - d, 90 - ref, d % 180, abs(180 - d) if q == 4 else 360 - d, d]
    wrong = [w for w in wrong if w != ref and w > 0]
    show = (lambda v: f"${rad_tex(v)}$") if radians else (lambda v: f"${v}°$")
    return Spec(
        prompt=f"Find the reference angle for ${angle_tex(deg, radians)}$.",
        answer=show(ref),
        kind="numbers",
        expected=[sp.pi * sp.Rational(ref, 180) if radians else sp.Integer(ref)],
        distractors=[show(w) for w in dict.fromkeys(wrong)],
        input_hint="e.g. pi/6" if radians else "Degrees, e.g. 55",
        explanation=ref_steps(deg, radians) + " A reference angle is always measured to the nearest part of the $x$-axis, so it's never negative and never more than $90°$.",
    )


REF_RULES_DEG = ["$\\theta$", "$180° - \\theta$", "$\\theta - 180°$", "$360° - \\theta$"]
REF_RULES_RAD = ["$\\theta$", "$\\pi - \\theta$", "$\\theta - \\pi$", "$2\\pi - \\theta$"]
BUILD_RULES = ["$r$", "$\\pi - r$", "$\\pi + r$", "$2\\pi - r$"]


@generator("reference-angle-chart", "Reference angle rules")
def reference_angle_chart(rng: random.Random) -> Spec:
    variant = rng.choice(["rules", "build", "worked"])
    quads = ["Quadrant I", "Quadrant II", "Quadrant III", "Quadrant IV"]
    if variant == "rules":
        both = rng.random() < 0.5
        rows = [[q, None, None] if both else [q, None] for q in quads]
        answers = [a for i in range(4) for a in ([REF_RULES_DEG[i], REF_RULES_RAD[i]] if both else [REF_RULES_RAD[i]])]
        extras = ["$90° - \\theta$", "$\\theta - 2\\pi$", "$\\pi + \\theta$"] if both else ["$\\theta - 2\\pi$", "$\\pi + \\theta$", "$\\frac{\\pi}{2} - \\theta$"]
        return Spec(
            prompt="An angle $\\theta$ is between $0$ and a full turn. Fill in how to find its reference angle in each quadrant.",
            answer="",
            kind="fill",
            fill=Fill(["Where $\\theta$ is", *(["Degrees"] if both else []), "Radians"], rows, answers, extras=extras),
            explanation="Measure back to the nearest part of the $x$-axis: in QII the $x$-axis is ahead at $\\pi$, so $\\pi - \\theta$; "
            "in QIII you've passed $\\pi$, so $\\theta - \\pi$; in QIV the axis is ahead at $2\\pi$, so $2\\pi - \\theta$. "
            "Always subtract the smaller from the bigger - a reference angle is never negative.",
        )
    if variant == "build":
        return Spec(
            prompt="You know a reference angle $r$. Fill in the angle in $[0, 2\\pi)$ that has reference angle $r$ in each quadrant. (You'll use this every time you solve a trig equation.)",
            answer="",
            kind="fill",
            fill=Fill(["Quadrant", "Angle"], [[q, None] for q in quads], list(BUILD_RULES), extras=["$r - \\pi$", "$\\frac{\\pi}{2} + r$", "$2\\pi + r$"]),
            explanation="QI is just $r$. QII stops short of $\\pi$ by $r$: $\\pi - r$. QIII goes past $\\pi$ by $r$: $\\pi + r$. QIV stops short of $2\\pi$ by $r$: $2\\pi - r$. "
            "For example, with $r = \\frac{\\pi}{6}$: $\\frac{\\pi}{6}, \\frac{5\\pi}{6}, \\frac{7\\pi}{6}, \\frac{11\\pi}{6}$.",
        )
    radians = rng.random() < 0.6
    degs = rng.sample(NON_AXIS, 4)
    rows, answers = [], []
    show = (lambda v: f"${rad_tex(v)}$") if radians else (lambda v: f"${v}°$")
    for d in degs:
        rows.append([show(d), None, None])
        answers += [QUAD_NAMES[quadrant(d) - 1], show(reference(d))]
    extras = [show(v) for v in (15, 75, 120) if show(v) not in answers]
    return Spec(
        prompt="For each angle, fill in its quadrant and reference angle. (Tiles can be used more than once.)",
        answer="",
        kind="fill",
        fill=Fill(["Angle", "Quadrant", "Reference angle"], rows, answers, extras=extras, reusable=True),
        explanation=" ".join(ref_steps(d, radians) for d in degs),
    )


SIGN_TABLE = {1: "++++++", 2: "+--+--", 3: "--+--+", 4: "-+--+-"}  # sin cos tan csc sec cot
ASTC = ["All six", "$\\sin$ and $\\csc$", "$\\tan$ and $\\cot$", "$\\cos$ and $\\sec$"]


@generator("quadrant-signs", "Signs by quadrant")
def quadrant_signs(rng: random.Random) -> Spec:
    variant = rng.choice(["chart", "chart", "astc", "which-quadrant", "sign-of"])
    quads = ["Quadrant I", "Quadrant II", "Quadrant III", "Quadrant IV"]
    if variant == "chart":
        six = rng.random() < 0.5
        cols = FUNCS if six else ["sin", "cos", "tan"]
        rows = [[q, *[None] * len(cols)] for q in quads]
        answers = [SIGN_TABLE[q][FUNCS.index(f)] for q in range(1, 5) for f in cols]
        return Spec(
            prompt="Fill in the sign of each function in each quadrant.",
            answer="",
            kind="fill",
            fill=Fill(["", *[f"$\\{f}\\theta$" for f in cols]], rows, answers, reusable=True),
            explanation="$\\cos\\theta = x$ and $\\sin\\theta = y$, so read the signs straight off the axes: right is $+x$, up is $+y$. "
            "$\\tan\\theta = \\frac{y}{x}$ is positive when $x$ and $y$ match (QI and QIII). Each reciprocal has the same sign as its partner. "
            "Memory trick, counterclockwise from QI: **A**ll **S**tudents **T**ake **C**alculus.",
        )
    if variant == "astc":
        return Spec(
            prompt="All Students Take Calculus: fill in which functions are positive in each quadrant.",
            answer="",
            kind="fill",
            fill=Fill(["Quadrant", "Positive functions"], [[q, None] for q in quads], list(ASTC), extras=["$\\sin$ and $\\cos$", "None"]),
            explanation="QI: **A**ll six. QII: **S**ine (and its reciprocal, cosecant). QIII: **T**angent (and cotangent). QIV: **C**osine (and secant). Everything not listed is negative in that quadrant.",
        )
    if variant == "which-quadrant":
        q = rng.randint(1, 4)
        f1, f2 = rng.sample(["sin", "cos", "tan"], 2)
        s1, s2 = SIGN_TABLE[q][FUNCS.index(f1)], SIGN_TABLE[q][FUNCS.index(f2)]
        word = {"+": "> 0", "-": "< 0"}
        return Spec(
            prompt=f"If $\\{f1}\\theta {word[s1]}$ and $\\{f2}\\theta {word[s2]}$, which quadrant is $\\theta$ in?",
            answer=quads[q - 1],
            kind="choice",
            choices=quads,
            explanation=f"$\\{f1}\\theta {word[s1]}$ in "
            + " and ".join(quads[i - 1] for i in range(1, 5) if SIGN_TABLE[i][FUNCS.index(f1)] == s1)
            + f"; $\\{f2}\\theta {word[s2]}$ in "
            + " and ".join(quads[i - 1] for i in range(1, 5) if SIGN_TABLE[i][FUNCS.index(f2)] == s2)
            + f". The only quadrant in both lists is {quads[q - 1]}.",
        )
    deg = rng.choice(NON_AXIS) + 360 * rng.choice([0, 0, 1, -1])
    f = rng.choice(FUNCS)
    q = quadrant(deg)
    sign = SIGN_TABLE[q][FUNCS.index(f)]
    return Spec(
        prompt=f"Is $\\{f}\\left({rad_tex(deg)}\\right)$ positive or negative?",
        answer="Positive" if sign == "+" else "Negative",
        kind="choice",
        choices=["Positive", "Negative"],
        explanation=f"${rad_tex(deg)}$ is in {quads[q - 1]}"
        + (f" (coterminal with ${rad_tex(deg % 360)}$)" if deg != deg % 360 else "")
        + f". Positive there: {ASTC[q - 1]}. So $\\{f}$ is {'positive' if sign == '+' else 'negative'}.",
    )


# ---------------------------------------------------------------- 3. sine and cosine


def evaluation_explanation(fn: str, deg: int, base: int, radians: bool) -> str:
    val = trig(fn, base)
    text = ref_steps(deg, radians) + " "
    if base % 90:
        x, y = point(base)
        text += f"The point is {point_tex(base)}. "
    else:
        text += f"The point on the axis is {point_tex(base)}. "
    recipe = {"sin": "y", "cos": "x", "tan": "\\frac{y}{x}", "csc": "\\frac{1}{y}", "sec": "\\frac{1}{x}", "cot": "\\frac{x}{y}"}[fn]
    if val is UNDEFINED:
        text += f"$\\{fn}\\theta = {recipe}$ would divide by zero there, so it's **undefined**."
    else:
        text += f"$\\{fn}\\theta = {recipe} = {L(val)}$."
    return text


@generator("sine-cosine-values", "Sine and cosine of special angles")
def sine_cosine_values(rng: random.Random) -> Spec:
    radians = rng.random() < 0.75
    base = rng.choice(SPECIAL)
    deg = big_angle(rng, base) if rng.random() < 0.35 else base
    fn = rng.choice(["sin", "cos"])
    val = trig(fn, base)
    other = trig("cos" if fn == "sin" else "sin", base)
    cands = [other, -val, -other, *[s for s in SPECIAL_VALUES[:5]], *[-s for s in SPECIAL_VALUES[1:5]]]
    return Spec(
        prompt=f"Find the exact value of $\\{fn}\\left({angle_tex(deg, radians)}\\right)$.",
        answer=m(val),
        kind="numbers",
        expected=[val],
        distractors=value_options(val, cands)[:6],
        input_hint="e.g. -sqrt(3)/2",
        explanation=evaluation_explanation(fn, deg, base, radians),
    )


# ---------------------------------------------------------------- 4. all six functions


@generator("six-trig-functions", "All six trig functions")
def six_trig_functions(rng: random.Random) -> Spec:
    radians = rng.random() < 0.75
    base = rng.choice(SPECIAL)
    deg = big_angle(rng, base) if rng.random() < 0.35 else base
    fn = rng.choice(["tan", "csc", "sec", "cot", "tan", "csc", "sec", "cot", "sin", "cos"])
    val = trig(fn, base)
    partner = {"sin": "cos", "cos": "sin", "csc": "sec", "sec": "csc", "tan": "cot", "cot": "tan"}[fn]
    mixups = [trig(partner, base), trig(RECIPROCAL[fn], base)]  # wrong reciprocal; forgot to flip
    cands = [*mixups, *(v if v is UNDEFINED else -v for v in [val] + mixups), UNDEFINED, 0, 1, -1]
    return Spec(
        prompt=f"Find the exact value of $\\{fn}\\left({angle_tex(deg, radians)}\\right)$. If it's undefined, type *undefined*.",
        answer=answer_text(val),
        kind="numbers",
        expected=UNDEFINED if val is UNDEFINED else [val],
        distractors=value_options(val, cands)[:6],
        input_hint="e.g. -2sqrt(3)/3 or undefined",
        explanation=evaluation_explanation(fn, deg, base, radians)
        + (" Rationalize: $\\frac{1}{\\sqrt{3}} = \\frac{\\sqrt{3}}{3}$ and $\\frac{2}{\\sqrt{3}} = \\frac{2\\sqrt{3}}{3}$." if val is not UNDEFINED and "sqrt(3)" in str(val) and fn in ("tan", "cot", "csc", "sec") else ""),
    )


@generator("six-function-chart", "Six functions of one angle")
def six_function_chart(rng: random.Random) -> Spec:
    radians = rng.random() < 0.8
    base = rng.choice(NON_AXIS + [90, 180, 270])
    deg = big_angle(rng, base) if rng.random() < 0.4 else base
    with_recipe = rng.random() < 0.4
    rows, answers = [], []
    for fn in FUNCS:
        val = trig(fn, base)
        if with_recipe:
            rows.append([f"$\\{fn}\\theta$", None, None])
            answers += [f"${RECIPE[fn]}$", answer_text(val)]
        else:
            rows.append([f"$\\{fn}\\theta$", f"${RECIPE[fn]}$", None])
            answers.append(answer_text(val))
    vals = [trig(f, base) for f in FUNCS]
    extras = [answer_text(-v) for v in vals if v is not UNDEFINED and v != 0]
    extras = [e for e in dict.fromkeys(extras) if e not in answers][:4]
    if UNDEFINED not in vals:
        extras.append("undefined")
    if with_recipe:
        extras += ["$\\frac{1}{xy}$"]
    return Spec(
        prompt=f"Let $\\theta = {angle_tex(deg, radians)}$. Fill in all six trig values"
        + (" and the unit-circle recipe for each" if with_recipe else "")
        + f". The point is {point_tex(base)}.",
        answer="",
        kind="fill",
        fill=Fill(["", *(["Recipe"] if with_recipe else ["Recipe"]), "Value"], rows, answers, extras=extras),
        explanation=ref_steps(deg, radians)
        + f" With $x = {L(point(base)[0])}$ and $y = {L(point(base)[1])}$: plug into the recipes. "
        "$\\sin$ and $\\csc$ both use $y$; $\\cos$ and $\\sec$ both use $x$; $\\tan$ and $\\cot$ use both. Anything that divides by $0$ is undefined.",
    )


@generator("reciprocal-pairs", "Reciprocal pairs")
def reciprocal_pairs(rng: random.Random) -> Spec:
    variant = rng.choice(["chart", "chart", "recipe-chart", "which", "value"])
    order = rng.sample(FUNCS, 6)
    if variant == "chart":
        return Spec(
            prompt="Match each function with its reciprocal.",
            answer="",
            kind="fill",
            fill=Fill(["Function", "Reciprocal", "So"], [[f"$\\{f}\\theta$", None, f"$\\{f}\\theta = \\frac{{1}}{{\\square}}$"] for f in order], [f"$\\{RECIPROCAL[f]}\\theta$" for f in order]),
            explanation="Each pair has exactly one *co*: $\\sin \\leftrightarrow$ **co**sec, **co**s $\\leftrightarrow$ sec, tan $\\leftrightarrow$ **co**t. "
            "Or swap the first letter: **s**in goes with **c**sc, **c**os goes with **s**ec. Or by coordinate: $\\sin$ and $\\csc$ both use $y$; $\\cos$ and $\\sec$ both use $x$.",
        )
    if variant == "recipe-chart":
        rows = [[f"$\\{f}\\theta$", None, None] for f in order]
        answers = [a for f in order for a in (f"${RECIPE[f]}$", f"$\\{RECIPROCAL[f]}\\theta$")]
        return Spec(
            prompt="Fill in each function's unit-circle recipe and its reciprocal.",
            answer="",
            kind="fill",
            fill=Fill(["Function", "Recipe", "Reciprocal"], rows, answers, extras=["$\\frac{1}{xy}$", "$xy$"]),
            explanation="$\\sin = y$, $\\cos = x$, $\\tan = \\frac{y}{x}$. Flip each one for its partner: $\\csc = \\frac{1}{y}$, $\\sec = \\frac{1}{x}$, $\\cot = \\frac{x}{y}$. "
            "Partners share a coordinate: $y$ for $\\sin/\\csc$, $x$ for $\\cos/\\sec$.",
        )
    if variant == "which":
        f = rng.choice(FUNCS)
        choices = [f"$\\{g}\\theta$" for g in FUNCS if g != f]
        return Spec(
            prompt=f"$\\{f}\\theta$ is the reciprocal of which function?",
            answer=f"$\\{RECIPROCAL[f]}\\theta$",
            kind="choice",
            choices=choices,
            explanation=f"$\\{f}\\theta = \\frac{{1}}{{\\{RECIPROCAL[f]}\\theta}}$. Both use "
            + {"sin": "$y$", "csc": "$y$", "cos": "$x$", "sec": "$x$", "tan": "$x$ and $y$", "cot": "$x$ and $y$"}[f]
            + ". The names cross over: **s**in pairs with **c**sc and **c**os with **s**ec.",
        )
    f = rng.choice(FUNCS)
    a, c = rng.choice([(3, 5), (4, 5), (5, 13), (12, 13), (8, 17), (15, 17), (7, 25), (1, 2), (2, 3), (1, 3)])
    sign = rng.choice([1, -1])
    given = sp.Rational(sign * a, c)
    if f in ("tan", "cot"):
        given = sp.Rational(sign * a, rng.choice([b for b in (2, 3, 4, 5, 7) if math.gcd(a, b) == 1 and b != a]))
    target = 1 / given
    return Spec(
        prompt=f"If $\\{f}\\theta = {L(given)}$, what is $\\{RECIPROCAL[f]}\\theta$?",
        answer=m(target),
        kind="numbers",
        expected=[target],
        distractors=value_options(target, [-target, given, -given, sp.sqrt(1 - given**2) if abs(given) < 1 else given + 1]),
        input_hint="e.g. -5/3",
        explanation=f"$\\{RECIPROCAL[f]}\\theta = \\frac{{1}}{{\\{f}\\theta}} = \\frac{{1}}{{{L(given)}}} = {L(target)}$. Flip the fraction and keep the sign.",
    )


PYTHAG_POINTS = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)]


@generator("trig-from-point", "Trig values from a point")
def trig_from_point(rng: random.Random) -> Spec:
    if rng.random() < 0.5:
        a, b, c = rng.choice(PYTHAG_POINTS)
        if rng.random() < 0.5:
            a, b = b, a
        x, y = sp.Rational(rng.choice([1, -1]) * a, c), sp.Rational(rng.choice([1, -1]) * b, c)
    else:
        deg = rng.choice(NON_AXIS)
        x, y = point(deg)
    fn = rng.choice(FUNCS)
    vals = {"sin": y, "cos": x, "tan": y / x, "csc": 1 / y, "sec": 1 / x, "cot": x / y}
    val = sp.nsimplify(sp.radsimp(vals[fn]))
    wrong_fn = {"sin": "cos", "cos": "sin", "tan": "cot", "cot": "tan", "csc": "sec", "sec": "csc"}
    cands = [vals[wrong_fn[fn]], vals[RECIPROCAL[fn]], -val, -vals[wrong_fn[fn]]]
    return Spec(
        prompt=f"The terminal side of $\\theta$ meets the unit circle at {pair_tex(x, y)}. Find $\\{fn}\\theta$.",
        answer=m(val),
        kind="numbers",
        expected=[val],
        distractors=value_options(val, [sp.nsimplify(sp.radsimp(c)) for c in cands]),
        input_hint="e.g. -4/3",
        explanation=f"$x = {L(x)}$ and $y = {L(y)}$. $\\{fn}\\theta = {RECIPE[fn]} = {L(val)}$."
        + (" Rationalize the denominator if there's a root on the bottom." if "sqrt" in str(val) and fn in ("tan", "cot", "csc", "sec") else ""),
    )


# ---------------------------------------------------------------- 5. right triangles


TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (9, 40, 41), (11, 60, 61), (20, 21, 29), (6, 8, 10)]


@generator("right-triangle-ratios", "Right triangle trigonometry")
def right_triangle_ratios(rng: random.Random) -> Spec:
    a, b, c = rng.choice(TRIPLES)
    if rng.random() < 0.5:
        a, b = b, a
    opp, adj, hyp = a, b, c
    sides = {"opp": opp, "adj": adj, "hyp": hyp}
    missing = rng.choice(["none", "none", "hyp", "opp", "adj"])
    labels = {"opp": "the side opposite $\\alpha$", "adj": "the side adjacent to $\\alpha$", "hyp": "the hypotenuse"}
    given = ", ".join(f"{labels[k]} is {sides[k]}" for k in ("opp", "adj", "hyp") if k != missing)
    fn = rng.choice(FUNCS)
    top, bottom = TRIANGLE[fn]
    val = sp.Rational(sides[top], sides[bottom])
    wrong = [sp.Rational(sides[bottom], sides[top])] + [sp.Rational(sides[t], sides[u]) for t, u in TRIANGLE.values() if (t, u) != (top, bottom)]
    pyth = ""
    if missing == "hyp":
        pyth = f"First the hypotenuse: ${opp}^2 + {adj}^2 = {opp**2 + adj**2}$, so the hypotenuse is ${hyp}$. "
    elif missing in ("opp", "adj"):
        known = adj if missing == "opp" else opp
        pyth = f"First the missing leg: ${hyp}^2 - {known}^2 = {hyp**2 - known**2}$, so it's ${sides[missing]}$. "
    return Spec(
        prompt=f"In a right triangle with acute angle $\\alpha$, {given}. Find $\\{fn}\\alpha$ as a fraction in lowest terms.",
        answer=m(val),
        kind="numbers",
        expected=[val],
        distractors=value_options(val, wrong),
        input_hint="e.g. 8/17",
        explanation=pyth + f"$\\{fn}\\alpha = \\frac{{\\text{{{top}}}}}{{\\text{{{bottom}}}}} = \\frac{{{sides[top]}}}{{{sides[bottom]}}}" + (f" = {L(val)}$." if val != sp.Rational(sides[top], sides[bottom]) or math.gcd(sides[top], sides[bottom]) != 1 else "$.")
        + " SOH CAH TOA covers the first three; flip each for csc, sec, and cot.",
    )


RATIO_TEX = {k: f"$\\frac{{\\text{{{t}}}}}{{\\text{{{b}}}}}$" for k, (t, b) in TRIANGLE.items()}


@generator("sohcahtoa-chart", "SOH CAH TOA chart")
def sohcahtoa_chart(rng: random.Random) -> Spec:
    order = rng.sample(FUNCS, 6)
    if rng.random() < 0.5:
        return Spec(
            prompt="Fill in each ratio for an acute angle in a right triangle.",
            answer="",
            kind="fill",
            fill=Fill(["Function", "Ratio"], [[f"$\\{f}\\theta$", None] for f in order], [RATIO_TEX[f] for f in order], extras=["$\\frac{\\text{hyp}}{\\text{hyp}}$", "$\\frac{\\text{opp}}{\\text{opp}}$"]),
            explanation="**S**ine = **O**pposite / **H**ypotenuse, **C**osine = **A**djacent / **H**ypotenuse, **T**angent = **O**pposite / **A**djacent (SOH CAH TOA). "
            "Cosecant, secant, and cotangent are the same three ratios flipped: csc flips sin, sec flips cos, cot flips tan.",
        )
    a, b, c = rng.choice(TRIPLES[:7])
    if rng.random() < 0.5:
        a, b = b, a
    sides = {"opp": a, "adj": b, "hyp": c}
    answers = [f"$\\frac{{{sides[TRIANGLE[f][0]]}}}{{{sides[TRIANGLE[f][1]]}}}$" for f in order]
    extras = [f"$\\frac{{{a}}}{{{a + b}}}$", f"$\\frac{{{c}}}{{{c}}}$"]
    return Spec(
        prompt=f"A right triangle has angle $\\alpha$ with opposite side {a}, adjacent side {b}, and hypotenuse {c}. Fill in all six ratios.",
        answer="",
        kind="fill",
        fill=Fill(["Function", "Value"], [[f"$\\{f}\\alpha$", None] for f in order], answers, extras=extras),
        explanation=f"Label first: opp $= {a}$, adj $= {b}$, hyp $= {c}$. Then $\\sin = \\frac{{{a}}}{{{c}}}$, $\\cos = \\frac{{{b}}}{{{c}}}$, $\\tan = \\frac{{{a}}}{{{b}}}$, "
        f"and flip each: $\\csc = \\frac{{{c}}}{{{a}}}$, $\\sec = \\frac{{{c}}}{{{b}}}$, $\\cot = \\frac{{{b}}}{{{a}}}$.",
    )


# ---------------------------------------------------------------- 6-8. identities

IDENTITIES = {
    # family: [(left side, right side, tempting wrong right sides)]
    "Reciprocal": [
        ("$\\csc\\theta =$", "$\\frac{1}{\\sin\\theta}$", ["$\\frac{1}{\\cos\\theta}$"]),
        ("$\\sec\\theta =$", "$\\frac{1}{\\cos\\theta}$", ["$\\frac{1}{\\sin\\theta}$"]),
        ("$\\cot\\theta =$", "$\\frac{1}{\\tan\\theta}$", ["$\\frac{1}{\\sec\\theta}$"]),
        ("$\\sin\\theta =$", "$\\frac{1}{\\csc\\theta}$", ["$\\frac{1}{\\sec\\theta}$"]),
        ("$\\cos\\theta =$", "$\\frac{1}{\\sec\\theta}$", ["$\\frac{1}{\\csc\\theta}$"]),
        ("$\\tan\\theta =$", "$\\frac{1}{\\cot\\theta}$", []),
    ],
    "Quotient": [
        ("$\\tan\\theta =$", "$\\frac{\\sin\\theta}{\\cos\\theta}$", ["$\\frac{\\cos\\theta}{\\sin\\theta}$"]),
        ("$\\cot\\theta =$", "$\\frac{\\cos\\theta}{\\sin\\theta}$", ["$\\frac{\\sin\\theta}{\\cos\\theta}$"]),
    ],
    "Pythagorean": [
        ("$\\sin^2\\theta + \\cos^2\\theta =$", "$1$", ["$0$"]),
        ("$1 + \\tan^2\\theta =$", "$\\sec^2\\theta$", ["$\\csc^2\\theta$"]),
        ("$1 + \\cot^2\\theta =$", "$\\csc^2\\theta$", ["$\\sec^2\\theta$"]),
        ("$1 - \\sin^2\\theta =$", "$\\cos^2\\theta$", ["$-\\cos^2\\theta$"]),
        ("$1 - \\cos^2\\theta =$", "$\\sin^2\\theta$", ["$\\tan^2\\theta$"]),
        ("$\\sec^2\\theta - 1 =$", "$\\tan^2\\theta$", ["$\\cot^2\\theta$"]),
        ("$\\csc^2\\theta - 1 =$", "$\\cot^2\\theta$", ["$-\\cot^2\\theta$"]),
    ],
    "Even-odd": [
        ("$\\sin(-\\theta) =$", "$-\\sin\\theta$", ["$\\sin\\theta$"]),
        ("$\\cos(-\\theta) =$", "$\\cos\\theta$", ["$-\\cos\\theta$"]),
        ("$\\tan(-\\theta) =$", "$-\\tan\\theta$", ["$\\tan\\theta$"]),
        ("$\\csc(-\\theta) =$", "$-\\csc\\theta$", ["$\\csc\\theta$"]),
        ("$\\sec(-\\theta) =$", "$\\sec\\theta$", ["$-\\sec\\theta$"]),
        ("$\\cot(-\\theta) =$", "$-\\cot\\theta$", ["$\\cot\\theta$"]),
    ],
}
IDENTITY_TIPS = {
    "Reciprocal": "Reciprocal pairs: $\\sin/\\csc$, $\\cos/\\sec$, $\\tan/\\cot$ - one *co* per pair.",
    "Quotient": "Tangent is $\\frac{y}{x} = \\frac{\\sin}{\\cos}$; cotangent is the flip.",
    "Pythagorean": "Start from $\\sin^2\\theta + \\cos^2\\theta = 1$. Divide it by $\\cos^2\\theta$ to get $\\tan^2\\theta + 1 = \\sec^2\\theta$, or by $\\sin^2\\theta$ to get $1 + \\cot^2\\theta = \\csc^2\\theta$. Moving a term across gives the rearranged versions.",
    "Even-odd": "Only $\\cos$ and $\\sec$ are even (the sign disappears). The other four are odd (the sign comes out front).",
}


@generator("identity-matching", "Identity word bank")
def identity_matching(rng: random.Random) -> Spec:
    family = rng.choice([*IDENTITIES, "Mixed", "Mixed"])
    if family == "Mixed":
        pool = [(fam, row) for fam, rows in IDENTITIES.items() for row in rows]
        rng.shuffle(pool)
        picks, lefts = [], set()
        for fam, row in pool:  # one row per left side: cot = cos/sin and cot = 1/tan can't be told apart
            if row[0] not in lefts and len(picks) < 6:
                picks.append((fam, row))
                lefts.add(row[0])
        families = sorted({fam for fam, _ in picks})
        rows_ = [row for _, row in picks]
    else:
        rows_ = rng.sample(IDENTITIES[family], min(6, len(IDENTITIES[family])))
        families = [family]
    answers = [r[1] for r in rows_]
    extras = [w for r in rows_ for w in r[2] if w not in answers]
    rng.shuffle(extras)
    title = "these identities" if family == "Mixed" else f"the {family.lower()} identities"
    return Spec(
        prompt=f"Complete {title}.",
        answer="",
        kind="fill",
        fill=Fill(["Identity", ""], [[r[0], None] for r in rows_], answers, extras=extras[:3]),
        explanation=" ".join(IDENTITY_TIPS[f] for f in families),
    )


# (expression, simplified answer, distractors, steps). Checked against SymPy in the tests.
SIMPLIFY_CASES = [
    ("\\tan x \\csc x", "\\sec x", ["\\csc x", "\\cot x", "\\sin x"], "\\frac{\\sin x}{\\cos x} \\cdot \\frac{1}{\\sin x} = \\frac{1}{\\cos x}", "tan(x)*csc(x)", "sec(x)"),
    ("\\cot x \\sec x", "\\csc x", ["\\sec x", "\\tan x", "\\cos x"], "\\frac{\\cos x}{\\sin x} \\cdot \\frac{1}{\\cos x} = \\frac{1}{\\sin x}", "cot(x)*sec(x)", "csc(x)"),
    ("\\frac{\\csc x}{\\cot x}", "\\sec x", ["\\tan x", "\\cos x", "\\csc x"], "\\frac{1}{\\sin x} \\cdot \\frac{\\sin x}{\\cos x} = \\frac{1}{\\cos x}", "csc(x)/cot(x)", "sec(x)"),
    ("\\csc\\theta \\cos\\theta", "\\cot\\theta", ["\\tan\\theta", "\\sec\\theta", "\\sin\\theta"], "\\frac{1}{\\sin\\theta} \\cdot \\cos\\theta = \\frac{\\cos\\theta}{\\sin\\theta}", "csc(x)*cos(x)", "cot(x)"),
    ("\\sec x \\sin x", "\\tan x", ["\\cot x", "\\csc x", "\\sin x"], "\\frac{1}{\\cos x} \\cdot \\sin x = \\frac{\\sin x}{\\cos x}", "sec(x)*sin(x)", "tan(x)"),
    ("\\tan^2 x \\cot^2 x", "1", ["\\sec^2 x", "\\csc^2 x", "0"], "\\tan x \\text{ and } \\cot x \\text{ are reciprocals, so their product is } 1", "tan(x)**2*cot(x)**2", "1"),
    ("\\frac{\\sin x}{1 - \\cos^2 x}", "\\csc x", ["\\sin x", "\\sec x", "\\cot x"], "\\frac{\\sin x}{\\sin^2 x} = \\frac{1}{\\sin x}", "sin(x)/(1-cos(x)**2)", "csc(x)"),
    ("1 - \\frac{\\cos^2\\theta}{1 + \\sin\\theta}", "\\sin\\theta", ["\\cos\\theta", "-\\sin\\theta", "1"], "1 - \\frac{(1 - \\sin\\theta)(1 + \\sin\\theta)}{1 + \\sin\\theta} = 1 - (1 - \\sin\\theta)", "1 - cos(x)**2/(1+sin(x))", "sin(x)"),
    ("\\sin x \\tan x + \\cos x", "\\sec x", ["\\csc x", "1", "\\tan x"], "\\frac{\\sin^2 x}{\\cos x} + \\frac{\\cos^2 x}{\\cos x} = \\frac{1}{\\cos x}", "sin(x)*tan(x)+cos(x)", "sec(x)"),
    ("\\sin x \\tan x \\csc^2 x", "\\sec x", ["\\csc x", "\\tan x", "1"], "\\sin x \\cdot \\frac{\\sin x}{\\cos x} \\cdot \\frac{1}{\\sin^2 x} = \\frac{1}{\\cos x}", "sin(x)*tan(x)*csc(x)**2", "sec(x)"),
    ("\\frac{\\sec x}{\\tan x} + \\cot x \\sec x", "2\\csc x", ["\\csc x", "2\\sec x", "\\csc^2 x"], "\\frac{1}{\\sin x} + \\frac{1}{\\sin x}", "sec(x)/tan(x)+cot(x)*sec(x)", "2*csc(x)"),
    ("1 - \\frac{\\sin^2 x}{1 - \\cos x}", "-\\cos x", ["\\cos x", "\\sin x", "1 + \\cos x"], "1 - \\frac{(1 - \\cos x)(1 + \\cos x)}{1 - \\cos x} = 1 - (1 + \\cos x)", "1 - sin(x)**2/(1-cos(x))", "-cos(x)"),
    ("2\\sin x \\tan x + 2\\cos x", "2\\sec x", ["2\\csc x", "2\\tan x", "2"], "\\frac{2\\sin^2 x + 2\\cos^2 x}{\\cos x} = \\frac{2}{\\cos x}", "2*sin(x)*tan(x)+2*cos(x)", "2*sec(x)"),
    ("\\sec^2 x \\csc x - \\csc x", "\\tan x \\sec x", ["\\csc x \\cot x", "\\tan x", "\\sec^2 x"], "\\csc x(\\sec^2 x - 1) = \\csc x \\tan^2 x = \\frac{1}{\\sin x} \\cdot \\frac{\\sin^2 x}{\\cos^2 x} = \\frac{\\sin x}{\\cos x} \\cdot \\frac{1}{\\cos x}", "sec(x)**2*csc(x)-csc(x)", "tan(x)*sec(x)"),
    ("\\sec^2 x \\sin x \\cos^2 x", "\\sin x", ["1", "\\cos x", "\\tan x"], "\\frac{1}{\\cos^2 x} \\cdot \\cos^2 x \\cdot \\sin x", "sec(x)**2*sin(x)*cos(x)**2", "sin(x)"),
    ("\\cos^2 x (1 + \\tan^2 x)", "1", ["\\sec^2 x", "\\cos^2 x", "\\sin^2 x"], "\\cos^2 x \\cdot \\sec^2 x = 1", "cos(x)**2*(1+tan(x)**2)", "1"),
    ("\\tan x + \\frac{\\cos x}{1 + \\sin x}", "\\sec x", ["\\csc x", "\\tan x", "1"], "\\frac{\\sin x(1 + \\sin x) + \\cos^2 x}{\\cos x(1 + \\sin x)} = \\frac{1 + \\sin x}{\\cos x(1 + \\sin x)}", "tan(x)+cos(x)/(1+sin(x))", "sec(x)"),
    ("\\sin x \\cot x", "\\cos x", ["\\sin x", "\\tan x", "1"], "\\sin x \\cdot \\frac{\\cos x}{\\sin x}", "sin(x)*cot(x)", "cos(x)"),
    ("\\cos x \\tan x", "\\sin x", ["\\cos x", "\\cot x", "1"], "\\cos x \\cdot \\frac{\\sin x}{\\cos x}", "cos(x)*tan(x)", "sin(x)"),
    ("\\frac{\\tan x}{\\sec x}", "\\sin x", ["\\cos x", "\\csc x", "\\tan^2 x"], "\\frac{\\sin x}{\\cos x} \\cdot \\cos x", "tan(x)/sec(x)", "sin(x)"),
    ("\\frac{\\cot x}{\\csc x}", "\\cos x", ["\\sin x", "\\sec x", "\\cot^2 x"], "\\frac{\\cos x}{\\sin x} \\cdot \\sin x", "cot(x)/csc(x)", "cos(x)"),
    ("(1 - \\sin^2 x)\\sec x", "\\cos x", ["\\sin x", "\\sec x", "1"], "\\cos^2 x \\cdot \\frac{1}{\\cos x}", "(1-sin(x)**2)*sec(x)", "cos(x)"),
    ("(\\sec^2 x - 1)\\cot^2 x", "1", ["\\tan^2 x", "\\sec^2 x", "0"], "\\tan^2 x \\cdot \\cot^2 x", "(sec(x)**2-1)*cot(x)**2", "1"),
    ("\\sin^2 x (1 + \\cot^2 x)", "1", ["\\cos^2 x", "\\csc^2 x", "\\sin^2 x"], "\\sin^2 x \\cdot \\csc^2 x", "sin(x)**2*(1+cot(x)**2)", "1"),
    ("\\csc^2 x - \\cot^2 x", "1", ["-1", "\\sec^2 x", "0"], "\\text{rearrange } 1 + \\cot^2 x = \\csc^2 x", "csc(x)**2-cot(x)**2", "1"),
    ("\\sin x \\sec x \\cot x", "1", ["\\sin x", "\\tan x", "\\sec^2 x"], "\\sin x \\cdot \\frac{1}{\\cos x} \\cdot \\frac{\\cos x}{\\sin x}", "sin(x)*sec(x)*cot(x)", "1"),
    # even-odd
    ("-\\sin(-x) + \\sin(-x)\\cos^2(-x)", "\\sin^3 x", ["-\\sin^3 x", "\\sin x(1 + \\cos^2 x)", "\\cos^3 x"], "\\sin x - \\sin x \\cos^2 x = \\sin x(1 - \\cos^2 x)", "-sin(-x)+sin(-x)*cos(-x)**2", "sin(x)**3"),
    ("(1 + \\cos(-x))(1 - \\cos(-x))", "\\sin^2 x", ["\\cos^2 x", "\\tan^2 x", "1"], "(1 + \\cos x)(1 - \\cos x) = 1 - \\cos^2 x", "(1+cos(-x))*(1-cos(-x))", "sin(x)**2"),
    ("\\sec(-x) - \\sec(-x)\\sin^2 x", "\\cos x", ["-\\cos x", "\\sin x", "\\sec x"], "\\sec x(1 - \\sin^2 x) = \\frac{1}{\\cos x} \\cdot \\cos^2 x", "sec(-x)-sec(-x)*sin(x)**2", "cos(x)"),
    ("\\csc(-x) - \\cos(-x)\\cot(-x)", "-\\sin x", ["\\sin x", "\\cos x", "-\\csc x"], "-\\frac{1}{\\sin x} + \\frac{\\cos^2 x}{\\sin x} = \\frac{\\cos^2 x - 1}{\\sin x} = \\frac{-\\sin^2 x}{\\sin x}", "csc(-x)-cos(-x)*cot(-x)", "-sin(x)"),
    ("\\tan(-x)\\csc(-x)\\cos(-x)\\sin(-x)", "-\\sin x", ["\\sin x", "\\cos x", "-\\cos x"], "(-\\tan x)(-\\csc x)(\\cos x)(-\\sin x) = -\\frac{\\sin x}{\\cos x} \\cdot \\frac{1}{\\sin x} \\cdot \\cos x \\cdot \\sin x", "tan(-x)*csc(-x)*cos(-x)*sin(-x)", "-sin(x)"),
    ("2\\sec^2(-x) - 1 + \\tan^2(-x)", "3\\sec^2 x - 2", ["3\\sec^2 x", "\\sec^2 x", "3\\tan^2 x - 2"], "2\\sec^2 x - 1 + (\\sec^2 x - 1)", "2*sec(-x)**2-1+tan(-x)**2", "3*sec(x)**2-2"),
    ("\\cos(-x)\\sec x", "1", ["-1", "\\cos^2 x", "\\sec^2 x"], "\\cos x \\cdot \\frac{1}{\\cos x}", "cos(-x)*sec(x)", "1"),
    ("\\frac{\\sin(-x)}{\\cos(-x)}", "-\\tan x", ["\\tan x", "-\\cot x", "\\cot x"], "\\frac{-\\sin x}{\\cos x}", "sin(-x)/cos(-x)", "-tan(x)"),
]


@generator("simplify-identities", "Simplifying with identities")
def simplify_identities(rng: random.Random) -> Spec:
    expr, ans, wrong, steps, *_ = rng.choice(SIMPLIFY_CASES)
    even_odd = "(-" in expr
    return Spec(
        prompt=f"Simplify ${expr}$ to a single term.",
        answer=f"${ans}$",
        kind="choice",
        distractors=[f"${w}$" for w in wrong],
        explanation=("First use the even-odd identities: $\\cos$ and $\\sec$ drop the negative, the other four pull it out front. " if even_odd else "Rewrite everything in sines and cosines, then cancel. ")
        + f"${expr} = {steps} = {ans}$.",
    )


QUADS = {1: "Quadrant I", 2: "Quadrant II", 3: "Quadrant III", 4: "Quadrant IV"}


@generator("pythagorean-identities", "Using the Pythagorean identities")
def pythagorean_identities(rng: random.Random) -> Spec:
    a, b, c = rng.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)])
    if rng.random() < 0.5:
        a, b = b, a
    q = rng.randint(1, 4)
    sx = 1 if q in (1, 4) else -1
    sy = 1 if q in (1, 2) else -1
    x, y = sp.Rational(sx * b, c), sp.Rational(sy * a, c)
    case = rng.choice(["sin->cos", "cos->sin", "tan->sec", "cot->csc", "sin->tan"])
    if case == "sin->cos":
        given, gval, want, val = "sin", y, "cos", x
        steps = f"$\\cos^2\\theta = 1 - \\sin^2\\theta = 1 - {L(y**2)} = {L(x**2)}$, so $\\cos\\theta = \\pm {L(abs(x))}$."
    elif case == "cos->sin":
        given, gval, want, val = "cos", x, "sin", y
        steps = f"$\\sin^2\\theta = 1 - \\cos^2\\theta = 1 - {L(x**2)} = {L(y**2)}$, so $\\sin\\theta = \\pm {L(abs(y))}$."
    elif case == "tan->sec":
        given, gval, want, val = "tan", y / x, "sec", 1 / x
        steps = f"$\\sec^2\\theta = 1 + \\tan^2\\theta = 1 + {L((y / x) ** 2)} = {L(1 / x**2)}$, so $\\sec\\theta = \\pm {L(abs(1 / x))}$."
    elif case == "cot->csc":
        given, gval, want, val = "cot", x / y, "csc", 1 / y
        steps = f"$\\csc^2\\theta = 1 + \\cot^2\\theta = 1 + {L((x / y) ** 2)} = {L(1 / y**2)}$, so $\\csc\\theta = \\pm {L(abs(1 / y))}$."
    else:
        given, gval, want, val = "sin", y, "tan", y / x
        steps = f"$\\cos^2\\theta = 1 - {L(y**2)} = {L(x**2)}$, so $\\cos\\theta = {L(x)}$ in this quadrant. Then $\\tan\\theta = \\frac{{\\sin\\theta}}{{\\cos\\theta}} = \\frac{{{L(y)}}}{{{L(x)}}}$."
    sign_rule = f"In {QUADS[q]}, $\\{want}\\theta$ is {'positive' if val > 0 else 'negative'}."
    return Spec(
        prompt=f"If $\\{given}\\theta = {L(gval)}$ and $\\theta$ is in {QUADS[q]}, find $\\{want}\\theta$.",
        answer=m(val),
        kind="numbers",
        expected=[val],
        distractors=value_options(val, [-val, 1 / val, -1 / val, gval, 1 - gval]),
        input_hint="e.g. -12/13",
        explanation=steps + " " + sign_rule + f" So $\\{want}\\theta = {L(val)}$.",
    )


EVEN = {"cos", "sec"}


@generator("even-odd-identities", "Even-odd identities")
def even_odd_identities(rng: random.Random) -> Spec:
    variant = rng.choice(["chart", "chart", "evaluate", "evaluate"])
    if variant == "chart":
        order = rng.sample(FUNCS, 6)
        with_rule = rng.random() < 0.5
        rows = [[f"$\\{f}$", None, None] if with_rule else [f"$\\{f}$", None] for f in order]
        answers = []
        for f in order:
            answers.append("Even" if f in EVEN else "Odd")
            if with_rule:
                answers.append(f"$\\{f}\\theta$" if f in EVEN else f"$-\\{f}\\theta$")
        extras = ["$-\\cos\\theta$", "$\\sin\\theta$"] if with_rule else []
        return Spec(
            prompt="Fill in whether each function is even or odd" + (", and what it does to a negative angle." if with_rule else "."),
            answer="",
            kind="fill",
            fill=Fill(["Function", "Even or odd", *(["$f(-\\theta) =$"] if with_rule else [])], rows, answers, extras=extras, reusable=not with_rule),
            explanation="Reflecting an angle across the $x$-axis keeps $x$ and flips $y$. So $\\cos$ (which is $x$) and its reciprocal $\\sec$ are **even**: $\\cos(-\\theta) = \\cos\\theta$. "
            "Everything that uses $y$ - $\\sin$, $\\csc$, $\\tan$, $\\cot$ - is **odd**: the negative comes out front.",
        )
    fn = rng.choice(FUNCS)
    deg = rng.choice([30, 45, 60, 120, 135, 150])
    val = trig(fn, -deg)
    pos = trig(fn, deg)
    return Spec(
        prompt=f"Use an even-odd identity to find $\\{fn}\\left(-{rad_tex(deg)}\\right)$.",
        answer=answer_text(val),
        kind="numbers",
        expected=[val],
        distractors=value_options(val, [pos if fn not in EVEN else -pos, -val, trig(RECIPROCAL[fn], deg), 1 / val if val != 0 else 2]),
        input_hint="e.g. -sqrt(3)/2",
        explanation=(f"$\\{fn}$ is even, so $\\{fn}\\left(-{rad_tex(deg)}\\right) = \\{fn}\\left({rad_tex(deg)}\\right) = {L(val)}$."
                     if fn in EVEN else
                     f"$\\{fn}$ is odd, so $\\{fn}\\left(-{rad_tex(deg)}\\right) = -\\{fn}\\left({rad_tex(deg)}\\right) = -\\left({L(pos)}\\right) = {L(val)}$."),
    )


# ---------------------------------------------------------------- 9-11. equations


def pi_tex(q) -> str:
    """LaTeX for q*pi where q is rational: 5/6 -> \\frac{5\\pi}{6}."""
    q = sp.nsimplify(q)
    if q == 0:
        return "0"
    sign = "-" if q < 0 else ""
    p, d = abs(q.p), q.q
    top = "\\pi" if p == 1 else f"{p}\\pi"
    return f"{sign}{top}" if d == 1 else f"{sign}\\frac{{{top}}}{{{d}}}"


def solutions(fn: str, val) -> list[int]:
    """Special angles in [0, 360) where fn equals val."""
    return [d for d in SPECIAL if trig(fn, d) is not UNDEFINED and sp.simplify(trig(fn, d) - val) == 0]


def angles_list(degs) -> list[sp.Expr]:
    return [sp.pi * sp.Rational(d, 180) for d in degs]


def angles_text(qs) -> str:
    qs = sorted(set(sp.nsimplify(q) for q in qs))
    if not qs:
        return "no solution"
    return ", ".join(f"${pi_tex(q)}$" for q in qs)


def angle_options(correct_qs, wrong_lists) -> list[str]:
    right = angles_text(correct_qs)
    out = []
    for qs in wrong_lists:
        text = angles_text(qs)
        if text != right and text not in out:
            out.append(text)
    return out


SIN_COS_VALUES = [sp.Rational(1, 2), -sp.Rational(1, 2), sp.sqrt(2) / 2, -sp.sqrt(2) / 2, sp.sqrt(3) / 2, -sp.sqrt(3) / 2, sp.Integer(1), sp.Integer(-1), sp.Integer(0)]
TAN_VALUES = [sp.Integer(1), sp.Integer(-1), sp.sqrt(3), -sp.sqrt(3), sp.sqrt(3) / 3, -sp.sqrt(3) / 3]


def linear_equation(rng: random.Random, fn: str, val) -> tuple[str, str]:
    """An equation a*fn(x) + b = c whose solution is fn(x) = val, plus the isolating step."""
    var = f"\\{fn} x"
    if val.is_Rational:
        a = val.q * rng.choice([1, 1, 2]) if val != 0 else rng.choice([2, 3, 5])
        b = rng.randint(-5, 5)
        c = a * val + b
        lhs = f"{'' if a == 1 else a}{var}" + (f" + {b}" if b > 0 else f" - {-b}" if b < 0 else "")
        eq = f"{lhs} = {L(c)}"
        step = f"${a if a != 1 else ''}{var} = {L(c - b)}$, so ${var} = {L(val)}$." if (a != 1 or b != 0) else f"${var} = {L(val)}$."
        return eq, step
    # radical values: clear the fraction, keep the radical as the constant
    k = val * (2 if fn != "tan" or abs(val) < 1 else 1)
    a = 2 if fn != "tan" or abs(val) < 1 else 1
    if fn == "tan" and abs(val) < 1:  # tan x = sqrt(3)/3  ->  3 tan x - sqrt(3) = 0
        a, k = 3, 3 * val
    const = -k
    eq = f"{a if a != 1 else ''}{var} {'+' if const > 0 else '-'} {L(abs(const))} = 0"
    step = f"${a if a != 1 else ''}{var} = {L(k)}$, so ${var} = {L(val)}$." if a != 1 else f"${var} = {L(val)}$."
    return eq, step


def solve_explanation(fn: str, val, degs) -> str:
    if val == 0 or abs(val) == 1 and fn != "tan":
        where = ", ".join(f"${rad_tex(d)}$" for d in degs)
        return f"${L(val)}$ is a {'$y$' if fn == 'sin' else '$x$'}-value only on an axis: ${'x' if True else ''}$ = {where}." if fn != "tan" else f"$\\tan x = 0$ at {where}."
    ref = reference(degs[0])
    quads = sorted({quadrant(d) for d in degs})
    sign = "positive" if val > 0 else "negative"
    builds = {1: "$r$", 2: "$\\pi - r$", 3: "$\\pi + r$", 4: "$2\\pi - r$"}
    return (
        f"The reference angle with $\\{fn} r = {L(abs(val))}$ is $r = {rad_tex(ref)}$. "
        f"$\\{fn}$ is {sign} in " + " and ".join(QUAD_NAMES[q - 1] for q in quads) + ". "
        + " ".join(f"{QUAD_NAMES[quadrant(d) - 1]}: {builds[quadrant(d)]} $= {rad_tex(d)}$." for d in degs)
    )


@generator("trig-equations-interval", "Solving trig equations on [0, 2π)")
def trig_equations_interval(rng: random.Random) -> Spec:
    fn = rng.choice(["sin", "cos", "sin", "cos", "tan"])
    val = rng.choice(TAN_VALUES if fn == "tan" else SIN_COS_VALUES)
    eq, step = linear_equation(rng, fn, val)
    degs = solutions(fn, val)
    qs = [sp.Rational(d, 180) for d in degs]
    other = "cos" if fn == "sin" else "sin"
    wrong = [
        [sp.Rational(d, 180) for d in solutions(fn, -val)],
        [sp.Rational(d, 180) for d in solutions(other, val)] if fn != "tan" else [sp.Rational(d, 180) for d in solutions("tan", 1 / val if val else 1)],
        qs[:1],
        [(1 - q) % 2 for q in qs],  # mirrored across the y-axis: wrong quadrants
        [q + sp.Rational(1, 2) for q in qs if q + sp.Rational(1, 2) < 2],
    ]
    return Spec(
        prompt=f"Solve ${eq}$ on $[0, 2\\pi)$.",
        answer=angles_text(qs),
        kind="numbers",
        expected=angles_list(degs),
        distractors=angle_options(qs, wrong),
        input_hint="Exact radians, separated by commas: 7pi/6, 11pi/6",
        explanation="Isolate the trig function: " + step + " " + solve_explanation(fn, val, degs),
    )


@generator("multiple-angle-equations", "Equations like sin(3x) = k")
def multiple_angle_equations(rng: random.Random) -> Spec:
    fn = rng.choice(["sin", "cos"])
    n = rng.choice([2, 2, 3, 4])
    val = rng.choice([v for v in SIN_COS_VALUES if v != 0 and abs(v) != 1] + [sp.Integer(-1), sp.Integer(1)])
    base = solutions(fn, val)
    base_q = [sp.Rational(d, 180) for d in base]
    qs = sorted({(b + 2 * k) / n for b in base_q for k in range(n)})
    wrong = [
        [b / n for b in base_q],  # forgot the extra cycles
        base_q,  # forgot to divide
        sorted({(b + k) / n for b in base_q for k in range(n)}),  # added pi instead of 2pi
        sorted({(b + 2 * k) / n for b in [sp.Rational(d, 180) for d in solutions(fn, -val)] for k in range(n)}),
    ]
    cycles = ", ".join(f"${pi_tex(b + 2 * k)}$" for b in base_q for k in range(n))
    divided = ", ".join(f"${pi_tex((b + 2 * k) / n)}$" for b in base_q for k in range(n))
    equation, isolate = f"\\{fn}({n}x) = {L(val)}", ""
    if val.is_Rational and rng.random() < 0.5:
        # the exam's version: isolate the trig function first, e.g. 2 - sin(3x) = 1
        coef, const = rng.choice([1, 2, -1, -2]), rng.choice([1, 2, 3, -1])
        rhs = const + coef * val
        lead = {1: "", -1: "-", 2: "2", -2: "-2"}[coef]
        body = f"{lead}\\{fn}({n}x)"
        lhs = f"{const} {'-' if coef < 0 else '+'} {body.lstrip('-')}" if rng.random() < 0.5 else f"{body} {'+' if const > 0 else '-'} {abs(const)}"
        equation = f"{lhs} = {L(rhs)}"
        isolate = (f"Isolate the trig part first: {'subtract' if const > 0 else 'add'} {abs(const)} from both sides"
                   f"{f', then divide by {coef}' if coef != 1 else ''}, which gives $\\{fn}({n}x) = {L(val)}$. ")
    return Spec(
        prompt=f"Solve ${equation}$ on $[0, 2\\pi)$.",
        answer=angles_text(qs),
        kind="numbers",
        expected=[sp.pi * q for q in qs],
        distractors=angle_options(qs, wrong),
        input_hint="Exact radians, separated by commas",
        explanation=isolate + f"First solve for the whole argument: ${n}x = $ " + ", ".join(f"${rad_tex(d)}$" for d in base)
        + f". Because $x$ only goes to $2\\pi$, ${n}x$ goes around {n} times, so add $2\\pi$ to each answer {n - 1} more time{'s' if n > 2 else ''} *before* dividing: ${n}x = $ "
        + cycles + f". Now divide each by {n}: $x = $ " + divided + f". That's {len(qs)} solutions.",
    )


def general_text(base_q, n, period=None) -> str:
    period = sp.Rational(2, n) if period is None else period
    k_tex = f"{pi_tex(period)}k" if period != 1 else "\\pi k"
    if period == 2:
        k_tex = "2\\pi k"
    return " or ".join(f"$x = {k_tex}$" if b == 0 else f"$x = {pi_tex(b / n)} + {k_tex}$" for b in base_q)


@generator("general-solutions", "General solutions")
def general_solutions(rng: random.Random) -> Spec:
    fn = rng.choice(["sin", "cos"])
    n = rng.choice([1, 1, 2, 3, 4, 5])
    val = rng.choice([v for v in SIN_COS_VALUES if abs(v) != 1])
    base_q = [sp.Rational(d, 180) for d in solutions(fn, val)]
    right = general_text(base_q, n)
    opposite = [sp.Rational(d, 180) for d in solutions(fn, -val)]
    wrong = [
        general_text(base_q, n, sp.Rational(1, n)),  # period pi instead of 2pi
        " or ".join(f"$x = {pi_tex(b / n)} + 2\\pi k$" for b in base_q),  # forgot to divide 2pi k
        general_text(opposite, n),
        general_text(base_q[:1], n),
        general_text([sp.Rational(d, 180) for d in solutions("cos" if fn == "sin" else "sin", val)], n),
        general_text(base_q[:1], n, sp.Rational(1, n)),
    ]
    arg = "x" if n == 1 else f"{n}x"
    return Spec(
        prompt=f"Find all solutions of $\\{fn}({arg}) = {L(val)}$, where $k$ is any integer.",
        answer=right,
        kind="choice",
        distractors=[w for w in dict.fromkeys(wrong) if w != right],
        explanation=f"On one turn, ${arg} = $ " + ", ".join(f"${pi_tex(b)}$" for b in base_q)
        + ". Sine and cosine repeat every $2\\pi$, so add $2\\pi k$ to each: "
        + ", ".join(f"${arg} = {pi_tex(b)} + 2\\pi k$" for b in base_q)
        + (f". Then divide *everything* by {n}, including the $2\\pi k$: " + right + "." if n > 1 else "."),
    )


def poly_tex(coeffs: list, fn: str) -> str:
    """LaTeX for a polynomial in sin x / cos x, highest power first."""
    deg = len(coeffs) - 1
    terms = []
    for i, c in enumerate(coeffs):
        p = deg - i
        if c == 0:
            continue
        var = {0: "", 1: f"\\{fn} x", 2: f"\\{fn}^2 x", 3: f"\\{fn}^3 x"}[p]
        mag = abs(c)
        body = (L(mag) if mag != 1 or p == 0 else "") + var
        terms.append(("-" if c < 0 else "+", body))
    text = ("-" if terms[0][0] == "-" else "") + terms[0][1]
    for sign, body in terms[1:]:
        text += f" {sign} {body}"
    return text


@generator("factoring-trig-equations", "Solving trig equations by factoring")
def factoring_trig_equations(rng: random.Random) -> Spec:
    fn = rng.choice(["sin", "cos"])
    u = sp.Symbol("u")
    variant = rng.choice(["quadratic", "quadratic", "square", "gcf", "cubic"])
    in_range = [sp.Integer(-1), -sp.Rational(1, 2), sp.Integer(0), sp.Rational(1, 2), sp.Integer(1)]
    if variant == "square":
        target = rng.choice([sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4), sp.Integer(1)])
        a = target.q * rng.choice([1, 1, 2])
        b = rng.randint(0, 6)
        eq = f"{a}\\{fn}^2 x{' + ' + str(b) if b else ''} = {L(a * target + b)}"
        roots = [sp.sqrt(target), -sp.sqrt(target)]
        factor_step = f"$u^2 = {L(target)}$, so $u = \\pm {L(sp.sqrt(target))}$."
    else:
        if variant == "gcf":
            roots = [sp.Integer(0), rng.choice([v for v in in_range if v != 0])]
        elif variant == "cubic":
            roots = [sp.Integer(0), *rng.sample([v for v in in_range if v != 0], 2)]
        else:
            roots = rng.sample(in_range, 2) if rng.random() < 0.65 else [rng.choice(in_range), rng.choice([sp.Integer(2), sp.Integer(-2), sp.Integer(3), sp.Integer(4)])]
        poly = sp.expand(sp.prod([u - r for r in roots]))
        poly = sp.expand(poly * math.lcm(*[int(sp.nsimplify(c).q) for c in sp.Poly(poly, u).all_coeffs()]))
        coeffs = sp.Poly(poly, u).all_coeffs()
        # sometimes move terms across so it has to be set to zero first
        if rng.random() < 0.5 and len(coeffs) >= 3 and any(c != 0 for c in coeffs[1:]):
            left = [coeffs[0]] + [0] * (len(coeffs) - 1)
            right = [-c for c in coeffs[1:]]
            eq = f"{poly_tex(left, fn)} = {poly_tex(right, fn)}"
        else:
            eq = f"{poly_tex(coeffs, fn)} = 0"
        factor_step = f"Set it equal to zero: ${sp.latex(poly)} = 0$. Factor: ${sp.latex(sp.factor(poly))} = 0$, so $u = $ " + ", ".join(f"${L(r)}$" for r in roots) + "."
    good = [r for r in roots if abs(r) <= 1]
    bad = [r for r in roots if abs(r) > 1]
    degs = sorted({d for r in good for d in solutions(fn, r)})
    qs = [sp.Rational(d, 180) for d in degs]
    wrong = [
        [sp.Rational(d, 180) for r in good[:1] for d in solutions(fn, r)],
        [sp.Rational(d, 180) for r in good for d in solutions("cos" if fn == "sin" else "sin", r)],
        [sp.Rational(d, 180) for r in good for d in solutions(fn, -r)],
        qs + [sp.Rational(1, 2)] if sp.Rational(1, 2) not in qs else qs[1:],
    ]
    return Spec(
        prompt=f"Solve ${eq}$ on $[0, 2\\pi)$.",
        answer=angles_text(qs),
        kind="numbers",
        expected=angles_list(degs),
        distractors=angle_options(qs, wrong),
        input_hint="Exact radians, separated by commas",
        explanation=f"Let $u = \\{fn} x$. " + factor_step + " "
        + (" ".join(f"$\\{fn} x = {L(r)}$ has no solution, because $\\{fn}$ only goes from $-1$ to $1$." for r in bad) + " " if bad else "")
        + " ".join(f"$\\{fn} x = {L(r)}$: " + ", ".join(f"${rad_tex(d)}$" for d in solutions(fn, r)) + "." for r in good),
    )


# ---------------------------------------------------------------- 12-14. inverse trig

INVERSE = {
    "sin": ("$[-1, 1]$", "$\\left[-\\frac{\\pi}{2}, \\frac{\\pi}{2}\\right]$"),
    "cos": ("$[-1, 1]$", "$[0, \\pi]$"),
    "tan": ("$(-\\infty, \\infty)$", "$\\left(-\\frac{\\pi}{2}, \\frac{\\pi}{2}\\right)$"),
}


@generator("inverse-trig-ranges", "Inverse trig domains and ranges")
def inverse_trig_ranges(rng: random.Random) -> Spec:
    variant = rng.choice(["chart", "chart", "output", "graph"])
    if variant == "chart":
        order = rng.sample(list(INVERSE), 3)
        rows = [[f"$\\{f}^{{-1}} x$", None, None] for f in order]
        answers = [a for f in order for a in INVERSE[f]]
        return Spec(
            prompt="Fill in the domain and range of each inverse trig function.",
            answer="",
            kind="fill",
            fill=Fill(["Function", "Domain (inputs)", "Range (outputs)"], rows, answers, extras=["$[0, 2\\pi)$", "$[-\\pi, \\pi]$", "$(0, \\pi)$"]),
            explanation="Each inverse swaps the domain and range of the original function on a piece that passes the horizontal line test. "
            "$\\sin^{-1}$ and $\\tan^{-1}$ output angles on the right half of the circle (QIV and QI); $\\cos^{-1}$ outputs the top half (QI and QII). "
            "Sine and cosine only output $-1$ to $1$, so that's what their inverses accept. $\\tan^{-1}$'s range uses parentheses because $\\tan$ is undefined at $\\pm\\frac{\\pi}{2}$.",
        )
    if variant == "output":
        f = rng.choice(list(INVERSE))
        lo, hi = {"sin": (-90, 90), "cos": (0, 180), "tan": (-89, 89)}[f]
        outside = rng.choice([d for d in (-150, -120, 120, 135, 150, 210, -60, -45, 100) if not lo <= d <= hi])
        inside = rng.sample([d for d in (-60, -45, -30, 0, 30, 60, 90, 120, 135, 150) if lo <= d <= hi], 3)
        return Spec(
            prompt=f"Which of these can **not** be an output of $\\{f}^{{-1}} x$?",
            answer=f"${rad_tex(outside)}$",
            kind="choice",
            distractors=[f"${rad_tex(d)}$" for d in inside],
            explanation=f"The range of $\\{f}^{{-1}} x$ is {INVERSE[f][1]}. ${rad_tex(outside)}$ is outside it.",
        )
    f = rng.choice(list(INVERSE))
    desc = {
        "sin": "rises from $\\left(-1, -\\frac{\\pi}{2}\\right)$ through the origin to $\\left(1, \\frac{\\pi}{2}\\right)$, with endpoints",
        "cos": "falls from $(-1, \\pi)$ through $\\left(0, \\frac{\\pi}{2}\\right)$ to $(1, 0)$, with endpoints",
        "tan": "rises through the origin forever in both directions, leveling off toward horizontal asymptotes at $y = \\pm\\frac{\\pi}{2}$ instead of ending",
    }[f]
    return Spec(
        prompt=f"A graph {desc}. Which function is it?",
        answer=f"$y = \\{f}^{{-1}} x$",
        kind="choice",
        choices=["$y = \\sin^{-1} x$", "$y = \\cos^{-1} x$", "$y = \\tan^{-1} x$"],
        explanation={
            "sin": "Domain $[-1, 1]$, range $\\left[-\\frac{\\pi}{2}, \\frac{\\pi}{2}\\right]$, passing through the origin: that's $\\sin^{-1}$.",
            "cos": "It starts high at $\\pi$ and ends at $0$ - decreasing, with range $[0, \\pi]$: that's $\\cos^{-1}$. It's the only one of the three that decreases.",
            "tan": "Domain is all real numbers and the graph has horizontal asymptotes at $\\pm\\frac{\\pi}{2}$: that's $\\tan^{-1}$.",
        }[f],
    )


@generator("evaluating-inverse-trig", "Evaluating inverse trig functions")
def evaluating_inverse_trig(rng: random.Random) -> Spec:
    f = rng.choice(list(INVERSE))
    if rng.random() < 0.35:
        x = round(rng.uniform(-0.98, 0.98), 4) if f != "tan" else round(rng.uniform(-6, 6), 4)
        val = {"sin": math.asin, "cos": math.acos, "tan": math.atan}[f](x)
        wrong = [math.degrees(val), -val, math.pi - val, {"sin": math.acos, "cos": math.asin, "tan": math.atan}[f](abs(x) if f == "tan" else x) if f != "tan" else val + math.pi]
        return Spec(
            prompt=f"Use a calculator in radian mode to evaluate $\\{f}^{{-1}}({x:g})$. Round to four decimal places.",
            answer=f"${dec(val, 4)}$",
            kind="numbers",
            expected=[rounded(val, 4)],
            distractors=dec_options(val, wrong, places=4),
            tolerance=0.00006,
            input_hint="e.g. 0.5716",
            explanation=f"In radian mode, $\\{f}^{{-1}}({x:g}) \\approx {dec(val, 4)}$. Check: it's in the range {INVERSE[f][1]}. "
            "If you got a number like 30-something or bigger than $\\pi$, the calculator was in degree mode.",
        )
    vals = {"sin": [v for v in SIN_COS_VALUES], "cos": [v for v in SIN_COS_VALUES], "tan": TAN_VALUES + [sp.Integer(0)]}[f]
    x = rng.choice(vals)
    window = [0, 30, 45, 60, 90, 120, 135, 150, 180] if f == "cos" else [-90, -60, -45, -30, 0, 30, 45, 60, 90]
    ans = next(d for d in window if trig(f, d) is not UNDEFINED and sp.simplify(trig(f, d) - x) == 0)
    wrong = [d for d in solutions(f, x) if d != ans % 360] + [-ans, reference(ans), 180 - ans, ans + 180, 90 - ans, ans - 90]
    wrong = [d for d in wrong if -360 < d < 360]
    return Spec(
        prompt=f"Find the exact value of $\\{f}^{{-1}}\\left({L(x)}\\right)$.",
        answer=f"${rad_tex(ans)}$",
        kind="numbers",
        expected=[sp.pi * sp.Rational(ans, 180)],
        distractors=[f"${rad_tex(d)}$" for d in dict.fromkeys(wrong) if d != ans],
        input_hint="e.g. -pi/3",
        explanation=f"Which angle in {INVERSE[f][1]} has $\\{f} = {L(x)}$? "
        + (f"The reference angle is ${rad_tex(reference(ans))}$, and the {'negative' if x < 0 else 'positive'} value " if x != 0 and abs(x) != 1 or f == "tan" and x != 0 else "")
        + (f"puts it at ${rad_tex(ans)}$." if (x != 0 and abs(x) != 1) or (f == 'tan' and x != 0) else f"It's ${rad_tex(ans)}$.")
        + {"sin": " $\\sin^{-1}$ only answers with angles from $-\\frac{\\pi}{2}$ to $\\frac{\\pi}{2}$, so negative inputs give negative angles (QIV, measured clockwise).",
           "cos": " $\\cos^{-1}$ only answers with angles from $0$ to $\\pi$, so negative inputs land in QII.",
           "tan": " $\\tan^{-1}$ only answers with angles between $-\\frac{\\pi}{2}$ and $\\frac{\\pi}{2}$, so negative inputs give negative angles."}[f],
    )


@generator("inverse-trig-equations", "Solving equations with inverse trig")
def inverse_trig_equations(rng: random.Random) -> Spec:
    f = rng.choice(["sin", "cos", "tan"])
    squared = rng.random() < 0.3 and f != "tan"
    if f == "tan":
        a, b = rng.choice([(5, 4), (3, 7), (2, 5), (4, 3), (7, 2)])
        b *= rng.choice([1, -1])
        v = sp.Rational(b, a)
        eq = f"{a}\\tan x {'-' if b > 0 else '+'} {abs(b)} = 0"
    else:
        a, b = rng.choice([(5, 2), (5, 3), (4, 3), (3, 1), (5, 1), (10, 7), (4, 1)])
        if squared:
            v = sp.Rational(b, a)
            eq = f"{a * a}\\{f}^2 x - {b * b} = 0"
        else:
            b *= rng.choice([1, -1])
            v = sp.Rational(b, a)
            eq = f"{a}\\{f} x {'-' if b > 0 else '+'} {abs(b)} = 0"
    targets = [v, -v] if squared else [v]
    sols = []
    for t in targets:
        t = float(t)
        if f == "sin":
            p = math.asin(t)
            sols += [p % (2 * math.pi), (math.pi - p) % (2 * math.pi)]
        elif f == "cos":
            p = math.acos(t)
            sols += [p, 2 * math.pi - p]
        else:
            p = math.atan(t)
            sols += [p % (2 * math.pi), (p + math.pi) % (2 * math.pi)]
    sols = sorted(set(round(s, 4) for s in sols))
    principal = {"sin": math.asin, "cos": math.acos, "tan": math.atan}[f](float(v))
    wrong_sets = [
        [principal],
        [principal, math.pi - principal] if f == "cos" else [principal, 2 * math.pi - principal] if f == "sin" else [principal, principal + 2 * math.pi],
        [s + 0.5 for s in sols[:2]],
    ]
    def show(vals):
        return ", ".join(f"${dec(s, 4)}$" for s in sorted(vals))
    right = show(sols)
    distractors = [w for w in dict.fromkeys(show(ws) for ws in wrong_sets) if w != right]
    isolate = (f"$\\{f}^2 x = {L(v**2)}$, so $\\{f} x = \\pm {L(abs(v))}$." if squared else f"$\\{f} x = {L(v)}$.")
    second = {
        "sin": "Sine has the same value at $\\theta$ and $\\pi - \\theta$, so the second angle is $\\pi$ minus the first.",
        "cos": "Cosine has the same value at $\\theta$ and $2\\pi - \\theta$, so the second angle is $2\\pi$ minus the first.",
        "tan": "Tangent repeats every $\\pi$, so the second angle is the first plus $\\pi$.",
    }[f]
    return Spec(
        prompt=f"Solve ${eq}$ on $[0, 2\\pi)$. Round to four decimal places.",
        answer=right,
        kind="numbers",
        expected=[rounded(s, 4) for s in sols],
        distractors=distractors,
        tolerance=0.0002,
        input_hint="e.g. 0.6747, 3.8163",
        explanation=f"Isolate: {isolate} The calculator gives $\\{f}^{{-1}}({L(v)}) \\approx {dec(principal, 4)}$"
        + (" (negative, so add $2\\pi$ to bring it into $[0, 2\\pi)$)" if principal < 0 else "")
        + f". {second}"
        + (f" Then repeat with $\\{f} x = {L(-v)}$." if squared else "")
        + f" Solutions: {right}.",
    )
