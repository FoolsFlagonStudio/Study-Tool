---
title: Graphs of Trigonometric Functions
section: 4 - Trigonometry - Functions, Graphs, and Applications
module: 13
status: draft
topics: [trig-graph-identify, trig-graph-features, sinusoid-features, transformation-chart, sinusoid-graph-match, sinusoid-from-graph, sinusoid-range, sinusoid-applications, tan-cot-features, tan-cot-from-graph, tan-cot-domain]
---

# Module 13: Graphs of Trigonometric Functions

**By the end of this module you can:** recognize the graphs of all six trig functions, read amplitude, period, phase shift, and midline from an equation or a graph, write the equation of a sinusoid or a tangent/cotangent graph, model repeating real-world motion, and state domains and ranges of transformed trig functions.

> [!info] The big idea
> Every graph in this module is a parent graph that has been **stretched, squeezed, and slid**. Four numbers control it:
> $$f(x) = A\sin(Bx - C) + D$$
> $|A|$ is how tall, $B$ is how fast it repeats, $\frac{C}{B}$ is how far it slides sideways, and $D$ is where its center line sits. If you can find those four numbers, you can go from equation to graph and back.

---

## 1. The Graphs of the Six Trig Functions

Plot $y = \sin x$ by reading the $y$-coordinates around the unit circle: $0$ at $0$, up to $1$ at $\frac{\pi}{2}$, back to $0$ at $\pi$, down to $-1$ at $\frac{3\pi}{2}$, and back to $0$ at $2\pi$. Then it repeats. Cosine does the same with the $x$-coordinates, so it starts at its top.

A function is **periodic** if a shift by some $P$ gives back the same graph: $f(x + P) = f(x)$. The smallest such $P > 0$ is the **period**.

| | Period | Domain | Range | Vertical asymptotes | Shape |
|---|---|---|---|---|---|
| $\sin x$ | $2\pi$ | all reals | $[-1, 1]$ | none | wave through the origin, rising |
| $\cos x$ | $2\pi$ | all reals | $[-1, 1]$ | none | wave starting at its max $(0, 1)$ |
| $\tan x$ | $\pi$ | $x \neq \frac{\pi}{2} + \pi k$ | all reals | $x = \frac{\pi}{2} + \pi k$ | rising S-curves through the origin |
| $\cot x$ | $\pi$ | $x \neq \pi k$ | all reals | $x = \pi k$ | falling curves, no $y$-intercept |
| $\sec x$ | $2\pi$ | $x \neq \frac{\pi}{2} + \pi k$ | $(-\infty, -1] \cup [1, \infty)$ | $x = \frac{\pi}{2} + \pi k$ | U-shapes; touches $(0, 1)$ |
| $\csc x$ | $2\pi$ | $x \neq \pi k$ | $(-\infty, -1] \cup [1, \infty)$ | $x = \pi k$ | U-shapes; no $y$-intercept |

**Where the asymptotes come from.** A function blows up where it divides by zero. $\tan x = \frac{\sin x}{\cos x}$ and $\sec x = \frac{1}{\cos x}$ divide by cosine, which is zero at $\frac{\pi}{2} + \pi k$. $\cot x$ and $\csc x$ divide by sine, which is zero at $\pi k$.

**Reciprocal graphs.** Secant hugs the outside of the cosine curve: where cosine is at $1$, secant is at $1$; as cosine shrinks toward $0$, secant shoots off to infinity. Where cosine increases, secant decreases (and vice versa). Cosecant does the same around sine.

### Practice

**1.** Which two functions have vertical asymptotes at $x = \pi k$?

> [!check]- Answer
> Cotangent and cosecant (both divide by $\sin x$).

**2.** What is the period of $y = \cot x$?

> [!check]- Answer
> $\pi$

**3.** True or false: $\sec x$ and $\csc x$ have the same range.

> [!check]- Answer
> True: $(-\infty, -1] \cup [1, \infty)$.

**4.** Which of the six graphs pass through the origin?

> [!check]- Answer
> Sine and tangent.

---

## 2. Amplitude, Period, Phase Shift, and Midline

