"""Exam-style application topics.

The official practice exams ask most questions inside a story, a table or a
graph, and often backward (given the result, find the input). These generators
mirror that style: a formula handed over in a story, a table to match to a
graph, a value to read off a curve, and the classic word problems (fences,
consecutive numbers, angles of elevation). Wrong choices are built from the
mistakes the exams themselves use as distractors.
"""

from __future__ import annotations

import math
import random

import sympy as sp

from ..core.problem import Spec, display, generator
from ..core.symbols import nice_number, x
from .exponentials import dec, dec_options, rounded
from .graphs import int_ticks, nice_ticks, panels, plot
from .quadratics import num, num_options, vf_tex

LETTERS = ["Graph A", "Graph B", "Graph C", "Graph D"]


def comma(n) -> str:
    """An integer with thousands separators, safe inside $...$."""
    return f"{int(n):,}".replace(",", "{,}")


def int_options(correct: int, wrongs, prefix: str = "", suffix: str = "") -> list[str]:
    out, seen = [], {int(correct)}
    for w in wrongs:
        try:
            w = int(round(float(w)))
        except (TypeError, ValueError, OverflowError):
            continue
        if w not in seen:
            seen.add(w)
            out.append(f"${prefix}{comma(w)}{suffix}$")
    return out


def int_answer(val: int, prefix: str = "", suffix: str = "") -> str:
    return f"${prefix}{comma(val)}{suffix}$"


def pct(r: float) -> str:
    return f"{r * 100:g}\\%"


# ================================================================ Module 1


ROOM_CHOICES = [
    "Yes, the table and the border fit in both directions.",
    "No, because the room is not long enough.",
    "No, because the room is not wide enough.",
]


@generator("polynomial-word-problems", "Polynomials in word problems")
def polynomial_word_problems(rng: random.Random) -> Spec:
    variant = rng.choice(["box", "box", "area", "profit", "exponent", "exponent", "room"])

    if variant == "box":
        k = rng.choice([2, 3, 4, 5])
        c = rng.choice([3, 4, 5, 6, 8, 10, 12, 15, 18])
        sign = rng.choice([1, 1, 1, -1])
        length = x + sign * c
        vol = sp.expand(k * x**2 * length)
        return Spec(
            prompt=f"The volume of a rectangular box is $V = L \\cdot W \\cdot H$. A box is $x$ inches high, ${k}x$ inches wide, "
            f"and ${sp.latex(length)}$ inches long. Write its volume as a polynomial.",
            answer=f"${sp.latex(vol)}$",
            kind="expr",
            expected=vol,
            distractors=[k * x**2 + length, k * x**2 + k * sign * c * x, (k + 1) * x**2 + k * sign * c * x, k * x**3 + sign * c, sp.expand(x**2 * length)],
            input_hint="A polynomial, e.g. 4x^3 + 72x^2",
            explanation=f"Multiply the two simple sides first: $x \\cdot {k}x = {k}x^2$. Then distribute to **both** terms of the length "
            f"(it's one quantity, so wrap it in parentheses): ${k}x^2({sp.latex(length)}) = {sp.latex(vol)}$.",
        )

    if variant == "area":
        a, b = rng.choice([2, 3, 4, 5]), rng.choice([1, 2, 3, 5, 7])
        c, d = rng.choice([1, 2, 3]), rng.choice([2, 4, 6, 8])
        L, W = a * x + b, c * x + d
        area = sp.expand(L * W)
        thing = rng.choice(["patio", "garden bed", "rug", "parking lot"])
        return Spec(
            prompt=f"A rectangular {thing} is ${sp.latex(L)}$ feet long and ${sp.latex(W)}$ feet wide. Write its area as a polynomial.",
            answer=f"${sp.latex(area)}$",
            kind="expr",
            expected=area,
            distractors=[a * c * x**2 + b * d, sp.expand(2 * L + 2 * W), a * c * x**2 + a * d * x + b * d, sp.expand(L + W)],
            input_hint="A polynomial, e.g. 6x^2 + 13x + 6",
            explanation=f"Area is length times width: $({sp.latex(L)})({sp.latex(W)})$. FOIL - first, outer, inner, last: "
            f"${a * c}x^2 + {a * d}x + {b * c}x + {b * d} = {sp.latex(area)}$. Don't skip the two middle terms.",
        )

    if variant == "profit":
        p, r = rng.choice([500, 600, 700, 800, 900]), rng.choice([1, 2])
        F, v, s = rng.choice([1200, 1800, 2400, 3000, 4500]), rng.choice([60, 90, 130, 150, 200]), rng.choice([1, 2, 3])
        R, C = p * x - r * x**2, F + v * x + s * x**2
        profit = sp.expand(R - C)
        return Spec(
            prompt=f"A company's cost function is $C(x) = {F} + {v}x + {sp.latex(s * x**2)}$ and its revenue function is "
            f"$R(x) = {sp.latex(R)}$. Profit is $P(x) = R(x) - C(x)$. Find the profit function.",
            answer=f"$P(x) = {sp.latex(profit)}$",
            kind="expr",
            expected=profit,
            distractors=[sp.expand(C - R), sp.expand(R - F + v * x + s * x**2), sp.expand(R - F - v * x + s * x**2), sp.expand(R + C)],
            tex_options={},
            input_hint="A polynomial in x",
            explanation=f"Subtract the **whole** cost function - the minus sign hits every term: "
            f"$({sp.latex(R)}) - {F} - {v}x - {sp.latex(s * x**2)} = {sp.latex(profit)}$.",
        )

    if variant == "exponent":
        while True:
            D = rng.choice([6, 10, 12, 15, 20])
            divisors = [d for d in range(2, D + 1) if D % d == 0]
            p1, p2, p3 = (sp.Rational(rng.randint(1, d - 1), d) for d in (rng.choice(divisors) for _ in range(3)))
            total = p1 + p2 - p3
            if total > 0 and total not in (p1, p2, p3, p1 + p2) and len({p1, p2, p3}) == 3:
                break
        story = rng.choice([
            "To calculate a constant for a revenue formula, you first simplify its main component:",
            "A growth model contains the factor below. Simplify it to a single power of $x$:",
            "Simplify:",
        ])
        frac = f"\\frac{{x^{{{sp.latex(p1)}}} \\cdot x^{{{sp.latex(p2)}}}}}{{x^{{{sp.latex(p3)}}}}}"
        return Spec(
            prompt=f"{story} ${frac}$",
            answer=f"$x^{{{sp.latex(total)}}}$",
            kind="expr",
            expected=x**total,
            distractors=[x ** (p1 + p2), x ** (p1 * p2 / p3), x ** (p1 + p2 + p3), x ** (p1 * p2 - p3)],
            input_hint="e.g. x^(1/3)",
            explanation=f"Multiplying: add the exponents. ${sp.latex(p1)} + {sp.latex(p2)} = {sp.latex(p1 + p2)}$ (common denominator first). "
            f"Dividing: subtract. ${sp.latex(p1 + p2)} - {sp.latex(p3)} = {sp.latex(total)}$. So the answer is $x^{{{sp.latex(total)}}}$ - "
            "stopping after the multiplication leaves you halfway.",
        )

    # room: will a table plus a border fit in a square room?
    while True:
        S = rng.randint(9, 15)
        L, W, b = rng.randint(5, 9), rng.randint(2, 4), rng.choice([2, 3])
        need_l, need_w = L + 2 * b, W + 2 * b
        if need_l != S and need_w < S and abs(need_l - S) <= 3:
            break
    answer = ROOM_CHOICES[0] if need_l < S else ROOM_CHOICES[1]
    trap = f"Yes, because the room is {need_l} feet by {need_l} feet."
    return Spec(
        prompt=f"A square dining room has an area of {S * S} square feet. A table is {L} feet long and {W} feet wide, and there must be a "
        f"{b}-foot border on every side so guests can move around. Will the table fit?",
        answer=answer,
        kind="choice",
        choices=[*ROOM_CHOICES, trap],
        explanation=f"The room's side is $\\sqrt{{{S * S}}} = {S}$ ft. The border goes on **both** ends of each direction: "
        f"length ${b} + {L} + {b} = {need_l}$ ft, width ${b} + {W} + {b} = {need_w}$ ft. "
        + (f"Both fit inside {S} ft, so yes." if need_l < S else f"The width fits, but {need_l} ft is longer than {S} ft - the room isn't long enough."),
    )


# ================================================================ Module 2


