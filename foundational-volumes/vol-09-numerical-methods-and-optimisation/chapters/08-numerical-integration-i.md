# 8. Numerical Integration I: Newton–Cotes Rules

**Starting point:** Riemann sums and error bounds from Volume 7, Chapter 15 (revisited here with rates and practice).

**Destination:** Apply composite trapezoid, midpoint, and Simpson rules; prove their error orders; choose the panel count for a target tolerance.

## Readiness check

- **8.R1:** Write the composite trapezoid rule for \(n\) panels on \([a,b]\).
- **8.R2:** Evaluate \(\int_0^2 x^2\,dx\).
- **8.R3:** For \(f(x)=1/x\) on \([1,2]\), bound \(|f''(x)|\).

## 8.1 Panels and weights

Divide \([a,b]\) into \(n\) panels of width \(h=(b-a)/n\). On each panel, replace \(f\) by a low-degree polynomial through sampled values and integrate it exactly. Trapezoid uses a line (degree \(1\), nodes at endpoints); Simpson uses a parabola through three nodes (degree \(2\), \(n\) even). Composite versions sum the panels; interior nodes are shared, giving the familiar weight patterns \(1,2,2,\dots,2,1\) (trapezoid) and \(1,4,2,4,\dots,4,1\) (Simpson):

\[
T_n=\frac h2\bigl[f_0+2f_1+\cdots+2f_{n-1}+f_n\bigr],\qquad
S_n=\frac h3\bigl[f_0+4f_1+2f_2+\cdots+4f_{n-1}+f_n\bigr].
\]

Geometrically, trapezoid tiles the region under the curve with trapezoids; Simpson tiles it with parabolic panels that hug curvature.

:::figure trapezoid-panels
Trapezoid panels join sample points with chords; Simpson panels join them with parabolas. For the convex \(x^2\) shown, chords lie above the curve (trapezoid overestimates) while the parabola matches exactly.

:::

## 8.2 Error formulas and orders

**Theorem (stated with the Euler–Maclaurin / Taylor argument sketched in Volume 7).** If \(|f''|\le K_2\) and \(|f^{(4)}|\le K_4\) on \([a,b]\),

\[
|E_T|\le\frac{K_2(b-a)^3}{12n^2},\qquad
|E_M|\le\frac{K_2(b-a)^3}{24n^2},\qquad
|E_S|\le\frac{K_4(b-a)^5}{180n^4}.
\]

Trapezoid and midpoint are second-order (\(O(h^2)=O(n^{-2})\)); Simpson is fourth-order (\(O(n^{-4})\)). Simpson is exact for cubics — a degree-of-exactness bonus from symmetry. Midpoint's constant is half trapezoid's, and trapezoid and midpoint errors have opposite signs for convex \(f\) (trapezoid overestimates, midpoint underestimates). Panel by panel, this gives Simpson's rule algebraically: on one Simpson panel, \(S=(2M+T)/3\) where \(M\) is the panel midpoint rule and \(T\) the single-panel trapezoid rule on the same panel (so the composite identity uses one midpoint and one panel-trapezoid per Simpson panel). These bounds need derivative bounds on the *whole* interval: a single spike in \(f^{(4)}\) voids the warranty.

### Worked example: \(\int_0^1 e^{-x^2}dx\) (no elementary antiderivative)

Exact value \(\approx0.746824\). Composited rules:

| \(n\) | \(T_n\) error | \(S_n\) error |
|---|---|---|
| 4 | \(-3.84\times10^{-3}\) | \(+3.12\times10^{-5}\) |
| 8 | \(-9.59\times10^{-4}\) | \(+1.99\times10^{-6}\) |
| 16 | \(-2.40\times10^{-4}\) | \(+1.25\times10^{-7}\) |

Trapezoid errors quarter as \(n\) doubles (\(O(n^{-2})\)); Simpson's shrink by \(\approx16\) (\(O(n^{-4})\)). Reading the ratios *is* measuring the order — Section 8.3 formalises this.

:::figure quadrature-convergence
Log-log error plots for trapezoid (\(n^{-2}\)), midpoint (\(n^{-2}\), half the constant), and Simpson (\(n^{-4}\)) on \(\int_0^1e^{-x^2}dx\). Straight lines of slopes \(-2\) and \(-4\) confirm the orders; the table above gives the numbers behind the lines.

:::

## 8.3 Measuring order and extrapolating

With errors \(E_n\) at \(n\) and \(2n\) panels, the observed order is \(p\approx\log_2|E_n/E_{2n}|\). Ratios near \(4\) confirm second order; near \(16\), fourth. If the ratio is near \(1\), something is wrong: a singularity, a discontinuity in a derivative, or roundoff floor (Chapter 9).