$$f(x) = A\sin(Bx - C) + D \qquad f(x) = A\cos(Bx - C) + D$$

| Feature | Formula | What it does |
|---|---|---|
| Amplitude | $\lvert A\rvert$ | distance from the midline to a peak; $A < 0$ also flips the graph |
| Period | $T = \frac{2\pi}{\lvert B\rvert}$ | length of one cycle; $\lvert B\rvert > 1$ squeezes, $\lvert B\rvert < 1$ stretches |
| Phase shift | $\frac{C}{B}$ | positive: slide right; negative: slide left |
| Midline | $y = D$ | the center line; also the vertical shift |

Amplitude is also half the height: $|A| = \frac{f_{\max} - f_{\min}}{2}$.

> [!warning] Reading $C$ correctly
> The formula has a **minus**: $Bx - C$. So $\sin\left(2x - \frac{\pi}{2}\right)$ has $C = \frac{\pi}{2}$ (shift right $\frac{\pi}{4}$), but $\sin\left(2x + \frac{\pi}{2}\right)$ has $C = -\frac{\pi}{2}$ (shift **left** $\frac{\pi}{4}$). And divide by $B$ - the shift is $\frac{C}{B}$, not $C$.

**Example:** $f(x) = -3\cos\left(\frac{\pi}{4}x - \frac{\pi}{2}\right) + 1$.
- Amplitude $|-3| = 3$, reflected (starts at a low point).
- Period $\frac{2\pi}{\pi/4} = 8$.
- Phase shift $\frac{\pi/2}{\pi/4} = 2$ to the right.
- Midline $y = 1$; it runs from $-2$ to $4$.

### Practice

**1.** Amplitude and period of $y = \frac{1}{2}\sin(3x)$?

> [!check]- Answer
> Amplitude $\frac{1}{2}$; period $\frac{2\pi}{3}$.

**2.** Phase shift of $y = \cos\left(x + \frac{\pi}{3}\right)$?

> [!check]- Answer
> $C = -\frac{\pi}{3}$, so $\frac{\pi}{3}$ to the left.

**3.** Phase shift of $y = 5\sin\left(\frac{\pi}{6}x - \frac{\pi}{2}\right)$?

> [!check]- Answer
> $\frac{\pi/2}{\pi/6} = 3$ to the right.

**4.** Period of $y = \sin\left(\frac{x}{3}\right)$?

> [!check]- Answer
> $B = \frac{1}{3}$, so $T = 6\pi$.

---

## 3. Graphing Transformed Sine and Cosine

Work in this order - it keeps the sliding and squeezing from tangling:

> [!abstract] Graphing $f(x) = A\sin(Bx - C) + D$ (or cosine)
> 1. **Midline:** draw the dashed line $y = D$.
> 2. **Amplitude:** draw guide lines $|A|$ above and below it.
> 3. **Phase shift:** mark $x = \frac{C}{B}$. That's where a cycle starts.
> 4. **Period:** mark lines every $T = \frac{2\pi}{|B|}$ from there, both ways.
> 5. **Draw one cycle** in each box. Sine starts on the midline going up; cosine starts at the top. If $A < 0$, flip that: sine starts going down, cosine starts at the bottom.

Each cycle splits into four equal quarters: start, quarter, half, three-quarters, end. For sine that's midline - max - midline - min - midline.

**Example:** $f(x) = 2\sin\left(\frac{\pi}{2}x - \frac{\pi}{2}\right) - 1$. Midline $y = -1$; guides at $1$ and $-3$; shift $\frac{\pi/2}{\pi/2} = 1$; period $4$. One cycle from $x = 1$ to $x = 5$: $(1, -1)$, $(2, 1)$, $(3, -1)$, $(4, -3)$, $(5, -1)$.

### Practice

**1.** Where does one cycle of $y = \cos\left(2x - \pi\right)$ start and end?

> [!check]- Answer
> Shift $\frac{\pi}{2}$, period $\pi$: from $x = \frac{\pi}{2}$ to $x = \frac{3\pi}{2}$, starting at a maximum.

**2.** List the five key points of one cycle of $y = -4\sin x + 2$.