GRADE_WEIGHTS = [
    (("0.5", "0.2", "0.1"), "0.2"),
    (("0.4", "0.15", "0.2"), "0.25"),
    (("0.3", "0.2", "0.1"), "0.4"),
    (("0.45", "0.2", "0.15"), "0.2"),
    (("0.35", "0.25", "0.15"), "0.25"),
]

FORMULA_SENTENCES = [
    (
        "The surface area of a triangular prism is twice the area of the base, $B$, plus the area of side 1, $S_1$, added to the area of side 2, $S_2$, added to the area of side 3, $S_3$.",
        "SA = 2B + S_1 + S_2 + S_3",
        ["SA = 2B + 3S", "SA = 2B + 3(S_1 + S_2 + S_3)", "SA = 2B + S_1 S_2 S_3"],
    ),
    (
        "A repair bill is a flat fee $F$ plus a rate $r$ for each hour $h$ of work.",
        "C = F + rh",
        ["C = (F + r)h", "C = Frh", "C = r + Fh"],
    ),
    (
        "The average $A$ of three test scores $a$, $b$, and $c$ is their sum divided by 3.",
        "A = \\frac{a + b + c}{3}",
        ["A = a + b + \\frac{c}{3}", "A = 3(a + b + c)", "A = \\frac{abc}{3}"],
    ),
    (
        "The perimeter of a rectangle is twice its length $L$ plus twice its width $W$.",
        "P = 2L + 2W",
        ["P = 2LW", "P = L + 2W", "P = 2(L + 2W)"],
    ),
    (
        "Kinetic energy $E$ is one half of the mass $m$ times the square of the velocity $v$.",
        "E = \\frac{1}{2}mv^2",
        ["E = \\left(\\frac{1}{2}mv\\right)^2", "E = \\frac{1}{2}(mv)^2", "E = 2mv^2"],
    ),
    (
        "The total pay $P$ is a base salary $B$ plus a commission of 6% of sales $s$.",
        "P = B + 0.06s",
        ["P = 0.06(B + s)", "P = B + 6s", "P = 0.06Bs"],
    ),
]


@generator("formula-word-problems", "Using a formula you're given")
def formula_word_problems(rng: random.Random) -> Spec:
    variant = rng.choice(["grade", "grade", "radical", "radical", "plug", "build"])

    if variant == "grade":
        (w1, w2, w3), wf = rng.choice(GRADE_WEIGHTS)
        W = [sp.Rational(w) for w in (w1, w2, w3)]
        WF = sp.Rational(wf)
        target, letter = rng.choice([(90, "an A"), (80, "a B"), (70, "a C")])
        for _ in range(200):
            scores = [rng.randint(target - 12, min(100, target + 8)) for _ in range(3)]
            known = sum(w * s for w, s in zip(W, scores))
            final = (target - known) / WF
            if target - 15 <= final <= 100 and final != target:
                break
        t, h, c = scores
        gap = target - known
        return Spec(
            prompt=f"To earn {letter} in a course, a student needs an overall average of {target}. The final grade is "
            f"$G = {w1}T + {w2}H + {w3}C + {wf}F$, where $T$ is the test average, $H$ the homework grade, $C$ the classwork grade, "
            f"and $F$ the final exam score. The student has $T = {t}$, $H = {h}$, and $C = {c}$. What score does the student need on the final exam?",
            answer=num(final),
            kind="numbers",
            expected=[final],
            distractors=num_options(final, [gap, target, 100, final + 5, gap * WF]),
            input_hint="A number, e.g. 95.5",
            explanation=f"Set the formula equal to {target} and plug in what you know: ${w1}({t}) + {w2}({h}) + {w3}({c}) = {nice_number(known)}$. "
            f"So ${nice_number(known)} + {wf}F = {target}$, which gives ${wf}F = {nice_number(gap)}$. "
            f"Divide by {wf}: $F = {nice_number(final)}$. (Stopping at {nice_number(gap)} is the trap - that's ${wf}F$, not $F$.)",
        )

    if variant == "radical":
        story = rng.choice(["storm", "skid", "pendulum"])
        if story == "storm":
            t = rng.choice([1, 1.5, 2, 2.5, 3, 4])
            val = (t * t * 216) ** (1 / 3)
            prompt = (f"How long a storm lasts can be estimated with $t = \\sqrt{{\\frac{{d^3}}{{216}}}}$, where $d$ is the storm's diameter in miles "
                      f"and $t$ is the time in hours. If a storm lasts {t:g} hours, what is its diameter?")
            why = (f"Square both sides to undo the root: ${t:g}^2 = {t * t:g} = \\frac{{d^3}}{{216}}$. Multiply by 216: $d^3 = {t * t * 216:g}$. "
                   f"Cube root: $d \\approx {dec(val)}$ miles.")
            wrong = [(t * 216) ** (1 / 3), (t * t / 216) ** (1 / 3), math.sqrt(t * t * 216), t * t * 216 / 3]
            unit = "miles"
        elif story == "skid":
            f = rng.choice([0.4, 0.5, 0.7, 0.8])
            s = rng.choice([30, 35, 40, 45, 50, 55, 60])
            val = s * s / (30 * f)
            prompt = (f"Police estimate a car's speed from its skid marks with $s = \\sqrt{{30fd}}$, where $s$ is the speed in mph, $d$ is the skid length "
                      f"in feet, and $f = {f:g}$ is the road's drag factor. How long a skid would a car going {s} mph leave?")
            why = f"Square both sides: ${s}^2 = {s * s} = 30({f:g})d = {30 * f:g}d$. Divide: $d = \\frac{{{s * s}}}{{{30 * f:g}}} \\approx {dec(val)}$ ft."
            wrong = [s / (30 * f), s * s / 30, (s / (30 * f)) ** 2, s * s * 30 * f / 100]
            unit = "feet"
        else:
            T = rng.choice([1.5, 2, 2.5, 3, 4])
            val = 9.8 * (T / (2 * math.pi)) ** 2
            prompt = (f"A pendulum's period is $T = 2\\pi\\sqrt{{\\frac{{L}}{{9.8}}}}$ seconds, where $L$ is its length in meters. "
                      f"How long is a pendulum with a period of {T:g} seconds?")
            why = (f"Divide by $2\\pi$: $\\frac{{{T:g}}}{{2\\pi}} \\approx {T / (2 * math.pi):.4f} = \\sqrt{{\\frac{{L}}{{9.8}}}}$. "
                   f"Square: ${(T / (2 * math.pi)) ** 2:.4f} = \\frac{{L}}{{9.8}}$. Multiply by 9.8: $L \\approx {dec(val)}$ m.")
            wrong = [9.8 * T / (2 * math.pi), 9.8 * (T / math.pi) ** 2, (T / (2 * math.pi)) ** 2 / 9.8, 9.8 * T * T]
            unit = "meters"
        return Spec(
            prompt=prompt + " Round to two decimal places.",
            answer=f"${dec(val)}$",
            kind="numbers",
            expected=[rounded(val, 2)],
            distractors=dec_options(val, wrong),
            tolerance=0.011,
            input_hint=f"In {unit}, e.g. 9.52",
            explanation=why + " To undo a square root, square **both** sides; undo the other operations in reverse order.",
        )

    if variant == "plug":
        if rng.random() < 0.5:
            r, h = rng.choice([2, 3, 4, 5, 6]), rng.choice([4, 5, 7, 8, 10, 12])
            val = 2 * math.pi * r * r + 2 * math.pi * r * h
            return Spec(
                prompt=f"A can's surface area is $SA = 2\\pi r^2 + 2\\pi rh$. Find the surface area of a can with radius {r} cm and height {h} cm. Round to two decimal places.",
                answer=f"${dec(val)}$",
                kind="numbers",
                expected=[rounded(val, 2)],
                distractors=dec_options(val, [(2 * math.pi * r) ** 2 + 2 * math.pi * r * h, math.pi * r * r + 2 * math.pi * r * h, 2 * math.pi * r * r * h, 2 * math.pi * r * r + math.pi * r * h]),
                tolerance=0.011,
                input_hint="Square cm, e.g. 150.80",
                explanation=f"Square first, then multiply: $2\\pi({r})^2 = {2 * r * r}\\pi$ and $2\\pi({r})({h}) = {2 * r * h}\\pi$. "
                f"Total ${2 * r * r + 2 * r * h}\\pi \\approx {dec(val)}$ cm².",
            )
        P, rate, t = rng.choice([1500, 2000, 2500, 4000, 6000]), rng.choice([3, 4, 5, 6, 7.5]), rng.choice([2, 3, 4, 5, 6])
        r = rate / 100
        val = P * (1 + r * t)
        return Spec(
            prompt=f"With simple interest, an account grows to $A = P(1 + rt)$. Find $A$ when \\${P:,} is invested at {rate:g}% for {t} years.",
            answer=f"$\\${dec(val)}$",
            kind="numbers",
            expected=[rounded(val, 2)],
            distractors=dec_options(val, [P * (1 + r) * t, P + r * t, P * (1 + rate * t), P * r * t], prefix="\\$"),
            tolerance=0.011,
            input_hint="Dollars and cents",
            explanation=f"Change the percent to a decimal: $r = {r:g}$. Inside the parentheses first: $1 + {r:g}({t}) = {1 + r * t:g}$. "
            f"Then multiply: ${P}({1 + r * t:g}) = \\${dec(val)}$.",
        )

    sentence, right, wrong = rng.choice(FORMULA_SENTENCES)
    return Spec(
        prompt=f"{sentence} Which formula says this?",
        answer=f"${right}$",
        kind="choice",
        distractors=[f"${w}$" for w in wrong],
        explanation="Translate phrase by phrase: *twice* or *times* multiplies, *plus* and *added to* add, *of* a percent multiplies, and "
        f"*divided by* puts the whole group over the number. That gives ${right}$.",
    )


