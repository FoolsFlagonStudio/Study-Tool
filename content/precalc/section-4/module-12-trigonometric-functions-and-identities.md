---
title: Trigonometric Functions and Identities
section: 4 - Trigonometry - Functions, Graphs, and Applications
module: 12
status: draft
topics: [unit-circle-chart, unit-circle-points, reference-angles, reference-angle-chart, quadrant-signs, sine-cosine-values, six-trig-functions, six-function-chart, reciprocal-pairs, trig-from-point, right-triangle-ratios, sohcahtoa-chart, right-triangle-applications, identity-matching, simplify-identities, pythagorean-identities, even-odd-identities, trig-equations-interval, multiple-angle-equations, general-solutions, factoring-trig-equations, inverse-trig-ranges, evaluating-inverse-trig, inverse-trig-equations]
---

# Module 12: Trigonometric Functions and Identities

**By the end of this module you can:** build the unit circle from memory, find any special angle's six trig values using a reference angle and the quadrant signs, use right triangles and the fundamental identities, solve trig equations (on one turn and in general), and work with the inverse trig functions.

> [!info] Why this matters
> This module is mostly about **memorizing a small amount and reusing it everywhere**. Three points in Quadrant I, four reference angle rules, four sign patterns, three reciprocal pairs, and three Pythagorean identities - that's the whole kit. Every problem afterwards is those pieces put together. The practice tool has drag-and-drop charts for each piece, so drill those until you can fill them in without thinking.

> [!tip] The memory sheet
> Section 16 at the bottom collects everything you need to memorize on one page, with blank charts to practice on.

---

## 1. The Unit Circle

The **unit circle** is the circle of radius $1$ centered at the origin: every point $(x, y)$ on it satisfies $x^2 + y^2 = 1$.

Because the radius is $1$, an angle of $\theta$ radians cuts off an arc of length exactly $\theta$ ($s = r\theta = \theta$). A full turn is $2\pi$, a half turn $\pi$, a quarter turn $\frac{\pi}{2}$.

### The axes

| Angle | $0$ | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{2}$ |
|---|---|---|---|---|
| Degrees | $0°$ | $90°$ | $180°$ | $270°$ |
| Point | $(1, 0)$ | $(0, 1)$ | $(-1, 0)$ | $(0, -1)$ |

### The three Quadrant I points

Drop a vertical line from the point to the $x$-axis and you get a right triangle with hypotenuse $1$.

- **$45°$ ($\frac{\pi}{4}$):** the triangle is isosceles, so $x = y$. Then $x^2 + x^2 = 1$ gives $x = \frac{\sqrt{2}}{2}$. Point: $\left(\frac{\sqrt{2}}{2}, \frac{\sqrt{2}}{2}\right)$.
- **$30°$ ($\frac{\pi}{6}$):** reflect the triangle across the $x$-axis and you get an equilateral triangle with sides $1$, so the height is cut in half: $y = \frac{1}{2}$. Pythagoras gives $x = \frac{\sqrt{3}}{2}$. Point: $\left(\frac{\sqrt{3}}{2}, \frac{1}{2}\right)$.
- **$60°$ ($\frac{\pi}{3}$):** the same triangle stood on end - the coordinates swap. Point: $\left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right)$.

> [!tip] Checking which is which
> At $30°$ the point is **wide and low**, so the bigger number $\frac{\sqrt{3}}{2}$ goes in $x$. At $60°$ it's **tall and narrow**, so the bigger number goes in $y$. Reading left to right across Quadrant I, $x$ counts down $1, \frac{\sqrt{3}}{2}, \frac{\sqrt{2}}{2}, \frac{1}{2}, 0$ and $y$ counts up the same list.

### The rest of the circle

Every other special point reuses one of these three, with signs changed by quadrant. Angles that share a **denominator** share a reference angle and therefore the same numbers:

| Family | Angles | Numbers used |
|---|---|---|
| $\frac{\pi}{6}$ | $\frac{\pi}{6}, \frac{5\pi}{6}, \frac{7\pi}{6}, \frac{11\pi}{6}$ | $\frac{\sqrt{3}}{2}$ and $\frac{1}{2}$, with $x$ the big one |
| $\frac{\pi}{4}$ | $\frac{\pi}{4}, \frac{3\pi}{4}, \frac{5\pi}{4}, \frac{7\pi}{4}$ | $\frac{\sqrt{2}}{2}$ and $\frac{\sqrt{2}}{2}$ |
| $\frac{\pi}{3}$ | $\frac{\pi}{3}, \frac{2\pi}{3}, \frac{4\pi}{3}, \frac{5\pi}{3}$ | $\frac{1}{2}$ and $\frac{\sqrt{3}}{2}$, with $y$ the big one |

### Practice

**1.** What point does $\frac{5\pi}{6}$ land on?

> [!check]- Answer
> It's in the $\frac{\pi}{6}$ family in Quadrant II ($x$ negative): $\left(-\frac{\sqrt{3}}{2}, \frac{1}{2}\right)$.

**2.** What point does $\frac{4\pi}{3}$ land on?

> [!check]- Answer
> $\frac{\pi}{3}$ family, Quadrant III (both negative): $\left(-\frac{1}{2}, -\frac{\sqrt{3}}{2}\right)$.

**3.** Which angle in $[0, 2\pi)$ lands on $\left(\frac{\sqrt{2}}{2}, -\frac{\sqrt{2}}{2}\right)$?

> [!check]- Answer
> $\frac{\pi}{4}$ family with $x > 0$, $y < 0$: Quadrant IV, so $\frac{7\pi}{4}$.

