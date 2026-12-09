# 2. Algorithms, Iteration, and Convergence Rates

**Starting point:** Errors and floating point from Chapter 1; limits and sequences from Volume 7.

**Destination:** Write an iterative method as pseudocode with an explicit stopping rule, estimate its rate and order of convergence, and predict iteration counts.

## Readiness check

- **2.R1:** Find \(\lim_{n\to\infty}(1/2)^n\) and \(\lim_{n\to\infty}1/n\).
- **2.R2:** Solve \(2^{-n}<10^{-6}\) for \(n\).
- **2.R3:** Evaluate \(\sum_{k=0}^{\infty}(1/3)^k\).

## 2.1 An algorithm is a contract

A numerical algorithm specifies inputs, outputs, and the rules in between. Pseudocode is the right level for this book: precise enough to test, loose enough to translate into any language. A complete specification answers four questions: What are the inputs and their assumptions? What is the update rule? When do we stop? What do we return if we stop by failure rather than by success?

```python
def bisection(f, a, b, tol, max_iter):
    fa = f(a)
    if fa * f(b) > 0:
        return 0.5 * (a + b), False   # no sign change: there is no bracket to certify
    for _ in range(max_iter):
        m = 0.5 * (a + b)
        if f(m) * fa < 0:
            b = m
        else:
            a, fa = m, f(m)
        if b - a < tol:
            return 0.5 * (a + b), True
    return 0.5 * (a + b), False
```

The contract includes the failure case: after `max_iter` steps the function returns its best bracket midpoint together with `False`, so the caller knows the tolerance was not certified. Silently returning a number after failure is a professional fault, not a convenience.

## 2.2 Stopping criteria: three different tests

A stopping rule compares something computable with a tolerance. The common choices test different quantities, and confusing them is a standard source of false confidence:

