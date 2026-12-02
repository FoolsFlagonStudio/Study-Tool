"""Section 4, Module 14 - Solving Oblique Triangles (Law of Sines, Law of Cosines)."""

from __future__ import annotations

import math
import random

from ..core.problem import Fill, Spec, generator
from .exponentials import dec, dec_options, rounded
from .graphs import triangle

TOL = 0.11  # nearest tenth, with room for rounding in intermediate steps


def sin(d):
    return math.sin(math.radians(d))


def cos(d):
    return math.cos(math.radians(d))


def asin_d(v):
    return math.degrees(math.asin(v))


def acos_d(v):
    return math.degrees(math.acos(v))


def g(v) -> str:
    """A given measurement as text: 12, 12.5, 37.2."""
    return f"{v:g}"


def tenth(v) -> str:
    return dec(v, 1)


def opts(val, wrong, unit=""):
    out = dec_options(val, [w for w in wrong if w is not None and math.isfinite(w) and w > 0], places=1)
    return [o + unit for o in out]


def random_triangle(rng: random.Random, decimals: bool = False):
    """Angles (A, B, C) in degrees, none tiny, and sides (a, b, c) with one side a 'nice' length."""
    while True:
        if decimals:
            A = round(rng.uniform(15, 120), 1)
            B = round(rng.uniform(15, 150 - A), 1)
        else:
            A = rng.randint(15, 120)
            B = rng.randint(15, max(16, 150 - A))
        C = round(180 - A - B, 1)
        if C >= 12:
            break
    k = rng.choice([5, 6, 8, 9, 10, 12, 14, 15, 18, 20, 24, 25, 30, 40, 45, 50, 60, 75, 80, 100]) / sin(A)
    return (A, B, C), (k * sin(A), k * sin(B), k * sin(C))


def named(rng: random.Random):
    """Shuffle which letters play which role, so problems aren't always 'find a'."""
    return rng.sample(["A", "B", "C"], 3)


SIDE = {"A": "a", "B": "b", "C": "c"}


# ---------------------------------------------------------------- 1. which tool


CASES = {
    "AAS": ("Two angles and a side **not** between them", "Law of Sines"),
    "ASA": ("Two angles and the side **between** them", "Law of Sines"),
    "SSA": ("Two sides and an angle **not** between them", "Law of Sines (ambiguous case)"),
    "SAS": ("Two sides and the angle **between** them", "Law of Cosines"),
    "SSS": ("All three sides", "Law of Cosines"),
}