**4.** What point does $\frac{3\pi}{2}$ land on?

> [!check]- Answer
> Straight down: $(0, -1)$.

---

## 2. Reference Angles and Quadrant Signs

### Reference angles

The **reference angle** of $\theta$ is the acute angle between its terminal side and the **nearest part of the $x$-axis**. It's never negative and never more than $90°$.

First get the angle between $0$ and a full turn (add or subtract $2\pi$ / $360°$ as needed), then:

| Where $\theta$ is | Reference angle (degrees) | Reference angle (radians) |
|---|---|---|
| Quadrant I | $\theta$ | $\theta$ |
| Quadrant II | $180° - \theta$ | $\pi - \theta$ |
| Quadrant III | $\theta - 180°$ | $\theta - \pi$ |
| Quadrant IV | $360° - \theta$ | $2\pi - \theta$ |

In QII and QIV the $x$-axis is still ahead of you ($\pi$ or $2\pi$), so subtract the angle from it. In QIII you've already passed $\pi$, so subtract $\pi$ from the angle.

### Building an angle from a reference angle

You'll use this one constantly when solving equations. If the reference angle is $r$:

| Quadrant | Angle |
|---|---|
| I | $r$ |
| II | $\pi - r$ |
| III | $\pi + r$ |
| IV | $2\pi - r$ |

With $r = \frac{\pi}{3}$: $\frac{\pi}{3}, \frac{2\pi}{3}, \frac{4\pi}{3}, \frac{5\pi}{3}$.

### Signs by quadrant

$\cos\theta = x$ and $\sin\theta = y$, so the signs come straight from the axes: right is $+x$, up is $+y$.

| | $\sin$ ($y$) | $\cos$ ($x$) | $\tan$ ($\frac{y}{x}$) | Positive here |
|---|---|---|---|---|
| QI | $+$ | $+$ | $+$ | **A**ll |
| QII | $+$ | $-$ | $-$ | **S**in (and csc) |
| QIII | $-$ | $-$ | $+$ | **T**an (and cot) |
| QIV | $-$ | $+$ | $-$ | **C**os (and sec) |

Counterclockwise from QI: **All Students Take Calculus**. Each reciprocal has the same sign as its partner.

### Practice

**1.** Reference angle for $250°$?

> [!check]- Answer
> QIII: $250° - 180° = 70°$.

**2.** Reference angle for $\frac{11\pi}{6}$?

> [!check]- Answer
> QIV: $2\pi - \frac{11\pi}{6} = \frac{\pi}{6}$.

**3.** Reference angle for $\frac{19\pi}{4}$?

> [!check]- Answer
> $\frac{19\pi}{4} - 4\pi = \frac{3\pi}{4}$, in QII: $\pi - \frac{3\pi}{4} = \frac{\pi}{4}$.

**4.** If $\sin\theta < 0$ and $\cos\theta > 0$, which quadrant?

> [!check]- Answer
> $y < 0$ and $x > 0$: Quadrant IV.

**5.** Is $\tan\left(\frac{2\pi}{3}\right)$ positive or negative?

> [!check]- Answer
> $\frac{2\pi}{3}$ is in QII, where only sine and cosecant are positive. Negative.

---

## 3. Sine and Cosine

For an angle $\theta$ whose terminal side meets the unit circle at $(x, y)$:

$$\cos\theta = x \qquad \sin\theta = y$$

So evaluating sine or cosine is just finding the point.

> [!abstract] Evaluating any special angle
> 1. Get a coterminal angle between $0$ and $2\pi$.
> 2. Find the reference angle and the quadrant.
> 3. Take the Quadrant I value for the reference angle.
> 4. Attach the sign for that quadrant.

**Example:** $\cos\left(\frac{17\pi}{6}\right)$. Subtract $2\pi$: $\frac{5\pi}{6}$. Reference angle $\frac{\pi}{6}$, Quadrant II. $\cos\frac{\pi}{6} = \frac{\sqrt{3}}{2}$, and cosine is negative in QII, so $\cos\left(\frac{17\pi}{6}\right) = -\frac{\sqrt{3}}{2}$.

Notation: $\sin^2\theta$ means $(\sin\theta)^2$. Calculators often need the parentheses.

### Practice

**1.** $\sin\left(\frac{7\pi}{6}\right)$?

> [!check]- Answer
> QIII, reference $\frac{\pi}{6}$: $-\frac{1}{2}$.

**2.** $\cos(\pi)$?

> [!check]- Answer
> The point is $(-1, 0)$, so $-1$.

**3.** $\cos\left(-\frac{\pi}{3}\right)$?

> [!check]- Answer
> Coterminal with $\frac{5\pi}{3}$ (QIV, $x > 0$): $\frac{1}{2}$.

**4.** $\sin(495°)$?

> [!check]- Answer
> $495° - 360° = 135°$, QII, reference $45°$: $\frac{\sqrt{2}}{2}$.

---

## 4. The Other Four Functions

The remaining four functions are built from $x$ and $y$ too:

| Function | Recipe | In terms of sin and cos | Undefined when |
|---|---|---|---|
| $\tan\theta$ | $\frac{y}{x}$ | $\frac{\sin\theta}{\cos\theta}$ | $x = 0$ |
| $\csc\theta$ | $\frac{1}{y}$ | $\frac{1}{\sin\theta}$ | $y = 0$ |
| $\sec\theta$ | $\frac{1}{x}$ | $\frac{1}{\cos\theta}$ | $x = 0$ |
| $\cot\theta$ | $\frac{x}{y}$ | $\frac{\cos\theta}{\sin\theta}$ | $y = 0$ |

