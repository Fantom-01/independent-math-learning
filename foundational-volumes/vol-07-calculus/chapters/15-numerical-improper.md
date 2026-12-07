# 15. Numerical Integration, Error, and Improper Integrals

**Starting point:** Riemann sums and the Fundamental Theorem from Chapters 12–14.

**Destination:** Approximate integrals with controlled error claims, recognize when an integral is improper, and decide convergence using limits and comparison.

## Readiness check

- **15.R1:** State the area of a trapezoid with parallel sides \(b_1,b_2\) and height \(h\).
- **15.R2:** Evaluate \(\int_1^\infty x^{-2}\,dx\).
- **15.R3:** Evaluate \(\ln1\).

## 15.1 Why numerical integration

Some functions have no elementary antiderivative: \(e^{-x^2}\) is the standard example. In other problems, the integrand is known only from measurements or a computer model. Numerical integration approximates the definite integral from function values.

All numerical methods return approximations. A decimal answer without an error estimate is incomplete when a precision claim is being made. The goal is not "the exact answer to many digits" but "an answer with a justified bound on the error."

## 15.2 Trapezoid, midpoint, and Simpson rules

Divide \([a,b]\) into \(n\) equal subintervals of width \(h=(b-a)/n\), with nodes \(x_i=a+ih\).

The **trapezoid rule** approximates each panel by a trapezoid:

\[
T_n=\frac h2\left[f(x_0)+2f(x_1)+\cdots+2f(x_{n-1})+f(x_n)\right].
\]

The **midpoint rule** uses the midpoint \(m_i=(x_{i-1}+x_i)/2\):

\[
M_n=h\sum_{i=1}^n f(m_i).
\]

**Simpson's rule** fits a parabola through three consecutive nodes and requires even \(n\):

\[
S_n=\frac h3\left[f(x_0)+4f(x_1)+2f(x_2)+4f(x_3)+\cdots+4f(x_{n-1})+f(x_n)\right].
\]

The pattern of coefficients is \(1,4,2,4,2,\ldots,4,1\).

:::figure trapezoid-simpson
The trapezoid rule joins sample points by straight segments. Simpson's rule uses parabolic panels, which can be much more accurate for smooth functions.
:::

### Worked example: trapezoid rule

For \(f(x)=x^2\) on \([0,2]\) with \(n=2\), \(h=1\) and nodes \(0,1,2\):

\[
T_2=\frac12[0+2(1)+4]=3.
\]

The exact integral is \(8/3\approx2.667\), so \(T_2\) overestimates by \(1/3\). With \(n=4\), the trapezoid value is \(2.75\), closer to \(8/3\). Refinement improves the approximation here, but the error is not zero at any finite \(n\).

### Worked example: Simpson's rule

For the same integral with \(n=2\),

\[
S_2=\frac13[0+4(1)+4]=\frac83,
\]

which is exact. Simpson's rule is exact for polynomials of degree at most three. That special exactness does not extend to all functions.

## 15.3 Error bounds

If \(|f''(x)|\le K\) on \([a,b]\), then

\[
|E_T|\le\frac{K(b-a)^3}{12n^2},
\qquad
|E_M|\le\frac{K(b-a)^3}{24n^2}.
\]

If \(|f^{(4)}(x)|\le K_4\), then for even \(n\),

\[
|E_S|\le\frac{K_4(b-a)^5}{180n^4}.
\]

These are worst-case bounds. The actual error may be much smaller. The bound is only as good as the constant \(K\), which must be justified on the whole interval.

### Worked example: choosing \(n\)

Suppose \(f(x)=1/x\) on \([1,2]\). Then \(f''(x)=2/x^3\), so \(|f''|\le2\) on \([1,2]\). To guarantee trapezoid error below \(0.001\),

\[
\frac{2(1)^3}{12n^2}<0.001
\quad\Longrightarrow\quad
n^2>\frac{2}{0.012}\approx166.7.
\]

Thus \(n\ge13\) suffices. This is a guarantee, not a prediction of the exact error.

## 15.4 Improper integrals

An integral is **improper** if the interval is unbounded or the integrand is unbounded at an endpoint or interior point.

For an infinite interval,

\[
\int_a^\infty f(x)\,dx=\lim_{R\to\infty}\int_a^R f(x)\,dx,
\]

provided the limit exists as a finite number. Similarly,

\[
\int_{-\infty}^b f(x)\,dx=\lim_{R\to-\infty}\int_R^b f(x)\,dx.
\]

For a vertical asymptote at \(a\),

\[
\int_a^b f(x)\,dx=\lim_{c\to a^+}\int_c^b f(x)\,dx,
\]

provided the limit exists. If the limit is finite, the integral **converges**; otherwise it **diverges**. The limit is part of the definition, not an optional computational trick.

### Worked example: a convergent tail

For \(p>1\),

\[
\int_1^\infty x^{-p}\,dx
=\lim_{R\to\infty}\left[\frac{x^{1-p}}{1-p}\right]_1^R
=\frac{1}{p-1}.
\]