> [!check]- Answer
> $(0, 2)$, $\left(\frac{\pi}{2}, -2\right)$, $(\pi, 2)$, $\left(\frac{3\pi}{2}, 6\right)$, $(2\pi, 2)$ - reflected, so it goes down first.

---

## 4. Finding the Equation from a Graph

Read the four numbers off the picture.

> [!abstract] Equation from a sinusoid's graph
> 1. **Midline:** halfway between the highest and lowest points, $D = \frac{\max + \min}{2}$.
> 2. **Amplitude:** $|A| = \max - D$.
> 3. **Sine or cosine?** If a convenient cycle starts on the midline, use sine; if it starts at a peak (or trough), use cosine. Use $A < 0$ if it starts going down (sine) or at a trough (cosine).
> 4. **Period:** peak to the next peak. Then $B = \frac{2\pi}{T}$.
> 5. **Phase shift:** the $x$-value where your chosen cycle starts, $h$. Then $C = B \cdot h$.

**Example:** a graph has max $5$, min $-1$, a peak at $x = 2$ and the next at $x = 10$. $D = 2$, $|A| = 3$, $T = 8$, $B = \frac{\pi}{4}$. Using cosine from the peak at $x = 2$: $C = \frac{\pi}{4} \cdot 2 = \frac{\pi}{2}$. So $f(x) = 3\cos\left(\frac{\pi}{4}x - \frac{\pi}{2}\right) + 2$.

> [!tip] More than one right answer
> The same graph can be written several ways - as a sine or a cosine, or starting from a different cycle. Pick the one with the smallest, simplest shift.

### Practice

**1.** A sinusoid has max $7$ and min $1$. Midline and amplitude?

> [!check]- Answer
> $D = 4$, $|A| = 3$.

**2.** Peaks at $x = -1$ and $x = 5$. Period and $B$?

> [!check]- Answer
> $T = 6$, $B = \frac{\pi}{3}$.

**3.** A graph crosses its midline $y = 0$ going up at $x = 3$, with amplitude $2$ and period $12$. Write it as a sine.

> [!check]- Answer
> $B = \frac{\pi}{6}$, $C = \frac{\pi}{6} \cdot 3 = \frac{\pi}{2}$: $f(x) = 2\sin\left(\frac{\pi}{6}x - \frac{\pi}{2}\right)$.

---

## 5. Domain and Range of Sinusoids

Sine and cosine accept every real number, and no stretch or shift changes that.

> [!abstract] Domain and range of $A\sin(Bx - C) + D$ and $A\cos(Bx - C) + D$
> - Domain: $(-\infty, \infty)$
> - Range: $[D - |A|,\; D + |A|]$

Use $|A|$: with $A = -3$ and $D = 5$ the range is $[2, 8]$, not $[8, 2]$.

### Practice

**1.** Range of $y = 4\sin\left(\frac{\pi}{6}x - 12\right) + 8$?

> [!check]- Answer
> $[4, 12]$

**2.** Range of $y = -2\cos(5x) - 3$?

> [!check]- Answer
> $[-5, -1]$

---

## 6. Modeling with Sinusoids

Anything that repeats smoothly - a Ferris wheel, a spring, tides, daylight hours - can be modeled with a sinusoid.

> [!abstract] Building a model
> 1. Amplitude: $|A| = \frac{\text{high} - \text{low}}{2}$.
> 2. Midline: $D = \frac{\text{high} + \text{low}}{2}$.
> 3. Period from the story (one full cycle), then $B = \frac{2\pi}{T}$.
> 4. Choose by the starting point: at the top, $A\cos$; at the bottom, $-A\cos$; on the midline going up, $A\sin$.
> 5. If the start isn't at $t = 0$, add a phase shift.

**Example (Ferris wheel):** radius $15$ m, center $18$ m up, one turn every $6$ minutes, boarding at the bottom. High $33$, low $3$: $|A| = 15$, $D = 18$, $B = \frac{\pi}{3}$. Starts at the bottom: $h(t) = -15\cos\left(\frac{\pi}{3}t\right) + 18$.

