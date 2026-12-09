# 7. Numerical Differentiation

**Starting point:** Derivatives and Taylor's theorem from Volume 7; truncation versus rounding from Chapter 1.

**Destination:** Approximate derivatives by finite differences, balance truncation against roundoff to choose the step, and improve accuracy by Richardson extrapolation.

## Readiness check

- **7.R1:** Expand \(f(x+h)\) by Taylor's theorem through the \(h^2\) term.
- **7.R2:** Compute \(\frac{d}{dx}e^x\) at \(x=1\).
- **7.R3:** What is machine epsilon, approximately?

## 7.1 Finite differences

Subtracting Taylor expansions at \(x+h\) and \(x\) gives the **forward difference**

\[
\frac{f(x+h)-f(x)}{h}=f'(x)+\frac{h}{2}f''(x)+O(h^2).
\]

Using \(x\pm h\) instead cancels the \(h\) term, giving the **central difference**

\[
\frac{f(x+h)-f(x-h)}{2h}=f'(x)+\frac{h^2}{6}f'''(x)+O(h^4).
\]

Central differences are second-order accurate (\(O(h^2)\) truncation); forward differences are first-order (\(O(h)\)). The orders are truncation statements: they describe exact-arithmetic error as \(h\to0\). Finite arithmetic adds the second error source.

### Worked example: \(e^x\) at \(x=1\)

