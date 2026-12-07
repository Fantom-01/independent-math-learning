# 16. Sequences, Series, and Taylor Approximation

**Starting point:** Limits, derivatives, and integrals from the preceding chapters.

**Destination:** Decide convergence of sequences and series, use standard series, and approximate functions with Taylor polynomials together with explicit remainder conditions.

## Readiness check

- **16.R1:** Evaluate the geometric sum \(\frac12+\frac14+\frac18+\cdots\).
- **16.R2:** Differentiate \(\sin x\).
- **16.R3:** Compute \(5!\).

## 16.1 Sequences and their limits

A **sequence** is an ordered list \(a_1,a_2,a_3,\ldots\). It converges to \(L\) if \(a_n\) can be made arbitrarily close to \(L\) by taking \(n\) sufficiently large. Formally, for every \(\varepsilon>0\) there is an integer \(N\) such that \(n>N\) implies \(|a_n-L|<\varepsilon\).

For example,

\[
\lim_{n\to\infty}\frac{n+1}{n}=1,
\qquad
\lim_{n\to\infty}\frac1n=0.
\]

A sequence can fail to converge by growing without bound, by oscillating, or by approaching different limits along different subsequences. Boundedness alone does not imply convergence: \((-1)^n\) is bounded but does not converge.

## 16.2 Series and partial sums

A **series** is a sum of infinitely many terms:

\[
\sum_{n=1}^\infty a_n.
\]

Its **partial sums** are

\[
S_N=\sum_{n=1}^N a_n.
\]

The series converges if the sequence \(S_N\) converges. Its value is the limit of the partial sums, not the result of adding infinitely many numbers in a single step.

A **geometric series** has the form

\[
\sum_{n=0}^\infty ar^n.
\]

For \(|r|<1\),

\[
\sum_{n=0}^\infty ar^n=\frac{a}{1-r}.
\]

For \(|r|\ge1\), the series diverges (except for the degenerate case \(a=0\)). The formula comes from

\[
S_N=a\frac{1-r^{N+1}}{1-r},
\]

and \(r^{N+1}\to0\) exactly when \(|r|<1\).

:::figure series-partial-sums
Partial sums of a geometric series can approach a finite limit even though infinitely many positive terms are added. The limit is the horizontal line suggested by the dots.
:::

## 16.3 The divergence test and positive series

If \(\sum a_n\) converges, then \(a_n\to0\). Equivalently, if \(a_n\) does not tend to \(0\), the series diverges. This is the **divergence test**.

The converse is false. The harmonic series

\[
\sum_{n=1}^\infty\frac1n
\]

has terms tending to \(0\), but it diverges. Its partial sums grow like \(\ln N\). Thus "terms go to zero" is necessary but not sufficient.

For series with nonnegative terms, several tests apply:

- **p-series:** \(\sum 1/n^p\) converges if and only if \(p>1\).
- **Comparison:** if \(0\le a_n\le b_n\) and \(\sum b_n\) converges, then \(\sum a_n\) converges; if \(\sum a_n\) diverges and \(a_n\le b_n\), then \(\sum b_n\) diverges.
- **Ratio test:** if \(\lim |a_{n+1}/a_n|=L<1\), the series converges absolutely; if \(L>1\), it diverges; if \(L=1\), the test is inconclusive.

The ratio test is particularly useful for factorials and exponentials. For \(a_n=n/2^n\),

\[
\frac{a_{n+1}}{a_n}
=\frac{n+1}{2^{n+1}}\cdot\frac{2^n}{n}
=\frac{n+1}{2n}\to\frac12<1,
\]

so the series converges.

## 16.4 Alternating series

An **alternating series** has terms whose signs alternate. If \(b_n\ge0\), \(b_{n+1}\le b_n\), and \(b_n\to0\), then

\[
\sum_{n=1}^\infty(-1)^{n-1}b_n
\]

converges. Moreover, the error after \(N\) terms is at most \(b_{N+1}\), the first omitted term.

The alternating harmonic series

\[
\sum_{n=1}^\infty\frac{(-1)^{n-1}}n
\]

converges, but the harmonic series of absolute values diverges. It is **conditionally convergent**: the series converges, but not absolutely.

Absolute convergence, \(\sum|a_n|<\infty\), implies convergence. The converse is false, as the alternating harmonic series shows. Absolute convergence is more robust because reordering absolutely convergent series does not change the sum; conditionally convergent series can change sum under reordering.

## 16.5 Taylor polynomials

If \(f\) has derivatives up to order \(n\) at \(a\), its **Taylor polynomial of degree \(n\)** is

\[
T_n(x)=\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k.
\]

It matches \(f\) and its first \(n\) derivatives at \(a\). For \(f(x)=e^x\) at \(a=0\),

\[
T_n(x)=1+x+\frac{x^2}{2!}+\cdots+\frac{x^n}{n!}.
\]

For \(\sin x\) at \(0\),

\[
T_1(x)=x,\qquad
T_3(x)=x-\frac{x^3}{3!},\qquad
T_5(x)=x-\frac{x^3}{3!}+\frac{x^5}{5!}.
\]