- **Step size:** \(|x_{k+1}-x_k|<\tau\). Small steps do not guarantee small error when convergence is slow: if \(x_k=1-2^{-k}\) approached a limit at rate \(1/2\), steps halve each time, but a step criterion with \(\tau=10^{-6}\) can stop while the remaining error is still \(10^{-6}\) — comparable here, but with slower rates the error can exceed the step by a large factor.
- **Residual:** \(|f(x_k)|<\tau\). A small residual certifies a good *fit to the equation as evaluated*, not a small error. If \(f'\) is tiny near the root, \(x_k\) can be far away while \(f(x_k)\) is tiny. Chapter 4 exploits this.
- **Bracket width:** for bracketing methods, \(b-a<\tau\) certifies error at most \(\tau/2\) for the midpoint, unconditionally. This is the gold standard when available.

A safe rule combines tests and uses both absolute and relative tolerances: stop when \(|x_{k+1}-x_k|\le\tau_{abs}+\tau_{rel}|x_{k+1}|\). The relative part lets large answers stop earlier in absolute terms; the absolute part handles answers near zero.

## 2.3 Rate and order of convergence

Let \(e_k=|x_k-x^\ast|\) be the error at step \(k\). A sequence converges **linearly** with rate \(\rho\in(0,1)\) if \(e_{k+1}\approx\rho e_k\). It converges with **order \(p\)** if

\[
e_{k+1}\approx C\,e_k^{\,p}\quad\text{for some }C>0.
\]

Order \(p=2\) is quadratic convergence: each step roughly doubles the number of correct digits. Order \(p=1\) is linear convergence, where each step gains a fixed number of digits only if \(\rho\) is small. The **rate** and the **order** and the **iteration count** are three different summaries: order describes how error transforms per step, rate is the constant factor for linear convergence, and count is how many steps a given tolerance needs. Doubling the order does not double the speed if the starting error is not yet small; asymptotic statements describe behaviour near the limit.

### Worked example: counting bisection steps

Bisection (Chapter 3) halves the bracket each step. Starting from \([1,2]\) for \(\sqrt2\), the error after \(k\) steps is at most \(2^{-k-1}\). For error below \(10^{-6}\) we need \(2^{-k-1}<10^{-6}\), that is \(k+1>\log_2(10^{6})\approx19.93\), so \(k\ge19\) steps suffice (twenty bracket halvings guarantee it). Each step buys exactly one binary digit — predictable, and slow.

### Worked example: reading an order from numbers

Suppose errors are \(e_k=0.1,0.01,0.001\): each step multiplies error by \(0.1\), linear with rate \(0.1\). Suppose instead \(e_k=0.1,0.001,10^{-7}\): ratios suggest \(e_{k+1}\approx e_k^{2}\) (up to constants), quadratic. Estimating order from three terms is a diagnostic, not a proof; Chapter 4 returns to measuring orders empirically.

:::figure convergence-rates
On a logarithmic error axis, linear convergence is a straight line (constant gain per step), while quadratic convergence bends downward ever more steeply (digits double). The picture is asymptotic: it describes behaviour once the iteration is near its limit.

:::

## 2.4 Order notation for work and error

We write \(O(\cdot)\) for "bounded by a constant multiple of" and \(o(\cdot)\) for "negligible compared with". A method whose error term is \(Ch^{p}\) has truncation error \(O(h^{p})\): halving \(h\) divides the error by \(2^{p}\), eventually. The hidden constant matters in practice; an \(O(h^4)\) method with a huge constant loses to an \(O(h^2)\) method with a small one at the \(h\) actually used. Operation counts grow the same way: Gaussian elimination costs \(O(n^3)\) operations (Chapter 10), which is why preprocessing a factorisation once and solving many times is worthwhile.

## 2.5 Testing before trusting

Test an implementation on problems with known answers, degenerate cases, and cases designed to break it:

```python
def test_bisection():
    root, ok = bisection(lambda x: x*x - 2, 1.0, 2.0, 1e-12, 100)
    assert ok and abs(root*root - 2) < 1e-12
    root, ok = bisection(lambda x: x*x + 1, -1.0, 1.0, 1e-12, 100)
    assert not ok  # no sign change: must report failure
```

The second test is as important as the first. A solver that returns a plausible number for \(x^2+1=0\) has failed silently, which is worse than failing loudly.

:::figure tolerance-stopping
A tolerance band turns a convergent sequence into a finite computation. The stopping test decides whether the band certifies the quantity you actually care about — step, residual, and bracket width are different quantities with different guarantees.

:::

### Guided practice

- **2.G1:** Count bisection steps from \([0,1]\) to guarantee error below \(10^{-9}\).
- **2.G2:** Errors \(0.2,0.04,0.0016\) come from which convergence type? Estimate the pattern.

## Chapter summary

An algorithm is a contract with a stopping rule and an honest failure return. Step, residual, and bracket tests certify different things; none should be used blindly. Linear convergence multiplies error by a rate each step; order \(p\) raises error to the \(p\)-th power. Iteration counts follow by taking logarithms. Test solvers on known answers and on inputs designed to fail.

## Independent exercises

### A. Fluency

- **2.01:** Solve \(3^{-n}<10^{-9}\) for integer \(n\).
- **2.02:** If \(e_{k+1}=0.3e_k\) and \(e_0=1\), find \(e_5\).
- **2.03:** If \(e_{k+1}=e_k^2\) and \(e_0=0.1\), find \(e_1,e_2,e_3\).
- **2.04:** State two quantities a stopping rule might test in root finding, and what each certifies.
- **2.05:** Write pseudocode for computing \(x^2\) by repeated multiplication count, in at most three lines.
- **2.06:** How many halvings reduce an interval of length \(8\) to below \(10^{-4}\)?

### B. Understanding

- **2.07:** Distinguish order, rate, and iteration count with one example each.
- **2.08:** Why does a small residual not guarantee a small error? Give a function where they differ dramatically.
- **2.09:** Explain why an \(O(h^4)\) method can lose to an \(O(h^2)\) method at practical \(h\).

### C. Error analysis

- **2.10:** A solver stops when \(|x_{k+1}-x_k|<10^{-10}\) for a linearly convergent method with rate \(0.99\). Estimate the remaining error and the flaw.
- **2.11:** A learner claims quadratic convergence from two error values \(0.1\) then \(0.01\). Correct the reasoning.

### D. Applications

- **2.12:** A fixed-point iteration has rate \(0.5\) and starts with error \(2\). How many steps for error below \(10^{-8}\)?
- **2.13:** A bank balance iteration multiplies by \(1.0001\) daily. What type of "convergence" is this, and why is a stopping rule based on step size wrong here?
- **2.14:** Design a test input that breaks a bisection implementation which assumes \(f(a)<0<f(b)\).

### E. Transfer and review

- **2.15:** For \(e_{k+1}=Ce_k^p\) with \(p>1\), explain why small starting error matters more than the constant \(C\).
- **2.16:** Show that bisection from \([a,b]\) needs at most \(\lceil\log_2((b-a)/\tau)\rceil\) halvings for bracket width \(\tau\).
- **2.17:** A method reports success when the residual is below \(10^{-14}\) for \(f(x)=10^{-8}(x-3)\). Can the root be far? Explain with numbers.
- **2.18:** Convert "six correct digits" into a relative tolerance.
- **2.19:** Why should a solver return a failure flag instead of its last iterate? Give a professional reason.

### F. Optional challenge

- **2.20:** For quadratic convergence \(e_{k+1}=Ce_k^2\) with \(C=1\), starting from \(e_0=10^{-1}\), prove by induction that \(e_k=10^{-2^k}\) and count steps to below \(10^{-16}\).

<!-- SOLUTIONS -->

**2.R1** \(\boxed{0}\) and \(\boxed{0}\).

**2.R2** \(n>\log_2(10^{6})\approx19.93\), so \(\boxed{n\ge20}\).

**2.R3** \(1/(1-1/3)=\boxed{3/2}\).

**2.G1** Need \(2^{-k}<10^{-9}\): \(k>\log_2(10^{9})\approx29.9\), so \(\boxed{30}\) halvings.

**2.G2** Each error is the square of the previous: \(0.04=0.2^2\), \(0.0016=0.04^2\). \(\boxed{\text{Quadratic convergence (order }p=2\text{).}}\)

**2.01** \(n>\ln(10^{9})/\ln3\approx18.86\), so \(\boxed{n\ge19}\).

**2.02** \(e_5=0.3^{5}=\boxed{0.00243}\).

**2.03** \(\boxed{e_1=0.01,\ e_2=0.0001,\ e_3=10^{-8}}\).

**2.04** Step size \(|x_{k+1}-x_k|\) certifies the last move was small; residual \(|f(x_k)|\) certifies the equation is nearly satisfied at \(x_k\) as evaluated. Neither alone certifies \(|x_k-x^\ast|\) without extra theory.

**2.05** Example: `y = 0; for i in 1..2: y = y + x` gives \(2x\); for \(x^2\): `y = x; y = y * x; return y`. Any correct three-line loop is acceptable.

**2.06** Need \(8/2^k<10^{-4}\): \(2^k>80000\), \(k>\log_2 80000\approx16.29\), so \(\boxed{17}\) halvings.

**2.07** Order: exponent in \(e_{k+1}\approx Ce_k^p\). Rate: the multiplier \(\rho\) for linear convergence. Count: steps to reach a tolerance, found by logarithms. Example: bisection has order \(1\), rate \(1/2\), and needs about \(20\) steps for \(10^{-6}\).

**2.08** If \(f\) is flat near its root, a large \(x\)-error produces tiny \(f(x)\). Example: \(f(x)=10^{-8}(x-3)\) has \(|f(x)|<10^{-14}\) for all \(|x-3|<10^{-6}\) — and more dramatically \(|f(103)|=10^{-6}\) while the error is \(100\).

**2.09** The \(O(h^4)\) constant may be enormous (large fourth derivative), so \(Ch^4\) exceeds the competitor's \(C'h^2\) until \(h\) is very small. Asymptotic order describes eventual behaviour, not behaviour at the \(h\) in hand.