**Example (tides):** high tide $10$ ft at 4 a.m., low tide $2$ ft six hours later. $|A| = 4$, $D = 6$, period $12$ hours, $B = \frac{\pi}{6}$. A peak at $t = 4$: $d(t) = 4\cos\left(\frac{\pi}{6}t - \frac{2\pi}{3}\right) + 6$.

> [!warning] Half a cycle
> "From the top to the bottom takes 3 seconds" is **half** a cycle. The period is 6.

### Practice

**1.** A weight bounces between $-2$ in and $-10$ in, starting at the top, and first reaches the bottom at $t = 3$ s. Model it.

> [!check]- Answer
> $|A| = 4$, $D = -6$, $T = 6$, $B = \frac{\pi}{3}$: $y(t) = 4\cos\left(\frac{\pi}{3}t\right) - 6$.

**2.** Sand ripples rise $3$ cm above and below the level sand, $8$ cm crest to crest, starting on the level sand going up. Model the height.

> [!check]- Answer
> $h(x) = 3\sin\left(\frac{\pi}{4}x\right)$.

**3.** A swing goes from $2$ ft to $6$ ft and makes $12$ cycles a minute, released at the top. Model the height in seconds.

> [!check]- Answer
> $|A| = 2$, $D = 4$, $T = 5$ s, $B = \frac{2\pi}{5}$: $h(t) = 2\cos\left(\frac{2\pi}{5}t\right) + 4$.

---

## 7. Transformed Tangent and Cotangent

$$f(x) = A\tan(Bx - C) + D \qquad f(x) = A\cot(Bx - C) + D$$

Same idea, two differences: there's no amplitude (they go to infinity), and the period uses $\pi$:

$$T = \frac{\pi}{|B|}$$

| | Tangent | Cotangent |
|---|---|---|
| Direction | rises left to right | falls left to right |
| At the phase shift $x = \frac{C}{B}$ | center of a curve (crosses $y = D$) | an asymptote |
| Asymptotes | $x = \frac{C}{B} + \frac{T}{2} + Tk$ | $x = \frac{C}{B} + Tk$ |

> [!abstract] Graphing tangent or cotangent
> 1. Midline $y = D$.
> 2. Stretch factor $|A|$ (if not 1).
> 3. Phase shift $\frac{C}{B}$.
> 4. Period $T = \frac{\pi}{|B|}$; mark lines $T$ apart.
> 5. Draw the asymptotes (halfway between those lines for tangent, on them for cotangent) and sketch each curve.

**Example:** $f(x) = \tan\left(\frac{\pi}{6}x - \frac{\pi}{3}\right) - 2$. Shift $2$, period $6$. Curves centered at $(2, -2)$, $(8, -2)$, ...; asymptotes at $5 + 6k$.

**Reading a graph:** asymptote spacing is the period, so $B = \frac{\pi}{T}$. Rising means tangent, falling means cotangent. For tangent, the shift is where a curve crosses its center line; for cotangent, it's an asymptote.

### Practice

**1.** Period of $y = \cot(4x)$?

> [!check]- Answer
> $\frac{\pi}{4}$

**2.** Phase shift and period of $y = \tan\left(\frac{\pi}{5}x + \frac{2\pi}{5}\right) + 1$?

> [!check]- Answer
> $C = -\frac{2\pi}{5}$, shift $-2$ (left 2); period $5$.

**3.** A graph of falling curves has asymptotes at $x = 1$ and $x = 5$ and center line $y = 3$. Equation?

> [!check]- Answer
> Cotangent, period $4$, $B = \frac{\pi}{4}$, shift $1$, $C = \frac{\pi}{4}$: $f(x) = \cot\left(\frac{\pi}{4}x - \frac{\pi}{4}\right) + 3$.

---

## 8. Domain and Range of Tangent and Cotangent

The range is always all real numbers. The domain is everything except the asymptotes.

> [!abstract] Domains ($k$ any integer)
> - $A\tan(Bx - C) + D$: all $x$ with $x \neq \frac{C}{B} + \frac{T}{2} + Tk$
> - $A\cot(Bx - C) + D$: all $x$ with $x \neq \frac{C}{B} + Tk$

