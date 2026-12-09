# 5. Interpolation I: Polynomial Interpolation and Its Error

**Starting point:** Functions, polynomials, and Taylor's theorem from Volumes 3 and 7.

**Destination:** Build the interpolating polynomial in Lagrange and Newton forms, apply the error term, and explain why equally spaced high-degree interpolation fails (Runge's phenomenon).

## Readiness check

- **5.R1:** Find the degree of \(p(x)=2x^3-x+5\) and its leading coefficient.
- **5.R2:** Evaluate the Lagrange basis \(\ell_0(x)\) for nodes \(0,1,2\) at \(x=0.5\).
- **5.R3:** State Taylor's theorem with Lagrange remainder for a function expanded at \(a\).

## 5.1 The interpolation problem

Given distinct nodes \(x_0,\dots,x_n\) and values \(y_i=f(x_i)\), find a polynomial \(p\) of degree at most \(n\) with \(p(x_i)=y_i\) for all \(i\). Existence and uniqueness follow from linear algebra (the Vandermonde system has a unique solution when nodes are distinct): there is exactly one such polynomial. Interpolation is exact at the nodes by construction; everywhere else it is an approximation whose quality Chapter 5 quantifies and Chapter 6 repairs.

## 5.2 Lagrange form

Define basis polynomials

\[
\ell_i(x)=\prod_{j\ne i}\frac{x-x_j}{x_i-x_j},
\]

each of degree \(n\) with \(\ell_i(x_j)=\delta_{ij}\). Then

\[
p(x)=\sum_{i=0}^{n} y_i\,\ell_i(x).
\]

Lagrange form is transparent but numerically clumsy: adding a node rebuilds everything, and the products overflow or lose precision for large \(n\). It is the right form for proofs and small problems.

### Worked example: three points of \(x^2+1\)

Nodes \(0,1,2\) with values \(1,2,5\). At \(x=1.5\):

\[
\ell_0=\frac{(1.5-1)(1.5-2)}{(0-1)(0-2)}=\frac{(0.5)(-0.5)}{2}=-0.125,
\]
\[
\ell_1=\frac{(1.5-0)(1.5-2)}{(1-0)(1-2)}=\frac{(1.5)(-0.5)}{-1}=0.75,\qquad
\ell_2=\frac{(1.5)(0.5)}{(2)(1)}=0.375.
\]

\[
p(1.5)=(-0.125)(1)+(0.75)(2)+(0.375)(5)=-0.125+1.5+1.875=3.25=1.5^2+1.
\]

Exact, as it must be: \(x^2+1\) has degree \(2\) and three nodes determine it completely.

## 5.3 Newton form and divided differences

Writing \(p\) in nested factored form,

\[
p(x)=c_0+c_1(x-x_0)+c_2(x-x_0)(x-x_1)+\cdots+c_n(x-x_0)\cdots(x-x_{n-1}),
\]

the coefficients \(c_k\) are **divided differences** \(f[x_0,\dots,x_k]\), computable by the recursive table

\[
f[x_i,x_j]=\frac{f(x_j)-f(x_i)}{x_j-x_i},\qquad
f[x_0,\dots,x_k]=\frac{f[x_1,\dots,x_k]-f[x_0,\dots,x_{k-1}]}{x_k-x_0}.
\]

Nested evaluation (Horner's scheme for this basis) is stable and incremental: a new node appends one term without disturbing the old ones. For a polynomial of degree \(m\le n\), divided differences of order \(>m\) are exactly zero — a useful exactness check.

### Worked example: divided differences for \(x^2+1\)

Values \(1,2,5\) at \(0,1,2\). First differences: \((2-1)/1=1\), \((5-2)/1=3\). Second divided difference: \((3-1)/2=1\). Hence

\[
p(x)=1+1\cdot x+1\cdot x(x-1)=x^2+1,
\]

recovering the function.

:::figure lagrange-interpolation
A quadratic through three data points. The interpolant matches the data exactly at the nodes; between nodes its accuracy depends on the function's smoothness and the product \(\prod(x-x_i)\), quantified by the error term below.

:::

## 5.4 The error term

**Theorem (stated; proof uses Rolle's theorem on the auxiliary function \(f-p\) vanishing at \(n+2\) points).** If \(f\) is \((n+1)\) times differentiable, then for each \(x\) there is a \(\xi\) between the extreme nodes and \(x\) with

\[
f(x)-p(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}\prod_{i=0}^{n}(x-x_i).
\]

Two lessons hide in the formula. First, the error is governed by the *product* of distances to the nodes, which is small between clustered nodes and large outside them (extrapolation again). Second, the factor \(f^{(n+1)}(\xi)/(n+1)!\) can grow with \(n\) and overwhelm the shrinking product — the mechanism of Runge's phenomenon.

### Worked example: interpolating \(e^x\)

Nodes \(0,1,2\), values \(1,e,e^2\). At \(x=1.5\) the interpolant gives \(p(1.5)\approx4.6846\) against \(e^{1.5}\approx4.4817\): error \(-0.203\) (the interpolant overshoots). The bound: \(|f'''|=e^\xi\le e^2\) on \([0,2]\), and \(|(1.5)(0.5)(-0.5)|=0.375\), so

\[
|f-p|\le\frac{e^2}{6}\cdot0.375\approx0.462,
\]

which contains the true error \(0.203\). Bounds are worst-case; the true error is typically smaller.

## 5.5 Runge's phenomenon

Interpolate \(f(x)=1/(1+25x^2)\) on \([-1,1]\) at \(n+1\) equally spaced nodes. At degree \(10\) the maximum error is already about \(1.9\); at degree \(20\) it exceeds \(50\); at degree \(40\) it exceeds \(10^{5}\) — *more* nodes make it worse, with wild oscillations near the ends. The culprit is the product term: equally spaced nodes leave the ends' (consequential) regions with huge products, and \(f^{(n+1)}\) grows because \(f\) has poles at \(x=\pm i/5\) in the complex plane (the mechanism is stated here without complex analysis).

The cure is node placement: **Chebyshev nodes** \(x_k=\cos\frac{(2k+1)\pi}{2(n+1)}\) cluster near the ends, minimise the maximum product term on \([-1,1]\), and restore convergence (degree \(20\): max error \(\approx0.015\); degree \(40\): \(\approx3\times10^{-4}\)). For smooth functions on an interval, Chebyshev interpolation converges geometrically. Equally spaced polynomial interpolation, by contrast, is a trap: it is the single most replicated numerical blunder in student work.

:::figure runge-phenomenon
Equally spaced interpolation of \(1/(1+25x^2)\) at degree \(10\) already oscillates badly near \(\pm1\), and worsens with degree. Chebyshev-distributed nodes (not shown) converge instead. The data are perfectly smooth; the failure is purely the node placement.

:::

### Guided practice

- **5.G1:** Interpolate \((0,1),(1,2),(2,5)\) at \(x=3\) using the Newton form \(x^2+1\). Comment on extrapolation.
- **5.G2:** Compute the divided-difference table for values \(2,3,6\) at \(x=0,1,2\) and write \(p(x)\).

## Chapter summary

One polynomial of degree at most \(n\) passes through \(n+1\) points. Lagrange form explains it; Newton form computes it; the error term \(f^{(n+1)}(\xi)\prod(x-x_i)/(n+1)!\) judges it. Equally spaced nodes at high degree diverge (Runge), while Chebyshev nodes converge. Local, low-degree interpolation never has this problem — Chapter 6 exploits that.

## Independent exercises

### A. Fluency

- **5.01:** Find the linear interpolant through \((0,0),(2,6)\) and evaluate at \(x=1\).
- **5.02:** Compute \(\ell_1(0.5)\) for nodes \(0,1,2\).
- **5.03:** Divided differences: values \(1,3,7\) at \(0,1,2\); find \(f[0,1]\), \(f[1,2]\), \(f[0,1,2]\).
- **5.04:** State the interpolation error term.
- **5.05:** Interpolate \((0,2),(1,3)\) linearly; value at \(x=2\)?
- **5.06:** Why are distinct nodes essential?

### B. Understanding

- **5.07:** Explain why degree \(n\) is forced by \(n+1\) points, not chosen.
- **5.08:** Why does the error term blow up outside the node interval? Connect to extrapolation.
- **5.09:** In what sense is Chebyshev placement optimal for the product term?

### C. Error analysis

- **5.10:** A learner interpolates \(1/(1+25x^2)\) at \(50\) equally spaced points and trusts the result. Diagnose.
- **5.11:** A learner uses degree-\(30\) interpolation of noisy data and fits every point exactly. What goes wrong between nodes?

### D. Applications

- **5.12:** A table gives \(e^x\) at \(0,1,2\). Estimate \(e^{0.5}\) by quadratic interpolation and compare with \(e^{0.5}\approx1.6487\).
- **5.13:** Temperature is sampled hourly; a quadratic through three readings estimates the half-hour value. When is this trustworthy?
- **5.14:** Steam-table interpolation between tabulated pressures is usually linear. Justify with the error term.

### E. Transfer and review

- **5.15:** Show that if \(f\) is a polynomial of degree \(\le n\), interpolation at \(n+1\) nodes is exact.
- **5.16:** Bound the error of linear interpolation of \(\sqrt{x}\) on \([1,4]\) at \(x=2\) using \(|f''|\le1/4\).
- **5.17:** Compute the Newton form for \((0,0),(1,1),(3,9)\) and identify the function.
- **5.18:** Why do divided differences of order \(>m\) vanish for a degree-\(m\) polynomial? (One sentence.)
- **5.19:** For nodes \(0,1,2\) and \(f=e^x\), evaluate the error bound at \(x=1.5\) and compare with the true error \(0.203\).

### F. Optional challenge

- **5.20:** Show that adding a node equal to an existing polynomial's graph point leaves the interpolant unchanged. (Use uniqueness.)

<!-- SOLUTIONS -->

**5.R1** Degree \(\boxed{3}\), leading coefficient \(\boxed{2}\).

**5.R2** \(\ell_0(0.5)=(0.5-1)(0.5-2)/((0-1)(0-2))=(0.75)/2=\boxed{0.375}\).

**5.R3** \(f(x)=T_n(x)+\dfrac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}\) for some \(c\) between \(a\) and \(x\).

**5.G1** \(p(3)=10\). This is extrapolation (outside \([0,2]\)); here it happens to be exact because \(f\) *is* \(x^2+1\), but in general extrapolated values inherit the product term's growth.

**5.G2** First differences: \(1,3\). Second: \((3-1)/2=1\). So \(p(x)=2+x+x(x-1)=\boxed{x^2+2}\) (check: values \(2,3,6\) at \(0,1,2\) ✓).

**5.01** \(p(x)=3x\); \(p(1)=\boxed{3}\).

**5.02** \(\ell_1(0.5)=(0.5)(0.5-2)/((1)(-1))=(0.5)(-1.5)/(-1)=\boxed{0.75}\).

**5.03** \(f[0,1]=2\), \(f[1,2]=4\), \(f[0,1,2]=(4-2)/2=\boxed{1}\).

**5.04** \(f(x)-p(x)=\dfrac{f^{(n+1)}(\xi)}{(n+1)!}\prod_i(x-x_i)\) for some \(\xi\) in the relevant interval.

**5.05** \(p(x)=2+x\); \(p(2)=\boxed{4}\) (extrapolation).

**5.06** Coincident nodes make the Vandermonde system singular: \(\ell_i\) would divide by zero, and no function (single-valued) can take two values at one point.

**5.07** \(n+1\) conditions (values at nodes) determine \(n+1\) coefficients of a degree-\(n\) polynomial uniquely. Lower degree generally cannot fit; higher degree is not unique.

**5.08** Outside \([x_0,x_n]\) every factor \(|x-x_i|\) exceeds the interval-scale values and grows with distance; the product term grows rapidly, especially at high degree.

**5.09** Chebyshev nodes minimise \(\max_{[-1,1]}\prod|x-x_i|\) over all node choices (scaled Chebyshev polynomial property, stated without proof).

**5.10** Runge's phenomenon: equally spaced high-degree interpolation diverges near the ends; at degree \(50\) the interpolant is useless away from the centre despite exact fits at nodes.

**5.11** The polynomial wiggles between nodes tracking noise — overfitting. Exact fit at data points says nothing off the points; with equispaced nodes the error term explodes.

**5.12** \(\ell_0,\ell_1,\ell_2\) at \(0.5\): \(0.375,0.75,-0.125\). Estimate \(=0.375(1)+0.75(e)-0.125(e^2)\approx0.375+2.0386-0.9236=\boxed{1.490}\). True \(1.6487\): error \(\approx-0.159\). (Quadratic through widely spaced points is crude; denser tables help.)

**5.13** Trustworthy when temperature is smooth and readings are dense relative to its variation; the error term is \(O(h^3 f''')\) for three-point local interpolation. Distrust near fronts or sensor faults.

**5.14** Linear interpolation error is \(f''(\xi)(x-x_0)(x-x_1)/2\); over a small tabulated step \(h\) this is \(O(h^2)\), tiny when tables are dense and \(f\) is smooth there.

**5.15** \(f-p\) is a polynomial of degree \(\le n\) vanishing at \(n+1\) distinct points, hence identically zero. (Uniqueness.)

**5.16** Error \(=|f''(\xi)|\,|(2-1)(2-4)|/2\le(1/4)(2)/2=\boxed{0.25}\). True error: \(\sqrt2-4/3\approx0.081\), within bound.

**5.17** Differences: \(1\), \(4\); second: \((4-1)/3=1\). \(p(x)=x+x(x-1)=\boxed{x^2}\).

**5.18** The \((m+1)\)-th finite difference of a degree-\(m\) polynomial telescopes to zero because each differencing lowers the degree.

**5.19** Bound \(\approx\boxed{0.462}\) (Chapter 5.4); true error \(\approx0.203\), inside the bound. Bounds are worst-case guarantees, not predictions.

**5.20** The old interpolant (degree \(\le n\)) passes through the \(n+2\) points consisting of the original \(n+1\) nodes plus the new graph point. By uniqueness for degree \(\le n+1\) at \(n+2\) points, it coincides with the new interpolant: adding a point already on the polynomial changes nothing.