@generator("linear-inequalities", "Inequality word problems")
def linear_inequalities(rng: random.Random) -> Spec:
    variant = rng.choice(["breakage", "breakage", "budget", "fundraiser", "commission"])
    for _ in range(300):
        if variant == "breakage":
            item = rng.choice(["lamps", "vases", "mirrors", "televisions", "glass tables"])
            n, p = rng.choice(range(100, 260, 10)), rng.choice([15, 20, 25, 30, 40])
            q = rng.choice([30, 40, 50, 60, 75])
            need = int(round(n * p * rng.uniform(0.5, 0.75), -2))
            raw = (n * p - need) / (p + q)
            ans = math.floor(raw)
            wrong = [ans + 1, ans - 1, math.floor((n * p - need) / q), math.floor((n * p - need) / p)]
            prompt = (f"A trucking company is hired to deliver {n} {item} for \\${p} each. It agrees to pay \\${q} for each one broken in transit, "
                      f"and it isn't paid the \\${p} for a broken one. If the company needs at least \\${need:,} for the trip, what is the most "
                      f"{item} it can afford to break?")
            why = (f"Each broken one costs \\${p} in lost pay **plus** the \\${q} penalty: \\${p + q}. Full pay is ${n}({p}) = {comma(n * p)}$. "
                   f"So ${comma(n * p)} - {p + q}x \\ge {comma(need)}$, which gives $x \\le {raw:.2f}$. It's a maximum, so round **down**: {ans}.")
        elif variant == "budget":
            base, rate = rng.choice([25, 30, 35, 40, 45, 50]), rng.choice([0.15, 0.2, 0.25, 0.3, 0.35, 0.4])
            budget = base + rng.randint(30, 120)
            raw = (budget - base) / rate
            ans = math.floor(raw)
            wrong = [ans + 1, math.floor(budget / rate), math.floor((budget + base) / rate), ans - 1]
            prompt = f"A rental truck costs \\${base} plus \\${rate:.2f} per mile. With a budget of \\${budget}, what is the most miles you can drive?"
            why = f"${base} + {rate:g}m \\le {budget}$, so ${rate:g}m \\le {budget - base}$ and $m \\le {raw:.2f}$. A maximum rounds **down**: {ans} miles."
        elif variant == "fundraiser":
            fixed, cost, price = rng.choice([150, 200, 250, 300, 400]), rng.choice([2, 3, 4, 5]), rng.choice([8, 9, 10, 12, 15])
            goal = rng.choice([500, 600, 750, 800, 1000, 1200])
            raw = (goal + fixed) / (price - cost)
            ans = math.ceil(raw)
            wrong = [ans - 1, math.ceil(goal / (price - cost)), math.ceil((goal + fixed) / price), ans + 1]
            prompt = (f"A club pays \\${fixed} to rent a booth, and each T-shirt costs \\${cost} to make. Shirts sell for \\${price}. "
                      f"What is the fewest shirts the club must sell to make a profit of at least \\${goal}?")
            why = (f"Profit is ${price}s - {cost}s - {fixed} = {price - cost}s - {fixed}$. Set ${price - cost}s - {fixed} \\ge {goal}$: "
                   f"$s \\ge {raw:.2f}$. A minimum rounds **up**: {ans} shirts.")
        else:
            base, c = rng.choice([1500, 1800, 2000, 2200, 2500]), rng.choice([0.04, 0.05, 0.06, 0.08])
            goal = base + rng.choice(range(400, 2000, 50))
            raw = (goal - base) / c
            ans = math.ceil(raw)
            wrong = [math.floor(raw) if math.floor(raw) != ans else ans - 1, math.ceil(goal / c), math.ceil((goal - base) * c * 100), ans + 100]
            prompt = (f"A salesperson earns \\${base:,} a month plus {c * 100:g}% commission on sales. What is the least they must sell in a month "
                      f"to earn at least \\${goal:,}? Round to the nearest whole dollar that works.")
            why = (f"${comma(base)} + {c:g}s \\ge {comma(goal)}$, so ${c:g}s \\ge {comma(goal - base)}$ and $s \\ge {raw:.2f}$. "
                   f"A minimum rounds **up**: \\${ans:,}.")
        if abs(raw - round(raw)) > 0.05 and ans > 0:
            break
    return Spec(
        prompt=prompt,
        answer=int_answer(ans),
        kind="numbers",
        expected=[ans],
        distractors=int_options(ans, wrong),
        input_hint="A whole number, no commas",
        explanation=why + " (Most and maximum round down; least and minimum round up - then check that your answer still works.)",
    )


# ================================================================ Module 3: tables and graphs


def _context(rng: random.Random, shape: str):
    """A data set: (x title, y title, xs, model, decimals, base_label)."""
    if shape == "linear-up":
        if rng.random() < 0.5:
            m, b = rng.choice([45, 60, 75, 90, 110, 120]), rng.choice(range(300, 1600, 100))
            xs = [10, 20, 30, 40, 50, 60, 90]
            return "Number of units", "Cost ($)", xs, (lambda v: m * v + b), 0, (m, b)
        m, b = rng.choice([0.4, 0.5, 0.6, 0.7, 0.8]), rng.choice([18, 20, 22, 24])
        xs = list(range(2, 20, 2))
        return "Years after 2000", "Percent", xs, (lambda v: m * v + b), 1, (m, b)
    if shape == "linear-down":
        m, b = rng.choice([150, 200, 250, 300]), rng.choice([9000, 12000, 15000, 18000])
        xs = [0, 6, 12, 18, 24, 30, 36]
        return "Months owned", "Value ($)", xs, (lambda v: b - m * v), 0, (-m, b)
    P, r = rng.choice([500, 1000, 1500, 2000]), rng.choice([0.07, 0.08, 0.1, 0.12])
    xs = [0, 5, 10, 15, 20, 25, 30]
    return "Years invested", "Value ($)", xs, (lambda v: P * (1 + r) ** v), 0, (P, r)


def _table(x_title: str, y_title: str, xs, ys, decimals: int) -> str:
    rows = "\n".join(f"| {v:g} | {y:,.{decimals}f} |" for v, y in zip(xs, ys))
    esc = lambda t: t.replace("$", "\\$")  # noqa: E731  a bare $ would start math
    return f"| {esc(x_title)} | {esc(y_title)} |\n|---|---|\n{rows}"


def _ranges(xs, curves):
    x0, x1 = 0, max(xs) * 1.05
    hi = max(max(f(v) for v in xs) for f in curves)
    return (x0, x1), (0, hi * 1.12)