### The reciprocal pairs

| Uses $y$ | Uses $x$ | Uses both |
|---|---|---|
| $\sin\theta = y$ | $\cos\theta = x$ | $\tan\theta = \frac{y}{x}$ |
| $\csc\theta = \frac{1}{y}$ | $\sec\theta = \frac{1}{x}$ | $\cot\theta = \frac{x}{y}$ |

Each column is a pair. Two ways to remember the names:
- **Exactly one "co" per pair:** sin / **co**sec, **co**s / sec, tan / **co**t.
- **The first letters cross over:** **s**in goes with **c**sc, **c**os goes with **s**ec.

### Undefined values

Tangent and secant divide by $x$, so they're undefined where $x = 0$: at $\frac{\pi}{2}$ and $\frac{3\pi}{2}$. Cotangent and cosecant divide by $y$, so they're undefined where $y = 0$: at $0$ and $\pi$.

### Rationalizing

$\frac{1}{\sqrt{3}} = \frac{\sqrt{3}}{3}$ and $\frac{2}{\sqrt{3}} = \frac{2\sqrt{3}}{3}$; $\frac{2}{\sqrt{2}} = \sqrt{2}$. Give answers without a root in the denominator.

**Example:** all six at $\frac{2\pi}{3}$. The point is $\left(-\frac{1}{2}, \frac{\sqrt{3}}{2}\right)$.

| $\sin$ | $\cos$ | $\tan$ | $\csc$ | $\sec$ | $\cot$ |
|---|---|---|---|---|---|
| $\frac{\sqrt{3}}{2}$ | $-\frac{1}{2}$ | $-\sqrt{3}$ | $\frac{2\sqrt{3}}{3}$ | $-2$ | $-\frac{\sqrt{3}}{3}$ |

### Practice

**1.** $\sec\left(\frac{\pi}{4}\right)$?

> [!check]- Answer
> $\frac{1}{x} = \frac{1}{\frac{\sqrt{2}}{2}} = \frac{2}{\sqrt{2}} = \sqrt{2}$.

**2.** $\cot\left(\frac{7\pi}{6}\right)$?

> [!check]- Answer
> Point $\left(-\frac{\sqrt{3}}{2}, -\frac{1}{2}\right)$. $\frac{x}{y} = \sqrt{3}$.

**3.** $\csc(\pi)$?

> [!check]- Answer
> $y = 0$, so it's undefined.

**4.** The terminal side of $\theta$ passes through $\left(-\frac{5}{13}, \frac{12}{13}\right)$ on the unit circle. Find $\tan\theta$ and $\sec\theta$.

> [!check]- Answer
> $\tan\theta = \frac{y}{x} = -\frac{12}{5}$; $\sec\theta = \frac{1}{x} = -\frac{13}{5}$.

**5.** If $\cos\theta = -\frac{3}{7}$, what is $\sec\theta$?

> [!check]- Answer
> Flip it: $-\frac{7}{3}$.

**6.** All six for $\frac{41\pi}{4}$.

> [!check]- Answer
> $\frac{41\pi}{4} - 10\pi = \frac{\pi}{4}$, so it's the $\frac{\pi}{4}$ point in QI: $\sin = \cos = \frac{\sqrt{2}}{2}$, $\tan = \cot = 1$, $\csc = \sec = \sqrt{2}$.

---

## 5. Right Triangle Trigonometry

Away from the unit circle, name the sides of a right triangle relative to an acute angle $\theta$:
- **Hypotenuse**: opposite the right angle (longest side).
- **Opposite**: across from $\theta$.
- **Adjacent**: next to $\theta$ (not the hypotenuse).

| Function | Ratio | | Function | Ratio |
|---|---|---|---|---|
| $\sin\theta$ | $\frac{\text{opp}}{\text{hyp}}$ | | $\csc\theta$ | $\frac{\text{hyp}}{\text{opp}}$ |
| $\cos\theta$ | $\frac{\text{adj}}{\text{hyp}}$ | | $\sec\theta$ | $\frac{\text{hyp}}{\text{adj}}$ |
| $\tan\theta$ | $\frac{\text{opp}}{\text{adj}}$ | | $\cot\theta$ | $\frac{\text{adj}}{\text{opp}}$ |

**SOH CAH TOA**: Sine-Opposite-Hypotenuse, Cosine-Adjacent-Hypotenuse, Tangent-Opposite-Adjacent. The right column is the left column flipped.

If only two sides are given, find the third with $a^2 + b^2 = c^2$ first.

**Example:** opposite $= 20$, hypotenuse $= 29$. Adjacent: $29^2 - 20^2 = 441$, so $21$. Then $\tan\theta = \frac{20}{21}$ and $\sec\theta = \frac{29}{21}$.

### Practice

**1.** Opposite $= 5$, adjacent $= 12$. Find all six.

> [!check]- Answer
> Hypotenuse $13$. $\sin = \frac{5}{13}$, $\cos = \frac{12}{13}$, $\tan = \frac{5}{12}$, $\csc = \frac{13}{5}$, $\sec = \frac{13}{12}$, $\cot = \frac{12}{5}$.

**2.** Adjacent $= 9$, hypotenuse $= 41$. Find $\sin\theta$.

> [!check]- Answer
> Opposite: $41^2 - 9^2 = 1600$, so $40$. $\sin\theta = \frac{40}{41}$.