@generator("triangle-cases", "AAS, ASA, SSA, SAS, SSS: which law?")
def triangle_cases(rng: random.Random) -> Spec:
    variant = rng.choice(["chart", "classify", "classify", "law"])
    if variant == "chart":
        order = rng.sample(list(CASES), 5)
        both = rng.random() < 0.5
        rows = [[f"**{k}**", None, None] if both else [f"**{k}**", None] for k in order]
        answers = [x for k in order for x in ((CASES[k][0], CASES[k][1]) if both else (CASES[k][1],))]
        return Spec(
            prompt="Fill in what each case gives you" + (" and which law solves it." if both else ": which law solves it? (Tiles can be used more than once.)"),
            answer="",
            kind="fill",
            fill=Fill(["Case", *(["What you know"] if both else []), "Use"], rows, answers, reusable=not both, extras=["Pythagorean theorem", "Two angles only"] if both else ["Pythagorean theorem"]),
            explanation="Read the letters in order around the triangle. If you know an angle **and the side across from it** (AAS, ASA after finding the third angle, SSA), you have a matching pair, so the Law of Sines works. "
            "If you don't have any matching pair (SAS, SSS), start with the Law of Cosines. SSA is ambiguous: it can give 0, 1, or 2 triangles.",
        )
    (A, B, C), (a, b, c) = random_triangle(rng)
    case = rng.choice(list(CASES))
    p, q, r = named(rng)
    ang = {"A": A, "B": B, "C": C}
    sid = {"A": a, "B": b, "C": c}
    if case == "AAS":
        given = f"${p} = {ang[p]}°$, ${q} = {ang[q]}°$, ${SIDE[p]} = {round(sid[p])}$"
    elif case == "ASA":
        given = f"${p} = {ang[p]}°$, ${q} = {ang[q]}°$, ${SIDE[r]} = {round(sid[r])}$"
    elif case == "SSA":
        given = f"${SIDE[p]} = {round(sid[p])}$, ${SIDE[q]} = {round(sid[q])}$, ${p} = {ang[p]}°$"
    elif case == "SAS":
        given = f"${SIDE[p]} = {round(sid[p])}$, ${SIDE[q]} = {round(sid[q])}$, ${r} = {ang[r]}°$"
    else:
        given = f"${SIDE[p]} = {round(sid[p])}$, ${SIDE[q]} = {round(sid[q])}$, ${SIDE[r]} = {round(sid[r])}$"
    why = {
        "AAS": f"Two angles, and side ${SIDE[p]}$ is across from angle ${p}$ - not between the two angles. AAS: Law of Sines.",
        "ASA": f"Two angles, and side ${SIDE[r]}$ is the side between vertices ${p}$ and ${q}$. ASA: find the third angle, then Law of Sines.",
        "SSA": f"Two sides and angle ${p}$, which is across from side ${SIDE[p]}$ (not between the sides). SSA: Law of Sines, and check for 0, 1, or 2 triangles.",
        "SAS": f"Two sides and angle ${r}$, which sits between sides ${SIDE[p]}$ and ${SIDE[q]}$. SAS: Law of Cosines.",
        "SSS": "Three sides, no angles. SSS: Law of Cosines.",
    }[case]
    if variant == "classify":
        return Spec(
            prompt=f"A triangle has {given}. Which case is this?",
            answer=case,
            kind="choice",
            choices=list(CASES),
            explanation=why + " (Side $a$ is always across from angle $A$, and so on.)",
        )
    return Spec(
        prompt=f"A triangle has {given}. What should you use to start solving it?",
        answer=CASES[case][1],
        kind="choice",
        choices=["Law of Sines", "Law of Sines (ambiguous case)", "Law of Cosines", "Pythagorean theorem"],
        explanation=why + " The Pythagorean theorem only works for right triangles.",
    )


# ---------------------------------------------------------------- 2. law of sines (AAS, ASA)


@generator("law-of-sines", "Law of Sines: AAS and ASA")
def law_of_sines(rng: random.Random) -> Spec:
    decimals = rng.random() < 0.4
    (A, B, C), (a, b, c) = random_triangle(rng, decimals)
    ang = {"A": A, "B": B, "C": C}
    p, q, r = named(rng)
    asa = rng.random() < 0.45
    known = r if asa else p  # the known side's opposite vertex
    side_val = round(({"A": a, "B": b, "C": c})[known], 1 if decimals else 0)
    scale = side_val / sin(ang[known])
    sides = {v: scale * sin(ang[v]) for v in "ABC"}
    target = rng.choice([v for v in "ABC" if v != known])
    ask_angle = rng.random() < 0.2
    labels = {p: f"{ang[p]}°", q: f"{ang[q]}°", SIDE[known]: g(side_val)}
    case = "ASA" if asa else "AAS"
    third = r
    steps = f"Third angle: ${third} = 180° - {ang[p]}° - {ang[q]}° = {ang[third]}°$. " if third != target or not ask_angle else ""
    if ask_angle:
        labels[third] = "?"
        return Spec(
            prompt=f"In triangle $ABC$, ${p} = {ang[p]}°$ and ${q} = {ang[q]}°$. Find angle ${third}$.",
            answer=f"${ang[third]}°$",
            kind="numbers",
            expected=[rounded(ang[third], 1)],
            distractors=[f"${w}°$" for w in dict.fromkeys([round(180 - ang[p], 1), round(90 - ang[q], 1) if ang[q] < 90 else round(ang[p] + ang[q] - 90, 1), round(360 - ang[p] - ang[q], 1), round(ang[p] + ang[q], 1)]) if w != ang[third] and w > 0],
            figure=triangle((A, B, C), labels),
            input_hint="Degrees, e.g. 51.1",
            explanation=f"The angles of a triangle add to $180°$: ${third} = 180° - {ang[p]}° - {ang[q]}° = {ang[third]}°$.",
        )
    labels[SIDE[target]] = "?"
    val = sides[target]
    wrong = [
        side_val * sin(ang[known]) / sin(ang[target]),  # ratio upside down
        side_val * sin(ang[target]),  # forgot to divide
        side_val * sin(ang[[v for v in "ABC" if v not in (known, target)][0]]) / sin(ang[known]),  # paired with the wrong angle
        side_val * math.sin(ang[target]) / math.sin(ang[known]) if abs(math.sin(ang[known])) > 0.05 else None,  # calculator in radians
        side_val * cos(ang[target]) / cos(ang[known]) if abs(cos(ang[known])) > 0.05 else None,
    ]
    return Spec(
        prompt=f"In triangle $ABC$ ({case}), ${p} = {ang[p]}°$, ${q} = {ang[q]}°$, and ${SIDE[known]} = {g(side_val)}$. Find ${SIDE[target]}$ to the nearest tenth.",
        answer=f"${tenth(val)}$",
        kind="numbers",
        expected=[rounded(val, 1)],
        distractors=opts(val, wrong),
        tolerance=TOL,
        figure=triangle((A, B, C), labels),
        input_hint="e.g. 12.9",
        explanation=(f"Third angle first: ${third} = 180° - {ang[p]}° - {ang[q]}° = {ang[third]}°$. " if case == "ASA" or third in (known, target) else "")
        + f"Pair the side you know with its opposite angle, and put the unknown on top: "
        f"$\\frac{{{SIDE[target]}}}{{\\sin {ang[target]}°}} = \\frac{{{g(side_val)}}}{{\\sin {ang[known]}°}}$, so "
        f"${SIDE[target]} = \\frac{{{g(side_val)} \\sin {ang[target]}°}}{{\\sin {ang[known]}°}} \\approx {tenth(val)}$. Calculator in **degree** mode.",
    )