**Example:** $f(x) = \tan\left(\frac{\pi}{10}x - \frac{3\pi}{10}\right) + 4$. Shift $3$, period $10$. Asymptotes: $3 + 5 + 10k = 8 + 10k$. Domain: $x \neq 8 + 10k$.

**Example:** $f(x) = \cot\left(\frac{\pi}{4}x + \frac{\pi}{2}\right)$. Shift $-2$, period $4$. Domain: $x \neq -2 + 4k$.

The vertical shift $D$ never moves the asymptotes.

### Practice

**1.** Domain of $y = \tan\left(\frac{\pi}{4}x - \pi\right)$?

> [!check]- Answer
> Shift $4$, period $4$: $x \neq 6 + 4k$ (the same set as $x \neq 2 + 4k$).

**2.** Domain of $y = \cot\left(\frac{\pi}{12}x - \frac{\pi}{4}\right) + 8$?

> [!check]- Answer
> Shift $3$, period $12$: $x \neq 3 + 12k$.

**3.** Range of $y = 5\tan(2x) - 7$?

> [!check]- Answer
> $(-\infty, \infty)$

---

## 9. Memory Sheet

| | Period | Range | Asymptotes |
|---|---|---|---|
| $\sin$, $\cos$ | | | |
| $\tan$ | | | |
| $\cot$ | | | |
| $\sec$ | | | |
| $\csc$ | | | |

> [!check]- Filled in
> | | Period | Range | Asymptotes |
> |---|---|---|---|
> | $\sin$, $\cos$ | $2\pi$ | $[-1, 1]$ | none |
> | $\tan$ | $\pi$ | all reals | $x = \frac{\pi}{2} + \pi k$ |
> | $\cot$ | $\pi$ | all reals | $x = \pi k$ |
> | $\sec$ | $2\pi$ | $(-\infty, -1] \cup [1, \infty)$ | $x = \frac{\pi}{2} + \pi k$ |
> | $\csc$ | $2\pi$ | $(-\infty, -1] \cup [1, \infty)$ | $x = \pi k$ |

**For $f(x) = A\,\text{trig}(Bx - C) + D$:** amplitude $= \underline{\quad}$, sin/cos period $= \underline{\quad}$, tan/cot period $= \underline{\quad}$, phase shift $= \underline{\quad}$, midline $= \underline{\quad}$, sin/cos range $= \underline{\quad}$

> [!check]- Filled in
> $|A|$; $\frac{2\pi}{|B|}$; $\frac{\pi}{|B|}$; $\frac{C}{B}$; $y = D$; $[D - |A|, D + |A|]$

---

## Module Review Quiz

**1.** Which function's graph starts at $(0, 1)$ and has U-shaped pieces?

> [!check]- Answer
> Secant.

**2.** Amplitude, period, phase shift, midline of $y = -2\sin\left(\frac{\pi}{3}x + \frac{\pi}{3}\right) + 5$?

> [!check]- Answer
> $2$; $6$; $1$ to the left; $y = 5$.

**3.** Range of that function?

> [!check]- Answer
> $[3, 7]$

**4.** A sinusoid has a minimum of $-6$ at $x = 0$ and a maximum of $2$ at $x = 4$. Write it as a cosine.

> [!check]- Answer
> $D = -2$, $|A| = 4$, period $8$, starts at a minimum: $f(x) = -4\cos\left(\frac{\pi}{4}x\right) - 2$.

**5.** A Ferris wheel of radius $10$ m with center $12$ m up turns once every $4$ minutes. You board at the bottom. Model your height.

> [!check]- Answer
> $h(t) = -10\cos\left(\frac{\pi}{2}t\right) + 12$

**6.** Period of $y = 3\tan\left(\frac{x}{2}\right)$?

> [!check]- Answer
> $\frac{\pi}{1/2} = 2\pi$

**7.** Domain of $y = \tan\left(\frac{\pi}{7}x - \frac{5\pi}{7}\right) - 7$?

> [!check]- Answer
> Shift $5$, period $7$: $x \neq 8.5 + 7k$.

**8.** Domain of $y = \cot\left(\frac{\pi}{8}x + \frac{3\pi}{8}\right) + 2$?

> [!check]- Answer
> Shift $-3$, period $8$: $x \neq -3 + 8k$.

