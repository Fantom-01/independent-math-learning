# 12. The Unit Circle and Trigonometric Graphs

**Starting point:** Right-triangle trig, coordinates, functions, and graph transformations.

**Destination:** Extend sine and cosine to every real angle, use radians, understand periodic graphs, and find all solutions in a stated interval.

## Readiness check

- **12.R1:** Give \(\sin30^\circ\) and \(\cos60^\circ\).
- **12.R2:** State the coordinates after a \(90^\circ\) anticlockwise rotation of \((1,0)\).
- **12.R3:** State the range of \(2x^2+1\) for real x.

Keep track of **degrees versus radians**. Radian formulas below are explicitly identified.

## 12.1 Radians measure arc length relative to radius

An angle of **one radian** subtends an arc equal in length to the circle's radius. For angle \(\theta\) in radians:

\[
s=r\theta.
\]

A full circumference is \(2\pi r\), so a full turn is \(2\pi\) radians. Therefore:

\[
180^\circ=\pi\text{ radians},\qquad
90^\circ=\frac\pi2,\qquad30^\circ=\frac\pi6.
\]

Convert degrees to radians by multiplying by \(\pi/180\), and radians to degrees by \(180/\pi\).

For a sector with \(0\le\theta\le2\pi\) radians:

\[
A=\frac12r^2\theta.
\]

These formulas are not valid with the same numerical \(\theta\) in degrees. For r = 3 and \(\theta=\pi/3\), arc length is \(\pi\) and sector area \(3\pi/2\).

### Guided practice

- **12.G1:** Convert \(150^\circ\) to radians. Find arc length for radius 6 m and that angle.

## 12.2 Define sine and cosine using a rotating radius

On a radius-1 circle centred at the origin, start from \((1,0)\) and rotate anticlockwise by \(\theta\). Define the endpoint:

\[
(\cos\theta,\sin\theta).
\]

Clockwise angles are negative. Extra full turns return to the same endpoint.

:::figure unit-circle
The unit circle defines cosine as horizontal coordinate and sine as vertical coordinate. Signs follow the quadrant.
:::

This agrees with right-triangle definitions in the first quadrant and extends them to all real angles.

| Quadrant | Cosine sign | Sine sign |
|---|---|---|
| I | + | + |
| II | − | + |
| III | − | − |
| IV | + | − |

For example, \(150^\circ\) has reference angle \(30^\circ\) in quadrant II:

\[
\cos150^\circ=-\frac{\sqrt3}{2},\qquad
\sin150^\circ=\frac12.
\]

The angles \(0,\pi/2,\pi,3\pi/2,2\pi\) give endpoints \((1,0),(0,1),(-1,0),(0,-1),(1,0)\).

## 12.3 Identities from the circle

Every endpoint satisfies \(x^2+y^2=1\), so:

\[
\cos^2\theta+\sin^2\theta=1.
\]

Reflection in the x-axis gives \(\cos(-\theta)=\cos\theta\) and \(\sin(-\theta)=-\sin\theta\).

Where \(\cos\theta\ne0\), define:

\[
\tan\theta=\frac{\sin\theta}{\cos\theta}.
\]

Tangent is undefined at \(\theta=\pi/2+k\pi\), for integer k. Zero cosine is a domain exclusion, not a very large finite tangent.

## 12.4 Periodic graphs

A **period** repeats the function: \(f(x+T)=f(x)\). The smallest positive period of sine and cosine is \(2\pi\) radians, or \(360^\circ\). For tangent it is \(\pi\), or \(180^\circ\).

:::figure trig-graphs
Sine and cosine repeat every 2π and remain between −1 and 1. Tangent has separate branches divided by vertical asymptotes.
:::

For \(y=A\sin(B(x-h))+D\), with \(A\ne0,B\ne0\), using radians:

- Amplitude: \(\lvert A\rvert\).
- Period: \(2\pi/\lvert B\rvert\).
- Midline: \(y=D\).
- Range: \(D-\lvert A\rvert\le y\le D+\lvert A\rvert\).
- A positive B gives the shift h in the usual phase description.

### Worked example: \(y=2\sin(3x)+1\)

Amplitude 2, period \(2\pi/3\), midline 1, range \(-1\le y\le3\).

Amplitude describes distance from the midline, not distance from zero. A negative A reflects the graph but does not give a negative amplitude.

## 12.5 Solve on the required interval

### Worked example: \(\sin x=1/2,\ 0\le x<2\pi\)

The unit circle has vertical coordinate \(1/2\) in quadrants I and II. Thus:

\[
x=\frac\pi6\quad\text{or}\quad x=\frac{5\pi}6.
\]

Over all real angles, add full turns to each branch: \(x=\pi/6+2k\pi\) or \(5\pi/6+2k\pi\), with integer k.

### Worked example: \(2\cos x=-1,\ 0^\circ\le x<360^\circ\)

Cosine is \(-1/2\) in quadrants II and III. Solutions are \(120^\circ,240^\circ\).

### Guided practice

- **12.G2:** Solve \(\sin x=-\sqrt2/2\) for \(0\le x<2\pi\).

State endpoints carefully. Including both 0 and \(2\pi\) counts two distinct inputs, even though they represent the same circle position.

## 12.6 Principal inverse branches

A periodic function is not one-to-one on its full domain, so inverse functions use restricted branches:

| Inverse | Input domain | Principal output range, radians |
|---|---|---|
| \(\arcsin x\) | \(-1\le x\le1\) | \(-\pi/2\le y\le\pi/2\) |
| \(\arccos x\) | \(-1\le x\le1\) | \(0\le y\le\pi\) |
| \(\arctan x\) | All real | \(-\pi/2<y<\pi/2\) |

\(\arcsin(\sin150^\circ)=30^\circ\), not \(150^\circ\). The calculator returns its principal value, after which the original problem's interval determines other solutions.

## 12.7 Rotation and oscillation

A point on a radius-r circle has position \((r\cos\theta,r\sin\theta)\). Its coordinate graph oscillates even though its speed around the circle may be constant.

A model \(h(t)=5+2\sin(\pi t/6)\), with t in seconds and radian argument, has midline 5, amplitude 2, and period 12 seconds. Values stay between 3 and 7.

This is a model of a repeating quantity, not automatically every oscillating process. Real motion can have changing amplitude or timing.

## Chapter summary

Radians link angles to arc length. The unit circle extends trig to all quadrants and explains signs, identities, and periodicity. Use principal inverses as tools, not as a substitute for finding every allowed angle.

## Independent exercises

### A. Fluency

- **12.01:** Convert \(120^\circ\) to radians.
- **12.02:** Convert \(3\pi/4\) radians to degrees.
- **12.03:** Find exact sine and cosine of \(210^\circ\).
- **12.04:** Find arc length for radius 4 and angle \(\pi/2\) radians.
- **12.05:** State amplitude, period, and range of \(y=3\sin(2x)-1\), in radians.
- **12.06:** Solve \(\cos x=0\) for \(0\le x<2\pi\).

### B. Understanding

- **12.07:** Why does \(s=r\theta\) require a radian angle?
- **12.08:** Why can tangent not be defined at every real angle?
- **12.09:** Why is \(\arcsin(\sin x)=x\) not an all-real identity?

### C. Error analysis

- **12.10:** A learner says the amplitude of \(-4\sin x+2\) is \(-4\). Correct it and give the range.
- **12.11:** A learner gives only \(30^\circ\) for \(\sin x=1/2\) on \(0^\circ\le x<360^\circ\). Complete it.

### D. Applications

- **12.12:** A radius-5 wheel rotates through 2 radians. Find the arc length.
- **12.13:** A point on a radius-10 circle is at angle \(150^\circ\). Find its exact coordinates.
- **12.14:** \(h(t)=8+3\cos(\pi t/4)\). State its range and period, with t in seconds and radian argument.

### E. Transfer and review

- **12.15:** Solve \(\sin x=0\) for \(0\le x\le2\pi\).
- **12.16:** Solve \(\tan x=1\) for \(0\le x<2\pi\).
- **12.17:** Find \(\arccos(-1/2)\) in radians.
- **12.18:** If \(\sin\theta=3/5\) and \(\theta\) is in quadrant II, find cosine and tangent exactly.
- **12.19:** Find a radius-6 sector's area for angle \(\pi/3\) radians.

### F. Optional challenge

- **12.20:** Describe all real angles solving \(\cos x=1\), and explain why the answer is an infinite set although the unit-circle endpoint is a single point.

<!-- SOLUTIONS -->

**12.R1** Both are \(\boxed{1/2}\).

**12.R2** \(\boxed{(0,1)}\).

**12.R3** \(\boxed{y\ge1}\).

**12.G1** \(150\pi/180=\boxed{5\pi/6}\). Arc \(6(5\pi/6)=\boxed{5\pi\text{ m}}\).

**12.G2** Negative sine in quadrants III and IV: \(\boxed{5\pi/4,\ 7\pi/4}\).

**12.01** \(\boxed{2\pi/3}\).

**12.02** \(\boxed{135^\circ}\).

**12.03** Quadrant III, reference \(30^\circ\): \(\boxed{\sin=-1/2,\ \cos=-\sqrt3/2}\).

**12.04** \(4(\pi/2)=\boxed{2\pi}\) length units.

**12.05** Amplitude \(\boxed3\), period \(\boxed\pi\), range \(\boxed{-4\le y\le2}\).

**12.06** \(\boxed{\pi/2,\ 3\pi/2}\).

**12.07** Radians are defined by \(\theta=s/r\). Degree values require conversion by \(\pi/180\) before that formula applies.

**12.08** Tangent divides sine by cosine, which is zero at \(\pi/2+k\pi\).

**12.09** Sine repeats and is not one-to-one on all reals. The inverse returns only its principal branch; \(150^\circ\) returns \(30^\circ\).

**12.10** Amplitude \(\boxed4\), range \(\boxed{-2\le y\le6}\).

**12.11** Both \(\boxed{30^\circ,150^\circ}\) give the required sine.

**12.12** \(5(2)=\boxed{10}\) length units.

**12.13** \(\boxed{(-5\sqrt3,5)}\).

**12.14** Range \(\boxed{5\le h\le11}\), period \(2\pi/(\pi/4)=\boxed{8\text{ s}}\).

**12.15** \(\boxed{0,\pi,2\pi}\); both endpoints are included in this question.

**12.16** \(\boxed{\pi/4,5\pi/4}\).

**12.17** Principal arccos range is \([0,\pi]\): \(\boxed{2\pi/3}\).

**12.18** Cosine is negative: \(\boxed{-4/5}\); tangent \(\boxed{-3/4}\).

**12.19** \((1/2)(36)(\pi/3)=\boxed{6\pi}\) square units.

**12.20** \(\boxed{x=2k\pi,\ k\text{ any integer}}\). Every full positive or negative turn reaches the same endpoint, but the real input angles differ.