@generator("law-of-sines-applications", "Law of Sines word problems")
def law_of_sines_applications(rng: random.Random) -> Spec:
    story = rng.choice(["surveyors", "trees", "guy-wire", "lighthouse"])
    if story == "surveyors":
        base = rng.choice([40, 47, 60, 80, 120, 150, 180, 200, 250])
        a1, a2 = rng.randint(35, 75), rng.randint(35, 75)
        top = 180 - a1 - a2
        which = rng.choice([1, 2])
        mine, other = (a1, a2) if which == 1 else (a2, a1)
        val = base * sin(other) / sin(top)
        return Spec(
            prompt=f"Two surveyors stand {base} m apart on one bank of a river. Each sights the same rock on the far bank: Surveyor 1's angle (between the line to Surveyor 2 and the line to the rock) is ${a1}°$, and Surveyor 2's is ${a2}°$. How far is **Surveyor {which}** from the rock, to the nearest tenth of a meter?",
            answer=f"${tenth(val)}$ m",
            kind="numbers",
            expected=[rounded(val, 1)],
            distractors=opts(val, [base * sin(mine) / sin(top), base * sin(top) / sin(other), base * sin(other), base / sin(top)], " m"),
            tolerance=TOL,
            input_hint="Meters, e.g. 171.7",
            explanation=f"The angle at the rock is $180° - {a1}° - {a2}° = {top}°$, and it's across from the {base} m baseline. "
            f"Surveyor {which}'s distance to the rock is the side **across from the other surveyor's angle** (${other}°$) - the side opposite Surveyor {which}'s own angle doesn't touch them. "
            f"$\\frac{{d}}{{\\sin {other}°}} = \\frac{{{base}}}{{\\sin {top}°}}$, so $d = \\frac{{{base} \\sin {other}°}}{{\\sin {top}°}} \\approx {tenth(val)}$ m.",
        )
    if story == "trees":
        dist = rng.choice([60, 80, 100, 120, 150])
        at_me, at_right = rng.randint(15, 40), rng.randint(20, 45)
        at_left = 180 - at_me - at_right
        val = dist * sin(at_me) / sin(at_left)
        return Spec(
            prompt=f"A surveyor is {dist} m from Tree R across a river. The angle at the surveyor between the lines of sight to Tree R and Tree L is ${at_me}°$, and the angle at Tree R between the surveyor and Tree L is ${at_right}°$. How far apart are the trees, to the nearest tenth of a meter?",
            answer=f"${tenth(val)}$ m",
            kind="numbers",
            expected=[rounded(val, 1)],
            distractors=opts(val, [dist * sin(at_me) / sin(at_right), dist * sin(at_right) / sin(at_left), dist * sin(at_left) / sin(at_me), dist * sin(at_me)], " m"),
            tolerance=TOL,
            input_hint="Meters, e.g. 45.3",
            explanation=f"The angle at Tree L is $180° - {at_me}° - {at_right}° = {at_left}°$. The {dist} m side (surveyor to Tree R) is across from Tree L's angle, and the tree-to-tree distance is across from the surveyor's ${at_me}°$. "
            f"$\\frac{{d}}{{\\sin {at_me}°}} = \\frac{{{dist}}}{{\\sin {at_left}°}}$, so $d \\approx {tenth(val)}$ m.",
        )
    if story == "guy-wire":
        steep, shallow = rng.choice([(74, 38), (70, 40), (65, 35), (60, 30), (72, 45), (68, 42)])
        gap = rng.choice([30, 40, 50, 60])
        inside = 180 - steep
        top = 180 - inside - shallow
        val = gap * sin(shallow) / sin(top)
        return Spec(
            prompt=f"A guy wire runs from the ground to the top of a tower at a ${steep}°$ angle of elevation. From a point {gap} ft farther from the tower, the angle of elevation to the top is ${shallow}°$. How long is the guy wire, to the nearest tenth of a foot?",
            answer=f"${tenth(val)}$ ft",
            kind="numbers",
            expected=[rounded(val, 1)],
            distractors=opts(val, [gap * sin(steep) / sin(top), gap * sin(shallow) / sin(steep), gap * sin(top) / sin(shallow), gap / cos(steep)], " ft"),
            tolerance=TOL,
            input_hint="Feet, e.g. 42",
            explanation=f"Use the triangle with the {gap} ft gap as a side. Its angle at the wire's foot is the supplement of ${steep}°$: $180° - {steep}° = {inside}°$. "
            f"Its angle at the top is $180° - {inside}° - {shallow}° = {top}°$, across from the {gap} ft gap. The wire is across from the ${shallow}°$ angle: "
            f"$w = \\frac{{{gap} \\sin {shallow}°}}{{\\sin {top}°}} \\approx {tenth(val)}$ ft.",
        )
    base = rng.choice([2, 3, 4, 5, 6])
    a1, a2 = rng.randint(30, 70), rng.randint(40, 80)
    top = 180 - a1 - a2
    val = base * sin(a1) / sin(top)
    return Spec(
        prompt=f"Two lookouts on a straight coastline are {base} mi apart. Lookout P sees a ship at a ${a1}°$ angle from the coastline, and lookout Q sees it at ${a2}°$. How far is the ship from lookout Q, to the nearest tenth of a mile?",
        answer=f"${tenth(val)}$ mi",
        kind="numbers",
        expected=[rounded(val, 1)],
        distractors=opts(val, [base * sin(a2) / sin(top), base * sin(top) / sin(a1), base * sin(a1), base * sin(a1) / sin(a2)], " mi"),
        tolerance=TOL,
        input_hint="Miles, e.g. 3.4",
        explanation=f"Angle at the ship: $180° - {a1}° - {a2}° = {top}°$, across from the {base} mi coastline. The distance from Q is across from P's angle: "
        f"$d = \\frac{{{base} \\sin {a1}°}}{{\\sin {top}°}} \\approx {tenth(val)}$ mi.",
    )