**3.** Which ratio is $\frac{\text{hyp}}{\text{adj}}$?

> [!check]- Answer
> Secant (the flip of cosine).

---

## 6. Right Triangle Word Problems

Angles of elevation, rivers, ramps, and ladders are all right triangles in disguise.

> [!abstract] Steps
> 1. Sketch it: the ground is usually one leg, the height the other, and a line of sight or a ladder the hypotenuse.
> 2. Label the sides **opposite** and **adjacent** to the angle you know, and the hypotenuse.
> 3. Pick the ratio that uses the side you know and the side you want (SOH CAH TOA), then solve.
> 4. Finding an angle? Use the inverse: $\theta = \tan^{-1}\left(\frac{\text{opp}}{\text{adj}}\right)$, in **DEG** mode.

| You know | You want | Use |
|---|---|---|
| ground distance (adjacent) | height (opposite) | $\tan$ |
| slant length (hypotenuse) | height (opposite) | $\sin$ |
| slant length (hypotenuse) | ground distance (adjacent) | $\cos$ |

> [!example] Altitude of a plane
> A plane is above a point 10 km along the ground from you, at a $35°$ angle of elevation. Height is opposite, ground is adjacent: $h = 10\tan 35° \approx 7.00$ km.

> [!example] River width
> Two trees 50 ft apart on your bank; the far tree is opposite the second one. The angle at the first tree is $49°$: $w = 50\tan 49° \approx 57.5$ ft.

> [!example] A ratio instead of an angle
> A building is 90 yd away and $\tan\theta = \frac{3}{5}$. Then $\frac{h}{90} = \frac{3}{5}$, so $h = 54$ yd.

### Practice

**1.** A 20 ft ladder makes a $70°$ angle with the ground. How high up the wall does it reach?

> [!check]- Answer
> $20\sin 70° \approx 18.79$ ft.

**2.** A ramp rises 3 ft over 12 ft. Its angle?

> [!check]- Answer
> $\tan^{-1}(0.25) \approx 14.0°$

---

## 7. The Fundamental Identities

An **identity** is an equation that's true for every input where both sides are defined. You'll use them to rewrite expressions into something simpler.

| Reciprocal | Quotient | Pythagorean |
|---|---|---|
| $\csc\theta = \frac{1}{\sin\theta}$ | $\tan\theta = \frac{\sin\theta}{\cos\theta}$ | $\sin^2\theta + \cos^2\theta = 1$ |
| $\sec\theta = \frac{1}{\cos\theta}$ | $\cot\theta = \frac{\cos\theta}{\sin\theta}$ | $1 + \tan^2\theta = \sec^2\theta$ |
| $\cot\theta = \frac{1}{\tan\theta}$ | | $1 + \cot^2\theta = \csc^2\theta$ |

> [!abstract] Simplifying strategy
> 1. Rewrite everything in terms of $\sin$ and $\cos$.
> 2. Use algebra: common denominators, factoring, canceling.
> 3. Look for $\sin^2 + \cos^2$ (or its rearrangements) and replace it.
> 4. Convert back to a single function if you can ($\frac{1}{\cos x} = \sec x$, and so on).

**Example:** $\cos x \csc x = \cos x \cdot \frac{1}{\sin x} = \frac{\cos x}{\sin x} = \cot x$.

**Example:** $\frac{\sec x}{\csc x} = \frac{1}{\cos x} \cdot \frac{\sin x}{1} = \tan x$.

### Practice

**1.** Simplify $\sin x \cot x$.

> [!check]- Answer
> $\sin x \cdot \frac{\cos x}{\sin x} = \cos x$.

**2.** Simplify $\frac{\tan x}{\sec x}$.

> [!check]- Answer
> $\frac{\sin x}{\cos x} \cdot \cos x = \sin x$.

**3.** Simplify $\sec x \cot x$.

> [!check]- Answer
> $\frac{1}{\cos x} \cdot \frac{\cos x}{\sin x} = \frac{1}{\sin x} = \csc x$.

**4.** Simplify $\csc^2 x \tan^2 x$.

> [!check]- Answer
> $\frac{1}{\sin^2 x} \cdot \frac{\sin^2 x}{\cos^2 x} = \frac{1}{\cos^2 x} = \sec^2 x$.

---

## 8. The Pythagorean Identities

On the unit circle $x^2 + y^2 = 1$, and $x = \cos\theta$, $y = \sin\theta$:

$$\sin^2\theta + \cos^2\theta = 1$$

Divide the whole thing by $\cos^2\theta$: $\tan^2\theta + 1 = \sec^2\theta$.
Divide it by $\sin^2\theta$: $1 + \cot^2\theta = \csc^2\theta$.

**Rearranged forms** you'll spot inside expressions:

| Expression | Replace with |
|---|---|
| $1 - \sin^2\theta$ | $\cos^2\theta$ |
| $1 - \cos^2\theta$ | $\sin^2\theta$ |
| $\sec^2\theta - 1$ | $\tan^2\theta$ |
| $\csc^2\theta - 1$ | $\cot^2\theta$ |

**Example:** $\frac{1 - \cos^2 x}{\sin x} = \frac{\sin^2 x}{\sin x} = \sin x$.

**Example (difference of squares):** $1 - \frac{\sin^2 x}{1 + \cos x} = 1 - \frac{(1 - \cos x)(1 + \cos x)}{1 + \cos x} = 1 - (1 - \cos x) = \cos x$.

### Finding one function from another

Given one value and the quadrant, use a Pythagorean identity, then choose the sign from the quadrant.

