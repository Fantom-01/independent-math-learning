# 6. Interpolation II: Splines, Monotonicity, and Extrapolation

**Starting point:** Polynomial interpolation and its error term from Chapter 5.

**Destination:** Use piecewise polynomials that stay local and stable, impose smoothness with cubic splines, preserve monotonicity when the data demand it, and refuse to extrapolate.

## Readiness check

- **6.R1:** Find the linear interpolant on \([1,4]\) through \((1,1),(4,2)\) and its value at \(x=2\).
- **6.R2:** State the error bound for linear interpolation on an interval of width \(h\).
- **6.R3:** What does \(f''\) measure, and what sign means concave down?

## 6.1 Piecewise linear: local and honest

Connect consecutive data points by line segments. On each panel \([x_i,x_{i+1}]\) the error is the Chapter 5 term with \(n=1\):

\[
|f(x)-p(x)|\le\frac{h^2}{8}\max|f''|
\]

(the maximum of \(|(x-x_i)(x-x_{i+1})|\) on the panel is \(h^2/4\), divided by \(2!\)). Doubling the density quarters the error: second-order convergence, everywhere local. The interpolant is continuous but has corners; derivatives jump at nodes. For tabulated functions this is often exactly right.

### Worked example: square root between \(1\) and \(4\)

Linear interpolation gives \(p(2)=1+\tfrac13(2-1)=\tfrac43\approx1.333\), against \(\sqrt2\approx1.4142\): error \(0.0809\). The bound: \(f''(x)=-1/(4x^{3/2})\), \(|f''|\le1/4\) on \([1,4]\), \(h=3\), so error \(\le\frac{9}{8}\cdot\frac14=0.281\). The bound is safe; the true error is smaller. Refining the table near \(1\) (where curvature is high) helps more than refining near \(4\) — adaptivity in miniature.

## 6.2 Cubic splines: smoothness without global polynomials

A **cubic spline** is piecewise cubic, continuous with continuous first and second derivatives at the knots. Imposing \(C^2\) smoothness at \(n-1\) interior knots plus two boundary conditions determines the spline uniquely (stated without proof; the system is tridiagonal and diagonally dominant — Chapter 10 explains why that matters). Standard boundary choices:

- **Natural spline:** \(S''(x_0)=S''(x_n)=0\). No derivative data needed; second-order accurate at boundaries.
- **Clamped spline:** \(S'(x_0),S'(x_n)\) prescribed. Best when endpoint slopes are known.

Error: \(O(h^4)\) for the clamped spline on smooth functions (stated without proof), versus \(O(h^2)\) for linear. Locality is the point: changing one data value perturbs the spline mainly nearby, and there is no Runge phenomenon because degree stays \(3\) while panels multiply.

### Worked example: natural spline through \((0,0),(1,1),(2,0)\)

With unit spacing, symmetry gives second derivatives \(M_0=M_2=0\) at the ends and \(M_1=-3\) in the middle (from the moment equation \(M_0+4M_1+M_2=6(y_0-2y_1+y_2)=-12\)). On \([0,1]\),

\[
S(x)=\frac{(1-x)^3M_0+x^3M_1}{6}+\Bigl(y_0-\frac{M_0}{6}\Bigr)(1-x)+\Bigl(y_1-\frac{M_1}{6}\Bigr)x
=1.5x-0.5x^3.
\]

Check: \(S(0)=0\), \(S(1)=1\), \(S''(x)=-3x\) gives \(S''(1)=-3=M_1\). At \(x=0.5\): \(S=0.6875\). The mirror piece on \([1,2]\) completes a smooth hill. A single quadratic through the three points would give \(2x-x^2\), value \(0.75\) at \(0.5\) — global polynomials and splines already disagree visibly with just three points.

:::figure spline-comparison
Linear segments, the unique quadratic, and the natural cubic spline through \((0,0),(1,1),(2,0)\). The spline is \(C^2\)-smooth and stays local; the quadratic is a single global object. With more points the quadratic version of this picture develops Runge oscillations, the spline does not.

:::

## 6.3 Monotonicity: when smoothness lies

