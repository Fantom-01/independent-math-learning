# 4. Root Finding II: Newton, Secant, and Safeguards

**Starting point:** Bisection and fixed-point iteration from Chapter 3.

**Destination:** Derive Newton's method, prove local quadratic convergence under stated hypotheses, exhibit its failure modes, and combine methods into safeguarded hybrids.

## Readiness check

- **4.R1:** Write the tangent line to \(y=f(x)\) at \(x_k\).
- **4.R2:** Evaluate \(\dfrac{d}{dx}(x^2-2)\) at \(x=1\).
- **4.R3:** Solve \((x-1)^2=0\) and state the multiplicity of the root.

## 4.1 Newton's method from the tangent line

At \(x_k\), replace \(f\) by its tangent line \(f(x_k)+f'(x_k)(x-x_k)\) and take the zero of that line as the next iterate:

\[
x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}.
\]

This is fixed-point iteration with \(g(x)=x-f(x)/f'(x)\), and

\[
g'(x)=1-\frac{f'(x)^2-f(x)f''(x)}{f'(x)^2}=\frac{f(x)f''(x)}{f'(x)^2},
\qquad\text{so}\qquad g'(x^\ast)=0\ \text{when }f(x^\ast)=0,\ f'(x^\ast)\ne0.
\]

A Taylor expansion gives the error recursion. With \(e_k=x_k-x^\ast\),

