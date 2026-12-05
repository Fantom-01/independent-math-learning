# 10. Polynomial and Rational Graphs

**Starting point:** Factorisation, algebraic fractions, functions, and inequalities.

**Destination:** Sketch from algebraic features, distinguish holes from asymptotes, and solve simple rational inequalities while preserving the original domain.

## Readiness check

- **10.R1:** Factorise \(x^2-1\).
- **10.R2:** State the original exclusion in \((x^2-1)/(x-1)\).
- **10.R3:** Solve \((x-1)(x+2)=0\).

Review Volume 2 or Chapters 8–9 as needed.

## 10.1 Roots, factors, and end behaviour

A polynomial is defined for every real input. In factored form, its zeros are visible.

### Worked example: \(p(x)=x(x+1)(x-2)\)

Zeros are \(-1,0,2\). Its highest-degree term is \(x^3\), so for sufficiently large positive x its value is positive and grows without bound; for sufficiently large negative x it is negative and decreases without bound.

The leading term controls this **end behaviour** because lower powers become relatively less influential as \(\lvert x\rvert\) grows. This observation does not locate every turning point.

For an even-degree polynomial with positive leading coefficient, both ends rise. A negative leading coefficient reverses the signs. For odd degree, the two ends point in opposite directions.

:::figure cubic-graph
The graph of x(x + 1)(x − 2) crosses at −1, 0, and 2. Its positive cubic leading term determines its far-left and far-right behaviour.
:::

## 10.2 Repeated roots change crossing behaviour

Near a root \(r\), write \(p(x)=(x-r)^m q(x)\), where \(q(r)\ne0\). The exponent \(m\) is the root's **multiplicity**.

- Odd \(m\): \((x-r)^m\) changes sign, so the graph crosses the axis.
- Even \(m\): it keeps its sign, so the graph touches and turns back locally.

For \(p(x)=(x-1)^2(x+2)\), the graph touches at 1 and crosses at \(-2\).

Repeated roots do not mean several distinct intercept points. Multiplicity records how often the factor occurs.

A sketch should show roots, y-intercept, sign intervals, and end behaviour. Without further analysis, do not claim that an arbitrary hand-drawn curve gives exact peak locations.

## 10.3 The reciprocal family

The function \(f(x)=1/x\) has domain \(x\ne0\) and range \(y\ne0\).

As x approaches zero from either side, values grow without bound in magnitude; the line \(x=0\) is a **vertical asymptote**. As \(\lvert x\rvert\) becomes large, \(1/x\) approaches zero; \(y=0\) is a **horizontal asymptote**.

An asymptote describes a limiting behaviour, not a rule that a graph is never permitted to cross any asymptote. A horizontal asymptote can be crossed at finite inputs.

### Worked example: \(f(x)=2/(x-3)+1\)

Shift the reciprocal shape right 3 and up 1, with vertical factor 2:

- Domain \(x\ne3\), range \(y\ne1\).
- Vertical asymptote \(x=3\).
- Horizontal asymptote \(y=1\).
- x-intercept from \(2/(x-3)+1=0\): \(x=1\).
- y-intercept \(f(0)=1/3\).

:::figure reciprocal-graph
For y = 2/(x − 3) + 1, the dashed lines x = 3 and y = 1 are asymptotes. Plot the branches separately across the excluded input.
:::

Do not connect plotted points across a vertical asymptote with a straight segment.

## 10.4 A removable hole is different

### Worked example: \(f(x)=(x^2-1)/(x-1)\)

Original domain: \(x\ne1\). Factor and simplify to \(x+1\), retaining the exclusion.

The graph is the line \(y=x+1\) with the point \((1,2)\) removed. Values near x = 1 remain close to 2; they do not become unbounded. This is a **hole**, not a vertical asymptote.

:::figure rational-hole
Cancellation reveals a straight line, but the original expression still excludes x = 1. The open point is (1, 2).
:::

A rational expression can have both holes and asymptotes. Factor first and record original exclusions before deciding which behaviour occurs.

## 10.5 Horizontal asymptotes by dominant terms

For \(f(x)=(2x+1)/(x+3)\), divide numerator and denominator by x for large nonzero x:

\[
f(x)=\frac{2+1/x}{1+3/x}.
\]

As \(1/x\) approaches zero, the ratio approaches 2. Thus \(y=2\) is a horizontal asymptote.

When numerator and denominator have the same degree, the ratio of their leading coefficients gives the horizontal asymptote. When numerator degree is smaller, the horizontal asymptote is zero.

If numerator degree is larger, there need not be a horizontal asymptote; polynomial division can reveal a sloping or curved polynomial asymptote. We do not need a general division algorithm here.

For example, \(f(x)=x+1/x\) approaches the line \(y=x\) in the sense that their difference \(1/x\) approaches zero.

## 10.6 Rational inequalities use signs and exclusions

### Worked example: \(\frac{x-1}{x+2}\ge0\)

Exclude \(-2\). Numerator zero 1 and denominator zero \(-2\) split the number line:

| Interval | Numerator | Denominator | Quotient |
|---|---|---|---|
| \(x<-2\) | − | − | + |
| \(-2<x<1\) | − | + | − |
| \(x>1\) | + | + | + |

Include x = 1 because zero is allowed; never include \(-2\). Solution:

\[
x<-2\quad\text{or}\quad x\ge1.
\]

### Guided practice