# ---------------------------------------------------------------- 3. the ambiguous case


def ssa(rng: random.Random, outcome: str):
    """Angle A, side a (opposite), side b with the requested number of triangles."""
    for _ in range(200):
        A = rng.randint(20, 70) if outcome != "obtuse" else rng.randint(95, 140)
        b = rng.choice([6, 8, 9, 10, 11, 12, 14, 15, 18, 20, 25, 30])
        h = b * sin(A)
        if outcome == "none":
            a = round(rng.uniform(0.4 * h, 0.93 * h), 1)
        elif outcome == "two":
            a = round(rng.uniform(h * 1.05, b * 0.95), 1)
        elif outcome == "one":
            a = round(rng.uniform(b * 1.05, b * 1.8), 1)
        else:  # obtuse A: one triangle if a > b, none otherwise
            a = round(rng.choice([rng.uniform(b * 1.1, b * 1.6), rng.uniform(b * 0.5, b * 0.95)]), 1)
        if a > 0 and abs(a - h) > 0.15 and abs(a - b) > 0.15:
            return A, a, b
    return 30, 9.0, 11.0


def ssa_solutions(A, a, b) -> list[float]:
    s = b * sin(A) / a
    if s > 1:
        return []
    B1 = asin_d(s)
    out = [B1] if A + B1 < 180 else []
    B2 = 180 - B1
    if A + B2 < 180 and abs(B2 - B1) > 1e-6:
        out.append(B2)
    return out