@generator("table-graph-match", "Matching tables, graphs, and equations")
def table_graph_match(rng: random.Random) -> Spec:
    shape = rng.choice(["linear-up", "linear-up", "linear-down", "exp-up"])
    x_title, y_title, xs, f, decimals, params = _context(rng, shape)
    ys = [f(v) for v in xs]
    table = _table(x_title, y_title, xs, ys, decimals)
    lo, hi = xs[0], xs[-1]

    if rng.random() < 0.6:
        reverse = lambda v: f(lo + hi - v)  # noqa: E731
        if shape == "exp-up":
            wrong_shape = lambda v: ys[0] + (ys[-1] - ys[0]) * (v - lo) / (hi - lo)  # noqa: E731  straight line
            shape_word = "curve that bends upward faster and faster (the differences keep growing)"
        else:
            span = max(ys) - min(ys)
            wrong_shape = lambda v: f(v) + 1.6 * span * (v - lo) * (hi - v) / ((hi - lo) / 2) ** 2  # noqa: E731  a hump
            shape_word = "straight line (the differences are constant)"
        options = [("right", f, x_title, y_title), ("swap", f, y_title, x_title), ("reverse", reverse, x_title, y_title), ("shape", wrong_shape, x_title, y_title)]
        rng.shuffle(options)
        (xr, yr) = _ranges(xs, [o[1] for o in options])
        svgs = []
        for kind, curve, xt, yt in options:
            svgs.append(plot([curve], xr, yr, nice_ticks(*xr, 6), nice_ticks(*yr, 5), label=f"{kind} graph", x_title=xt, y_title=yt, height=250))
        right = LETTERS[[o[0] for o in options].index("right")]
        trend = "fall" if shape == "linear-down" else "rise"
        return Spec(
            prompt=f"The table shows some data.\n\n{table}\n\nWhich graph best represents the data?",
            answer=right,
            kind="choice",
            choices=LETTERS,
            figure=panels(svgs, LETTERS),
            explanation=f"Check three things, in order. **Axes:** {x_title.lower()} goes across and {y_title.lower()} goes up - one graph has them swapped. "
            f"**Trend:** the values {trend}, which rules out the graph going the other way. **Shape:** a {shape_word}. Only {right} passes all three.",
        )

    # which equation fits the table
    if shape == "exp-up":
        P, r = params
        b = 1 + r
        right = f"y = {comma(P)}({b:g})^x"
        wrong = [f"y = {comma(P)}({r:g})^x", f"y = {comma(P)}(1 + {b:g}x)", f"y = {b:g}({comma(P)})^x", f"y = {comma(P)} + {comma(round(P * r))}x"]
        why = (f"The values grow by the same **factor** each year (divide neighbors: about ${b:g}$), so the model is exponential: "
               f"$y = a \\cdot b^x$ with $a = {comma(P)}$ (the value at 0) and $b = {b:g}$.")
        prompt_table = _table("Years invested (x)", "Value ($)", xs, ys, 2)
    else:
        m, b = params
        name = "C(x)" if x_title == "Number of units" else "y"
        right = f"{name} = {nice_number(m)}x + {comma(b)}" if m > 0 else f"{name} = {comma(b)} - {nice_number(-m)}x"
        wrong = (
            [f"{name} = ({nice_number(m)} + x) - {comma(b)}", f"{name} = {comma(b)}x + {nice_number(m)}", f"{name} = {nice_number(m)}x - {comma(b)}"]
            if m > 0 else
            [f"{name} = {nice_number(-m)}x - {comma(b)}", f"{name} = {comma(b)} + {nice_number(-m)}x", f"{name} = {nice_number(-m)} - {comma(b)}x"]
        )
        step = xs[1] - xs[0]
        why = (f"Slope: between the first two rows $x$ goes up {step:g} and the output changes by ${nice_number(m * step)}$, so "
               f"$m = \\frac{{{nice_number(m * step)}}}{{{step:g}}} = {nice_number(m)}$. Intercept: plug in a row, "
               f"${nice_number(ys[0])} = {nice_number(m)}({xs[0]:g}) + b$, so $b = {nice_number(b)}$.")
        prompt_table = _table(x_title + " (x)", y_title, xs, ys, decimals)
    return Spec(
        prompt=f"The table shows some data.\n\n{prompt_table}\n\nWhich function represents the data?",
        answer=f"${right}$",
        kind="choice",
        distractors=[f"${w}$" for w in wrong],
        explanation=why,
    )


@generator("reading-graphs", "Reading values off a graph")
def reading_graphs(rng: random.Random) -> Spec:
    variant = rng.choice(["value", "value", "when", "intersection", "intersection"])

    if variant in ("value", "when"):
        P, r = rng.choice([(1000, 0.12), (1500, 0.1), (2000, 0.1), (2500, 0.08), (3000, 0.08), (1000, 0.15)])
        f = lambda t: P * (1 + r) ** t  # noqa: E731
        t_max = 35
        y_top = max(f(25) * 1.6, 10000)
        y_top = min(y_top, f(t_max))
        y_top = math.ceil(y_top / 5000) * 5000
        svg = plot([f], (0, t_max), (0, y_top), nice_ticks(0, t_max, 7), nice_ticks(0, y_top, 8), x_title="Years", y_title="Value ($)", label="Investment growth")
        readable = [t for t in (10, 15, 20, 25, 30) if f(t) < y_top * 0.95 and f(t) > y_top * 0.08] or [20]
        t_ask = rng.choice(readable)
        step = 1000 if y_top <= 30000 else 5000
        val = int(round(f(t_ask) / step) * step)
        if variant == "value":
            others = [int(round(f(t) / step) * step) for t in (t_ask - 5, t_ask + 5, t_ask + 10, t_ask - 10) if 0 <= t <= t_max]
            return Spec(
                prompt=f"The graph shows the growth of an investment. The $x$-axis is in years and the $y$-axis is its value in dollars. About how much is the investment worth at {t_ask} years?",
                answer=int_answer(val, "\\$"),
                kind="numbers",
                expected=[val],
                tolerance=step,
                distractors=int_options(val, others, "\\$"),
                figure=svg,
                input_hint="About how many dollars, e.g. 20000",
                explanation=f"Go up from {t_ask} on the $x$-axis to the curve, then straight across to the $y$-axis: about \\${val:,}.",
            )
        wrong = [t_ask - 5, t_ask + 5, t_ask + 10 if t_ask + 10 <= t_max else t_ask - 10]
        return Spec(
            prompt=f"The graph shows the growth of an investment. The $x$-axis is in years and the $y$-axis is its value in dollars. About when is it worth \\${val:,}?",
            answer=f"${t_ask}$ years",
            kind="numbers",
            expected=[t_ask],
            tolerance=1.5,
            distractors=[f"${w}$ years" for w in wrong],
            figure=svg,
            input_hint="Years, e.g. 25",
            explanation=f"Find \\${val:,} on the $y$-axis, go across to the curve, then down to the $x$-axis: about {t_ask} years.",
        )

    for _ in range(200):
        m1, m2 = rng.choice([6, 8, 10, 12, 15]), rng.choice([5, 6, 8, 10])
        q = rng.randint(4, 10)
        b1 = rng.choice(range(40, 130, 5))
        p = m1 * q + b1
        b2 = p + m2 * q
        if p != q:
            break
    q_max = 2 * q + 4
    top = max(b2, m1 * q_max + b1) * 1.05
    svg = plot([lambda v: m1 * v + b1, lambda v: -m2 * v + b2], (0, q_max), (0, top), nice_ticks(0, q_max, 8), nice_ticks(0, top, 6),
               x_title="Quantity, q", y_title="Price, p", label="Supply and demand")
    return Spec(
        prompt=f"The graph shows a supply function, $p = {m1}q + {b1}$, and a demand function, $p = -{m2}q + {b2}$. What is the market "
        "equilibrium point (where the two graphs cross), written as $(q, p)$?",
        answer=f"$({q}, {p})$",
        kind="numbers",
        expected=(q, p),
        ordered=True,
        distractors=[(p, q), (2 * q, 2 * p), (2 * p, 2 * q), (q, b1)],
        figure=svg,
        input_hint="An ordered pair, e.g. (6, 157)",
        explanation=f"Read it off the graph, then confirm by setting the two equal: ${m1}q + {b1} = -{m2}q + {b2}$, so ${m1 + m2}q = {b2 - b1}$ "
        f"and $q = {q}$. Then $p = {m1}({q}) + {b1} = {p}$. Quantity is across ($x$) and price is up ($y$), so the point is $({q}, {p})$ - not $({p}, {q})$.",
    )


# ================================================================ Module 5


LINEAR_STORIES = [
    ("the annual out-of-pocket health care cost per person", "\\$", 2000),
    ("the average yearly tuition at a state college", "\\$", 2010),
    ("the average monthly rent in a city", "\\$", 2005),
]