Because sine is odd, only odd powers appear. Because cosine is even, only even powers appear:

\[
\cos x\approx1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots.
\]

:::figure taylor-approximations
Higher-degree Taylor polynomials follow the function over a wider interval. Near the base point the lower-degree approximations may be excellent; far away they can diverge sharply from the function.
:::

## 16.6 Taylor's theorem and remainder

A Taylor polynomial is generally an approximation, not an equality. **Taylor's theorem with Lagrange remainder** states that if \(f\) has \(n+1\) derivatives on an interval containing \(a\) and \(x\), then

\[
f(x)=T_n(x)+R_n(x),
\]

where, for some \(c\) between \(a\) and \(x\),

\[
R_n(x)=\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}.
\]

This is an existence statement: \(c\) depends on \(x\) and is not usually known explicitly. To bound the error, bound \(|f^{(n+1)}(c)|\) on the interval.

### Worked example: bounding an exponential approximation

Approximate \(e^{0.2}\) by \(T_3(0.2)\). Here

\[
T_3(0.2)=1+0.2+\frac{0.04}{2}+\frac{0.008}{6}
=1.221333\ldots
\]

The remainder is

\[
R_3(0.2)=\frac{e^c}{4!}(0.2)^4
\]

for some \(c\in(0,0.2)\). Since \(e^c<e^{0.2}<1.23\),

\[
|R_3|\le\frac{1.23(0.0016)}{24}\approx8.2\times10^{-5}.
\]

The approximation is therefore accurate to about four decimal places, with a justified bound. The exact value is about \(1.221403\).

:::figure taylor-remainder
The remainder is the vertical gap between the function and the polynomial. A derivative bound converts that unknown gap into a numerical error bound.
:::

## 16.7 Standard series and intervals

The geometric series gives, for \(|x|<1\),

\[
\frac1{1-x}=1+x+x^2+\cdots.
\]

Integrating or differentiating standard series can produce new ones, but only inside the interval where the operations are justified. For example,

\[
\ln(1+x)=x-\frac{x^2}{2}+\frac{x^3}{3}-\cdots
\]

for \(-1<x\le1\), while the geometric series itself has interval \((-1,1)\).

The exponential, sine, and cosine series converge for every real \(x\). The logarithm series converges at \(x=1\) conditionally but diverges at \(x=-1\). Endpoint behaviour must be checked separately from the radius of convergence.

A function can be infinitely differentiable and still not equal its Taylor series everywhere. Equality requires the remainder to tend to zero. This is why Taylor's theorem, not the mere existence of derivatives, is the relevant tool for approximation claims.

## 16.8 Practical approximation

To use a Taylor polynomial responsibly:

1. Choose the base point and degree.
2. State the interval on which the approximation is used.
3. Bound the relevant derivative on that interval.
4. Convert the remainder formula into a numerical error bound.
5. Compare with any independent numerical check.

A plot of several Taylor polynomials can build intuition, but it does not prove an error bound. The remainder formula does.

### Guided practice

- **16.G1:** Evaluate the geometric series \(3+1+\frac13+\cdots\).
- **16.G2:** Write the degree-2 Taylor polynomial for \(e^x\) at \(0\) and use it to estimate \(e^{0.1}\).

## Chapter summary

Sequences converge when their terms approach a limit. Series converge when their partial sums do. Geometric and p-series are benchmarks; comparison and ratio tests handle many positive series. The divergence test is necessary but not sufficient. Alternating series can converge conditionally. Taylor polynomials approximate functions locally, and Taylor's theorem with remainder supplies error bounds under derivative conditions. Equality with an infinite series requires the remainder to vanish in the limit.

## Independent exercises

### A. Fluency

- **16.01:** Find \(\lim_{n\to\infty}(n+1)/n\).
- **16.02:** Find \(\lim_{n\to\infty}1/n\).
- **16.03:** Evaluate \(\sum_{n=1}^\infty 1/2^n\).
- **16.04:** Evaluate \(\sum_{n=0}^\infty 3(0.1)^n\).
- **16.05:** Does \(\sum 1/n^2\) converge?
- **16.06:** Does the harmonic series converge?

### B. Understanding

- **16.07:** Use the ratio test on \(\sum n/2^n\).
- **16.08:** Does \(\sum(-1)^{n-1}/n\) converge absolutely, conditionally, or diverge?
- **16.09:** Does \(\sum 2^n\) converge?

### C. Error analysis

- **16.10:** A learner says a series converges whenever its terms tend to \(0\). Give a counterexample and explain.
- **16.11:** A learner says a Taylor polynomial equals the function for all \(x\). Explain why this is generally false.

### D. Applications

- **16.12:** Write \(T_3\) for \(e^x\) at \(0\), estimate \(e^{0.2}\), and bound the error.
- **16.13:** Write \(T_3\) for \(\sin x\) at \(0\), estimate \(\sin(0.2)\), and bound the error.
- **16.14:** Write \(T_4\) for \(\cos x\) at \(0\).