**Richardson extrapolation** for trapezoid: \(T_{2n}\) has error \(C/(2n)^2\); eliminating it,

\[
I\approx\frac{4T_{2n}-T_n}{3},
\]

which is essentially Simpson's rule in disguise when grids nest. Extrapolation is how adaptive codes (Chapter 9) estimate error cheaply: compare two resolutions, and the *difference* estimates the error of the finer one.

## 8.4 Choosing \(n\) for a tolerance

From \(|E_T|\le K_2(b-a)^3/(12n^2)<\tau\), solve \(n>\sqrt{K_2(b-a)^3/(12\tau)}\). Worked: \(f(x)=1/x\) on \([1,2]\), \(K_2=\max|2/x^3|=2\), tolerance \(10^{-3}\): \(n>\sqrt{2/(12\times10^{-3})}\approx12.9\), so \(n\ge13\) panels *guarantee* the bound (the true error will be much smaller; guarantees are worst-case).

### Guided practice

- **8.G1:** Trapezoid with \(n=4\) for \(\int_0^2x^2dx\); compare with \(8/3\).
- **8.G2:** Simpson with \(n=4\) for \(\int_0^1e^{-x^2}dx\) using values \(1,0.9394,0.7788,0.5698,0.3679\).

## Chapter summary

Composite trapezoid and midpoint are \(O(h^2)\); Simpson is \(O(h^4)\) and exact for cubics. Error bounds require global derivative bounds and give worst-case guarantees. Observed error ratios measure the order in practice, and Richardson extrapolation converts two resolutions into an improved estimate plus an error estimate. Singularities break the orders — next chapter.

## Independent exercises

### A. Fluency

- **8.01:** Trapezoid \(n=2\) for \(\int_0^2x\,dx\) (exact \(2\)).
- **8.02:** Simpson \(n=2\) for \(\int_0^2x^3dx\) (exact \(4\)).
- **8.03:** State Simpson's order and degree of exactness.
- **8.04:** Midpoint \(n=2\) for \(\int_0^2x^2dx\).
- **8.05:** Write \(S_n\) in terms of \(M_n,T_n\) and verify the identity's source.
- **8.06:** Error bound for trapezoid, \(\int_1^2dx/x\), \(n=10\), \(K_2=2\).

### B. Understanding

- **8.07:** Why is Simpson exact for cubics though built from parabolas?
- **8.08:** Why do trapezoid and midpoint errors have opposite signs for convex \(f\)?
- **8.09:** What does an observed error ratio near \(1\) under refinement tell you?

### C. Error analysis

- **8.10:** A learner applies Simpson to \(|x|^{1/2}\)-type integrand and claims \(O(h^4)\). Diagnose.
- **8.11:** A learner doubles \(n\) a thousandfold, sees no improvement, and concludes the integral is wrong. What floor has been reached?

### D. Applications

- **8.12:** Estimate \(\int_0^1e^{-x^2}dx\) by trapezoid \(n=4\) (values in 8.G2 data) and give the error vs \(0.746824\).
- **8.13:** A velocity table sampled every second is integrated by trapezoid. What error order, and what assumption?
- **8.14:** Choose \(n\) guaranteeing Simpson error \(<10^{-6}\) for \(\int_0^1e^{-x^2}dx\) using \(K_4\le12\) (bound \(|f^{(4)}|\le12\) on \([0,1]\)).

### E. Transfer and review

- **8.15:** Show \(S_n=(2M_n+T_n)/3\) panelwise for one Simpson panel.
- **8.16:** From the Chapter 8.2 table, estimate trapezoid's observed order between \(n=4\) and \(8\).
- **8.17:** Richardson extrapolate \(\int_0^1e^{-x^2}dx\) from \(T_4,T_8\) (values \(0.7429841,0.7458656\)); compare with exact.
- **8.18:** Why does the trapezoid bound fail if \(f''\) is unbounded at an endpoint?
- **8.19:** Simpson needs even \(n\). State a remedy for odd requirements.

### F. Optional challenge

- **8.20:** For \(f(x)=x^4\) on \([0,1]\), compute Simpson \(S_2\) and its error; verify the \(K_4\) bound is attained up to the stated constant.

<!-- SOLUTIONS -->

**8.R1** \(T_n=\frac h2[f_0+2f_1+\cdots+2f_{n-1}+f_n]\), \(h=(b-a)/n\).

**8.R2** \(\boxed{[x^3/3]_0^2=8/3}\).

**8.R3** \(f''(x)=2/x^3\le\boxed{2}\) on \([1,2]\).