**Example:** $\cos\theta = -\frac{8}{17}$, $\theta$ in QIII. $\sin^2\theta = 1 - \frac{64}{289} = \frac{225}{289}$, so $\sin\theta = \pm\frac{15}{17}$. In QIII sine is negative: $\sin\theta = -\frac{15}{17}$.

### Practice

**1.** Simplify $\cos^2 x + \cos^2 x \tan^2 x$.

> [!check]- Answer
> $\cos^2 x(1 + \tan^2 x) = \cos^2 x \sec^2 x = 1$.

**2.** Simplify $\frac{\sec^2 x - 1}{\sec^2 x}$.

> [!check]- Answer
> $\frac{\tan^2 x}{\sec^2 x} = \frac{\sin^2 x}{\cos^2 x} \cdot \cos^2 x = \sin^2 x$.

**3.** $\tan\theta = \frac{3}{4}$ and $\theta$ is in QIII. Find $\sec\theta$.

> [!check]- Answer
> $\sec^2\theta = 1 + \frac{9}{16} = \frac{25}{16}$. Secant (like cosine) is negative in QIII: $-\frac{5}{4}$.

---

## 9. Even-Odd Identities

Reflecting an angle across the $x$-axis turns $\theta$ into $-\theta$: $x$ stays the same and $y$ flips sign.

| Even (sign disappears) | Odd (sign comes out front) |
|---|---|
| $\cos(-\theta) = \cos\theta$ | $\sin(-\theta) = -\sin\theta$ |
| $\sec(-\theta) = \sec\theta$ | $\csc(-\theta) = -\csc\theta$ |
| | $\tan(-\theta) = -\tan\theta$ |
| | $\cot(-\theta) = -\cot\theta$ |

Only **cosine and secant** are even - they're the two that only use $x$. Everything that uses $y$ is odd.

**Example:** $\sin(-x)\cot(-x) = (-\sin x)(-\cot x) = \sin x \cdot \frac{\cos x}{\sin x} = \cos x$.

### Practice

**1.** $\sin\left(-\frac{\pi}{4}\right)$?

> [!check]- Answer
> Odd: $-\sin\frac{\pi}{4} = -\frac{\sqrt{2}}{2}$.

**2.** $\sec\left(-\frac{\pi}{3}\right)$?

> [!check]- Answer
> Even: $\sec\frac{\pi}{3} = 2$.

**3.** Simplify $\cos(-x)\tan(-x)$.

> [!check]- Answer
> $\cos x \cdot (-\tan x) = -\cos x \cdot \frac{\sin x}{\cos x} = -\sin x$.

**4.** Simplify $(1 - \sin(-x))(1 + \sin(-x))$.

> [!check]- Answer
> $(1 + \sin x)(1 - \sin x) = 1 - \sin^2 x = \cos^2 x$.

---

## 10. Solving Trig Equations Over One Turn

A trig equation asks the reverse question: *which angles* give this value? Because the functions repeat, there are infinitely many answers, so most problems ask only for those in $[0, 2\pi)$ - one turn, including $0$ but not $2\pi$.

> [!abstract] Solving on $[0, 2\pi)$
> 1. Isolate the trig function with algebra.
> 2. Find the reference angle $r$ for the absolute value.
> 3. Use the sign to pick the quadrants (All Students Take Calculus).
> 4. Build each angle from $r$: $r$, $\pi - r$, $\pi + r$, $2\pi - r$.

**Example:** $2\sin x + \sqrt{3} = 0$. So $\sin x = -\frac{\sqrt{3}}{2}$. Reference angle $\frac{\pi}{3}$. Sine is negative in QIII and QIV: $\pi + \frac{\pi}{3} = \frac{4\pi}{3}$ and $2\pi - \frac{\pi}{3} = \frac{5\pi}{3}$.

Values of $0$ and $\pm 1$ happen on the axes and usually give just one or two angles: $\cos x = -1$ only at $\pi$.

### When the angle is multiplied: $\sin(nx)$

If the argument is $nx$, then as $x$ goes once around, $nx$ goes around $n$ times - so expect $n$ times as many solutions.

> [!abstract] Solving $f(nx) = k$ on $[0, 2\pi)$
> 1. Solve for the whole argument $nx$ on one turn.
> 2. Add $2\pi$ to each of those, $n - 1$ more times.
> 3. Divide every one of them by $n$.

**Example:** $\cos(2x) = \frac{1}{2}$. One turn: $2x = \frac{\pi}{3}, \frac{5\pi}{3}$. Add $2\pi$: $\frac{7\pi}{3}, \frac{11\pi}{3}$. Divide by 2: $x = \frac{\pi}{6}, \frac{5\pi}{6}, \frac{7\pi}{6}, \frac{11\pi}{6}$.

### Practice

**1.** Solve $2\cos x - 1 = 0$ on $[0, 2\pi)$.

> [!check]- Answer
> $\cos x = \frac{1}{2}$. QI and QIV: $\frac{\pi}{3}, \frac{5\pi}{3}$.

**2.** Solve $\tan x + 1 = 0$ on $[0, 2\pi)$.

> [!check]- Answer
> $\tan x = -1$, reference $\frac{\pi}{4}$, negative in QII and QIV: $\frac{3\pi}{4}, \frac{7\pi}{4}$.

**3.** Solve $\sin(2x) = \frac{\sqrt{2}}{2}$ on $[0, 2\pi)$.