A cubic spline through monotone data need not be monotone: it can overshoot between points, inventing maxima and minima that the data exclude. Where monotonicity is a physical constraint (cumulative quantities, concentrations), use a **monotone piecewise cubic Hermite** interpolant (PCHIP): slopes at knots are chosen (e.g. by a weighted harmonic mean of neighbouring secants) so each panel preserves monotonicity. The price is lower smoothness (\(C^1\) only) and lower order where data are steep. The choice is modelling, not taste: state the constraint, then pick the interpolant that respects it.

## 6.4 Extrapolation: the warning label

Every formula in Chapters 5–6 is an interpolation theorem: the error term's product \(\prod(x-x_i)\) grows *outside* the node interval, and no bound controls behaviour where there is no data. Extrapolated values are guesses dressed as computations. Polynomial extrapolation is the most dangerous because high-degree terms dominate far out; even linear extrapolation assumes a trend persists, which is a modelling claim, not a theorem. Rule of this book: **interpolation is computation; extrapolation is speculation** — label it, bound it with physics if you must, and never silently extend a spline.

:::figure extrapolation-danger
Inside the data interval, interpolation error is controlled by panel width and smoothness. Outside, the error term's product grows without bound and the curves fan out: several interpolants agreeing on all data disagree arbitrarily beyond it. Nothing in the data chooses among them.

:::

### Guided practice