**8.G1** \(h=0.5\): \(T_4=0.25[0+2(0.25)+2(1)+2(2.25)+4]=0.25(11)=\boxed{2.75}\). Error \(+1/12\approx0.0833\) vs \(8/3\).

**8.G2** \(h=0.25\): \(S_4=\frac{0.25}{3}[1+4(0.9394)+2(0.7788)+4(0.5698)+0.3679]\approx\boxed{0.74686}\). Error \(\approx+3.1\times10^{-5}\) vs \(0.746824\).

**8.01** \(T_2=\frac12[0+2(1)+2]=\boxed{2}\) (exact for linears).

**8.02** \(S_2=\frac13[0+4(1)+8]=\boxed{4}\) — exact, as cubics promise.

**8.03** Order \(\boxed{O(h^4)}\); exact for polynomials of degree \(\le3\).

**8.04** Midpoints \(0.5,1.5\), width \(1\): \(0.25+2.25=\boxed{2.5}\). Error \(-1/6\) vs \(8/3\): underestimate, as convexity predicts.

**8.05** \(\boxed{S=(2M+T)/3\text{ panelwise}}\): on one panel of half-width \(h\), \(M=2hf(m)\) and the single-panel trapezoid is \(T=h(f_0+f_2)\); then \((2M+T)/3=\frac{h}{3}(f_0+4f(m)+f_2)\), Simpson's weights \(1,4,1\).

**8.06** \(|E_T|\le2/ (12\cdot100)=\boxed{1/600\approx1.67\times10^{-3}}\).

**8.07** Symmetry: the parabola through three points of a cubic differs from the cubic by a multiple of \((x-x_0)(x-x_1)(x-x_2)\), whose integral over the symmetric panel vanishes. Hence exactness extends one degree (algebraic fact; proof by the error term's odd symmetry).

**8.08** Trapezoid chords lie above a convex curve (overestimates); the midpoint tangent-based rectangle lies below (underestimates). Opposite signs, midpoint half the magnitude.

**8.09** The assumed order is broken — likely a singularity or nonsmooth point inside the interval, or the roundoff floor. Refinement theory requires smoothness the function lacks.

**8.10** \(f^{(4)}\) blows up at the singularity: the \(O(h^4)\) bound is void. Observed order drops (Chapter 9 treats singular integrands properly).

**8.11** The roundoff floor: with astronomically many panels, accumulated rounding \(\sim n\varepsilon\) (or worse) dominates truncation. Finer is no longer better.

**8.12** \(T_4\approx0.7429841\); error \(\approx\boxed{-3.84\times10^{-3}}\) vs \(0.746824\).

**8.13** \(O(h^2)\) trapezoid assuming velocity is smooth (\(C^2\)) between samples; kinks at gear changes degrade it locally.

**8.14** Need \(12/(180n^4)<10^{-6}\): \(n^4>12/(180\times10^{-6})=66666.7\), \(n>16.07\); Simpson needs even \(n\), so \(\boxed{n=18}\) suffices (guarantee).

**8.15** One panel \([x_0,x_2]\), midpoint \(x_1\), panel half-width \(h\): trapezoid \(T=h(f_0+f_2)\); midpoint over the panel \(M=2h f_1\). \((2M+T)/3=(4hf_1+hf_0+hf_2)/3=\frac{h}{3}(f_0+4f_1+f_2)=S\). ∎

**8.16** Ratio \(3.84\times10^{-3}/9.59\times10^{-4}\approx4.0\); \(\log_2 4=2\). \(\boxed{\text{Order }2}\), as theory says.

**8.17** \(I\approx(4T_8-T_4)/3=(2.9834624-0.7429841)/3\approx\boxed{0.746826}\). Error \(\approx2\times10^{-6}\) vs exact \(0.746824\) — Richardson buys Simpson-level accuracy from trapezoid values.

**8.18** The bound requires \(|f''|\le K_2\) on the whole interval; near an endpoint singularity \(f''\) is unbounded, the Taylor remainder is uncontrolled there, and the observed order drops.

**8.19** Use Simpson on the first \(n-1\) panels plus one trapezoid (or Simpson \(3/8\)) panel for the remainder; or simply round up to the next even \(n\).

**8.20** Nodes \(0,0.5,1\), values \(0,0.0625,1\): \(S_2=\frac{0.5}{3}[0+4(0.0625)+1]=\frac{0.5}{3}(1.25)=\boxed{0.20833}\). Exact \(\int_0^1x^4dx=0.2\); error \(+0.00833\). Bound: \(K_4=24\), \(|E_S|\le24/(180\cdot2^4)=24/2880=0.00833\). The bound is attained exactly for quartics (\(f^{(4)}\) constant). ∎