> [!check]- Answer
> $2x = \frac{\pi}{4}, \frac{3\pi}{4}, \frac{9\pi}{4}, \frac{11\pi}{4}$, so $x = \frac{\pi}{8}, \frac{3\pi}{8}, \frac{9\pi}{8}, \frac{11\pi}{8}$.

**4.** Solve $\sin(3x) = -1$ on $[0, 2\pi)$.

> [!check]- Answer
> $3x = \frac{3\pi}{2}, \frac{7\pi}{2}, \frac{11\pi}{2}$, so $x = \frac{\pi}{2}, \frac{7\pi}{6}, \frac{11\pi}{6}$.

---

## 11. General Solutions

To describe **every** solution, add a whole number of full turns to each one-turn answer: $+ 2\pi k$, where $k$ is any integer ($k = \dots, -2, -1, 0, 1, 2, \dots$).

**Example:** $\sin x = \frac{1}{2}$ has $x = \frac{\pi}{6} + 2\pi k$ or $x = \frac{5\pi}{6} + 2\pi k$.

With $nx$, add $2\pi k$ **before** dividing, so the period gets divided too:

**Example:** $\cos(3x) = -\frac{\sqrt{2}}{2}$. One turn: $3x = \frac{3\pi}{4}, \frac{5\pi}{4}$. Generalize: $3x = \frac{3\pi}{4} + 2\pi k$ or $\frac{5\pi}{4} + 2\pi k$. Divide by 3: $x = \frac{\pi}{4} + \frac{2\pi}{3}k$ or $x = \frac{5\pi}{12} + \frac{2\pi}{3}k$.

> [!warning] Common slip
> Dividing the angle but not the $2\pi k$. In the example above, $x = \frac{\pi}{4} + 2\pi k$ misses two-thirds of the solutions.

### Practice

**1.** All solutions of $\cos x = -\frac{1}{2}$.

> [!check]- Answer
> $x = \frac{2\pi}{3} + 2\pi k$ or $x = \frac{4\pi}{3} + 2\pi k$.

**2.** All solutions of $\sin(2x) = 0$.

