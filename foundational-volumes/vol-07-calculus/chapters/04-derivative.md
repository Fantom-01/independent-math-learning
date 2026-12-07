# 4. The Derivative at a Point

**Starting point:** Limits from Chapter 2, continuity from Chapter 3, and difference quotients from Chapter 1.

**Destination:** Define the derivative as a limit of secant slopes, compute simple derivatives from the definition, and distinguish differentiability from continuity.

## Readiness check

- **4.R1:** Expand \((2+h)^2\).
- **4.R2:** Simplify \(\dfrac{(1+h)^2-1}{h}\) for \(h\ne0\).
- **4.R3:** Find the slope of the line through \((2,5)\) and \((6,13)\).

## 4.1 From average to instantaneous rate

For a function \(f\), the average rate on \([a,a+h]\) is

\[
\frac{f(a+h)-f(a)}{h}.
\]

If this quotient approaches a finite number as \(h\to0\), that number is the **derivative of \(f\) at \(a\)**, written \(f'(a)\):

\[
f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}.
\]

The derivative is the instantaneous rate of change. Geometrically, it is the slope of the tangent line at the point \((a,f(a))\). The tangent is the limiting position of secant lines through that point.

:::figure secant-to-tangent
As the second point approaches the first, the secant slopes approach the tangent slope. Here \(f(x)=x^2\) at \(x=1\) has derivative \(2\).
:::

An equivalent form uses \(x\to a\):

\[
f'(a)=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}.
\]

Both forms describe the same quotient; the first emphasises a step \(h\), the second a variable point \(x\).

## 4.2 Computing from the definition

### Worked example: a quadratic

For \(f(x)=x^2\) at \(a=3\),

\[
\frac{f(3+h)-f(3)}{h}
=\frac{(9+6h+h^2)-9}{h}
=6+h.
\]

Therefore

\[
f'(3)=\lim_{h\to0}(6+h)=6.
\]

The tangent at \((3,9)\) has slope \(6\), so its equation is

\[
y-9=6(x-3),\qquad y=6x-9.
\]

### Worked example: a reciprocal

For \(f(x)=1/x\) at \(a=2\),

\[
\frac{f(2+h)-f(2)}{h}
=\frac{\frac1{2+h}-\frac12}{h}
=\frac{\frac{2-(2+h)}{2(2+h)}}{h}
=\frac{-h}{2h(2+h)}
=\frac{-1}{2(2+h)}.
\]

The cancellation of \(h\) is valid for \(h\ne0\). Letting \(h\to0\),

\[
f'(2)=\frac{-1}{2\cdot2}=-\frac14.
\]

The function is decreasing near \(2\), so a negative slope is reasonable. The tangent is \(y-\tfrac12=-\tfrac14(x-2)\).

### Worked example: a square root

For \(f(x)=\sqrt{x}\) at \(a=9\), multiply by the conjugate:

\[
\frac{\sqrt{9+h}-3}{h}
=\frac{9+h-9}{h(\sqrt{9+h}+3)}
=\frac{1}{\sqrt{9+h}+3}.
\]