\[
e_{k+1}=\frac{f''(x^\ast)}{2f'(x^\ast)}\,e_k^{\,2}+O(e_k^{3}).
\]

**Theorem (local quadratic convergence; hypotheses stated, proof sketched by the expansion above).** If \(f\) is twice continuously differentiable near a simple root \(x^\ast\) (\(f(x^\ast)=0\), \(f'(x^\ast)\ne0\)), then Newton iteration starting sufficiently close converges quadratically: errors square each step. "Sufficiently close" is essential — the theorem is local, and Section 4.2 shows what happens far away.

### Worked example: \(\sqrt2\), digit doubling

For \(f(x)=x^2-2\) from \(x_0=1\):

\[
1\to1.5\to1.4166667\to1.4142157\to1.4142135624.
\]

Errors: \(0.414,\ 0.0858,\ 0.00245,\ 2.1\times10^{-6},\ 1.6\times10^{-12}\). Once near the root, each step roughly doubles the correct digits, exactly as the error recursion predicts with constant \(f''/(2f')=1/(2\sqrt2)\).

:::figure newton-tangents
Newton's method follows tangent lines to their zeros. Near a simple root the tangents land ever closer (quadratic convergence). The same picture shows the danger: where the tangent is nearly flat, its zero is far away.

:::

```python
def newton(f, fp, x0, tol=1e-12, max_iter=50):
    x = x0
    for _ in range(max_iter):
        d = fp(x)
        if d == 0:
            return x, False          # horizontal tangent: cannot step
        step = f(x) / d
        x = x - step
        if abs(step) < tol:
            return x, True
    return x, False
```

## 4.2 Failure modes: three exhibits

**Exhibit A: division by a small derivative.** Solve \(e^x=2\) from \(x_0=-10\). The Newton step is \(x-(e^x-2)/e^x\); at \(x_0=-10\) the derivative \(e^{-10}\approx4.5\times10^{-5}\) is tiny, and the step throws the iterate to \(x_1\approx44042\), after which overflow follows. The tangent line is nearly horizontal, so its zero is absurdly far. Any implementation must guard \(|f'(x_k)|\) against smallness relative to \(|f(x_k)|\).

**Exhibit B: a two-cycle.** For \(f(x)=x^3-2x+2\) from \(x_0=0\): \(f(0)=2\), \(f'(0)=-2\), so \(x_1=0-2/(-2)=1\); then \(f(1)=1\), \(f'(1)=1\), so \(x_2=1-1=0\). The iteration cycles \(0\leftrightarrow1\) forever although a real root exists near \(-1.77\).

**Exhibit C: multiple roots converge only linearly.** For \(f(x)=(x-1)^2\), Newton gives \(x_{k+1}-1=(x_k-1)/2\): errors halve, never square. In general a root of multiplicity \(m\) gives linear convergence with rate \((m-1)/m\). For \(f(x)=x^3\) (multiplicity \(3\) at \(0\)), iterates shrink by \(2/3\) each step from \(x_0=1\): \(1,0.667,0.444,\dots\). Multiplicity can be estimated from the observed rate, and modified Newton \(x-f/mf'\) restores quadratic convergence — used without proof here.

:::figure newton-cycle
For \(f(x)=x^3-2x+2\), Newton from \(x_0=0\) jumps to \(1\), and from \(1\) jumps back to \(0\). The tangents at the two points cross the \(x\)-axis at each other's bases. No amount of iteration escapes the cycle.

:::

## 4.3 Secant and false position

The **secant method** replaces \(f'\) by a divided difference from the last two iterates:

\[
x_{k+1}=x_k-f(x_k)\,\frac{x_k-x_{k-1}}{f(x_k)-f(x_{k-1})}.
\]

For \(x^2-2\) from \(1,2\): \(1.3333,1.4000,1.41463,1.4142114,\dots\) — superlinear with order the golden ratio \(\varphi\approx1.618\) (stated without proof), needing no derivative. The **false position** (regula falsi) method uses the same chord formula but keeps a bracket: the chord's zero replaces the endpoint of the same sign. False position always retains a bracket, but one endpoint can stagnate: for \(x^2-2\) on \([1,2]\), the right endpoint \(2\) never moves, and convergence becomes linear and slow (errors \(0.081,0.0142,0.00245,\dots\) decreasing by a worsening factor). Illinois modifications (halving the retained endpoint's weight) fix stagnation; we note the idea without developing it.

## 4.4 Safeguards and stopping

Professional root finders combine speed with the bracket certificate:

1. Maintain a bracket \([a,b]\) whenever sign information allows.
2. Take a Newton or secant step; if it leaves the bracket, or if \(|f'|\) is dangerously small, fall back to bisection.
3. Stop on bracket width when a bracket is kept; otherwise stop on a step test combined with a residual test, and report which test fired.

Hybrid methods (Brent's method is the famous example) are guaranteed to converge at least as fast as bisection and usually much faster. The guarantee is the point: quadratic convergence is a local promise, bracketing is a global one.

### Guided practice

- **4.G1:** Carry out two Newton steps for \(f(x)=x^2-2\) from \(x_0=2\).
- **4.G2:** For \(f(x)=(x-1)^3\), find the Newton error factor and the rate.

## Chapter summary

Newton's method follows tangent lines; near a simple root it converges quadratically because \(g'(x^\ast)=0\). Far away it can explode (small derivative), cycle, or crawl (multiple roots). Secant needs no derivative; false position keeps a bracket but can stagnate. Safe solvers hybridise: fast steps inside a maintained bracket, bisection as the fallback, and stopping tests matched to what each certifies.

## Independent exercises

### A. Fluency

- **4.01:** One Newton step for \(f(x)=x^2-2\) from \(x_0=2\).
- **4.02:** One Newton step for \(f(x)=e^x-2\) from \(x_0=0\).
- **4.03:** State the Newton update formula.
- **4.04:** For \(f(x)=x^3\), compute Newton iterates from \(x_0=1\) (two steps).
- **4.05:** One secant step for \(x^2-2\) from \(x_0=1,x_1=2\).
- **4.06:** Why does Newton fail outright at a point where \(f'(x_k)=0\)?

### B. Understanding

- **4.07:** Derive \(g'(x^\ast)=0\) for Newton's \(g\) and state the consequence.
- **4.08:** Explain the two-cycle for \(x^3-2x+2\) geometrically.
- **4.09:** Why is secant order \(1.618\) less than quadratic despite using two recent points?

### C. Error analysis

- **4.10:** A learner runs Newton on \(e^x=2\) from \(-10\) and reports overflow as "the root is large". Correct the diagnosis.
- **4.11:** A learner stops Newton when \(|f(x_k)|<10^{-14}\) for \(f(x)=10^{-8}(x-3)\) and claims \(x_k\) accurate to \(10^{-14}\). Correct the claim.

### D. Applications

- **4.12:** Use Newton to solve \(\cos x=x\) from \(x_0=1\); give \(x_1,x_2\).
- **4.13:** Solve \(x^3-2=0\) by Newton from \(x_0=1.5\); give two iterates.
- **4.14:** A chemical equilibrium equation is \(f(x)=x^2-2x-1\) for a concentration \(x>0\). Newton from \(x_0=3\): compute one step and check the root \(1+\sqrt2\).

### E. Transfer and review

- **4.15:** Show a multiplicity-\(m\) root gives Newton rate \((m-1)/m\).
- **4.16:** For false position on \(x^2-2\), \([1,2]\), compute the first step and explain endpoint stagnation.
- **4.17:** Estimate the order from errors \(0.1,0.01,0.0001\): linear or quadratic? Justify.
- **4.18:** Design a hybrid stopping rule combining bracket width and step size; state what each part certifies.
- **4.19:** Newton for \(\sqrt[3]{2}\) via \(x^3-2\): why does starting at \(x_0=0\) fail immediately?

### F. Optional challenge

- **4.20:** Modified Newton for multiplicity \(m\): \(x_{k+1}=x_k-mf(x_k)/f'(x_k)\). Show for \(f(x)=(x-1)^2\) and \(m=2\) one step from any \(x_0\ne1\) lands exactly on \(1\).

<!-- SOLUTIONS -->

**4.R1** \(y=f(x_k)+f'(x_k)(x-x_k)\).

**4.R2** \(2x|_{x=1}=\boxed{2}\).

**4.R3** \(x=\boxed{1}\), multiplicity \(\boxed{2}\).

**4.G1** \(x_1=2-(4-2)/4=\boxed{1.5}\); \(x_2=1.5-(2.25-2)/3=\boxed{1.4166667}\).

**4.G2** \(x_{k+1}-1=(x_k-1)- (x_k-1)^3/(3(x_k-1)^2)=(2/3)(x_k-1)\). Rate \(\boxed{2/3}\), linear.

**4.01** \(x_1=2-(2)/4=\boxed{1.5}\).

**4.02** \(x_1=0-(1-2)/1=\boxed{1}\).

**4.03** \(\boxed{x_{k+1}=x_k-f(x_k)/f'(x_k)}\).

**4.04** \(x_1=1-1/3=\boxed{2/3}\); \(x_2=2/3-(8/27)/(3\cdot4/9)=2/3-(8/27)/(4/3)=\boxed{4/9}\).

**4.05** \(x_2=2-2(2-1)/(2-(-1))=2-2/3=\boxed{4/3}\).

**4.06** The formula divides by \(f'(x_k)\); at a horizontal tangent there is no finite step (the tangent never meets the axis, or meets it only if \(f(x_k)=0\) too).

**4.07** \(g'(x)=ff''/(f')^2\); at a simple root \(f=0\), so \(g'(x^\ast)=0\), giving \(e_{k+1}=O(e_k^2)\): quadratic convergence.

**4.08** The tangent at \(0\) (value \(2\), slope \(-2\)) reaches zero at \(x=1\); the tangent at \(1\) (value \(1\), slope \(1\)) reaches zero at \(x=0\). Each step undoes the last.

**4.09** The secant derivative estimate lags one step behind; the error recursion \(e_{k+1}\approx Ce_ke_{k-1}\) yields order \(\varphi=(1+\sqrt5)/2\approx1.618<2\) (stated without proof).

**4.10** Overflow is the small-derivative failure: at \(x_0=-10\), \(f'=e^{-10}\approx4.5\times10^{-5}\), so the tangent's zero is near \(44042\), not near \(\ln2\approx0.693\). The root is small; the *step* exploded. Guard \(|f'|\) or bracket.

**4.11** Error \(\approx\) residual \(/|f'|=10^{-14}/10^{-8}=\boxed{10^{-6}}\). The root may be off by about \(10^{-6}\), eight orders worse than claimed.

**4.12** \(f(1)=\cos1-1\approx-0.4597\), \(f'(1)=-\sin1-1\approx-1.8415\). \(x_1=1-(-0.4597)/(-1.8415)\approx\boxed{0.7504}\). \(x_2\approx\boxed{0.7391}\) (converged to four digits in two steps; compare fixed-point's slow crawl in Chapter 3).

**4.13** \(x_1=1.5-(1.375)/(3\cdot2.25)=1.5-0.2037=\boxed{1.2963}\); \(x_2\approx\boxed{1.2609}\) (root \(\sqrt[3]2\approx1.259921\); one more step lands to six digits).

**4.14** \(f(3)=9-6-1=2\), \(f'(3)=4\); \(x_1=3-0.5=\boxed{2.5}\), moving toward \(1+\sqrt2\approx2.414\).

**4.15** Near a multiplicity-\(m\) root, \(f\approx c(x-x^\ast)^m\), \(f'\approx cm(x-x^\ast)^{m-1}\), so \(f/f'\approx(x-x^\ast)/m\) and \(e_{k+1}\approx(1-1/m)e_k\): rate \((m-1)/m\).

**4.16** First step: chord from \((1,-1)\) to \((2,2)\) hits zero at \(x=4/3>1\); new bracket \([4/3,2]\). Thereafter the right endpoint \(2\) keeps its sign and the chord keeps landing left; convexity makes \(2\) stagnate while the left endpoint creeps up.

**4.17** Ratios: \(e_1/e_0=0.1\), \(e_2/e_1=0.01\). The ratio itself shrinks tenfold, consistent with \(e_{k+1}\approx e_k^2\) (quadratic), not a constant rate. (Three terms suggest; a theorem would prove.)

**4.18** Example: maintain a bracket; stop when bracket width \(<\tau_{abs}+\tau_{rel}|x|\) (certifies error) *or* when a Newton step \(<\) that tolerance occurs twice consecutively (corroborates). Report which fired. Bracket width is the certificate; step size is corroboration.

**4.19** \(f'(0)=0\) for \(x^3-2\): division by zero. Newton needs \(f'(x_0)\ne0\) and a non-tiny derivative.

**4.20** \(x_1=x_0-2(x_0-1)^2/(2(x_0-1))=x_0-(x_0-1)=\boxed{1}\). For a genuine multiplicity-\(m\) root this restores quadratic convergence (stated; proof by the same Taylor expansion).