- **6.G1:** Linear-interpolate \(\ln x\) at \(x=2\) from \((1,0),(4,\ln4)\); compare with \(\ln2\).
- **6.G2:** For the natural spline of Section 6.2, verify \(S'(1)\) from both pieces agrees.

## Chapter summary

Piecewise linear interpolation converges at \(O(h^2)\) and never surprises globally. Cubic splines add \(C^2\) smoothness at \(O(h^4)\) (clamped) while staying local, at the cost of possible overshoot; monotone Hermite variants sacrifice smoothness to respect shape constraints. Extrapolation is uncontrolled by any of these theories and must be labelled as modelling speculation.

## Independent exercises

### A. Fluency

- **6.01:** Linear interpolant through \((0,1),(1,3)\) at \(x=0.5\).
- **6.02:** State the two standard cubic-spline boundary conditions.
- **6.03:** Error order of piecewise linear interpolation as \(h\to0\).
- **6.04:** For the Section 6.2 spline, evaluate \(S(0.5)\) on \([1,2]\)'s piece by symmetry.
- **6.05:** Why is a spline called \(C^2\)?
- **6.06:** Give one quantity where monotonicity of the interpolant is mandatory.

### B. Understanding

- **6.07:** Explain why splines avoid Runge's phenomenon.
- **6.08:** What do you pay for monotone (PCHIP) interpolation relative to a cubic spline?
- **6.09:** Why is extrapolation from a spline still speculation even though the spline is smooth?

### C. Error analysis

- **6.10:** A learner's spline through monotone cumulative data dips below zero between points. Diagnose and fix.
- **6.11:** A learner extrapolates a quadratic fit \(10\) table-widths out and reports six digits. Correct the practice.

### D. Applications

- **6.12:** A dosing table is sampled every \(5\) minutes. Between samples, linear vs spline: what decides?
- **6.13:** GPS tracks are interpolated for rendering. Which interpolant respects "speed never negative"? Why?
- **6.14:** Census counts (nonnegative, increasing then flattening) are interpolated for a report. Choose and justify an interpolant.

### E. Transfer and review

- **6.15:** Verify the moment equation \(M_0+4M_1+M_2=-12\) for Section 6.2 from the \(C^2\) condition at \(x=1\).
- **6.16:** Bound linear-interpolation error for \(e^x\) on \([0,1]\) at \(x=0.5\) using \(|f''|\le e\); compare with the true error of the chord value \((1+e)/2\).
- **6.17:** Show the natural spline piece \(1.5x-0.5x^3\) has \(S''(0)=0\). Why is that the "natural" condition?
- **6.18:** A clamped spline needs what extra data? Where would you get it physically?
- **6.19:** Two splines through the same data with different boundary conditions: where do they differ most, and why?

### F. Optional challenge

- **6.20:** Explain why a cubic spline's coefficient system is tridiagonal, and conjecture its solution cost using Chapter 10's operation counts.

<!-- SOLUTIONS -->

**6.R1** \(p(x)=1+(x-1)/3\); \(p(2)=\boxed{4/3}\).

**6.R2** \(|f-p|\le\frac{h^2}{8}\max|f''|\) on the panel.

**6.R3** \(f''\) is the rate of change of slope (curvature sign); concave down means \(\boxed{f''<0}\).

**6.G1** \(p(2)=\ln4/3\approx0.4621\); true \(\ln2\approx0.6931\); error \(\approx-0.231\). Wide panels on a curving function are crude.

**6.G2** Left piece: \(S'(x)=1.5-1.5x^2\), \(S'(1)=0\). Right piece by symmetry is the mirror, derivative also \(0\) at \(x=1\). \(C^1\) holds (indeed this symmetric example has a flat top).

**6.01** \(p(0.5)=1+2(0.5)=\boxed{2}\).

**6.02** Natural: \(S''=0\) at both ends. Clamped: \(S'\) prescribed at both ends.

**6.03** \(\boxed{O(h^2)}\).

**6.04** By symmetry \(S(1.5)=\boxed{0.6875}\).

**6.05** The spline and its first two derivatives are continuous at every knot.

**6.06** Any cumulative quantity (total dose delivered, cumulative rainfall): an interpolant must not decrease or go negative between readings.

**6.07** Degree is fixed at \(3\); refinement adds panels, not degree. The error term per panel is \(O(h^4)\) with local \(h\), and no global product term grows.

**6.08** Smoothness drops from \(C^2\) to \(C^1\), and order drops where slopes are limited. You gain guaranteed shape preservation.

**6.09** Smoothness is a property *between* knots. Outside the data range there are no knots constraining the curve; the error product grows and different extensions diverge.

**6.10** Cubic splines can overshoot monotone data. Fix: monotone Hermite (PCHIP) interpolation, accepting \(C^1\) smoothness.

**6.11** Extrapolation is uncontrolled: the error term's product at that distance is astronomically large. Report the extrapolation as a modelling assumption with a physically justified bound, or do not extrapolate.

**6.12** Smoothness of the underlying quantity and required accuracy: smooth PK curves justify splines; abrupt dosing events favour linear (no overshoot).

**6.13** A monotone interpolant for the cumulative-distance-like track coordinate, or linear. A plain cubic spline can reverse direction between samples (negative instantaneous speed along the track), which rendering may show as a glitch.

**6.14** Monotone Hermite: counts are nonnegative and the trend (rising, then flattening) is shape information a report must not violate. A natural spline could dip or overshoot.

**6.15** For unit spacing the moment (C²-continuity) equation at the interior knot is \(M_0+4M_1+M_2=6(y_0-2y_1+y_2)=6(0-2+0)=-12\). Natural ends give \(M_0=M_2=0\), hence \(M_1=-3\) — matching \(S''(1^-)=-3\) from the left piece \(1.5x-0.5x^3\), as C² continuity requires.

**6.16** Bound: \(h^2/8\cdot e=e/8\approx0.340\) on \([0,1]\). True: chord at \(0.5\) is \((1+e)/2\approx1.859\); \(e^{0.5}\approx1.649\); error \(\approx0.210\), inside the bound.

**6.17** \(S''(x)=-3x\), so \(S''(0)=0\). "Natural" = the spline behaves like a physical flexible ruler (zero bending moment) at the ends (analogy; the condition is a choice).

**6.18** Endpoint slopes \(S'(x_0),S'(x_n)\); physically from measured rates (e.g. initial/final flow rates) or an asymptotic condition.

**6.19** Near the boundaries: boundary conditions are local constraints whose influence decays into the interior (for the tridiagonal moment system). Far inside, both splines nearly coincide.

**6.20** Each panel's coefficients involve only neighbouring knot moments \(M_{i-1},M_i,M_{i+1}\), giving three diagonals. Elimination on a tridiagonal system is \(O(n)\) operations (Chapter 10 counts \(O(n^3)\) for dense systems; sparsity is the saving).