@generator("linear-model-applications", "Linear models in the real world")
def linear_model_applications(rng: random.Random) -> Spec:
    variant = rng.choice(["depreciation", "year", "year", "which", "table", "equilibrium"])

    if variant == "depreciation":
        V = rng.choice(range(450_000, 1_250_000, 50_000))
        r = rng.choice([1500, 2000, 2500, 3000, 4000, 5000])
        years = V / (12 * r)
        fmt = lambda a, b, c: f"{a:,}; {b:,}; {c:,.2f}"  # noqa: E731
        right = fmt(V, 12 * r, years)
        wrong = [fmt(12 * r, V, years), fmt(V, r, V / r / 10), fmt(V, 12 * r, V / r), fmt(12 * r, V, V / r / 10)]
        thing = rng.choice(["building", "warehouse", "piece of equipment", "office complex"])
        return Spec(
            prompt=f"The value $y$ of a {thing} after $x$ months is $y = {comma(V)} - {comma(r)}x$. According to this model, it has an initial value of ___, "
            "loses ___ in value per **year**, and reaches a value of zero in ___ years.",
            answer=right,
            kind="choice",
            distractors=[w for w in wrong if w != right],
            explanation=f"Initial value: the constant, \\${V:,} (when $x = 0$). Per month it loses \\${r:,}, so per year $12 \\times {comma(r)} = {comma(12 * r)}$. "
            f"Zero: ${comma(V)} - {comma(r)}x = 0$ gives $x = {nice_number(sp.Rational(V, r))}$ **months**; divide by 12 for {years:.2f} years.",
        )

    if variant == "year":
        what, unit, base = rng.choice(LINEAR_STORIES)
        for _ in range(500):
            m = rng.choice([12.5, 18.4, 22.6, 28.8, 35.2, 41.5, 56.0])
            b = rng.choice(range(800, 4000, 25))
            n = rng.randint(12, 40)
            target = round(b + m * (n + rng.uniform(0.5, 0.95)), -1)
            xs = (target - b) / m
            if 0.5 <= xs - math.floor(xs) <= 0.97 and xs > 5:
                break
        year = base + math.ceil(xs)
        return Spec(
            prompt=f"A model estimates {what} as $y = {nice_number(m)}x + {comma(b)}$, where $x$ is the number of years after {base} and $y$ is in dollars. "
            f"In what year does the model predict it will reach {unit}{target:,.0f}?",
            answer=f"${year}$",
            kind="numbers",
            expected=[year],
            distractors=[f"${year + d}$" for d in (10, -10, 20)],
            input_hint="A year, e.g. 2029",
            explanation=f"Set $y$ to the target and solve: ${comma(target)} = {nice_number(m)}x + {comma(b)}$, so $x = \\frac{{{comma(target - b)}}}{{{nice_number(m)}}} \\approx {xs:.2f}$. "
            f"That's years **after {base}**, so add: ${base} + {xs:.2f} \\approx {base + xs:.2f}$ - during {year}.",
        )

    if variant == "which":
        a, b = rng.choice([352, 480, 615, 952, 1210]), rng.choice([1200, 1750, 2400, 3100])
        what = rng.choice(["the average annual cost per consumer for health care", "a company's monthly payroll", "the cost of a gym membership over time"])
        return Spec(
            prompt=f"Which of these could be a **linear** function describing {what}?",
            answer=f"$A = {a}x + {comma(b)}$",
            kind="choice",
            distractors=[f"$A = \\frac{{{a}}}{{x}} + {comma(b)}$", f"$A = {a}xy + {comma(b)}$", f"$A = {comma(b)}x + {a}x^2$"],
            explanation="A linear function has one input variable, only to the first power, in the form $mx + b$. "
            "Dividing by $x$, a second variable ($xy$), or an $x^2$ term all make it something else.",
        )

    if variant == "table":
        return table_graph_match_function(rng)

    m1, m2 = rng.choice([6, 8, 10, 12, 15]), rng.choice([4, 5, 6, 8, 10])
    q = rng.randint(4, 15)
    b1 = rng.choice(range(20, 150, 5))
    p = m1 * q + b1
    b2 = p + m2 * q
    return Spec(
        prompt=f"A supply function is $p = {m1}q + {b1}$ and a demand function is $p = -{m2}q + {b2}$, where $q$ is quantity and $p$ is price. "
        "Find the equilibrium point $(q, p)$, where supply equals demand.",
        answer=f"$({q}, {p})$",
        kind="numbers",
        expected=(q, p),
        ordered=True,
        distractors=[(p, q), (2 * q, 2 * p), (q, b1), (q + 1, p + m1)],
        input_hint="An ordered pair, e.g. (6, 157)",
        explanation=f"Set them equal: ${m1}q + {b1} = -{m2}q + {b2}$. Then ${m1 + m2}q = {b2 - b1}$, so $q = {q}$, and $p = {m1}({q}) + {b1} = {p}$. "
        "Write it as (quantity, price).",
    )


def table_graph_match_function(rng: random.Random) -> Spec:
    """Linear table -> its function, the air-bud cost question."""
    m, b = rng.choice([45, 60, 75, 90, 110, 120]), rng.choice(range(300, 1600, 100))
    xs = [10, 20, 30, 40, 50, 60, 90]
    ys = [m * v + b for v in xs]
    item = rng.choice(["a set of earbuds", "a phone case", "a desk lamp", "a backpack"])
    table = _table("# of units", "Cost ($)", xs, ys, 0)
    return Spec(
        prompt=f"The table shows the cost of producing {item}.\n\n{table}\n\nWhich function represents the data?",
        answer=f"$C(x) = {m}x + {b}$",
        kind="choice",
        distractors=[f"$C(x) = ({m} + x) - {b}$", f"$C(x) = {b}x + {m}$", f"$C(x) = {m}x - {b}$"],
        explanation=f"Slope: 10 more units add ${10 * m}$ to the cost, so $m = \\frac{{{10 * m}}}{{10}} = {m}$. "
        f"Intercept: ${ys[0]} = {m}(10) + b$, so $b = {b}$. Check another row: ${m}(90) + {b} = {ys[-1]}$ ✓",
    )


# ================================================================ Module 6