### E. Transfer and review

- **16.15:** Find the interval of convergence of \(\sum x^n\).
- **16.16:** Write the degree-3 Taylor polynomial for \(\ln(1+x)\) at \(0\).
- **16.17:** Evaluate \(\sum_{n=1}^\infty \frac{1}{n(n+1)}\).
- **16.18:** Use the ratio test on \(\sum 2^n/n!\).
- **16.19:** Explain why \(|\sin x-T_3(x)|\le |x|^5/120\) for \(|x|\le1\), where \(T_3(x)=x-x^3/6\).

### F. Optional challenge

- **16.20:** Show that \(\sum(-1)^n/n^2\) converges absolutely.

<!-- SOLUTIONS -->

**16.R1** \(a=1/2\), \(r=1/2\), sum \((1/2)/(1-1/2)=\boxed{1}\).

**16.R2** \(\boxed{\cos x}\).

**16.R3** \(5!=5\cdot4\cdot3\cdot2\cdot1=\boxed{120}\).

**16.G1** \(a=3\), \(r=1/3\), sum \(3/(1-1/3)=3/(2/3)=\boxed{9/2}\).

**16.G2** \(T_2(x)=1+x+x^2/2\). At \(0.1\): \(1+0.1+0.005=\boxed{1.105}\).

**16.01** \((n+1)/n=1+1/n\to\boxed{1}\).

**16.02** \(\boxed{0}\).

**16.03** \(a=1/2\), \(r=1/2\): \((1/2)/(1/2)=\boxed{1}\).

**16.04** \(3/(1-0.1)=3/0.9=\boxed{10/3}\).

**16.05** p-series with \(p=2>1\), so it \(\boxed{\text{converges}}\).

**16.06** The harmonic series \(\boxed{\text{diverges}}\), even though \(1/n\to0\).

**16.07** Ratio: \((n+1)/2^{n+1}\cdot2^n/n=(n+1)/(2n)\to1/2<1\). The series \(\boxed{\text{converges}}\).

**16.08** The alternating harmonic series converges by the alternating series test. The absolute series is harmonic and diverges. Therefore it converges \(\boxed{\text{conditionally}}\).

**16.09** The terms \(2^n\to\infty\), so they do not tend to \(0\). The series \(\boxed{\text{diverges}}\) by the divergence test.

**16.10** The harmonic series \(\sum1/n\) has terms tending to \(0\) but diverges. Terms tending to zero is necessary, not sufficient; partial sums may still grow without bound.

**16.11** A finite Taylor polynomial agrees with the function at the base point and in derivatives up to its degree, but it generally differs elsewhere. Equality holds only if the remainder tends to zero (or the function is itself a polynomial of that degree). For example, \(T_1(x)=x\) for \(\sin x\) differs from \(\sin x\) for \(x\ne0\).

**16.12** \(T_3(x)=1+x+x^2/2+x^3/6\). At \(0.2\):

\[
T_3(0.2)=1+0.2+0.02+\frac{0.008}{6}\approx\boxed{1.22133}.
\]

Remainder \(|R_3|\le e^{0.2}(0.2)^4/24<1.23(0.0016)/24\approx\boxed{8.2\times10^{-5}}\).

**16.13** \(T_3(x)=x-x^3/6\). At \(0.2\):

\[
T_3(0.2)=0.2-\frac{0.008}{6}\approx\boxed{0.198667}.
\]

Using the degree-4 form (the \(x^4\) coefficient is zero) and the fifth derivative \(\cos c\),

\[
|R|\le\frac{(0.2)^5}{120}\approx\boxed{2.67\times10^{-6}}.
\]

**16.14** \(T_4(x)=\boxed{1-\frac{x^2}{2}+\frac{x^4}{24}}\).

**16.15** Geometric with \(r=x\): converges for \(|x|<1\), diverges for \(|x|\ge1\). Interval \(\boxed{(-1,1)}\).

**16.16** \(\ln(1+x)\approx\boxed{x-\frac{x^2}{2}+\frac{x^3}{3}}\).

**16.17** \(\frac1{n(n+1)}=\frac1n-\frac1{n+1}\), so the partial sum telescopes to \(1-\frac1{N+1}\to\boxed{1}\).

**16.18** Ratio:

\[
\frac{2^{n+1}}{(n+1)!}\cdot\frac{n!}{2^n}=\frac{2}{n+1}\to0<1.
\]

The series \(\boxed{\text{converges}}\).

**16.19** Since sine is odd, \(T_3=T_4\) (the \(x^4\) coefficient is zero). Apply Taylor's theorem with Lagrange remainder at degree \(4\): the remainder is \(\cos(c)x^5/5!\) for some \(c\) between \(0\) and \(x\). Since \(|\cos c|\le1\), the error is at most \(\boxed{|x|^5/120}\). This bound is valid for all real \(x\), in particular \(|x|\le1\).

**16.20** Absolute values give \(\sum 1/n^2\), a p-series with \(p=2>1\), which converges. Therefore the original alternating series converges absolutely.