For \(p=2\), the value is \(1\). The region has infinite width but finite area.

:::figure improper-tail
The tail of \(1/x^2\) becomes thin fast enough for the total area to be finite. The limit of the truncated integrals is the value of the improper integral.
:::

### Worked example: a divergent tail

For \(p=1\),

\[
\int_1^\infty\frac1x\,dx
=\lim_{R\to\infty}\ln R=\infty.
\]

The integral diverges. The terms \(1/x\) tend to zero, but not fast enough for the accumulated area to stay finite. This distinction is central to series as well.

## 15.5 Convergence tests for improper integrals

The **p-test** states:

\[
\int_1^\infty\frac1{x^p}\,dx
\text{ converges if and only if }p>1.
\]

For the singularity at \(0\),

\[
\int_0^1\frac1{x^p}\,dx
\text{ converges if and only if }p<1.
\]

**Comparison test.** If \(0\le f(x)\le g(x)\) for large \(x\) and \(\int g\) converges, then \(\int f\) converges. If \(0\le g(x)\le f(x)\) and \(\int g\) diverges, then \(\int f\) diverges.

For example, since \(0\le 1/(x^2+1)\le1/x^2\) for \(x\ge1\), and \(\int_1^\infty x^{-2}dx\) converges, the integral of \(1/(x^2+1)\) converges. The comparison gives convergence, not the exact value.

A positive integrand does not by itself imply convergence: \(1/x\) is positive on \([1,\infty)\), yet its integral diverges. Positivity is useful for comparison, not a substitute for a limit.

## 15.6 Numerical handling of improper integrals

To approximate \(\int_1^\infty f(x)\,dx\), truncate at \(R\) and bound the tail:

\[
\int_1^\infty f=\int_1^R f+\int_R^\infty f.
\]

If \(0\le f(x)\le C/x^p\) with \(p>1\), the tail is at most \(C/[(p-1)R^{p-1}]\). Choose \(R\) to make the tail small, then approximate the finite integral numerically. This separates the truncation error from the quadrature error; both must be controlled for a rigorous decimal claim.

At a vertical asymptote, a substitution may remove the singularity. For example, \(u=\sqrt x\) turns \(\int_0^1 x^{-1/2}dx\) into a proper integral. Otherwise, integrate from \(c>0\) and take a limit.

## 15.7 What numerical checks can and cannot show

A convergence plot or a table of values can suggest that a limit exists. It cannot prove convergence for all truncations. The p-test and comparison test are proved from limits of antiderivatives. Numerical evidence is valuable for detecting errors and estimating constants; it is not a substitute for the definition.

### Guided practice

- **15.G1:** Apply the trapezoid rule with \(n=2\) to \(f(x)=x^2\) on \([0,2]\).
- **15.G2:** Evaluate \(\int_0^1 x^{-1/2}dx\).

## Chapter summary

Trapezoid, midpoint, and Simpson rules approximate integrals from samples. Error bounds require derivative bounds on the whole interval and give worst-case guarantees, not exact errors. Improper integrals are defined by limits over unbounded intervals or singularities. The p-test and comparison test decide convergence; a finite value requires the limit to exist. Numerical truncation and quadrature errors must be controlled separately.

## Independent exercises

### A. Fluency

- **15.01:** Use the midpoint rule with \(n=2\) for \(f(x)=x\) on \([0,2]\).
- **15.02:** Use the trapezoid rule with \(n=2\) for \(f(x)=x\) on \([0,2]\).
- **15.03:** Use the trapezoid rule with \(n=4\) for \(f(x)=x^2\) on \([0,2]\).
- **15.04:** Use Simpson's rule with \(n=2\) for \(f(x)=x^2\) on \([0,2]\).
- **15.05:** Use Simpson's rule with \(n=2\) for \(f(x)=1/x\) on \([1,3]\).
- **15.06:** Use the midpoint rule with \(n=2\) for \(f(x)=1/x\) on \([1,3]\).

### B. Understanding

- **15.07:** For \(f(x)=x^2\) on \([0,2]\) and \(n=4\), use the trapezoid error bound to bound the error.
- **15.08:** Simpson's rule is exact for cubics. Does this imply it is exact for every smooth function? Explain.
- **15.09:** Evaluate \(\int_1^\infty x^{-2}dx\) and interpret the result geometrically.

### C. Error analysis

- **15.10:** A learner checks a numerical integral at several sample sizes, sees the values stabilize, and claims the integral is exact. Explain the problem.
- **15.11:** A learner says \(\int_1^\infty 1/x\,dx\) converges because the integrand is positive and decreasing. Correct the reasoning.

### D. Applications

- **15.12:** Evaluate \(\int_0^\infty e^{-x}dx\).
- **15.13:** Evaluate \(\int_1^\infty x^{-3/2}dx\).
- **15.14:** Determine whether \(\int_2^\infty \dfrac{1}{x\ln x}\,dx\) converges or diverges.

