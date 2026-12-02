---
title: Solving Oblique Triangles
section: 4 - Trigonometry - Functions, Graphs, and Applications
module: 14
status: draft
topics: [triangle-cases, law-of-sines, law-of-sines-applications, ambiguous-case, law-of-cosines, law-of-cosines-applications]
---

# Module 14: Solving Oblique Triangles

**By the end of this module you can:** tell which of the five triangle cases you're in, solve any triangle with the Law of Sines or the Law of Cosines, handle the ambiguous SSA case (zero, one, or two triangles), and turn word problems about distances and angles into triangles you can solve.

> [!info] Nothing new, just new combinations
> This module only uses tools you already have: sines and cosines in degree mode, inverse trig functions, and the fact that a triangle's angles add to $180°$. The two laws are just ways of connecting sides to angles when there's no right angle.

**Labeling rule** (used everywhere below): angles are capital letters $A$, $B$, $C$; the side **across from** each angle gets the matching lowercase letter $a$, $b$, $c$.

---

## 1. Oblique Triangles and the Five Cases

An **oblique triangle** has no right angle, so SOH CAH TOA doesn't apply directly. To **solve** a triangle means to find all three sides and all three angles. You need three pieces to start (at least one of them a side), and *which* three decides the method.

| Case | You know | Start with |
|---|---|---|
| AAS | two angles and a side **not** between them | Law of Sines |
| ASA | two angles and the side **between** them | third angle, then Law of Sines |
| SSA | two sides and an angle **not** between them | Law of Sines - the ambiguous case |
| SAS | two sides and the angle **between** them | Law of Cosines |
| SSS | all three sides | Law of Cosines |

> [!tip] The quick test
> Do you know an angle **and** the side across from it (a matching pair)? Then the Law of Sines works. ASA gets a matching pair as soon as you find the third angle. SAS and SSS have no matching pair, so they need the Law of Cosines first.