@generator("ambiguous-case", "The ambiguous case (SSA)")
def ambiguous_case(rng: random.Random) -> Spec:
    outcome = rng.choice(["none", "two", "two", "one", "obtuse"])
    A, a, b = ssa(rng, outcome)
    sols = ssa_solutions(A, a, b)
    h = b * sin(A)
    s = b * sin(A) / a
    count = len(sols)
    if rng.random() < 0.5:
        reason = (
            f"$\\sin B = \\frac{{{g(b)} \\sin {A}°}}{{{g(a)}}} \\approx {s:.4f}$, which is more than 1 - no angle has that sine, so **no triangle**."
            if s > 1 else
            f"$\\sin B = \\frac{{{g(b)} \\sin {A}°}}{{{g(a)}}} \\approx {s:.4f}$, so $B \\approx {asin_d(s):.1f}°$ or $B \\approx {180 - asin_d(s):.1f}°$ (supplements share a sine). "
            + " ".join(f"With $B = {B:.1f}°$: $A + B = {A + B:.1f}°$ {'< 180°, so it works' if A + B < 180 else '≥ 180°, so it fails'}." for B in (asin_d(s), 180 - asin_d(s)))
        )
        shortcut = (f" Shortcut: the height is $h = b \\sin A \\approx {h:.2f}$. "
                    + ("$a < h$: too short to reach - none." if A < 90 and a < h else "$h < a < b$: it can swing to two spots - two triangles." if A < 90 and a < b else "$a \\geq b$: one triangle." if A < 90 else "With an obtuse $A$, there's one triangle only if $a > b$."))
        return Spec(
            prompt=f"How many triangles have $A = {A}°$, $a = {g(a)}$, and $b = {g(b)}$?",
            answer=str(count),
            kind="choice",
            choices=["0", "1", "2"],
            explanation=reason + shortcut,
        )
    if count == 0:
        return Spec(
            prompt=f"Solve for angle $B$ given $A = {A}°$, $a = {g(a)}$, $b = {g(b)}$. Give every possible value to the nearest tenth, or type *none* if no triangle exists.",
            answer="No triangle",
            kind="numbers",
            expected="undefined",
            distractors=list(dict.fromkeys([f"${asin_d(min(1, s * 0.9)):.1f}°$", f"${asin_d(min(1, a * sin(A) / b)):.1f}°$", f"${180 - asin_d(min(1, a * sin(A) / b)):.1f}°$", "$90.0°$", f"${180 - A - 30:.1f}°$"])),
            input_hint="e.g. 39.0, 141.0 or none",
            explanation=f"$\\sin B = \\frac{{{g(b)} \\sin {A}°}}{{{g(a)}}} \\approx {s:.4f} > 1$. Sine never exceeds 1, so no triangle exists.",
        )
    B1 = asin_d(s)
    right = ", ".join(f"${tenth(B)}°$" for B in sols)
    wrong = [f"${tenth(B1)}°$", f"${tenth(B1)}°$, ${tenth(180 - B1)}°$", f"${tenth(asin_d(min(1, a * sin(A) / b)))}°$", f"${tenth(180 - B1)}°$", "No triangle"]
    return Spec(
        prompt=f"Solve for angle $B$ given $A = {A}°$, $a = {g(a)}$, $b = {g(b)}$. Give every possible value to the nearest tenth, or type *none* if no triangle exists.",
        answer=right,
        kind="numbers",
        expected=[rounded(B, 1) for B in sols],
        distractors=[w for w in dict.fromkeys(wrong) if w != right],
        tolerance=TOL,
        input_hint="e.g. 39.0, 141.0 or none",
        explanation=f"$\\frac{{\\sin B}}{{{g(b)}}} = \\frac{{\\sin {A}°}}{{{g(a)}}}$, so $\\sin B \\approx {s:.4f}$ and $B \\approx {B1:.1f}°$. "
        f"The supplement $180° - {B1:.1f}° = {180 - B1:.1f}°$ has the same sine; with $A = {A}°$ it {'also fits' if len(sols) == 2 else 'makes the angles add past 180°, so it fails'}. "
        + ("Two triangles." if len(sols) == 2 else "One triangle."),
    )