### E. Transfer and review

- **15.15:** Show that \(\int_1^\infty 1/x\,dx\) diverges.
- **15.16:** Show that \(\int_0^1 1/x\,dx\) diverges.
- **15.17:** Evaluate \(\int_0^1 x^{-1/2}dx\).
- **15.18:** Use comparison to show \(\int_1^\infty \dfrac{1}{x^2+1}\,dx\) converges, and give a bound on its value.
- **15.19:** Estimate \(\int_0^1 e^{-x^2}dx\) with the trapezoid rule and \(n=4\), and bound the error using \(|f''|\le2\).

### F. Optional challenge

- **15.20:** Find an \(n\) that guarantees trapezoid error below \(0.001\) for \(\int_1^2 \frac1x\,dx\).

<!-- SOLUTIONS -->

**15.R1** \(A=\frac{b_1+b_2}{2}h\).

**15.R2** \(\left[-x^{-1}\right]_1^\infty=0-(-1)=\boxed{1}\).

**15.R3** \(\boxed{0}\).

**15.G1** \(h=1\), nodes \(0,1,2\): \(T_2=\frac12[0+2(1)+4]=\boxed{3}\).

**15.G2** \(\int_0^1 x^{-1/2}dx=\left[2\sqrt x\right]_0^1=\boxed{2}\).

**15.01** Midpoints \(0.5,1.5\), width \(1\): \(1(0.5)+1(1.5)=\boxed{2}\).

**15.02** \(T_2=\frac12[0+2(1)+2]=\boxed{2}\).

**15.03** \(h=0.5\). \(T_4=\frac{0.5}{2}[0+2(0.25)+2(1)+2(2.25)+4]=0.25(11)=\boxed{2.75}\).

**15.04** \(S_2=\frac13[0+4(1)+4]=\boxed{8/3}\).

**15.05** \(h=1\): \(S_2=\frac13[1+4(1/2)+1/3]=\frac13(1+2+1/3)=\boxed{10/9}\).

**15.06** Midpoints \(1.5,2.5\): \(M_2=1(2/3+2/5)=10/15+6/15=\boxed{16/15}\).

**15.07** \(|f''|=2\), so \(|E_T|\le2(2)^3/(12\cdot16)=16/192=\boxed{1/12\approx0.0833}\). The actual error is \(8/3-2.75=1/12\), so the bound is attained here.

**15.08** No. Simpson's exactness for cubics is a special algebraic property of degree-three polynomials. For a general smooth function, the fourth-derivative error term is usually nonzero, and the rule is only an approximation.

**15.09** \(\int_1^\infty x^{-2}dx=1\). The region under \(1/x^2\) for \(x\ge1\) has infinite horizontal extent but finite area \(1\).

**15.10** Stable numerical values across sample sizes are evidence of convergence, not proof of exactness. The true integral may differ from the stable value by a small amount, and the samples may miss features between nodes. An error bound or exact antiderivative is needed for an exactness claim.

**15.11** Positivity and decrease do not imply convergence. \(\int_1^R 1/x\,dx=\ln R\to\infty\). The p-test requires \(p>1\); here \(p=1\), so the integral diverges.

**15.12** \(\left[-e^{-x}\right]_0^\infty=0-(-1)=\boxed{1}\).

**15.13** \(\left[-2x^{-1/2}\right]_1^\infty=0-(-2)=\boxed{2}\).

**15.14** \(\int_2^R \frac{dx}{x\ln x}=\ln(\ln R)-\ln(\ln2)\to\infty\). The integral \(\boxed{\text{diverges}}\), even though \(1/(x\ln x)\to0\).

**15.15** \(\int_1^R 1/x\,dx=\ln R\to\infty\), so the improper integral diverges.

**15.16** \(\int_c^1 1/x\,dx=-\ln c\to\infty\) as \(c\to0^+\), so it diverges.

**15.17** \(\left[2\sqrt x\right]_0^1=\boxed{2}\). The singularity is integrable.

**15.18** For \(x\ge1\), \(0<1/(x^2+1)<1/x^2\). Since \(\int_1^\infty x^{-2}dx=1\), the comparison test gives convergence, and the value is positive and less than \(1\). (In fact it equals \(\pi/4\).)

**15.19** Nodes \(0,0.25,0.5,0.75,1\), values approximately \(1,0.9394,0.7788,0.5698,0.3679\). Then

\[
T_4=0.125[1+2(0.9394+0.7788+0.5698)+0.3679]\approx\boxed{0.7430}.
\]

With \(|f''|\le2\), the error is at most \(2/(12\cdot16)=1/96\approx0.0104\). The exact value is about \(0.7468\), within the bound.

**15.20** For \(f(x)=1/x\) on \([1,2]\), \(|f''|\le2\). Require

\[
\frac{2}{12n^2}<0.001.
\]

Then \(n^2>166.7\), so \(\boxed{n\ge13}\) suffices.