- **10.G1:** Solve \((x-3)/(x+1)<0\), retaining the denominator restriction.
- **10.G2:** Simplify \((x^2-4)/(x-2)\) and solve where the original expression is positive.

**Programming connection:** Sampling a graph on a coarse grid can miss a hole or jump across an asymptote. Domain analysis is part of graphing, not an optional check after drawing.

## Chapter summary

Use factors and leading terms to organise sketches. Multiplicity affects axis crossing. Denominator exclusions may produce holes or asymptotes, and rational inequalities need sign analysis rather than unrestricted multiplication by a variable denominator.

## Independent exercises

### A. Fluency

- **10.01:** Find the real zeros of \(x(x-4)(x+2)\).
- **10.02:** State the far-left and far-right behaviour of \(y=-x^4+2x\).
- **10.03:** For \((x-2)^2(x+1)\), state which root is crossed and which is touched.
- **10.04:** Find both asymptotes of \(y=3/(x+2)-4\).
- **10.05:** State the domain and hole of \((x^2-9)/(x-3)\).
- **10.06:** Find the horizontal asymptote of \((5x+1)/(2x-3)\).

### B. Understanding

- **10.07:** Why does a cancelled denominator factor still matter to the graph?
- **10.08:** Is every excluded input a vertical asymptote? Explain.
- **10.09:** Can a graph cross a horizontal asymptote? Explain using \(x/(x^2+1)\).

### C. Error analysis

- **10.10:** A learner graphs \(1/x\) by joining points across zero with a line segment. Explain the error.
- **10.11:** A learner multiplies \((x-2)/(x+1)>0\) by \(x+1\) without cases. Give the correct solution.

### D. Applications

- **10.12:** Average cost per item is \(A(n)=200+6000/n\), for positive integer n. Find \(A(20)\) and explain the long-run level predicted by the model.
- **10.13:** A distance-time model is \(t=120/v\), for speed \(v>0\). Find time at 40 km/h and describe behaviour as positive speed approaches zero.
- **10.14:** A graphing routine receives \((x^2-4)/(x-2)\). Which input must it reject even after simplification?

### E. Transfer and review

- **10.15:** Solve \((x-2)/(x+3)\le0\).
- **10.16:** Find the domain, vertical asymptote, and hole of \((x-1)/[(x-1)(x+2)]\).
- **10.17:** Find the y-intercept of \(x(x-1)(x+3)\).
- **10.18:** State the range of \(y=-2/(x-1)+3\).
- **10.19:** Give a polynomial with roots \(-1\) and 2, where 2 has multiplicity two.

### F. Optional challenge

- **10.20:** Solve \((x^2-1)/(x-1)\ge0\) on its original domain. Explain why one apparently allowed point must be removed.

<!-- SOLUTIONS -->

**10.R1** \(\boxed{(x-1)(x+1)}\).

**10.R2** \(\boxed{x=1}\).

**10.R3** \(\boxed{x=1\text{ or }-2}\).

**10.G1** Critical values \(-1,3\). The quotient is negative between them: \(\boxed{-1<x<3}\). Both endpoints are excluded.

**10.G2** Original exclusion \(x=2\); simplified value \(x+2\). Positivity requires \(x>-2\), with \(\boxed{x\ne2}\) retained.

**10.01** \(\boxed{-2,0,4}\).

**10.02** Both ends decrease without bound: the negative even leading term dominates.

**10.03** Crosses at \(\boxed{-1}\), touches at \(\boxed2\).

**10.04** Vertical \(\boxed{x=-2}\); horizontal \(\boxed{y=-4}\).

**10.05** Domain \(\boxed{x\ne3}\); simplified \(x+3\), hole \(\boxed{(3,6)}\).

**10.06** Leading-coefficient ratio: \(\boxed{y=5/2}\).

**10.07** The original expression was undefined there. Simplification preserves values on the original domain, not at an excluded input.

**10.08** **No.** A cancelled factor can produce a finite hole, as in \((x^2-1)/(x-1)\) at 1.

**10.09** **Yes.** The horizontal asymptote is zero, but the graph passes through \((0,0)\). Its values still approach zero as \(\lvert x\rvert\) grows.

**10.10** Zero is excluded and separates two unbounded branches. The connecting segment inserts points not on the function and misrepresents its behaviour.

**10.11** Use signs with critical values \(-1,2\). The solution is \(\boxed{x<-1\text{ or }x>2}\); \(-1\) is undefined and 2 gives zero.

**10.12** \(A(20)=200+300=\boxed{\text{₦}500}\) per item. As n increases, the fixed-cost share decreases towards zero, so average cost approaches **₦200 per item**, from above.

**10.13** \(120/40=\boxed{3\text{ hours}}\). As positive v approaches zero, predicted time increases without bound; v = 0 is not permitted.

**10.14** \(\boxed{x=2}\).

**10.15** The quotient is nonpositive on \(\boxed{-3<x\le2}\). Exclude denominator zero and include numerator zero.

**10.16** Domain excludes \(\boxed{1,-2}\). Simplified \(1/(x+2)\): vertical asymptote \(\boxed{x=-2}\), hole \(\boxed{(1,1/3)}\).

**10.17** At zero, \(\boxed0\).

**10.18** \(\boxed{y\ne3}\).

**10.19** For example, \(\boxed{p(x)=(x+1)(x-2)^2}\).

**10.20** Simplify to \(x+1\) but exclude 1. Thus \(\boxed{x\ge-1,\ x\ne1}\). The missing point is \((1,2)\).