# ---------------------------------------------------------------- 4. law of cosines (SAS, SSS)


@generator("law-of-cosines", "Law of Cosines: SAS and SSS")
def law_of_cosines(rng: random.Random) -> Spec:
    p, q, r = named(rng)
    if rng.random() < 0.5:
        # SAS: two sides around angle r, find the side across from it
        x, y = rng.randint(3, 30), rng.randint(3, 30)
        ang = rng.choice([rng.randint(20, 150), round(rng.uniform(20, 150), 1)])
        val = math.sqrt(x * x + y * y - 2 * x * y * cos(ang))
        at_p = acos_d((y * y + val * val - x * x) / (2 * y * val))  # angle across from side x
        order = {r: ang, p: at_p, q: 180 - ang - at_p}
        labels = {SIDE[p]: g(x), SIDE[q]: g(y), r: f"{g(ang)}°", SIDE[r]: "?"}
        wrong = [
            x * x + y * y - 2 * x * y * cos(ang),  # forgot the square root
            math.sqrt(x * x + y * y + 2 * x * y * cos(ang)),  # sign error
            math.sqrt(abs(x * x + y * y - 2 * x * y * math.cos(ang))),  # radian mode
            math.sqrt(x * x + y * y),  # Pythagorean theorem
            math.sqrt(abs(x * x + y * y - x * y * cos(ang))),
        ]
        return Spec(
            prompt=f"In triangle $ABC$, ${SIDE[p]} = {x}$, ${SIDE[q]} = {y}$, and ${r} = {g(ang)}°$. Find ${SIDE[r]}$ to the nearest tenth.",
            answer=f"${tenth(val)}$",
            kind="numbers",
            expected=[rounded(val, 1)],
            distractors=opts(val, wrong),
            tolerance=TOL,
            figure=triangle(tuple(order[v] for v in "ABC"), labels),
            input_hint="e.g. 11.3",
            explanation=f"SAS: the known angle ${r}$ is between the known sides, so use the version of the Law of Cosines with $\\cos {r}$: "
            f"${SIDE[r]}^2 = {x}^2 + {y}^2 - 2({x})({y})\\cos {g(ang)}° \\approx {x * x + y * y - 2 * x * y * cos(ang):.2f}$, so ${SIDE[r]} \\approx {tenth(val)}$."
            + (" Since the angle is obtuse, $\\cos$ is negative and the subtraction turns into addition - the side comes out longer." if ang > 90 else ""),
        )
    # SSS: find one angle
    while True:
        s = sorted(rng.sample(range(3, 31), 3))
        if s[0] + s[1] > s[2] + 1:
            break
    rng.shuffle(s)
    sides = dict(zip("ABC", s))
    target = rng.choice("ABC")
    o1, o2 = [v for v in "ABC" if v != target]
    cos_t = (sides[o1] ** 2 + sides[o2] ** 2 - sides[target] ** 2) / (2 * sides[o1] * sides[o2])
    val = acos_d(cos_t)
    angles = {v: acos_d((sides[[u for u in "ABC" if u != v][0]] ** 2 + sides[[u for u in "ABC" if u != v][1]] ** 2 - sides[v] ** 2) / (2 * sides[[u for u in "ABC" if u != v][0]] * sides[[u for u in "ABC" if u != v][1]])) for v in "ABC"}
    labels = {SIDE[v]: str(sides[v]) for v in "ABC"} | {target: "?"}
    wrong = [
        acos_d(-cos_t),  # sign flipped in the formula
        angles[o1],  # solved for the wrong angle
        angles[o2],
        math.acos(cos_t),  # calculator in radian mode
        asin_d(math.sin(math.radians(val))) if val > 90 else val + 10,  # inverse sine can't give an obtuse angle
    ]
    return Spec(
        prompt=f"A triangle has sides $a = {sides['A']}$, $b = {sides['B']}$, and $c = {sides['C']}$. Find angle ${target}$ to the nearest tenth of a degree.",
        answer=f"${tenth(val)}°$",
        kind="numbers",
        expected=[rounded(val, 1)],
        distractors=[f"${o.strip('$')}°$" for o in opts(val, wrong)],
        tolerance=TOL,
        figure=triangle(tuple(angles[v] for v in "ABC"), labels),
        input_hint="Degrees, e.g. 48.5",
        explanation=f"SSS: solve the Law of Cosines for the angle. $\\cos {target} = \\frac{{{SIDE[o1]}^2 + {SIDE[o2]}^2 - {SIDE[target]}^2}}{{2{SIDE[o1]}{SIDE[o2]}}} = "
        f"\\frac{{{sides[o1]}^2 + {sides[o2]}^2 - {sides[target]}^2}}{{2({sides[o1]})({sides[o2]})}} \\approx {cos_t:.4f}$, so ${target} = \\cos^{{-1}}({cos_t:.4f}) \\approx {tenth(val)}°$."
        + (" A negative cosine means an obtuse angle - the largest side is across from it." if cos_t < 0 else "")
        + " (Use $\\cos^{-1}$ for angles here, not $\\sin^{-1}$: inverse cosine can return an obtuse angle, inverse sine can't.)",
    )