> [!check]- Answer
> $2x = 0 + 2\pi k$ or $\pi + 2\pi k$, so $x = \pi k$ or $x = \frac{\pi}{2} + \pi k$. (Together that's $x = \frac{\pi}{2}k$.)

**3.** All solutions of $\sin(4x) = \frac{\sqrt{3}}{2}$.

> [!check]- Answer
> $4x = \frac{\pi}{3} + 2\pi k$ or $\frac{2\pi}{3} + 2\pi k$, so $x = \frac{\pi}{12} + \frac{\pi}{2}k$ or $x = \frac{\pi}{6} + \frac{\pi}{2}k$.

---

## 12. Solving by Factoring

When the trig function is squared or cubed, treat it like a variable. Let $u = \sin x$ (or $\cos x$) and solve the polynomial.

> [!abstract] u-substitution
> 1. Let $u$ be the trig function and rewrite the equation.
> 2. Get $0$ on one side; factor (watch for a GCF).
> 3. Solve each factor for $u$.
> 4. Put the trig function back and solve each equation.
> 5. Throw out values outside $[-1, 1]$ - sine and cosine can't reach them.

**Example:** $2\cos^2 x + \cos x - 1 = 0$. With $u = \cos x$: $(2u - 1)(u + 1) = 0$, so $\cos x = \frac{1}{2}$ or $\cos x = -1$. Solutions: $\frac{\pi}{3}, \pi, \frac{5\pi}{3}$.

**Example:** $\sin^2 x - 2\sin x - 3 = 0$. $(u - 3)(u + 1) = 0$. $\sin x = 3$ is impossible; $\sin x = -1$ gives $\frac{3\pi}{2}$.

**Example (GCF):** $\cos^2 x = \cos x$. Don't divide by $\cos x$ - you'd lose solutions. $\cos x(\cos x - 1) = 0$: $\cos x = 0$ gives $\frac{\pi}{2}, \frac{3\pi}{2}$; $\cos x = 1$ gives $0$.

### Practice

**1.** Solve $2\sin^2 x - \sin x - 1 = 0$ on $[0, 2\pi)$.

> [!check]- Answer
> $(2u + 1)(u - 1) = 0$. $\sin x = 1$: $\frac{\pi}{2}$. $\sin x = -\frac{1}{2}$: $\frac{7\pi}{6}, \frac{11\pi}{6}$.

**2.** Solve $4\sin^2 x - 1 = 0$ on $[0, 2\pi)$.

> [!check]- Answer
> $\sin x = \pm\frac{1}{2}$: $\frac{\pi}{6}, \frac{5\pi}{6}, \frac{7\pi}{6}, \frac{11\pi}{6}$.

**3.** Solve $\sin^3 x = \sin x$ on $[0, 2\pi)$, then give the general solution.

> [!check]- Answer
> $\sin x(\sin x - 1)(\sin x + 1) = 0$: $\sin x = 0, 1, -1$ gives $0, \frac{\pi}{2}, \pi, \frac{3\pi}{2}$. General: $x = \frac{\pi}{2}k$.

---

## 13. Inverse Trig Functions

Sine, cosine, and tangent repeat, so they fail the horizontal line test and have no inverse as-is. Restrict each to a piece that hits every output exactly once; the inverse function undoes that piece.

| Function | Domain (inputs) | Range (outputs) | Range on the circle |
|---|---|---|---|
| $\sin^{-1} x$ (arcsin) | $[-1, 1]$ | $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ | right half (QIV and QI) |
| $\cos^{-1} x$ (arccos) | $[-1, 1]$ | $[0, \pi]$ | top half (QI and QII) |
| $\tan^{-1} x$ (arctan) | $(-\infty, \infty)$ | $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ | right half, ends excluded |

An inverse trig function takes a **number** in and gives an **angle** out.

> [!warning] Notation
> $\sin^{-1} x$ means arcsin, **not** $\frac{1}{\sin x}$. That's $\csc x$.

### The graphs

Each inverse graph is its original (on the restricted piece) reflected across $y = x$:
- $y = \sin^{-1} x$ rises from $\left(-1, -\frac{\pi}{2}\right)$ through the origin to $\left(1, \frac{\pi}{2}\right)$.
- $y = \cos^{-1} x$ falls from $(-1, \pi)$ through $\left(0, \frac{\pi}{2}\right)$ to $(1, 0)$ - the only one that decreases.
- $y = \tan^{-1} x$ rises through the origin forever, leveling off toward horizontal asymptotes $y = \pm\frac{\pi}{2}$.

### Practice

**1.** Range of $\cos^{-1} x$?

> [!check]- Answer
> $[0, \pi]$

**2.** Can $\sin^{-1} x$ ever equal $\frac{2\pi}{3}$?

> [!check]- Answer
> No - its outputs stop at $\frac{\pi}{2}$.

**3.** Which inverse graph passes through $(1, 0)$?

> [!check]- Answer
> $\cos^{-1}$, because $\cos 0 = 1$.

---

## 14. Evaluating Inverse Trig Functions

Ask: *which angle in the range has this value?*

**Examples:**
- $\sin^{-1}\left(-\frac{1}{2}\right) = -\frac{\pi}{6}$ (in $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$; not $\frac{7\pi}{6}$ or $\frac{11\pi}{6}$).
- $\cos^{-1}\left(-\frac{\sqrt{2}}{2}\right) = \frac{3\pi}{4}$ (negative cosine on the top half means QII).
- $\tan^{-1}(-1) = -\frac{\pi}{4}$.

For other values, use a calculator **in radian mode**: $\cos^{-1}(0.3) \approx 1.2661$. Check that the answer lands in the right range.

### Practice

**1.** $\cos^{-1}\left(-\frac{1}{2}\right)$?

> [!check]- Answer
> $\frac{2\pi}{3}$

**2.** $\sin^{-1}\left(\frac{\sqrt{2}}{2}\right)$?

> [!check]- Answer
> $\frac{\pi}{4}$

**3.** $\tan^{-1}\left(\sqrt{3}\right)$?

> [!check]- Answer
> $\frac{\pi}{3}$

**4.** $\sin^{-1}(0.75)$ to four decimal places?

> [!check]- Answer
> $0.8481$

---

## 15. Solving Equations with Inverse Trig

When the value isn't one of the special ones, use the inverse function on a calculator to get one angle, then use symmetry to find the other one in $[0, 2\pi)$.

| Function | Second solution |
|---|---|
| $\sin x = k$ | $\pi - (\text{first})$ |
| $\cos x = k$ | $2\pi - (\text{first})$ |
| $\tan x = k$ | $(\text{first}) + \pi$ |

If the calculator gives a negative angle, add $2\pi$ to bring it into $[0, 2\pi)$.

**Example:** $4\tan x - 9 = 0$. $\tan x = 2.25$, so $x \approx 1.1526$ and $1.1526 + \pi \approx 4.2942$.

**Example:** $3\sin x + 2 = 0$. $\sin x = -\frac{2}{3}$; calculator: $-0.7297$. Second: $\pi - (-0.7297) = 3.8713$. First, brought into range: $-0.7297 + 2\pi = 5.5535$. Solutions: $3.8713, 5.5535$.

### Practice

**1.** Solve $5\cos x - 2 = 0$ on $[0, 2\pi)$ to four decimals.

> [!check]- Answer
> $\cos^{-1}(0.4) \approx 1.1593$; $2\pi - 1.1593 \approx 5.1239$.

**2.** Solve $9\sin^2 x = 4$ on $[0, 2\pi)$ to four decimals.

> [!check]- Answer
> $\sin x = \pm\frac{2}{3}$. $\sin^{-1}\frac{2}{3} \approx 0.7297$, so $0.7297, 2.4119, 3.8713, 5.5535$.

**3.** Solve $\tan^2 x - 2\tan x - 8 = 0$ on $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$.

> [!check]- Answer
> $(\tan x - 4)(\tan x + 2) = 0$: $\tan^{-1} 4 \approx 1.3258$ and $\tan^{-1}(-2) \approx -1.1071$.

---

## 16. Memory Sheet

Everything to memorize, in one place. Cover the answers and fill in the blanks.

**Quadrant I points**

| Angle | $0$ | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ |
|---|---|---|---|---|---|
| $\cos$ ($x$) | | | | | |
| $\sin$ ($y$) | | | | | |

> [!check]- Filled in
> | Angle | $0$ | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ |
> |---|---|---|---|---|---|
> | $\cos$ ($x$) | $1$ | $\frac{\sqrt{3}}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac{1}{2}$ | $0$ |
> | $\sin$ ($y$) | $0$ | $\frac{1}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac{\sqrt{3}}{2}$ | $1$ |

**Reference angle rules and building angles**

| Quadrant | Reference angle of $\theta$ | Angle with reference $r$ | Positive functions |
|---|---|---|---|
| I | | | |
| II | | | |
| III | | | |
| IV | | | |

> [!check]- Filled in
> | Quadrant | Reference angle of $\theta$ | Angle with reference $r$ | Positive functions |
> |---|---|---|---|
> | I | $\theta$ | $r$ | All |
> | II | $\pi - \theta$ | $\pi - r$ | sin, csc |
> | III | $\theta - \pi$ | $\pi + r$ | tan, cot |
> | IV | $2\pi - \theta$ | $2\pi - r$ | cos, sec |

**The six functions**

| Function | Recipe | Reciprocal of | Right triangle | Even or odd |
|---|---|---|---|---|
| $\sin$ | | | | |
| $\cos$ | | | | |
| $\tan$ | | | | |
| $\csc$ | | | | |
| $\sec$ | | | | |
| $\cot$ | | | | |

> [!check]- Filled in
> | Function | Recipe | Reciprocal of | Right triangle | Even or odd |
> |---|---|---|---|---|
> | $\sin$ | $y$ | $\csc$ | $\frac{\text{opp}}{\text{hyp}}$ | odd |
> | $\cos$ | $x$ | $\sec$ | $\frac{\text{adj}}{\text{hyp}}$ | even |
> | $\tan$ | $\frac{y}{x}$ | $\cot$ | $\frac{\text{opp}}{\text{adj}}$ | odd |
> | $\csc$ | $\frac{1}{y}$ | $\sin$ | $\frac{\text{hyp}}{\text{opp}}$ | odd |
> | $\sec$ | $\frac{1}{x}$ | $\cos$ | $\frac{\text{hyp}}{\text{adj}}$ | even |
> | $\cot$ | $\frac{x}{y}$ | $\tan$ | $\frac{\text{adj}}{\text{opp}}$ | odd |

**Pythagorean identities:** $\sin^2\theta + \cos^2\theta = \underline{\quad}$, $\;1 + \tan^2\theta = \underline{\quad}$, $\;1 + \cot^2\theta = \underline{\quad}$

> [!check]- Filled in
> $1$, $\sec^2\theta$, $\csc^2\theta$

**Inverse functions**

| | Domain | Range |
|---|---|---|
| $\sin^{-1}$ | | |
| $\cos^{-1}$ | | |
| $\tan^{-1}$ | | |

> [!check]- Filled in
> | | Domain | Range |
> |---|---|---|
> | $\sin^{-1}$ | $[-1, 1]$ | $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ |
> | $\cos^{-1}$ | $[-1, 1]$ | $[0, \pi]$ |
> | $\tan^{-1}$ | $(-\infty, \infty)$ | $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ |

---

## Module Review Quiz

**1.** What point does $\frac{11\pi}{6}$ land on?

> [!check]- Answer
> $\left(\frac{\sqrt{3}}{2}, -\frac{1}{2}\right)$

**2.** Reference angle of $\frac{23\pi}{6}$?

> [!check]- Answer
> $\frac{23\pi}{6} - 2\pi = \frac{11\pi}{6}$ (QIV): $2\pi - \frac{11\pi}{6} = \frac{\pi}{6}$.

**3.** $\csc\left(\frac{5\pi}{4}\right)$?

> [!check]- Answer
> $y = -\frac{\sqrt{2}}{2}$, so $\frac{1}{y} = -\sqrt{2}$.

**4.** $\tan\left(\frac{\pi}{2}\right)$?

> [!check]- Answer
> Undefined ($x = 0$).

**5.** In a right triangle, opposite $= 7$ and hypotenuse $= 25$. Find $\cot\theta$.

> [!check]- Answer
> Adjacent $= 24$; $\cot\theta = \frac{24}{7}$.

**6.** Simplify $\frac{\csc x}{\sec x}$.

> [!check]- Answer
> $\frac{1}{\sin x} \cdot \cos x = \cot x$.

**7.** $\sin\theta = -\frac{12}{13}$ and $\theta$ is in QIV. Find $\cos\theta$.

> [!check]- Answer
> $\cos^2\theta = \frac{25}{169}$; positive in QIV: $\frac{5}{13}$.

**8.** Simplify $\tan(-x)\cos(-x)$.

> [!check]- Answer
> $-\tan x \cos x = -\sin x$.

**9.** Solve $2\sin x + 1 = 0$ on $[0, 2\pi)$.

> [!check]- Answer
> $\frac{7\pi}{6}, \frac{11\pi}{6}$

**10.** Solve $\cos(2x) = -1$ on $[0, 2\pi)$.

> [!check]- Answer
> $2x = \pi, 3\pi$, so $x = \frac{\pi}{2}, \frac{3\pi}{2}$.

**11.** General solution of $\cos(4x) = \frac{\sqrt{3}}{2}$.

> [!check]- Answer
> $x = \frac{\pi}{24} + \frac{\pi}{2}k$ or $x = \frac{11\pi}{24} + \frac{\pi}{2}k$.

**12.** Solve $2\cos^2 x - 3\cos x + 1 = 0$ on $[0, 2\pi)$.

> [!check]- Answer
> $(2u - 1)(u - 1) = 0$: $0, \frac{\pi}{3}, \frac{5\pi}{3}$.

**13.** $\sin^{-1}\left(-\frac{\sqrt{3}}{2}\right)$?

> [!check]- Answer
> $-\frac{\pi}{3}$

**14.** Solve $7\cos x + 3 = 0$ on $[0, 2\pi)$ to four decimals.

> [!check]- Answer
> $\cos^{-1}\left(-\frac{3}{7}\right) \approx 2.0137$; $2\pi - 2.0137 \approx 4.2695$.