As \(h\to0\), this tends to \(1/6\). Thus \(f'(9)=1/6\).

## 4.3 Notation and units

Common notations for the derivative are

\[
f'(x),\qquad \frac{df}{dx},\qquad \frac{dy}{dx},\qquad Df(x).
\]

The notation \(dy/dx\) suggests a ratio of changes, but it is a single limit, not a fraction of infinitesimals. Leibniz notation is especially convenient for the chain rule and for applications.

If \(s(t)\) is position in metres and \(t\) is time in seconds, then \(s'(t)\) has units of metres per second. If \(C(q)\) is cost in dollars and \(q\) is items, then \(C'(q)\) has units of dollars per item. The units of \(f'(a)\) are the units of \(f\) divided by the units of \(x\).

## 4.4 Differentiability implies continuity

If \(f'(a)\) exists, then \(f\) is continuous at \(a\). To see why, write for \(x\ne a\),

\[
f(x)-f(a)=\frac{f(x)-f(a)}{x-a}(x-a).
\]

Taking \(x\to a\), the quotient tends to \(f'(a)\) and \((x-a)\to0\). The product tends to \(f'(a)\cdot0=0\), so \(f(x)\to f(a)\). Thus continuity is necessary for differentiability.

The converse fails. The function \(f(x)=|x|\) is continuous at \(0\), but

\[
\frac{|0+h|-|0|}{h}=\frac{|h|}{h}
\]

equals \(1\) for \(h>0\) and \(-1\) for \(h<0\). The one-sided limits differ, so the derivative at \(0\) does not exist. The graph has a corner.

:::figure nondifferentiable
A corner has different one-sided slopes. A vertical tangent has slopes that grow without bound. Both functions are continuous at the marked point, but neither has a finite derivative there.
:::

A function can also fail to be differentiable at a vertical tangent, such as \(\sqrt[3]{x}\) at \(0\), or at a discontinuity. Continuity rules out jumps and holes but not corners or vertical tangents.

## 4.5 One-sided derivatives

The left derivative uses \(h\to0^-\), and the right derivative uses \(h\to0^+\). A two-sided derivative exists exactly when both one-sided derivatives exist and are equal. This is useful at piecewise joins and endpoints.

At an endpoint of a domain, only the inward one-sided derivative is available. For \(f(x)=\sqrt{x}\) at \(0\), the right-hand quotient is \(1/\sqrt{h}\), which grows without bound; the derivative at the endpoint is not finite.

## 4.6 Local linearity

Near \(a\), the tangent line is the best linear approximation to the graph:

\[
f(a+h)\approx f(a)+f'(a)h.
\]

The error is small compared with \(h\) when \(f'(a)\) exists. This is the beginning of linear approximation and Taylor theory. It is an approximation, not an equality, unless the function is itself linear.

### Guided practice

- **4.G1:** Use the definition to find \(f'(1)\) for \(f(x)=x^2\).
- **4.G2:** Use the definition to find \(f'(2)\) for \(f(x)=1/x\).

## Chapter summary

The derivative is the limit of a difference quotient. It measures instantaneous change and gives the tangent slope. Differentiability implies continuity, but continuity does not imply differentiability: corners and vertical tangents are counterexamples. Units are output units per input unit. One-sided derivatives handle endpoints and joins.

## Independent exercises

### A. Fluency

- **4.01:** Use the definition to differentiate \(f(x)=3x+2\).
- **4.02:** Find \(f'(4)\) for \(f(x)=x^2\).
- **4.03:** Find \(f'(-1)\) for \(f(x)=x^2\).
- **4.04:** Find \(f'(2)\) for \(f(x)=x^3\).
- **4.05:** Find \(f'(1)\) for \(f(x)=1/x\).
- **4.06:** Find \(f'(9)\) for \(f(x)=\sqrt{x}\).

### B. Understanding

- **4.07:** Explain why differentiability implies continuity, and give a continuous function that is not differentiable at a point.
- **4.08:** What does \(f'(a)\) mean geometrically, and what does its sign tell you?
- **4.09:** A cost function \(C(q)\) is in dollars and \(q\) in items. What are the units of \(C'(q)\), and what does \(C'(50)=12\) mean?

### C. Error analysis

- **4.10:** A learner claims \(f'(2)=f(2)\) because "the derivative at 2 is the value at 2." Correct the confusion.
- **4.11:** A learner says \(|x|\) has derivative \(0\) at \(0\) because the graph is symmetric. Explain why this is wrong.

### D. Applications

- **4.12:** A population is \(P(t)\) people at time \(t\) years. Interpret \(P'(3)=250\), including units.
- **4.13:** A factory's cost is \(C(x)\) dollars for \(x\) units. Interpret \(C'(100)=8\).
- **4.14:** An object has position \(s(t)=t^2\) metres at time \(t\) seconds. Find its velocity at \(t=3\).

### E. Transfer and review

- **4.15:** Use the definition to find \(f'(1)\) for \(f(x)=x^2+3x\).
- **4.16:** Let \(f(x)=x^2\) for \(x\le1\) and \(f(x)=2x-1\) for \(x>1\). Is \(f\) differentiable at \(1\)? Justify with one-sided derivatives.
- **4.17:** Is \(f(x)=|x-2|\) differentiable at \(x=2\)? Explain.
- **4.18:** Use the definition to show that \(f(x)=x^3\) is differentiable at \(0\), and find \(f'(0)\).
- **4.19:** Find the tangent line to \(y=x^2\) at \(x=2\).

### F. Optional challenge

- **4.20:** Use the definition to find the derivative of \(f(x)=\sqrt{x+1}\) at \(x=0\).

<!-- SOLUTIONS -->

**4.R1** \((2+h)^2=4+4h+h^2\).

**4.R2** \(\dfrac{1+2h+h^2-1}{h}=\dfrac{h(2+h)}{h}=2+h\) for \(h\ne0\).

**4.R3** \((13-5)/(6-2)=8/4=\boxed{2}\).

**4.G1** \(\dfrac{(1+h)^2-1}{h}=\dfrac{2h+h^2}{h}=2+h\to\boxed{2}\).

**4.G2** \(\dfrac{1/(2+h)-1/2}{h}=\dfrac{-h}{2h(2+h)}=\dfrac{-1}{2(2+h)}\to\boxed{-\tfrac14}\).

**4.01** \(\dfrac{3(x+h)+2-(3x+2)}{h}=\dfrac{3h}{h}=3\), so \(f'(x)=\boxed{3}\).

**4.02** \(\dfrac{(4+h)^2-16}{h}=8+h\to\boxed{8}\).

**4.03** \(\dfrac{(-1+h)^2-1}{h}=-2+h\to\boxed{-2}\).

**4.04** \(\dfrac{(2+h)^3-8}{h}=12+6h+h^2\to\boxed{12}\).

**4.05** \(\dfrac{1/(1+h)-1}{h}=\dfrac{-1}{1+h}\to\boxed{-1}\).

**4.06** Conjugate: \(\dfrac{\sqrt{9+h}-3}{h}=\dfrac{1}{\sqrt{9+h}+3}\to\boxed{1/6}\).

**4.07** If the derivative exists, \(f(x)-f(a)=\frac{f(x)-f(a)}{x-a}(x-a)\to f'(a)\cdot0=0\), so \(f(x)\to f(a)\). The absolute value \(f(x)=|x|\) is continuous at \(0\) but has one-sided slopes \(-1\) and \(1\), so it is not differentiable there.

**4.08** \(f'(a)\) is the slope of the tangent to \(y=f(x)\) at \(x=a\). A positive sign means the function is increasing locally; a negative sign means decreasing locally; zero suggests a horizontal tangent, though the function may still be increasing, decreasing, or neither nearby.

**4.09** Units are dollars per item. \(C'(50)=12\) means that near \(50\) items, the cost is increasing at about \(12\) dollars per additional item. It is a marginal rate, not the total cost of the 51st item exactly.

**4.10** \(f(2)\) is an output value; \(f'(2)\) is a limit of slopes. For example, \(f(x)=x^2\) has \(f(2)=4\) but \(f'(2)=4\) only coincidentally; \(f(x)=x^2+1\) has \(f(2)=5\) and \(f'(2)=4\). The derivative depends on change near \(2\), not on the height at \(2\).

**4.11** Symmetry does not force a tangent. At \(0\), the right quotient is \(1\) and the left quotient is \(-1\); they disagree, so the derivative does not exist. The graph has a corner, not a horizontal tangent.

**4.12** \(P'(3)=250\) means the population is increasing at about \(250\) people per year at \(t=3\). The units are people per year.

**4.13** Near \(100\) units, cost is increasing at about \(8\) dollars per additional unit. This is a marginal cost, an instantaneous rate, not necessarily the exact cost jump from \(100\) to \(101\).

**4.14** \(s'(t)=2t\) (computed from the definition or the power rule later), so \(s'(3)=6\). The velocity is \(\boxed{6\text{ m/s}}\).

**4.15** \(\dfrac{(1+h)^2+3(1+h)-4}{h}=\dfrac{1+2h+h^2+3+3h-4}{h}=\dfrac{5h+h^2}{h}=5+h\to\boxed{5}\).

**4.16** Left derivative at \(1\): \(\frac{(1+h)^2-1}{h}=2+h\to2\) as \(h\to0^-\). Right derivative: \(\frac{(2(1+h)-1)-1}{h}=\frac{2h}{h}=2\). Both equal \(2\), and the function is continuous at \(1\), so \(f'(1)=\boxed{2}\).

**4.17** For \(h>0\), \(\frac{|2+h-2|-0}{h}=1\); for \(h<0\), it is \(-1\). The one-sided derivatives differ, so the derivative at \(2\) \(\boxed{\text{does not exist}}\). The graph has a corner at \((2,0)\).

**4.18** \(\dfrac{(0+h)^3-0}{h}=\dfrac{h^3}{h}=h^2\to0\). Thus \(f'(0)=\boxed{0}\). The tangent is horizontal, even though the function is increasing through \(0\).

**4.19** \(f'(2)=4\) and \(f(2)=4\). The tangent is \(y-4=4(x-2)\), or \(\boxed{y=4x-4}\).

**4.20** \(\dfrac{\sqrt{1+h}-1}{h}=\dfrac{1+h-1}{h(\sqrt{1+h}+1)}=\dfrac{1}{\sqrt{1+h}+1}\to\boxed{\tfrac12}\).