@generator("law-of-cosines-applications", "Law of Cosines word problems")
def law_of_cosines_applications(rng: random.Random) -> Spec:
    story = rng.choice(["cars", "field", "ships", "tunnel", "baseball"])
    if story == "cars":
        ang = rng.choice([35, 40, 50, 55, 65, 70, 80, 100, 110, 120])
        v1, v2 = rng.choice([45, 50, 55, 60, 65]), rng.choice([25, 30, 35, 40])
        minutes = rng.choice([15, 20, 30, 45, 60, 90])
        d1, d2 = v1 * minutes / 60, v2 * minutes / 60
        val = math.sqrt(d1 * d1 + d2 * d2 - 2 * d1 * d2 * cos(ang))
        return Spec(
            prompt=f"Two roads leave an intersection at a ${ang}°$ angle. Car A drives one at {v1} mph and Car B the other at {v2} mph, both leaving at noon. How far apart are they after {minutes} minutes, to the nearest tenth of a mile?",
            answer=f"${tenth(val)}$ mi",
            kind="numbers",
            expected=[rounded(val, 1)],
            distractors=opts(val, [math.sqrt(d1 * d1 + d2 * d2), math.sqrt(d1 * d1 + d2 * d2 + 2 * d1 * d2 * cos(ang)), math.sqrt(v1 * v1 + v2 * v2 - 2 * v1 * v2 * cos(ang)), d1 + d2 - d1 * d2 * cos(ang) / 10], " mi"),
            tolerance=TOL,
            input_hint="Miles, e.g. 23.1",
            explanation=f"Distances first: Car A goes ${v1} \\cdot \\frac{{{minutes}}}{{60}} = {g(d1)}$ mi and Car B ${g(d2)}$ mi. The ${ang}°$ angle is between those two sides (SAS): "
            f"$d^2 = {g(d1)}^2 + {g(d2)}^2 - 2({g(d1)})({g(d2)})\\cos {ang}°$, so $d \\approx {tenth(val)}$ mi.",
        )
    if story == "field":
        while True:
            s = sorted(rng.sample([15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80], 3))
            if s[0] + s[1] > s[2] + 5:
                break
        x, y, opp = rng.sample(s, 3)
        cos_t = (x * x + y * y - opp * opp) / (2 * x * y)
        val = acos_d(cos_t)
        return Spec(
            prompt=f"A triangular garden has sides {x} m, {y} m, and {opp} m. Find the angle between the {x} m side and the {y} m side, to the nearest tenth of a degree.",
            answer=f"${tenth(val)}°$",
            kind="numbers",
            expected=[rounded(val, 1)],
            distractors=[f"${o.strip('$')}°$" for o in opts(val, [acos_d(-cos_t), acos_d((x * x + opp * opp - y * y) / (2 * x * opp)), acos_d((y * y + opp * opp - x * x) / (2 * y * opp)), val / 2 + 10])],
            tolerance=TOL,
            input_hint="Degrees, e.g. 44.4",
            explanation=f"The angle between the {x} m and {y} m sides is across from the {opp} m side. "
            f"$\\cos \\alpha = \\frac{{{x}^2 + {y}^2 - {opp}^2}}{{2({x})({y})}} \\approx {cos_t:.4f}$, so $\\alpha \\approx {tenth(val)}°$.",
        )
    if story == "ships":
        h1, h2 = rng.choice([(20, 80), (30, 110), (45, 130), (10, 75), (60, 150)])
        sp1, sp2 = rng.choice([12, 15, 18, 20]), rng.choice([10, 14, 16, 22])
        hours = rng.choice([2, 3, 4, 1.5])
        d1, d2 = sp1 * hours, sp2 * hours
        ang = h2 - h1
        val = math.sqrt(d1 * d1 + d2 * d2 - 2 * d1 * d2 * cos(ang))
        return Spec(
            prompt=f"Two ships leave port together. One sails on a bearing of ${h1}°$ at {sp1} knots, the other on a bearing of ${h2}°$ at {sp2} knots. How far apart are they after {g(hours)} hours, to the nearest tenth of a nautical mile?",
            answer=f"${tenth(val)}$ nmi",
            kind="numbers",
            expected=[rounded(val, 1)],
            distractors=opts(val, [math.sqrt(d1 * d1 + d2 * d2), math.sqrt(d1 * d1 + d2 * d2 - 2 * d1 * d2 * cos(h2 + h1)) if h1 + h2 < 180 else d1 + d2, math.sqrt(d1 * d1 + d2 * d2 + 2 * d1 * d2 * cos(ang)), abs(d1 - d2) + 5], " nmi"),
            tolerance=TOL,
            input_hint="e.g. 52.4",
            explanation=f"Both bearings are measured from north, so the angle between the courses is ${h2}° - {h1}° = {ang}°$. Distances: ${g(d1)}$ and ${g(d2)}$ nmi. "
            f"$d^2 = {g(d1)}^2 + {g(d2)}^2 - 2({g(d1)})({g(d2)})\\cos {ang}°$, so $d \\approx {tenth(val)}$ nmi.",
        )
    if story == "tunnel":
        x, y = rng.choice([(1.2, 1.8), (2.4, 3.1), (850, 1200), (640, 910), (3.5, 2.2)])
        ang = rng.randint(40, 120)
        val = math.sqrt(x * x + y * y - 2 * x * y * cos(ang))
        unit = "km" if x < 10 else "m"
        return Spec(
            prompt=f"To plan a tunnel through a hill from point P to point Q, an engineer stands at point R, {g(x)} {unit} from P and {g(y)} {unit} from Q. The angle PRQ is ${ang}°$. How long is the tunnel, to the nearest tenth?",
            answer=f"${tenth(val)}$ {unit}",
            kind="numbers",
            expected=[rounded(val, 1)],
            distractors=opts(val, [math.sqrt(x * x + y * y), x * x + y * y - 2 * x * y * cos(ang), math.sqrt(x * x + y * y + 2 * x * y * cos(ang)), x + y], f" {unit}"),
            tolerance=TOL if unit == "km" else 0.6,
            input_hint="e.g. 1.6",
            explanation=f"Two sides and the angle between them (SAS): $PQ^2 = {g(x)}^2 + {g(y)}^2 - 2({g(x)})({g(y)})\\cos {ang}°$, so $PQ \\approx {tenth(val)}$ {unit}.",
        )
    mound, base = 60.5, 90
    val = math.sqrt(mound * mound + base * base - 2 * mound * base * cos(45))
    return Spec(
        prompt="A baseball diamond is a square with 90 ft sides. The pitcher's mound is 60.5 ft from home plate on the line from home to second base. How far is the mound from first base, to the nearest tenth of a foot?",
        answer=f"${tenth(val)}$ ft",
        kind="numbers",
        expected=[rounded(val, 1)],
        distractors=opts(val, [90 - 60.5 + 34, math.sqrt(60.5**2 + 90**2), math.sqrt(60.5**2 + 90**2 - 2 * 60.5 * 90 * cos(90)) - 20, 90 * math.sqrt(2) - 60.5], " ft"),
        tolerance=TOL,
        input_hint="Feet, e.g. 63.7",
        explanation="The line from home to second cuts the square's corner in half, so the angle at home between first base and the mound is $45°$. "
        f"$d^2 = 60.5^2 + 90^2 - 2(60.5)(90)\\cos 45° \\approx {val ** 2:.1f}$, so $d \\approx {tenth(val)}$ ft.",
    )