**2.10** Remaining error \(\approx\) step \(\times\rho/(1-\rho)\approx10^{-10}\times99\approx\boxed{10^{-8}}\). A small step with slow rate still leaves error about \(100\) times the step.

**2.11** One ratio pair cannot establish order: \(0.01=0.1^2\) also fits linear convergence with rate \(0.1\). Order claims need at least three successive errors, and ideally a theorem.

**2.12** Need \(2\cdot0.5^{k}<10^{-8}\): \(0.5^k<5\times10^{-9}\), \(k>\log_2(2\times10^{8})\approx27.6\), so \(\boxed{28}\) steps.

**2.13** It diverges (grows without bound); there is no limit to converge to. A step-size rule would run forever or stop arbitrarily. Growth problems need a horizon or a target, not a convergence test.

**2.14** Any bracket with \(f(a)>0>f(b)\) (signs reversed), e.g. \(f(x)=2-x^2\) on \([1,2]\): code assuming \(f(a)<0\) keeps the wrong half and converges to an endpoint or fails.

**2.15** With \(e_0\) small, \(e_1=Ce_0^2\) is already tiny and squaring dominates; with \(e_0\ge1/C\) the iteration may not contract at all. The basin of attraction is set by size, not by \(C\) alone.

**2.16** After \(k\) halvings the width is \((b-a)/2^k\). Requiring \((b-a)/2^k\le\tau\) gives \(k\ge\log_2((b-a)/\tau)\); rounding up gives the stated count.

**2.17** Yes — that is the point. A residual \(|f(x)|=10^{-8}|x-3|\) below \(10^{-14}\) forces \(|x-3|<10^{-6}\): an error up to \(10^{-6}\), eight orders of magnitude worse than the residual suggests. In general, error \(\approx\) residual divided by \(|f'|\) (here \(10^{-14}/10^{-8}=10^{-6}\)), so a flatter \(f\) converts modest residuals into huge errors: residual \(10^{-6}\) with this \(f\) allows \(|x-3|=100\). A small residual certifies root accuracy only through \(|f'|\) (or a bracket).

**2.18** Relative tolerance \(\boxed{10^{-6}}\) (error below one unit in the sixth significant digit).

**2.19** Callers make decisions based on the number; a silent failure flag lets them retry, refine, or warn. Returning an uncertified value as if certified propagates a hidden error into downstream work.

**2.20** Induction: \(e_{k+1}=e_k^2=(10^{-2^k})^2=10^{-2^{k+1}}\). Need \(2^k>16\), so \(\boxed{k\ge5}\) steps from \(e_0=10^{-1}\) to below \(10^{-16}\) (five squarings reach \(10^{-32}\)).