(AAA isn't on the list: three angles fix the shape but not the size.)

### Practice

**1.** $A = 40°$, $B = 75°$, $c = 12$. Which case?

> [!check]- Answer
> ASA - side $c$ is between vertices $A$ and $B$.

**2.** $a = 9$, $b = 14$, $C = 62°$. Which case and which law?

> [!check]- Answer
> SAS (angle $C$ is between sides $a$ and $b$): Law of Cosines.

**3.** $b = 10$, $c = 7$, $C = 30°$. Which case?

> [!check]- Answer
> SSA - angle $C$ is across from side $c$, not between the two sides.

---

## 2. The Law of Sines (AAS and ASA)

$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$$

Each side divided by the sine of its opposite angle gives the same number. (Flip every fraction and it's still true, which is handier when you're solving for an angle.)

**Why it's true:** drop a height $h$ from $C$ to side $c$. In the two right triangles, $\sin A = \frac{h}{b}$ and $\sin B = \frac{h}{a}$. So $h = b \sin A = a \sin B$, which rearranges to $\frac{a}{\sin A} = \frac{b}{\sin B}$.

> [!abstract] Solving AAS or ASA
> 1. Sketch and label.
> 2. Third angle: $180°$ minus the other two.
> 3. Use the known side's ratio with each unknown side, **unknown on top**: $b = \frac{a \sin B}{\sin A}$.
> 4. Use given values when you can (not ones you rounded), and round final answers to the nearest tenth.

**Example (AAS):** $A = 42°$, $C = 63°$, $a = 15$. Then $B = 75°$.
$c = \frac{15 \sin 63°}{\sin 42°} \approx 20.0$ and $b = \frac{15 \sin 75°}{\sin 42°} \approx 21.7$.

**Example (ASA):** $A = 35°$, $B = 80°$, $c = 20$ (between them). $C = 65°$, so $a = \frac{20 \sin 35°}{\sin 65°} \approx 12.7$ and $b = \frac{20 \sin 80°}{\sin 65°} \approx 21.7$.

> [!tip] Sanity check
> The longest side is across from the largest angle, and the shortest side across from the smallest. If not, something's swapped.

### Practice

**1.** $B = 28°$, $C = 117°$, $b = 18$. Find $A$, $a$, and $c$.

> [!check]- Answer
> $A = 35°$; $a = \frac{18 \sin 35°}{\sin 28°} \approx 22.0$; $c = \frac{18 \sin 117°}{\sin 28°} \approx 34.2$.

**2.** $A = 50°$, $C = 50°$, $b = 9$. Find $a$.

> [!check]- Answer
> $B = 80°$; $a = \frac{9 \sin 50°}{\sin 80°} \approx 7.0$ (and $c = a$, since the triangle is isosceles).

---

## 3. Law of Sines Applications

Draw the picture first - the math is easy once you see which side sits across from which angle.

**Example (surveyors):** two surveyors 150 m apart sight the same tree across a river at $52°$ and $71°$ from the baseline. The angle at the tree is $57°$, across from the 150 m baseline. The distance from the surveyor at $52°$ to the tree is the side **across from the other surveyor's $71°$**:
$$d = \frac{150 \sin 71°}{\sin 57°} \approx 169.1 \text{ m}$$

> [!warning] Whose side is whose?
> The side across from your own angle doesn't touch you. Your distance to the far point is across from the *other* person's angle.

**Example (tower with two sightings):** the angle of elevation to a tower top is $70°$ from point $P$ and $40°$ from point $Q$, 50 ft farther away. In triangle $PQ$-top: the angle at $P$ is the supplement, $110°$; the angle at the top is $180° - 110° - 40° = 30°$. The line from $P$ to the top is across from $40°$:
$$\frac{50 \sin 40°}{\sin 30°} \approx 64.3 \text{ ft}$$

### Practice

**1.** Lookouts 4 mi apart see a ship at $55°$ (from P) and $65°$ (from Q) off the coastline. Distance from P to the ship?

> [!check]- Answer
> Angle at the ship $60°$. Across from Q's $65°$: $\frac{4 \sin 65°}{\sin 60°} \approx 4.2$ mi.

**2.** From 80 m away, the angle at a surveyor between two trees is $25°$, and the angle at the near tree is $40°$. How far apart are the trees?

> [!check]- Answer
> Far tree's angle: $115°$, across from the 80 m side. $\frac{80 \sin 25°}{\sin 115°} \approx 37.3$ m.

---

## 4. The Ambiguous Case (SSA)

Given $A$, $a$, and $b$, side $a$ has to swing from $C$ to reach the base. It might be too short, just reach, or reach in two places.

Let $h = b \sin A$ (the height from $C$).

| When $A$ is acute | Triangles |
|---|---|
| $a < h$ | **0** (too short to reach) |
| $a = h$ | **1** (a right triangle) |
| $h < a < b$ | **2** (swings to two spots) |
| $a \geq b$ | **1** |

If $A$ is obtuse: one triangle when $a > b$, none when $a \leq b$.

> [!abstract] Solving SSA with the Law of Sines
> 1. $\sin B = \frac{b \sin A}{a}$.
> 2. If $\sin B > 1$: **no triangle**.
> 3. Otherwise $B_1 = \sin^{-1}(\ldots)$, and its supplement $B_2 = 180° - B_1$ has the same sine.
> 4. Keep $B_2$ only if $A + B_2 < 180°$.
> 5. Finish each triangle: $C = 180° - A - B$, then $c$ by the Law of Sines.

**Example:** $A = 35°$, $a = 8$, $b = 12$. $\sin B = \frac{12 \sin 35°}{8} \approx 0.8604$, so $B_1 \approx 59.4°$ and $B_2 \approx 120.6°$. Both fit ($35° + 120.6° < 180°$).
- Triangle 1: $C_1 \approx 85.6°$, $c_1 = \frac{8 \sin 85.6°}{\sin 35°} \approx 13.9$
- Triangle 2: $C_2 \approx 24.4°$, $c_2 \approx 5.8$

**Example:** $A = 50°$, $a = 7$, $b = 10$. $\sin B = \frac{10 \sin 50°}{7} \approx 1.094 > 1$: no triangle.

### Practice

**1.** How many triangles: $A = 25°$, $a = 6$, $b = 10$?

> [!check]- Answer
> $h = 10 \sin 25° \approx 4.23$; $h < 6 < 10$: two.

**2.** How many: $A = 110°$, $a = 9$, $b = 12$?

> [!check]- Answer
> $A$ is obtuse and $a < b$: none.

**3.** Solve for $B$: $A = 40°$, $a = 15$, $b = 11$.

> [!check]- Answer
> $\sin B \approx 0.4714$, $B \approx 28.1°$. The supplement $151.9°$ plus $40°$ is over $180°$, so one triangle: $B \approx 28.1°$.

---

## 5. The Law of Cosines (SAS and SSS)

$$a^2 = b^2 + c^2 - 2bc \cos A$$
$$b^2 = a^2 + c^2 - 2ac \cos B$$
$$c^2 = a^2 + b^2 - 2ab \cos C$$

It's the Pythagorean theorem with a correction term: when $C = 90°$, $\cos C = 0$ and you get $c^2 = a^2 + b^2$ back.

Solved for the angle:
$$\cos A = \frac{b^2 + c^2 - a^2}{2bc}$$
(and the same pattern for $B$ and $C$).

> [!abstract] SAS
> 1. Use the version with the **known angle** to find the side across from it.
> 2. Then find a second angle - the Law of Cosines (angle form) is safest; the Law of Sines works for the **smaller** of the remaining angles.
> 3. Third angle by subtraction.

**Example:** $b = 8$, $c = 11$, $A = 115°$. $a^2 = 64 + 121 - 176 \cos 115° \approx 259.4$, so $a \approx 16.1$. Because $\cos 115° < 0$, the minus sign turns into a plus - the side across from an obtuse angle comes out long.

> [!abstract] SSS
> 1. Find the **largest** angle first (across from the longest side) with $\cos^{-1}$.
> 2. The other two are then acute, so the Law of Sines or Law of Cosines both work.
> 3. Third angle by subtraction.

**Example:** $a = 7$, $b = 9$, $c = 13$. Largest angle $C$: $\cos C = \frac{49 + 81 - 169}{126} \approx -0.3095$, so $C \approx 108.0°$. Then $\cos A = \frac{81 + 169 - 49}{234} \approx 0.8590$, $A \approx 30.8°$, and $B \approx 41.2°$.

> [!warning] Why largest first
> $\sin^{-1}$ never returns an obtuse angle. If you use the Law of Sines on an obtuse angle you'll get its supplement instead. $\cos^{-1}$ handles obtuse angles correctly (negative cosine means obtuse).

### Practice

**1.** $a = 12$, $c = 20$, $B = 48°$. Find $b$.

> [!check]- Answer
> $b^2 = 144 + 400 - 480 \cos 48° \approx 222.8$; $b \approx 14.9$.

**2.** $a = 10$, $b = 6$, $c = 7$. Find $A$.

> [!check]- Answer
> $\cos A = \frac{36 + 49 - 100}{84} \approx -0.1786$; $A \approx 100.3°$.

**3.** $a = 5$, $b = 5$, $C = 70°$. Find $c$ and the other angles.

> [!check]- Answer
> $c^2 = 50 - 50 \cos 70° \approx 32.9$, $c \approx 5.7$. Isosceles, so $A = B = \frac{180° - 70°}{2} = 55°$ exactly.

---

## 6. Law of Cosines Applications

Look for two known distances that meet at a known angle (SAS), or three known distances (SSS).

**Example (diverging roads):** two roads split at $72°$. One car goes 40 mph, the other 55 mph. After 30 minutes they've gone 20 mi and 27.5 mi:
$$d^2 = 20^2 + 27.5^2 - 2(20)(27.5)\cos 72° \approx 816.4, \quad d \approx 28.6 \text{ mi}$$

**Example (ships on bearings):** bearings are measured clockwise from north, so ships on bearings $35°$ and $120°$ are $85°$ apart. Use that as the included angle.

**Example (field):** a triangular plot has sides 30 m, 40 m, 55 m. The angle between the 30 m and 40 m sides is across from the 55 m side:
$$\cos \alpha = \frac{30^2 + 40^2 - 55^2}{2(30)(40)} = -0.21875, \quad \alpha \approx 102.6°$$

### Practice

**1.** Ships leave port at 15 and 20 knots on bearings $40°$ and $130°$. How far apart after 2 hours?

> [!check]- Answer
> 30 and 40 nmi with a $90°$ angle between them: $\sqrt{900 + 1600} = 50$ nmi (the Law of Cosines reduces to Pythagoras).

**2.** A tunnel will run from P to Q. From point R, P is 1.5 km away, Q is 2.1 km away, and angle PRQ is $68°$. Tunnel length?

> [!check]- Answer
> $\sqrt{2.25 + 4.41 - 6.3 \cos 68°} \approx 2.1$ km.

---

## 7. Memory Sheet

| Case | You know | Use |
|---|---|---|
| AAS | | |
| ASA | | |
| SSA | | |
| SAS | | |
| SSS | | |

> [!check]- Filled in
> | Case | You know | Use |
> |---|---|---|
> | AAS | two angles, side not between | Law of Sines |
> | ASA | two angles, side between | third angle, then Law of Sines |
> | SSA | two sides, angle not between | Law of Sines (0, 1, or 2 triangles) |
> | SAS | two sides, angle between | Law of Cosines |
> | SSS | three sides | Law of Cosines (largest angle first) |

**Law of Sines:** $\underline{\qquad}$ **Law of Cosines:** $\underline{\qquad}$ **SSA test** ($A$ acute, $h = b \sin A$): 0 if $\underline{\quad}$, 2 if $\underline{\quad}$, 1 if $\underline{\quad}$

> [!check]- Filled in
> $\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$; $c^2 = a^2 + b^2 - 2ab\cos C$; $a < h$; $h < a < b$; $a \geq b$ (or $a = h$)

---

## Module Review Quiz

**1.** $a = 6$, $b = 11$, $c = 9$. Which case, and which law first?

> [!check]- Answer
> SSS; Law of Cosines.

**2.** $A = 58°$, $B = 47°$, $a = 20$. Find $b$.

> [!check]- Answer
> $b = \frac{20 \sin 47°}{\sin 58°} \approx 17.2$

**3.** $A = 30°$, $a = 7$, $b = 10$. How many triangles? Find each $B$.

> [!check]- Answer
> $h = 5 < 7 < 10$: two. $\sin B \approx 0.7143$: $B \approx 45.6°$ or $134.4°$.

**4.** $b = 15$, $c = 9$, $A = 100°$. Find $a$.

> [!check]- Answer
> $a^2 = 225 + 81 - 270 \cos 100° \approx 352.9$; $a \approx 18.8$.

**5.** $a = 4$, $b = 5$, $c = 8$. Find the largest angle.

> [!check]- Answer
> $C$: $\cos C = \frac{16 + 25 - 64}{40} = -0.575$; $C \approx 125.1°$.

**6.** Two cars leave an intersection on roads $60°$ apart, at 30 and 50 mph. How far apart after 1 hour?

> [!check]- Answer
> $\sqrt{900 + 2500 - 3000 \cos 60°} = \sqrt{1900} \approx 43.6$ mi.