@generator("quadratic-word-problems", "Quadratic word problems")
def quadratic_word_problems(rng: random.Random) -> Spec:
    variant = rng.choice(["max-profit", "max-profit", "fence", "fence", "consecutive", "break-even"])

    if variant == "max-profit":
        a = rng.choice([1, 1, 2])
        xv = rng.randint(15, 60)
        top = rng.choice(range(100, 2500, 25))
        b = 2 * a * xv
        c = a * xv * xv - top
        if c <= 0:
            c, top = a * xv * xv // 2, a * xv * xv - a * xv * xv // 2
        P = f"{'-' if a == 1 else f'-{a}'}x^2 + {b}x - {comma(c)}"
        if rng.random() < 0.65:
            return Spec(
                prompt=f"A small firm's profit is $P(x) = {P}$, where $x$ is the number of units produced. What is the maximum profit the firm can earn?",
                answer=int_answer(top, "\\$"),
                kind="numbers",
                expected=[top],
                distractors=int_options(top, [c, xv, b, top + c], "\\$"),
                input_hint="Dollars, no commas",
                explanation=f"The parabola opens down, so the maximum is at the vertex. $x = -\\frac{{b}}{{2a}} = -\\frac{{{b}}}{{2(-{a})}} = {xv}$ units. "
                f"The question asks for the **profit**, so plug it in: $P({xv}) = {comma(top)}$ dollars.",
            )
        return Spec(
            prompt=f"A small firm's profit is $P(x) = {P}$, where $x$ is the number of units produced. How many units should it produce to earn the most profit?",
            answer=f"${xv}$",
            kind="numbers",
            expected=[xv],
            distractors=int_options(xv, [b, top, 2 * xv, xv // 2]),
            input_hint="Units, e.g. 35",
            explanation=f"Maximum is at the vertex: $x = -\\frac{{b}}{{2a}} = -\\frac{{{b}}}{{2(-{a})}} = {xv}$ units. (The profit itself would be $P({xv}) = {comma(top)}$.)",
        )

    if variant == "fence":
        F = rng.choice(range(80, 480, 40))
        if rng.random() < 0.7:
            L, W = F // 4, F // 2
            fmt = lambda l, w: f"L = {l:g} feet, W = {w:g} feet"  # noqa: E731
            if rng.random() < 0.6:
                return Spec(
                    prompt=f"A dog owner has {F} feet of fencing to enclose a rectangular pen. The house wall forms one side, so the fence covers only "
                    "the other three: two sides of length $L$ (out from the wall) and one side of width $W$ (parallel to the wall). "
                    "What dimensions give the largest area?",
                    answer=fmt(L, W),
                    kind="choice",
                    distractors=[fmt(W, L), fmt(F / 2, F / 2), fmt(F / 8, 3 * F / 4), fmt(F / 3, F / 3)],
                    explanation=f"Fence: $2L + W = {F}$, so $W = {F} - 2L$. Area: $A = LW = L({F} - 2L) = -2L^2 + {F}L$. "
                    f"Its vertex is at $L = -\\frac{{{F}}}{{2(-2)}} = {L}$, so $W = {F} - 2({L}) = {W}$.",
                )
            area = L * W
            return Spec(
                prompt=f"A farmer has {F} feet of fencing for a rectangular pen against a barn wall (the wall is one side; fence the other three). "
                "What is the largest area the pen can have, in square feet?",
                answer=int_answer(area),
                kind="numbers",
                expected=[area],
                distractors=int_options(area, [(F // 4) ** 2, F * F // 4, F * F // 16, F // 2 * F // 2]),
                input_hint="Square feet, no commas",
                explanation=f"$2L + W = {F}$ gives $A = L({F} - 2L) = -2L^2 + {F}L$. Vertex: $L = {L}$, so $W = {W}$ and $A = {L} \\cdot {W} = {comma(area)}$ ft².",
            )
        side = F / 4
        area = side * side
        return Spec(
            prompt=f"You have {F} feet of fencing to enclose a rectangle on all four sides. What is the largest area you can enclose, in square feet?",
            answer=num(area),
            kind="numbers",
            expected=[sp.nsimplify(area)],
            distractors=num_options(area, [F * F / 8, F / 2 * F / 2, F * F / 16 * 2, F * 4]),
            input_hint="Square feet",
            explanation=f"$2L + 2W = {F}$, so $W = {F // 2} - L$ and $A = L({F // 2} - L)$. The vertex is at $L = {side:g}$, making it a square: "
            f"${side:g}^2 = {nice_number(area)}$ ft².",
        )

    if variant == "consecutive":
        kind, step = rng.choice([("even", 2), ("odd", 2), ("whole", 1)])
        n = rng.randint(5, 20)
        if kind == "even" and n % 2:
            n += 1
        if kind == "odd" and n % 2 == 0:
            n += 1
        prod = n * (n + step)
        pairs = [[n - step, n], [n + step, n + 2 * step], [n + 2 * step, n + 3 * step], [n - 2 * step, n - step]]
        pairs = [p for p in pairs if p[0] > 0]
        return Spec(
            prompt=f"Find two consecutive positive {kind} numbers whose product is {prod}.",
            answer=display([n, n + step]),
            kind="numbers",
            expected=[n, n + step],
            distractors=pairs,
            input_hint="Two numbers, e.g. 12, 14",
            explanation=f"Call them $n$ and $n + {step}$. Then $n(n + {step}) = {prod}$, so $n^2 + {step}n - {prod} = 0$. "
            f"Factor: $(n - {n})(n + {n + step}) = 0$. Positive means $n = {n}$, so the numbers are {n} and {n + step}. Check: ${n} \\cdot {n + step} = {prod}$ ✓",
        )

    r1, r2 = sorted(rng.sample(range(10, 90, 2), 2))
    price = rng.choice([90, 100, 120, 150])
    v = price - (r1 + r2)
    if v <= 0:
        price = r1 + r2 + rng.choice([10, 20, 30])
        v = price - (r1 + r2)
    fixed = r1 * r2
    return Spec(
        prompt=f"A company's revenue is $R(x) = {price}x - x^2$ and its cost is $C(x) = {comma(fixed)} + {v}x$, where $x$ is the number of units. "
        "Find the break-even points (where revenue equals cost).",
        answer=display([r1, r2]),
        kind="numbers",
        expected=[r1, r2],
        distractors=[[-r1, -r2], [(r1 + r2) // 2], [r1, r1 + r2], [r2 - r1, r2]],
        input_hint="Both values, e.g. 20, 60",
        explanation=f"Set them equal: ${price}x - x^2 = {comma(fixed)} + {v}x$. Move everything to one side: $x^2 - {r1 + r2}x + {comma(fixed)} = 0$. "
        f"Factor: $(x - {r1})(x - {r2}) = 0$, so it breaks even at {r1} and {r2} units. (The quadratic formula works too.)",
    )


@generator("parabola-from-graph", "Finding a parabola's equation from its graph")
def parabola_from_graph(rng: random.Random) -> Spec:
    while True:
        a = rng.choice([1, 2, 3, 4, -1, -2, -3])
        h, k = rng.randint(-4, 4), rng.randint(-6, 6)
        if h != 0 and k != 0 and h != k and abs(h) != abs(k):
            break
    f = lambda v: a * (v - h) ** 2 + k  # noqa: E731
    x0, x1 = min(h - 4, -1), max(h + 4, 1)
    y0, y1 = (min(k - 2, -1), max(k + 8, 1)) if a > 0 else (min(k - 8, -1), max(k + 2, 1))
    svg = plot([f], (x0, x1), (y0, y1), int_ticks(x0, x1), int_ticks(y0, y1), label="Transformed parabola")
    right = f"$g(x) = {vf_tex(a, h, k)}$"
    options = [vf_tex(a, -h, k), vf_tex(a, h, -k), vf_tex(a, -h, -k), vf_tex(a, k, h), vf_tex(a, -k, -h), vf_tex(-a, h, k)]
    wrong = list(dict.fromkeys(f"$g(x) = {o}$" for o in options if f"$g(x) = {o}$" != right))
    return Spec(
        prompt="The graph of $f(x) = x^2$ is transformed into the graph below. Which function does the graph show?",
        answer=right,
        kind="choice",
        distractors=wrong,
        figure=svg,
        explanation=f"Vertex: $({h}, {k})$, so the form is $a(x {'-' if h > 0 else '+'} {abs(h)})^2 {'+' if k > 0 else '-'} {abs(k)}$ - "
        f"inside the parentheses the sign is **opposite** the $x$-coordinate. Stretch: one unit right of the vertex the graph is at "
        f"$y = {k + a}$, which is ${a}$ from the vertex, so $a = {a}$.",
    )


# ================================================================ Module 8


@generator("exponential-models", "Exponential and log models in context")
def exponential_models(rng: random.Random) -> Spec:
    variant = rng.choice(["population", "population", "continuous", "log-model"])

    if variant == "population":
        what, base, a, b = rng.choice([
            ("the U.S. population, in millions", 1800, 8.36, 1.0192),
            ("a country's population, in millions", 1900, 12.4, 1.0145),
            ("the number of registered vehicles in a state, in thousands", 1950, 210.0, 1.024),
            ("a city's population, in thousands", 1900, 35.5, 1.017),
        ])
        year = base + rng.choice(range(120, 260, 10)) if base == 1800 else base + rng.choice(range(60, 160, 10))
        n = year - base
        f = lambda t: a * b**t  # noqa: E731
        val = round(f(n))
        unit = "million" if "millions" in what else "thousand"
        return Spec(
            prompt=f"A model for {what}, is $P(x) = {a:g}({b:g})^x$, where $x$ is the number of years after {base}. "
            f"Use it to estimate the value in {year}. Round to the nearest whole {unit}.",
            answer=f"${comma(val)}$ {unit}",
            kind="numbers",
            expected=[val],
            tolerance=1,
            distractors=[f"${comma(round(f(t)))}$ {unit}" for t in (n - 10, n + 10, n - 30) if round(f(t)) != val],
            input_hint=f"In {unit}s, e.g. 971",
            explanation=f"$x$ counts years **after {base}**: $x = {year} - {base} = {n}$. Then $P({n}) = {a:g}({b:g})^{{{n}}} \\approx {f(n):.2f}$, "
            f"about {val:,} {unit}.",
        )

    if variant == "continuous":
        P = rng.choice([2000, 2500, 5000, 8000, 10000])
        r = rng.choice([0.035, 0.042, 0.048, 0.052, 0.063, 0.07])
        t = rng.choice([5, 8, 10, 12, 15, 20, 25])
        val = P * math.exp(r * t)
        return Spec(
            prompt=f"\\${P:,} is invested for {t} years at {r * 100:g}% compounded continuously. The value is $S = {comma(P)}e^{{{r:g}t}}$, "
            f"where $t$ is in years. What is it worth after {t} years? Round to the nearest cent.",
            answer=f"$\\${dec(val)}$",
            kind="numbers",
            expected=[rounded(val, 2)],
            tolerance=0.011,
            distractors=dec_options(val, [P * (1 + r) ** t, P * (1 + r * t), P * math.exp(r) * t, P * math.exp(r * t / 12)], prefix="\\$"),
            input_hint="Dollars and cents",
            explanation=f"Multiply in the exponent first: ${r:g} \\times {t} = {r * t:g}$. Then $e^{{{r * t:g}}} \\approx {math.exp(r * t):.6f}$, "
            f"and ${comma(P)} \\times {math.exp(r * t):.6f} \\approx \\${dec(val)}$. (Use the $e^x$ key: **2nd** then **ln**.)",
        )

    a, b = rng.choice([(37.6, 81.2), (24.5, 40.3), (31.2, 62.8), (18.9, 22.4)])
    base = 1950
    year = rng.choice([2030, 2035, 2040, 2045, 2050])
    n = year - base
    val_m = a * math.log(n) - b
    people = round(val_m * 1_000_000)
    wrong = [round((a * math.log10(n) - b) * 1e6), round((a * math.log(n - 10) - b) * 1e6), round((a * math.log(n + 10) - b) * 1e6), round(val_m * 1e5)]
    return Spec(
        prompt=f"For years from 1970 projected to 2050, the number of women in the workforce, in millions, is modeled by $y = {a:g}\\ln x - {b:g}$, "
        f"where $x$ is the number of years after {base}. Predict how many women will be in the workforce in {year}.",
        answer=int_answer(people),
        kind="numbers",
        expected=[people],
        tolerance=2,
        distractors=[f"${comma(w)}$" for w in dict.fromkeys(wrong) if w > 0 and w != people],
        input_hint="A whole number of people, no commas",
        explanation=f"$x = {year} - {base} = {n}$. $y = {a:g}\\ln {n} - {b:g} \\approx {val_m:.6f}$ **million**. Multiply by 1,000,000: about {people:,} women. "
        "(Using **log** instead of **ln** is the common slip.)",
    )


# ================================================================ Module 9


@generator("time-to-reach", "Solving for time in growth and decay")
def time_to_reach(rng: random.Random) -> Spec:
    variant = rng.choice(["grow", "grow", "decay-seconds", "decay-months", "annual"])
    if variant == "grow":
        P, r = rng.choice([1000, 2000, 2500, 5000]), rng.choice([0.045, 0.05, 0.055, 0.063, 0.07, 0.08])
        mult = rng.choice([2, 3, 4, 2.5])
        T = P * mult
        t = math.log(T / P) / r
        places, unit = 0, "years"
        prompt = (f"If \\${P:,} is invested at {r * 100:g}% compounded continuously, its value is $S = {comma(P)}e^{{{r:g}t}}$, where $t$ is in years. "
                  f"How long until it is worth \\${T:,.0f}? Round to the nearest year.")
        setup = f"${comma(T)} = {comma(P)}e^{{{r:g}t}}$. Divide by {P:,}: ${mult:g} = e^{{{r:g}t}}$"
        lnv, k = T / P, r
    elif variant == "decay-seconds":
        P0, k = rng.choice([90, 95, 100, 110, 120]), rng.choice([0.38, 0.42, 0.491, 0.55, 0.6])
        V = rng.choice([40, 45, 50, 55, 60])
        t = math.log(V / P0) / -k
        places, unit = 3, "seconds"
        prompt = (f"After the aortic valve closes, the pressure in the aorta is modeled by $P = {P0}e^{{-{k:g}t}}$, where $t$ is in seconds. "
                  f"How long until the pressure reaches {V}? Round to three decimal places.")
        setup = f"${V} = {P0}e^{{-{k:g}t}}$. Divide by {P0}: $\\frac{{{V}}}{{{P0}}} = e^{{-{k:g}t}}$"
        lnv, k = V / P0, -k
    elif variant == "decay-months":
        S0, k = rng.choice([18000, 20000, 22000, 25000, 30000]), rng.choice([0.25, 0.3, 0.35, 0.4, 0.45])
        V = rng.choice([500, 800, 1000, 1500, 2000])
        t = math.log(V / S0) / -k
        places, unit = 1, "months"
        prompt = (f"After an ad campaign ends, a product's monthly sales (in dollars) decay as $S = {comma(S0)}e^{{-{k:g}t}}$, where $t$ is in months. "
                  f"The company will stop making it when sales drop to \\${V:,}. How long until that happens? Round to one decimal place.")
        setup = f"${comma(V)} = {comma(S0)}e^{{-{k:g}t}}$. Divide: $\\frac{{{comma(V)}}}{{{comma(S0)}}} = e^{{-{k:g}t}}$"
        lnv, k = V / S0, -k
    else:
        P, r = rng.choice([1000, 3000, 5000, 8000]), rng.choice([0.04, 0.05, 0.06, 0.075, 0.08])
        mult = rng.choice([2, 3, 1.5])
        t = math.log(mult) / math.log(1 + r)
        places, unit = 1, "years"
        prompt = (f"\\${P:,} is invested at {r * 100:g}% compounded annually, so $A = {comma(P)}({1 + r:g})^t$. How many years until it grows to "
                  f"\\${P * mult:,.0f}? Round to one decimal place.")
        setup = f"Divide by {P:,}: ${mult:g} = {1 + r:g}^t$"
        val = t
        return Spec(
            prompt=prompt,
            answer=f"${dec(val, places)}$ {unit}",
            kind="numbers",
            expected=[rounded(val, places)],
            tolerance=0.06,
            distractors=[f"{o} {unit}" for o in dec_options(val, [mult / r, math.log(mult) / r, math.log10(mult) / math.log(1 + r) * 10, math.log(mult * P) / math.log(1 + r)], places)],
            input_hint=f"{unit.capitalize()}, e.g. 9.4",
            explanation=f"{setup}. Take ln of both sides and bring the exponent down: $\\ln {mult:g} = t\\ln {1 + r:g}$. "
            f"So $t = \\frac{{\\ln {mult:g}}}{{\\ln {1 + r:g}}} \\approx {dec(val, places)}$ {unit}.",
        )
    val = t
    tol = {0: 0.5, 1: 0.06, 3: 0.0006}[places]
    if variant == "grow":
        wrong = [math.log10(lnv) / k, math.log(T) / k, lnv / k, math.log(lnv) * k * 100]
    else:
        start = P0 if variant == "decay-seconds" else S0
        target = V
        wrong = [math.log10(lnv) / k, math.log(target) / -k, (1 - lnv) / -k, -math.log(lnv) * -k * 10, math.log(start / target) / (-k * 10)]
    return Spec(
        prompt=prompt,
        answer=f"${dec(val, places)}$ {unit}",
        kind="numbers",
        expected=[rounded(val, places)],
        tolerance=tol,
        distractors=[f"{o} {unit}" for o in dec_options(val, [w for w in wrong if w > 0], places)],
        input_hint=f"{unit.capitalize()}",
        explanation=f"Isolate the $e$ part first: {setup}. Take $\\ln$ of both sides - it undoes $e$: $\\ln({lnv:.4f}) = {k:g}t$. "
        f"Divide: $t = \\frac{{\\ln({lnv:.4f})}}{{{k:g}}} \\approx {dec(val, places)}$ {unit}.",
    )


# ================================================================ Module 10


@generator("sequence-word-problems", "Sequence and series word problems")
def sequence_word_problems(rng: random.Random) -> Spec:
    variant = rng.choice(["monthly-sum", "raises", "seats", "doubling", "decimal-sum"])

    if variant == "monthly-sum":
        a, g = rng.choice([1000, 1200, 1500, 2000, 2500]), rng.choice([0.05, 0.08, 0.1, 0.12])
        n = 12
        r = 1 + g
        val = a * (r**n - 1) / (r - 1)
        return Spec(
            prompt=f"A small company makes a \\${a:,} profit in its first month and expects profit to grow {g * 100:g}% each month for the next two years. "
            "How much profit will it earn in its **first year**? Round to the nearest dollar.",
            answer=int_answer(round(val), "\\$"),
            kind="numbers",
            expected=[round(val)],
            tolerance=1,
            distractors=int_options(round(val), [a * r ** (n - 1), a * (r ** (n - 1) - 1) / (r - 1), a * (r**24 - 1) / (r - 1), a * n * r], "\\$"),
            input_hint="Dollars, no commas",
            explanation=f"Each month is {r:g} times the one before: geometric with $a_1 = {comma(a)}$, $r = {r:g}$. The first year is 12 months: "
            f"$S_{{12}} = \\frac{{{comma(a)}({r:g}^{{12}} - 1)}}{{{r:g} - 1}} \\approx {comma(round(val))}$. (Two years is a distraction - the question asks about the first year.)",
        )

    if variant == "raises":
        raise_, years = rng.choice([1500, 2000, 2500, 3000]), rng.randint(5, 10)
        nth = years + 1
        val = years * raise_
        return Spec(
            prompt=f"A job offers a starting salary with a \\${raise_:,} raise each year for the next {years} years. How much more than your starting "
            f"salary will you make in your {nth}th year?",
            answer=int_answer(val),
            kind="numbers",
            expected=[val],
            distractors=int_options(val, [nth * raise_, (years - 1) * raise_, val + 500]),
            input_hint="Dollars, no commas",
            explanation=f"Year 1 is the starting salary; each later year adds one raise. Year {nth} has had {nth} - 1 = {years} raises: "
            f"${years} \\times {comma(raise_)} = {comma(val)}$. This is $a_n = a_1 + (n - 1)d$.",
        )

    if variant == "seats":
        first, d, rows = rng.choice([10, 12, 14, 16, 18, 20]), rng.choice([2, 3, 4]), rng.choice([15, 20, 22, 25, 30])
        last = first + (rows - 1) * d
        total = rows * (first + last) // 2 if rows * (first + last) % 2 == 0 else None
        if total is None:
            rows += 1
            last = first + (rows - 1) * d
            total = rows * (first + last) // 2
        return Spec(
            prompt=f"The front row of an auditorium has {first} seats, the next row has {first + d}, the next {first + 2 * d}, and so on. "
            f"How many seats are there in {rows} rows?",
            answer=int_answer(total),
            kind="numbers",
            expected=[total],
            distractors=int_options(total, [last, rows * (first + first + rows * d) // 2, total + rows * d // 2 + d, rows * first]),
            input_hint="A whole number",
            explanation=f"Arithmetic with $a_1 = {first}$, $d = {d}$. Last row: $a_{{{rows}}} = {first} + ({rows} - 1)({d}) = {last}$. "
            f"Sum: $\\frac{{{rows}({first} + {last})}}{{2}} = {comma(total)}$.",
        )

    if variant == "doubling":
        n0, hours = rng.choice([500, 1000, 2000, 3000]), rng.randint(4, 8)
        factor = rng.choice([(2, "doubles"), (3, "triples")])
        r, word = factor
        val = n0 * r**hours
        return Spec(
            prompt=f"A bacteria culture {word} every hour. If it starts with {n0:,} bacteria, how many are present at the end of {hours} hours?",
            answer=int_answer(val),
            kind="numbers",
            expected=[val],
            distractors=int_options(val, [n0 * r ** (hours - 1), n0 * (r ** (hours + 1) - 1) // (r - 1), n0 * r ** (hours - 2), n0 * r * hours]),
            input_hint="A whole number, no commas",
            explanation=f"The starting {n0:,} is time 0, so after {hours} hours it has {word.rstrip('s')}d {hours} times: "
            f"${comma(n0)} \\cdot {r}^{{{hours}}} = {comma(val)}$. (Using ${r}^{{{hours - 1}}}$ counts the start as hour 1 - a common slip.)",
        )

    a = rng.choice([sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(1, 8)])
    r = 2
    n = rng.choice([10, 12, 13, 15])
    total = a * (r**n - 1)
    terms = ", ".join(f"{nice_number(a * r**i)}" for i in range(4))
    return Spec(
        prompt=f"Find the sum of the first {n} terms of the geometric sequence ${terms}, \\ldots$",
        answer=num(total),
        kind="numbers",
        expected=[total],
        distractors=num_options(total, [a * r**n, a * r ** (n - 1), a * (r ** (n - 1) - 1), r**n - 1]),
        input_hint="A number, e.g. 8191.75",
        explanation=f"$a_1 = {nice_number(a)}$ and $r = 2$. $S_{{{n}}} = \\frac{{{nice_number(a)}(2^{{{n}}} - 1)}}{{2 - 1}} = {nice_number(a)}({2**n - 1}) = {nice_number(total)}$.",
    )


# ================================================================ Module 12


@generator("right-triangle-applications", "Right triangle word problems")
def right_triangle_applications(rng: random.Random) -> Spec:
    variant = rng.choice(["elevation", "line-of-sight", "river", "ratio", "angle", "ladder"])
    deg = rng.choice([25, 28, 32, 35, 38, 41, 44, 49, 52, 57, 62])
    th = math.radians(deg)
    places = 2

    if variant == "elevation":
        d = rng.choice([40, 50, 75, 90, 120, 150, 200])
        val = d * math.tan(th)
        thing = rng.choice(["a building", "a cell tower", "a flagpole", "a tree"])
        prompt = f"From a point {d} feet from the base of {thing}, the angle of elevation to the top is ${deg}°$. How tall is it?"
        why = f"Opposite (height) and adjacent ({d} ft) means **tangent**: $\\tan {deg}° = \\frac{{h}}{{{d}}}$, so $h = {d}\\tan {deg}° \\approx {dec(val)}$ ft."
        wrong = [d * math.sin(th), d * math.cos(th), d / math.tan(th)]
    elif variant == "line-of-sight":
        d = rng.choice([5, 8, 10, 12, 15])
        val = d * math.tan(th)
        prompt = (f"An airplane is approaching a point that is {d} kilometers (along the ground) from an observer, and the angle of elevation from the "
                  f"observer to the plane is ${deg}°$ when it's directly above that point. What is the plane's altitude?")
        why = f"The {d} km is along the ground (adjacent) and the altitude is opposite: $h = {d}\\tan {deg}° \\approx {dec(val)}$ km."
        wrong = [d * math.sin(th), d * math.cos(th), d / math.tan(th)]
    elif variant == "river":
        d = rng.choice([30, 40, 50, 60, 80, 100])
        val = d * math.tan(th)
        prompt = (f"To measure a river's width, you mark two trees {d} feet apart on your side. A tree on the far bank is directly opposite the second tree. "
                  f"From the first tree, the angle to the far tree (measured from your bank) is ${deg}°$. How wide is the river?")
        why = f"The bank distance ({d} ft) is adjacent to the ${deg}°$ angle and the width is opposite: $w = {d}\\tan {deg}° \\approx {dec(val)}$ ft."
        wrong = [d * math.sin(th), d * math.cos(th), d / math.tan(th)]
    elif variant == "ratio":
        p, q = rng.choice([(3, 5), (2, 3), (4, 5), (3, 4), (5, 8), (7, 10)])
        d = q * rng.choice([10, 15, 18, 20, 30])
        val = d * p / q
        places = 1
        prompt = f"A building is {d} yards away. The tangent of the angle from the ground to its top is $\\frac{{{p}}}{{{q}}}$. How tall is the building?"
        why = f"$\\tan\\theta = \\frac{{\\text{{height}}}}{{\\text{{distance}}}}$, so $\\frac{{{p}}}{{{q}}} = \\frac{{h}}{{{d}}}$ and $h = {d} \\cdot \\frac{{{p}}}{{{q}}} = {val:g}$ yd."
        wrong = [d * q / p, d * p, d / q * (q - p) if q != p else d + 1, d - p]
    elif variant == "angle":
        h, d = rng.choice([(30, 50), (45, 60), (80, 100), (12, 20), (25, 40), (120, 90)])
        val = math.degrees(math.atan(h / d))
        places = 1
        prompt = f"A ramp rises {h} inches over a horizontal distance of {d} inches. What angle does it make with the ground? Round to the nearest tenth of a degree."
        why = f"Rise is opposite, run is adjacent: $\\tan\\theta = \\frac{{{h}}}{{{d}}}$, so $\\theta = \\tan^{{-1}}\\left(\\frac{{{h}}}{{{d}}}\\right) \\approx {dec(val, 1)}°$. (Use DEG mode.)"
        wrong = [math.degrees(math.atan(d / h)), math.degrees(math.asin(min(h / d, 1))) if h < d else 90 - val + 3, math.degrees(math.acos(min(h / d, 1))) if h < d else val + 10]
    else:
        L = rng.choice([12, 16, 20, 24, 28, 32])
        val = L * math.cos(th)
        prompt = f"A {L}-foot ladder leans against a wall, making a ${deg}°$ angle with the ground. How far is its base from the wall?"
        why = f"The ladder is the hypotenuse; the base distance is adjacent to the ${deg}°$ angle: $d = {L}\\cos {deg}° \\approx {dec(val)}$ ft."
        wrong = [L * math.sin(th), L * math.tan(th), L / math.cos(th)]
    return Spec(
        prompt=prompt + ("" if variant in ("angle", "ratio") else " Round to two decimal places."),
        answer=f"${dec(val, places)}$",
        kind="numbers",
        expected=[rounded(val, places)],
        tolerance=0.011 if places == 2 else 0.06,
        distractors=dec_options(val, wrong, places),
        input_hint="A number",
        explanation="Sketch the right triangle and label what's **opposite** and **adjacent** to the angle you know. " + why,
    )