True value \(f'(1)=e\approx2.71828\).

| \(h\) | Forward error | Central error |
|---|---|---|
| \(0.1\) | \(+0.1406\) | \(+0.00453\) |
| \(0.01\) | \(+0.01364\) | \(+4.5\times10^{-5}\) |
| \(0.001\) | \(+0.001360\) | \(+4.5\times10^{-7}\) |

Central differences win by two orders at each \(h\), as the theory says. But watch \(h=10^{-8}\): both errors become \(\approx-6.6\times10^{-9}\) and worsen with smaller \(h\). That is roundoff taking over.

:::figure finite-difference-stencil
Finite differences replace the tangent by secants. The forward secant uses \(x\) and \(x+h\); the central secant uses \(x-h\) and \(x+h\), symmetrically placed so its slope tracks the tangent to second order.

:::

## 7.2 The step-size trade-off

Truncation error shrinks as \(h\) shrinks (\(O(h)\) forward, \(O(h^2)\) central). Roundoff does the opposite: the numerator \(f(x+h)-f(x)\) is a difference of nearly equal numbers, each carrying absolute error \(\sim\varepsilon|f|\); dividing by \(h\) (or \(2h\)) amplifies it to \(\sim\varepsilon|f|/h\). Total error behaves like \(Ah^{p}+B\varepsilon/h\), minimised where the two terms balance:

- forward difference (\(p=1\)): optimal \(h\sim\varepsilon^{1/2}\approx1.5\times10^{-8}\), best error \(\sim10^{-8}\);
- central difference (\(p=2\)): optimal \(h\sim\varepsilon^{1/3}\approx6\times10^{-6}\), best error \(\sim10^{-10}\).

These are orders of magnitude, not magic constants, but they kill a persistent misconception: *smaller \(h\) is not always better*, and numerical differentiation can never deliver full double precision. That is a theorem-shaped fact about the data, not a defect of any particular formula.

:::figure difference-error-curves
Truncation error falls with \(h\); roundoff rises like \(\varepsilon/h\). Their sum is U-shaped with a minimum near \(\varepsilon^{1/3}\) for central differences. The flat bottom — not the left edge — is where a careful computation lives.

:::

## 7.3 Richardson extrapolation

Central differences with \(h\) and \(h/2\) have errors \(Ch^2\) and \(C(h/2)^2\); eliminating the leading term,

\[
D_R=\frac{4D(h/2)-D(h)}{3}=f'(x)+O(h^4).
\]

### Worked example

For \(e^x\) at \(1\) with \(h=0.2\) and \(0.1\): \(D(0.2)\approx2.73644\), \(D(0.1)\approx2.72281\). Then

\[
D_R=\frac{4(2.72281)-2.73644}{3}\approx2.71827,
\]

error about \(-9\times10^{-6}\), versus \(0.00453\) for \(D(0.1)\) alone — a \(500\)-fold improvement for one extra function evaluation pair. Extrapolation spends evaluations to buy order, the standard bargain of this subject.

```python
def central_diff(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)

def richardson(f, x, h):
    return (4 * central_diff(f, x, h / 2) - central_diff(f, x, h)) / 3
```

## 7.4 Second derivatives and noisy data

The symmetric second-difference formula

\[
\frac{f(x+h)-2f(x)+f(x-h)}{h^2}=f''(x)+\frac{h^2}{12}f^{(4)}(x)+O(h^4)
\]

amplifies roundoff like \(\varepsilon/h^2\), so its optimal \(h\) is larger (\(\sim\varepsilon^{1/4}\)) and its best attainable accuracy worse (about \(10^{-8}\) relative in favourable cases). For \(e^x\) at \(1\): \(h=0.4,0.2,0.1\) give errors \(0.0364,0.00907,0.00227\) — the \(O(h^2)\) quartering is plainly visible. With *measured* data there is a third error: noise in \(f\) is amplified by \(1/h\) (or \(1/h^2\)), so differencing raw data without smoothing is hopeless. Smooth first (Chapter 12), then differentiate; or fit the derivative directly.

### Guided practice

- **7.G1:** Compute the central difference for \(f(x)=x^3\) at \(x=2\) with \(h=0.1\); compare with \(f'(2)=12\).
- **7.G2:** Apply Richardson extrapolation to your 7.G1 pair using also \(h=0.05\). (Compute \(D(0.05)\) first.)

## Chapter summary

Forward differences are \(O(h)\), central \(O(h^2)\), in truncation. Roundoff grows like \(\varepsilon/h\) (first derivative) or \(\varepsilon/h^2\) (second), so each formula has an optimal step and a best-possible accuracy well short of machine precision. Richardson extrapolation cancels the leading truncation term. Differentiating noisy data amplifies noise; smooth first.

## Independent exercises

### A. Fluency

- **7.01:** Forward difference for \(f(x)=x^2\) at \(x=3\), \(h=0.1\). True value \(6\).
- **7.02:** Central difference for \(f(x)=x^2\) at \(x=3\), \(h=0.1\).
- **7.03:** State the truncation order of the central difference.
- **7.04:** Why does roundoff grow as \(h\) shrinks in a difference quotient?
- **7.05:** Second difference for \(e^x\) at \(1\) with \(h=0.2\) (value \(\approx2.72735\)); error?
- **7.06:** Optimal \(h\) scaling for central differences in \(\varepsilon\).

### B. Understanding

- **7.07:** Explain the U-shaped total-error curve.
- **7.08:** Why is central better than forward at the same \(h\) (truncation only)?
- **7.09:** Why can numerical differentiation never reach \(10^{-16}\) accuracy in double precision?

### C. Error analysis

- **7.10:** A learner uses \(h=10^{-14}\) for a central difference of \(e^x\) at \(1\) and gets \(0\). Explain.
- **7.11:** A learner differentiates noisy tabulated data directly and gets wild slopes. Diagnose.

### D. Applications

- **7.12:** Estimate \(f'(1)\) for \(f(x)=\ln x\) by central difference with \(h=0.01\). True value \(1\).
- **7.13:** A speedometer computes velocity from position samples \(0.1\) s apart with position noise \(10^{-3}\) m. Estimate the velocity noise from a forward difference.
- **7.14:** For \(f(x)=\sin x\) at \(x=0\), central difference with any \(h\) is exact. Why?

### E. Transfer and review

- **7.15:** Derive the central-difference error term \(h^2f'''(x)/6\) by subtracting Taylor expansions.
- **7.16:** Richardson for forward differences: errors \(Ch\) and \(C h/2\); find the extrapolated combination and its order.
- **7.17:** Show the second-difference truncation error is \(h^2f^{(4)}/12\) by adding expansions.
- **7.18:** With \(h=10^{-3}\), central-differencing \(e^x\) at \(1\) gave error \(4.5\times10^{-7}\). Which error source dominates there?
- **7.19:** A function is known to relative error \(10^{-6}\) (measured). What step balances truncation for central differences, roughly? (Order-of-magnitude answer.)

### F. Optional challenge

- **7.20:** Prove the optimal central-difference \(h\) scales as \(\varepsilon^{1/3}\) by minimising \(Ah^2+B\varepsilon/h\). State the best achievable error scaling.

<!-- SOLUTIONS -->

**7.R1** \(f(x+h)=f(x)+hf'(x)+\frac{h^2}{2}f''(x)+O(h^3)\).

**7.R2** \(\boxed{e}\).

**7.R3** \(\varepsilon\approx\boxed{2.22\times10^{-16}}\).

**7.G1** \(D=(2.1^3-1.9^3)/0.2=(9.261-6.859)/0.2=\boxed{12.01}\). Error \(0.01=h^2\cdot f'''/6=0.01\cdot6/6\). Exact agreement with theory.

**7.G2** \(D(0.05)=(2.05^3-1.95^3)/0.1=(8.615125-7.414875)/0.1=\boxed{12.0025}\). Richardson: \(D_R=(4D(0.05)-D(0.1))/3=(48.01-12.01)/3=\boxed{12.0}\) (exact here: error term is purely \(h^2\) since \(f^{(5)}=0\)).

**7.01** \(((3.1)^2-9)/0.1=(9.61-9)/0.1=\boxed{6.1}\). Error \(+0.1\).

**7.02** \(((3.1)^2-(2.9)^2)/0.2=(9.61-8.41)/0.2=\boxed{6.0}\) exactly (central differences are exact for quadratics).

**7.03** \(\boxed{O(h^2)}\), error \(\approx h^2f'''(x)/6\).

**7.04** The numerator subtracts nearly equal values; its absolute rounding error \(\sim\varepsilon|f|\) is divided by the tiny \(h\), amplifying relative damage: roundoff \(\sim\varepsilon|f|/h\).

**7.05** Error \(=2.72735-e\approx\boxed{+0.00907}\).

**7.06** \(h_{opt}\sim\varepsilon^{1/3}\approx\boxed{6\times10^{-6}}\).

**7.07** Truncation \(Ah^p\) falls with \(h\); roundoff \(B\varepsilon/h\) rises. Their sum minimises where they balance, giving a U (flat bottom) in log-log view.

**7.08** Symmetry cancels the \(h\) term in the Taylor sum, leaving \(O(h^2)\) instead of \(O(h)\).

**7.09** Roundoff \(\sim\varepsilon/h\) alone exceeds \(10^{-16}\) for every usable \(h\); at the optimum, truncation and roundoff meet around \(10^{-10}\) for central differences.

**7.10** At \(h=10^{-14}\), \(1+h\) rounds to \(1\) in double precision near \(x=1\): \(f(x+h)=f(x-h)\) as stored, so the quotient is \(0\). Catastrophic cancellation taken to the limit.

**7.11** Differencing amplifies noise by \(1/h\); unsmoothed data must be smoothed (or fitted) before differentiating. The wild slopes are noise \(/h\), not signal.

**7.12** \(D=(\ln1.01-\ln0.99)/0.02\approx(0.009950-(-0.010050))/0.02=\boxed{1.00003}\). Error \(\approx3\times10^{-5}\), matching \(h^2|f'''|/6\) with \(f'''=2\).

**7.13** Noise \(\approx2\times10^{-3}/0.1=\boxed{0.02\text{ m/s}}\) (two samples' noise combined over the step). Shorter sampling makes it worse, not better.

**7.14** It is not exact. By oddness the central difference at \(0\) is \((\sin h-\sin(-h))/(2h)=\sin h/h\approx1-h^2/6\): it tends to \(f'(0)=1\) as \(h\to0\) with error \(h^2/6\), but for finite \(h\) it differs from \(1\). Symmetry cancels the odd Taylor terms in the *error expansion*; it does not make the quotient exact. A learner claiming exactness has confused symmetry with exactness.

**7.15** \(f(x\pm h)=f\pm hf'+\frac{h^2}{2}f''\pm\frac{h^3}{6}f'''+\frac{h^4}{24}f^{(4)}+\cdots\). Subtract: \(f(x+h)-f(x-h)=2hf'+\frac{h^3}{3}f'''+\cdots\); divide by \(2h\): \(f'+h^2f'''/6+O(h^4)\).

**7.16** \(D_R=2D(h/2)-D(h)\): errors \(Ch/2\cdot2-Ch=0\); remaining \(O(h^2)\). Forward Richardson gains one order, central gains two when applied to its \(h^2\) term.

**7.17** \(f(x+h)+f(x-h)=2f+h^2f''+\frac{h^4}{12}f^{(4)}+\cdots\); subtract \(2f\), divide by \(h^2\): \(f''+h^2f^{(4)}/12+O(h^4)\).

**7.18** Truncation: \(h^2e/6\approx4.5\times10^{-7}\), while roundoff \(\sim\varepsilon/h\approx2\times10^{-13}\) is negligible. Truncation dominates at \(h=10^{-3}\).

**7.19** Balance \(h^2\sim\delta/h\) with data error \(\delta\sim10^{-6}|f|\): \(h\sim\delta^{1/3}\sim\boxed{10^{-2}}\) (times scale factors). With measured data the optimal step is far larger than with exact function values.

**7.20** Minimise \(g(h)=Ah^2+B\varepsilon/h\): \(g'=2Ah-B\varepsilon/h^2=0\) gives \(h^3=B\varepsilon/(2A)\), so \(h\sim\varepsilon^{1/3}\) and \(g_{min}\sim\boxed{\varepsilon^{2/3}}\approx3.6\times10^{-11}\) up to constants.
