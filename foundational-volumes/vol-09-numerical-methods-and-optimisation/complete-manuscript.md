# Numerical Methods and Optimisation

**Volume 9 · Mathematics for Independent Learners**

## How to use this book

Most problems worth solving cannot be solved exactly: the equation has no closed form, the system has a million unknowns, or the function is known only from measurements. Numerical methods turn such problems into finite computations *with error statements*. A number without an error claim is unfinished; this book teaches you to attach the claim, and to know when the claim is justified.

The route is deliberate. Chapters 1–2 build the language of error, floating point, conditioning, and convergence. Chapters 3–9 treat scalar problems: roots, interpolation, differentiation, integration. Chapters 10–13 treat systems: linear equations, iteration, least squares, eigenvalues. Chapters 14–15 treat optimisation, and Chapter 16 synthesises everything into professional practice: verification, validation, scaling, and reproducibility.

### Prerequisites

Use algebra and functions from Volumes 2–3, matrices and eigenpairs from Volume 5, and limits, derivatives, integrals, and Taylor's theorem from Volume 7. Basic programming is assumed at the level of reading short pseudocode and Python excerpts; every excerpt is explained mathematically before it appears. No prior numerical analysis is assumed.

### The route through the book

- **Chapters 1–2:** why approximation is unavoidable; floating point, cancellation, conditioning; algorithms, stopping rules, convergence rates and orders.
- **Chapters 3–4:** root finding by bisection and fixed-point iteration; Newton, secant, false position, hybrids, and their failure modes.
- **Chapters 5–6:** polynomial interpolation (Lagrange, Newton, error term, Runge); splines, monotonicity, and the extrapolation warning.
- **Chapters 7–9:** numerical differentiation (truncation vs roundoff, Richardson); trapezoid/Simpson; Gauss, adaptive, singular, and Monte Carlo integration.
- **Chapters 10–13:** elimination, pivoting, LU, conditioning; Jacobi, Gauss–Seidel, conjugate gradient; least squares; eigenvalues by power, inverse, Rayleigh, QR.
- **Chapters 14–16:** unconstrained optimisation; constrained optimisation and KKT; reliability, verification, validation, and professional reporting.

### How to study

Read a worked example with a pencil, then recompute it. For every method, ask four questions: What are the assumptions? What is the error order? How does it fail? What does the stopping test actually certify? The exercises in each chapter are ordered from fluency to challenge; the error-analysis items (category C) train exactly the scepticism this subject demands.

Two distinctions run through the book. *Truncation* error (from finite steps) fights *rounding* error (from finite precision): more work helps the first and hurts the second. And *residual* (how well the computed answer satisfies the equations) is not *error* (how far it is from the true answer): conditioning is the bridge, and Chapter 10 builds it.

### Questions, solutions, and navigation

Every indexed question has a solution in the final part, after all chapters and the reference. Click a question label to visit its solution; click the solution label to return. For example, **4.R1** is a readiness check, **4.G1** guided practice, and **4.12** Independent Exercise 12 of Chapter 4. The contents contain actual PDF page numbers, and bookmarks provide further navigation.

### Conventions

- Floating point means IEEE double precision (53 binary digits) unless stated otherwise; machine epsilon is \(\varepsilon=2^{-52}\).
- \(O(\cdot)\) hides a constant; orders are stated for smooth functions under the hypotheses given. Observed orders from tables are diagnostics, not proofs.
- Convergence theorems are labelled: *proved/sketched*, *stated without proof*, or *stated without proof — see references*. Where a result is used without proof, its hypotheses are stated in full.
- Finite-precision computation is never presented as proof. Numerical tables evidence behaviour; theorems (labelled) cover generality.
- Code excerpts are pseudocode or short Python with only the standard library; they are tested by the volume's checking scripts where they make numerical claims.

### What finite precision can and cannot do

A program that prints sixteen digits has not established sixteen digits. Conditioning bounds what the *data* allow; stability bounds what the *algorithm* preserves; truncation bounds what the *step count* delivers. This volume computes all three whenever a precision claim is made, and Chapter 16 turns the habit into a reporting checklist.

### What this volume does—and does not—promise

It gives a first course in numerical analysis and optimisation: roots, interpolation, differentiation, integration, linear systems, least squares, eigenvalues, and constrained/unconstrained optimisation, each with assumptions, derivations or labelled statements, error orders, failure cases, and worked numbers. It does not treat differential equations, FFT, sparse-direct internals, global optimisation, or stochastic optimisation beyond Monte Carlo integration. Those are later subjects. The aim is independent reasoning: know what a computation means, when to trust it, and how to check.


---

# 1. Why Numerical Methods? Error, Floating Point, and Trust

**Starting point:** Algebra, functions, limits, derivatives, and integrals from Volumes 2, 3, and 7, and matrices from Volume 5.

**Destination:** Explain why most problems must be approximated, distinguish rounding from truncation error, read a floating-point number, and estimate absolute and relative error and conditioning.

## Readiness check

- **1.R1:** Convert \(0.5\) and \(0.25\) to binary fractions.
- **1.R2:** Find the absolute and relative error of the approximation \(3.14\) for \(\pi\).
- **1.R3:** Solve \(x^2=2\) for \(x>0\), and state why the answer is not a finite decimal.

## 1.1 Approximation is the rule, not the exception

A numerical method replaces a problem we cannot solve exactly — or cannot solve exactly in finite time — by a finite computation. Three different barriers force this. First, *existence*: most equations have no formula in elementary functions, such as \(e^x=x^2+3\) or \(\cos x=x\). Second, *size*: a linear system with a million unknowns cannot be solved by hand, but a systematic algorithm can. Third, *information*: a measured function is known only at sample points, yet we need its integral, derivative, or best fit everywhere.

A numerical answer is therefore a pair: a value, and a statement about its error. A decimal with no error claim is unfinished work. This chapter builds the vocabulary for error claims; later chapters attach specific error formulas to specific methods.

There are three sources of error, and keeping them apart is the whole subject in miniature:

- **Modelling error:** the equations may not describe the real situation. No amount of computation repairs a wrong model. Chapter 16 returns to this.
- **Truncation error:** the error from replacing an infinite process (a limit, a series, a refinement) by a finite one. It can usually be made smaller by doing more steps.
- **Rounding error:** the error from storing numbers in finite precision. Doing more steps can make this *larger*, because each step adds new rounding.

A good method balances the last two. A stopping rule that ignores rounding can chase digits that do not exist; a rule that ignores truncation stops far from the answer.

Finite-precision computation is not a proof. A program that prints ten stable digits has sampled ten digits; it has not proved a theorem about every input. Where this book states a convergence theorem, we label whether it is proved, sketched, or used without full proof.

## 1.2 Floating point: binary numbers with limited digits

Computers store numbers in binary. A double-precision number has a sign, a 52-bit stored fraction (53 bits of precision including the leading \(1\)), and an 11-bit exponent. Write a nonzero stored number as

\[
x = \pm m \cdot 2^{e}, \qquad 1 \le m < 2,
\]

where \(m\) has 53 significant binary digits. The spacing between consecutive stored numbers near \(x\) is the **unit in the last place** (ulp). Near \(1\), the spacing is \(2^{-52}\approx 2.22\times10^{-16}\). This number is the **machine epsilon** \(\varepsilon\): the smallest positive number such that \(1+\varepsilon\) is distinguishable from \(1\) in double precision.

:::figure floating-point-ladder
Stored doubles near \(1\) are spaced by \(2^{-52}\approx2.2\times10^{-16}\). Near \(1024\) the spacing is \(2^{-42}\), about \(2.3\times10^{-13}\): absolute spacing grows with size, while relative spacing stays roughly constant. That trade-off is the essence of floating point.

:::

Because \(10\) is not a power of \(2\), most decimal fractions have no exact binary form: \(0.1\) is stored as a binary fraction that is slightly larger than \(1/10\). The stored value is the nearest representable number to the intended one, and the discrepancy is at most half an ulp. **Rounding error** is this forced adjustment. It is relative: storing \(x\) to 53 binary digits gives a relative error at most \(2^{-53}\approx1.1\times10^{-16}\), whatever the size of \(x\) — unless \(x\) is so small that denormal numbers run out of bits, a boundary case we note but do not pursue.

### Worked example: how big is one ulp at \(1000\)?

Since \(512\le1000<1024=2^{10}\), numbers near \(1000\) have exponent \(9\), and the spacing is \(2^{9-52}=2^{-43}\approx1.14\times10^{-13}\). So \(1000\) and \(1000+10^{-13}\) are the *same* stored number, while \(1000\) and \(1000+2\times10^{-13}\) differ by about two ulps. Absolute precision is worse for large numbers; relative precision, about \(10^{-16}\), is unchanged.

## 1.3 Absolute error, relative error, and significant digits

For an approximation \(\hat x\) to a true value \(x\),

\[
\text{absolute error}=|\hat x-x|,\qquad
\text{relative error}=\frac{|\hat x-x|}{|x|}.
\]

Relative error is meaningless when \(x=0\); then only absolute error makes sense. A relative error of \(10^{-6}\) corresponds to about six correct decimal digits. Two computations can have the same relative error but wildly different absolute errors if their scales differ, which is why this book always states which error is meant.

### Worked example: error in \(3.14\) for \(\pi\)

With \(\pi\approx3.14159265\),

\[
|3.14-\pi|\approx0.00159,\qquad
\text{relative error}\approx\frac{0.00159}{3.14159}\approx5.1\times10^{-4}.
\]

The absolute error is about \(1.6\times10^{-3}\); the relative error is about \(5\times10^{-4}\), roughly three to four significant digits.

## 1.4 Catastrophic cancellation

Cancellation occurs when two nearly equal numbers are subtracted and the significant digits destroy each other. The result inherits the *absolute* rounding errors of the operands, which are now large compared with the difference.

### Worked example: \(\sqrt{1+x}-1\) for tiny \(x\)

Algebraically,

\[
\frac{\sqrt{1+x}-1}{x}=\frac{1}{\sqrt{1+x}+1},
\]

by multiplying numerator and denominator by \(\sqrt{1+x}+1\). The right side is harmless for small \(x\): at \(x=10^{-8}\) it gives \(0.49999999875\). The left side asks a computer to subtract \(1\) from \(\sqrt{1+x}\approx1+5\times10^{-9}\); in double precision the subtraction keeps absolute error of order \(10^{-16}\), so the quotient by \(10^{-8}\) has error of order \(10^{-8}\) (numbers computed in Chapter 1's checks: at \(x=10^{-12}\) the naive form gives \(0.50004445\), and at \(x=10^{-16}\) it gives \(0\)). The cure is algebraic rearrangement before evaluation, not more precision. Chapter 7 shows the same trap inside finite differences.

:::figure cancellation-loss
For \(\sqrt{x+1}-\sqrt{x}\) the true value is \(1/(\sqrt{x+1}+\sqrt{x})\), which a stable formula gives accurately. The direct difference loses digits as \(x\) grows, because the two square roots agree to many places before they are subtracted.

:::

## 1.5 Conditioning: how sensitive is the question?

Even with exact arithmetic, a small change in the data may produce a large change in the answer. That sensitivity is a property of the *problem*, not of any algorithm: the problem is **ill-conditioned**. A method applied to an ill-conditioned problem cannot deliver accurate digits, however carefully coded.

For a function \(f\), the relative condition number at \(x\) is

\[
\kappa_f(x)=\left|\frac{x f'(x)}{f(x)}\right|,
\]

so that \(\frac{|\Delta f|}{|f|}\approx\kappa_f\frac{|\Delta x|}{|x|}\). For \(f(x)=x^2-2\) at the root \(\sqrt2\), the relevant sensitivity is in the inverse direction: a residual error \(\delta\) in \(f\) moves the root by about \(\delta/|f'(\sqrt2)|=\delta/(2\sqrt2)\). For linear systems \(Ax=b\), Chapter 10 defines \(\kappa(A)=\|A\|\,\|A^{-1}\|\) and proves the working rule: relative error in the solution can be up to \(\kappa(A)\) times the relative error in the data.

Conditioning is not optional decoration. Before computing, ask whether the answer *can* be known to the accuracy requested. If \(\kappa\) is \(10^{12}\), double precision (relative \(10^{-16}\)) can promise at best about four digits, and a program printing sixteen is printing noise.

### Worked example: a squaring that amplifies

Suppose \(x\) is known to relative error \(10^{-8}\) and we need \(f(x)=x^{10}\). Then \(\kappa_f=10\), so \(f\) has relative error about \(10^{-7}\). The computation added no error; the data already limited the answer. Reporting \(x^{10}\) to twelve digits would be dishonest.

## 1.6 Reproducibility

The same code on the same machine with the same input gives the same output, so a numerical result is reproducible in that narrow sense. It is not automatically reproducible *as mathematics*: different orderings of summation, different libraries, or parallel reductions can change the last digits and, for ill-conditioned problems, every digit. Chapter 16 turns this into a checklist: record the method, the tolerance, the data, and the software versions, and test on problems with known answers.

### Guided practice

- **1.G1:** Compute the spacing of doubles near \(4\), and the relative spacing.
- **1.G2:** Rewrite \(\sqrt{x+1}-\sqrt{x}\) in a form safe for large \(x\), and evaluate both forms at \(x=10^{8}\).

## Chapter summary

Numerical methods exist because exact solutions are often unavailable, too large, or known only from samples. Error has three sources — modelling, truncation, and rounding — which must be kept separate. Doubles carry 53 binary digits; machine epsilon is \(2^{-52}\); rounding is relative, cancellation is absolute, and conditioning bounds what any method can deliver. A trustworthy answer states its error, not just its digits.

## Independent exercises

### A. Fluency

- **1.01:** Write \(0.75\) and \(0.625\) as binary fractions.
- **1.02:** State machine epsilon for double precision and its decimal value.
- **1.03:** Find the absolute and relative error of \(1.414\) for \(\sqrt2\).
- **1.04:** How many ulps separate \(1\) and \(1+10^{-15}\) approximately? Is \(1+10^{-15}\) stored as \(1\)?
- **1.05:** Compute the relative condition number of \(f(x)=x^3\) at \(x=2\).
- **1.06:** Find ulp spacing near \(2^{20}\) and its relative size.

### B. Understanding

- **1.07:** Explain why rounding error is called relative while cancellation error is effectively absolute.
- **1.08:** Why can more steps of an iteration make the final answer worse? Name the two error sources in tension.
- **1.09:** A program prints \(28\) digits for \(\sqrt2\). How many can double precision justify? Explain.

### C. Error analysis

- **1.10:** A learner subtracts two numbers agreeing to 14 digits and reports the difference to 14 digits. Correct the claim.
- **1.11:** A learner says doubling the number of trapezoid panels always improves accuracy. Give the flaw and the name of the competing error.

### D. Applications

- **1.12:** A temperature is recorded as \(20.0000001^\circ\)C with instrument uncertainty \(10^{-6}\) relative. To how many digits can a computed heat-flow difference be trusted if it involves subtracting two such readings?
- **1.13:** Interest compounded daily is computed by repeated multiplication by \(1+r/365\). Identify the rounding source and why it stays relatively small.
- **1.14:** A bridge deflection is computed from loads known to \(1\%\). The program prints \(0.123456789\) m. What should be reported instead, and why?

### E. Transfer and review

- **1.15:** Rationalise \(\dfrac{\sqrt{2+h}-\sqrt2}{h}\) and evaluate the stable form at \(h=10^{-10}\).
- **1.16:** Show that \(f(x)=1/x\) has relative condition number \(1\) for all \(x\ne0\).
- **1.17:** For \(f(x)=e^x\) at \(x=1\), find \(\kappa_f\) and interpret it.
- **1.18:** Explain why relative error is undefined for a true value of \(0\), and what to report instead.
- **1.19:** Give an example where absolute error is tiny but relative error is large, and vice versa.

### F. Optional challenge

- **1.20:** The quadratic formula subtracts \(\sqrt{b^2-4ac}\) from \(b\) when \(b>0\). Rewrite the smaller root in cancellation-safe form using the product of roots \(c/a\).



---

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



---

# 3. Root Finding I: Bisection and Fixed-Point Iteration

**Starting point:** Continuity and the Intermediate Value Theorem from Volume 7; convergence language from Chapter 2.

**Destination:** Find roots by bisection with a guaranteed bracket, and by fixed-point iteration when a contraction condition holds; recognise when each method must fail.

## Readiness check

- **3.R1:** State the Intermediate Value Theorem for a continuous function on \([a,b]\).
- **3.R2:** Find \(\cos(0)\) and \(\cos(\pi/2)\).
- **3.R3:** If \(|g'(x)|\le0.5\) on an interval, what does the Mean Value Theorem give for \(|g(u)-g(v)|\)?

## 3.1 The root-finding problem

Given \(f\), find \(x^\ast\) with \(f(x^\ast)=0\). We assume \(f\) is continuous on the working interval; without continuity a sign change need not contain a root: \(f(x)=1/x\) changes sign across \(0\) on \([-1,1]\) but has no root there. Discontinuities are the first failure mode of every bracketing method.

## 3.2 Bisection: guaranteed, one bit at a time

If \(f(a)\) and \(f(b)\) have opposite signs, the IVT promises a root inside. Evaluate at the midpoint \(m=(a+b)/2\); whichever half keeps the sign change becomes the new bracket. The root stays inside forever (**bracketing invariant**), and after \(k\) steps the bracket width is \((b-a)/2^k\), so the midpoint has error at most \((b-a)/2^{k+1}\). Bisection converges linearly with rate \(1/2\), needs no derivatives, and never diverges — provided the function is continuous and the initial signs are correct. Its cost is slowness and its need for a bracket, which fails when roots are even-multiplicity (no sign change) or when no bracket is at hand.

### Worked example: \(\sqrt2\) by bisection

For \(f(x)=x^2-2\) on \([1,2]\): \(f(1)=-1<0<f(2)=2\).

| Step | Bracket | Width |
|---|---|---|
| 0 | \([1,\ 2]\) | \(1\) |
| 1 | \([1,\ 1.5]\) | \(0.5\) |
| 2 | \([1.25,\ 1.5]\) | \(0.25\) |
| 3 | \([1.375,\ 1.5]\) | \(0.125\) |
| 4 | \([1.375,\ 1.4375]\) | \(0.0625\) |

Each step's midpoint improves the certified error bound by half. After \(20\) halvings the width is below \(10^{-6}\).

:::figure bisection-brackets
Each bisection step keeps the half-interval whose endpoints still straddle a sign change. The bracket width is a certificate: the root is inside, with certainty, whatever the function does between sample points — as long as it is continuous.

:::

## 3.3 Fixed-point iteration

Rewrite \(f(x)=0\) as \(x=g(x)\). Starting from \(x_0\), iterate \(x_{k+1}=g(x_k)\). A **fixed point** of \(g\) is exactly a root of \(f\). Geometrically one plots \(y=x\) and \(y=g(x)\) and walks the staircase between them (the cobweb).

### Worked example: \(\cos x=x\)

Take \(g(x)=\cos x\), \(x_0=0.5\). Then \(x_1=\cos(0.5)\approx0.8776\), \(x_2\approx0.6390\), \(x_3\approx0.8027\), converging to the Dottie number \(x^\ast\approx0.739085\). The errors shrink by a factor near \(|g'(x^\ast)|=|\!-\sin(x^\ast)|\approx0.674\) per step: linear convergence, and the rate is visible in the cobweb's tightening staircase.

:::figure cobweb-contraction
Cobweb iteration for \(x=\cos x\). Each horizontal-then-vertical step replaces the current guess by \(g\) applied to it. The staircase spirals in because \(|g'(x^\ast)|=\sin(x^\ast)\approx0.67<1\): near the fixed point, \(g\) shrinks distances.

:::

## 3.4 The contraction condition

**Theorem (used with proof sketch).** If \(g\) maps a closed interval \(I\) into itself and \(|g'(x)|\le L<1\) on \(I\), then \(g\) has exactly one fixed point in \(I\), iteration from any start in \(I\) converges to it linearly with rate \(L\), and

\[
|x_k-x^\ast|\le\frac{L^k}{1-L}|x_1-x_0|.
\]

The proof sketch: the Mean Value Theorem gives \(|g(u)-g(v)|\le L|u-v|\), so successive errors shrink by \(L\); summing the geometric series gives the bound; existence follows because \(g(x)-x\) changes sign across \(I\) when \(g\) maps \(I\) into itself, so the IVT supplies a fixed point. The a-posteriori form \(|x_k-x^\ast|\le\frac{L}{1-L}|x_k-x_{k-1}|\) is the practical stopping estimate: it converts an observed step into an error bound, and it is exactly the correction Chapter 2's exercise 2.10 warns about when \(L\) is close to \(1\).

The condition \(L<1\) is sufficient, not necessary, and it is local near the solution that matters. Newton iteration (Chapter 4) is fixed-point iteration with \(g(x)=x-f(x)/f'(x)\) chosen so \(g'(x^\ast)=0\), giving quadratic convergence — when \(f'\) is not near zero.

Choice of \(g\) matters. For \(x^2-2=0\), \(g(x)=(x+2/x)/2\) (Newton's form) converges quadratically from \(x_0=1\): \(1.5,1.4167,1.41422,\dots\). The algebraically equivalent \(g(x)=\sqrt{2}\) "iteration" is not an iteration at all, and \(g(x)=x^2-1\) diverges from most starts because \(|g'|=2|x|>1\) near \(\sqrt2\). Same equation, different \(g\), opposite fates.

### Guided practice

- **3.G1:** Run three bisection steps for \(x^3-x-1=0\) on \([1,2]\).
- **3.G2:** Check the contraction condition for \(g(x)=\cos x\) on \([0,1]\).

## Chapter summary

Bisection needs continuity and a sign change; it guarantees a shrinking bracket and linear convergence at rate \(1/2\). Fixed-point iteration needs a suitable rewriting \(x=g(x)\); a contraction \(|g'|\le L<1\) gives existence, uniqueness, linear convergence, and computable error bounds. The rewriting is part of the method: a bad \(g\) diverges even when the equation is benign.

## Independent exercises

### A. Fluency

- **3.01:** Give a bracket for the root of \(x^3-x-1\) and verify the sign change.
- **3.02:** Run two bisection steps for \(x^2-5\) on \([2,3]\).
- **3.03:** For \(g(x)=1+x-x^2\), find \(g'(x)\) and where \(|g'|<1\).
- **3.04:** State the bracketing invariant of bisection.
- **3.05:** Starting from \(x_0=0\), iterate \(x_{k+1}=\cos(x_k)\) twice.
- **3.06:** How many bisection steps from \([0,4]\) guarantee width below \(10^{-10}\)?

### B. Understanding

- **3.07:** Why does bisection fail for a root of even multiplicity?
- **3.08:** Explain, with the cobweb, why \(|g'(x^\ast)|>1\) repels iteration.
- **3.09:** Why is the contraction condition sufficient but not necessary?

### C. Error analysis

- **3.10:** A learner applies bisection to \(1/x\) on \([-1,1]\). Diagnose the failure.
- **3.11:** A learner reports the endpoint of a width-\(10^{-8}\) bracket as the root with error \(10^{-8}\). Correct the bound.

### D. Applications

- **3.12:** Use bisection logic to bracket the solution of \(e^x=x+2\) in \((1,2)\); give signs.
- **3.13:** The equation \(\ln x = x/2\) has a root near \(x\approx4.3\)? Check signs at \(4\) and \(5\) and refine once.
- **3.14:** A thermostat switches equipment at a sign change of a continuous temperature error. Which textbook method is this, and what is guaranteed?

### E. Transfer and review

- **3.15:** Prove the a-posteriori bound \(|x_k-x^\ast|\le\frac{L}{1-L}|x_k-x_{k-1}|\) for a contraction, by summing a geometric series.
- **3.16:** Show \(g(x)=(x+2/x)/2\) for \(\sqrt2\) satisfies \(g(x)-\sqrt2=(x-\sqrt2)^2/(2x)\); state the convergence consequence.
- **3.17:** Newton's iteration (Chapter 4 preview) writes \(x^3-2=0\) as \(x=g(x)=x-(x^3-2)/(3x^2)\). Compute one step from \(x_0=1.5\) and compare with \(\sqrt[3]{2}\approx1.2599\).
- **3.18:** Why does iteration for \(g(x)=x^2-1\) diverge from \(x_0=2\)? Answer with \(|g'|\).
- **3.19:** Bisection on \([1,2]\) for \(\sqrt2\): after \(k\) steps bound the midpoint error and evaluate at \(k=10\).

### F. Optional challenge

- **3.20:** Construct a continuous \(f\) with \(f(0)<0<f(1)\) whose root bisection finds, but where bisection's midpoint sequence converges to the root from only one side eventually. Explain why the bracket still certifies error.



---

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



---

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



---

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



---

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



---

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



---

# 9. Numerical Integration II: Gauss, Adaptive, Singular, and Monte Carlo

**Starting point:** Newton–Cotes rules and their error orders from Chapter 8.

**Destination:** Explain Gaussian quadrature, adaptive refinement, singular integrands, and Monte Carlo integration with its \(1/\sqrt{N}\) error scaling.

## Readiness check

- **9.R1:** Where are the roots of \(x^2-1/3\)? (You will need them.)
- **9.R2:** State the Central Limit Theorem's scaling for a sample mean.
- **9.R3:** Evaluate \(\int_0^1 x^{-1/2}\,dx\).

## 9.1 Gaussian quadrature: optimal nodes

Newton–Cotes fixes nodes first, then solves for weights. Gaussian quadrature chooses *both*: \(n\) nodes and weights so that the rule is exact for polynomials of degree \(2n-1\) — twice as many conditions as free parameters, because the nodes are placed at the roots of orthogonal polynomials. On \([-1,1]\), the 2-point rule uses nodes \(\pm1/\sqrt3\) and weights \(1,1\); the 3-point rule uses \(0,\pm\sqrt{3/5}\) with weights \(8/9,5/9,5/9\). Transport to \([a,b]\) by an affine map.

### Worked example: \(\int_0^1 e^xdx\) by 2- and 3-point Gauss

Exact: \(e-1\approx1.718282\). Two-point (nodes \(0.5\pm1/(2\sqrt3)\approx0.2113,0.7887\), weights \(0.5\)): \(\approx1.717896\), error \(-3.9\times10^{-4}\). Three-point: \(\approx1.718281\), error \(\approx-8\times10^{-7}\). Three evaluations beat Chapter 8's four-panel Simpson value materially, because exactness for degree \(5\) captures more of \(e^x\). Composite Gauss (apply the rule panelwise) retains high order and handles less smooth integrands.

:::figure gauss-nodes
Gaussian nodes cluster toward the middle of their panel for \(n=2,3\) (shown on \([0,1]\)), where they exactly integrate degree \(3\) and \(5\) polynomials respectively. Freedom in node placement buys two extra degrees of exactness per node.

:::

## 9.2 Adaptive quadrature

Uniform panels waste work where \(f\) is calm and starve where it is wild. Adaptive quadrature integrates a panel by two rules (or a rule on the panel and on its two halves), compares them — their difference estimates the error (Richardson, Chapter 8) — and recursively subdivides panels that fail the tolerance, allocating a share of the tolerance to each. The result concentrates panels near singularities and kinks automatically. Commercial libraries implement exactly this (adaptive Simpson, QUADPACK's QAGS for singularities). The certificate is weaker than a derivative bound: it is an *estimate*, validated by the subdivision agreeing with itself, not a proof. For production work, cross-check with a second method.

## 9.3 Singular integrands

If \(f\) blows up at an endpoint but is integrable — \(\int_0^1x^{-1/2}dx=2\) — Newton–Cotes rules cannot even evaluate: trapezoid needs \(f(0)=\infty\). Remedies:

- **Substitution:** \(u=\sqrt{x}\) turns \(\int_0^1x^{-1/2}dx\) into \(\int_0^1 2\,du=2\), removing the singularity.
- **Midpoint/open rules:** avoid endpoints; for \(\sqrt{x}\) on \([0,1]\) trapezoid errors decay only like \(n^{-3/2}\) (observed order \(\approx1.5\), not \(2\)), because \(f''\) blows up at \(0\).
- **Gauss rules:** interior nodes never sample the endpoint, and composite Gauss handles endpoint singularities far better than Newton–Cotes, though order still degrades.

Simpson with \(n=2\) for \(\int_0^1\sqrt{x}\,dx\) gives \(0.6381\) against \(2/3\): error \(-0.0286\), far worse than its smooth-function promise. Singularities are Chapter 8's hypothesis failures made concrete.

## 9.4 Monte Carlo integration

For \(\int_a^b f\) with \(f\ge0\) (or after shifting), sample uniform points \(U_i\in[a,b]\) and average:

\[
\hat I=\frac{b-a}{N}\sum_{i=1}^N f(U_i),\qquad
\mathbb{E}[\hat I]=I,\qquad
\operatorname{sd}(\hat I)=\frac{(b-a)\,\sigma_f}{\sqrt N},
\]

where \(\sigma_f\) is the standard deviation of \(f(U)\). Error scales as \(1/\sqrt N\): halving the error costs four times the samples, and two extra digits cost \(10^{4}\) times. In dimensions \(1\)–\(3\), deterministic quadrature crushes Monte Carlo; in dimension \(50\), Monte Carlo is often the only option, because grid methods need \(n^{50}\) points. Monte Carlo error is statistical: report an estimate *plus* a standard error, never a bare number.

### Worked example: \(\int_0^1 e^{-x^2}dx\), \(N=10\)

Samples \(0.13,0.71,0.42,0.97,0.05,0.58,0.23,0.84,0.36,0.66\) give function values averaging \(\hat I\approx0.7495\) with sample standard deviation \(\approx0.213\), so standard error \(\approx0.213/\sqrt{10}\approx0.067\). Exact value \(0.7468\): the estimate is well within one standard error, and the standard error itself correctly warns that two digits are all \(N=10\) can support.

:::figure monte-carlo-points
Uniform points in the unit square; the fraction under \(y=e^{-x^2}\) estimates the integral. Deterministic quadrature would place these points on a grid — superior in low dimension. In high dimension grids are impossible and random points are not.

:::

### Guided practice

- **9.G1:** Apply 2-point Gauss on \([0,1]\) to \(f(x)=x^3\); verify exactness.
- **9.G2:** With \(\sigma_f=0.2\) on \([0,1]\), how many samples give standard error below \(10^{-3}\)?

## Chapter summary

Gauss quadrature spends its freedom on node placement and doubles the degree of exactness. Adaptive quadrature allocates panels where the error estimate demands them; its certificate is an estimate. Endpoint singularities defeat Newton–Cotes (evaluate at \(\infty\)) and degrade every order; substitution or interior-node rules are the remedies. Monte Carlo trades the \(h^{-d}\) curse of dimensionality for \(N^{-1/2}\) error with an honest statistical error bar.

## Independent exercises

### A. Fluency

- **9.01:** State the 2-point Gauss nodes and weights on \([-1,1]\).
- **9.02:** Degree of exactness of the \(n\)-point Gauss rule.
- **9.03:** Monte Carlo: \(N\) quadruples. Error factor?
- **9.04:** Substitute \(u=\sqrt{x}\) in \(\int_0^1x^{-1/2}dx\) and evaluate.
- **9.05:** Why can't composite trapezoid start at \(x=0\) for \(\int_0^1x^{-1/2}dx\)?
- **9.06:** Adaptive quadrature: what two quantities are compared on each panel?

### B. Understanding

- **9.07:** Why do Gauss nodes sit inside the interval and never at endpoints?
- **9.08:** When does Monte Carlo beat grid quadrature? Give the dimensional reason.
- **9.09:** Why is an adaptive error estimate not a proof?

### C. Error analysis

- **9.10:** A learner reports a Monte Carlo integral from \(N=100\) to eight digits with no error bar. Correct the reporting.
- **9.11:** A learner applies Simpson (closed rule) to \(\int_0^1x^{-1/2}dx\). Diagnose two distinct failures.

### D. Applications

- **9.12:** 3-point Gauss on \([0,1]\) for \(\int_0^1e^xdx\): nodes \(0.5,\ 0.5\pm0.5\sqrt{3/5}\), weights \(\frac{5}{18},\frac{8}{18},\frac{5}{18}\). Compute the estimate and compare with \(e-1\).
- **9.13:** Expected value pricing in finance uses Monte Carlo in high dimensions. State the error behaviour and one variance-reduction idea (name only).
- **9.14:** A \(10\)-dimensional integral by product trapezoid with \(20\) points per axis needs how many evaluations? Contrast with Monte Carlo for \(10^{-3}\) accuracy.

### E. Transfer and review

- **9.15:** Transport the 2-point Gauss rule from \([-1,1]\) to \([a,b]\): give nodes and weights.
- **9.16:** For \(\int_0^1\sqrt{x}dx=2/3\), trapezoid errors at \(n=4,16,64\) are \(-0.0234,-0.00309,-0.000396\). Estimate the observed order.
- **9.17:** A Monte Carlo estimate has standard error \(\sigma/\sqrt N\). How must \(N\) change to cut the error by \(10\)?
- **9.18:** Why does substitution fix \(x^{-1/2}\) but a kink like \(|x|\) needs panel splitting instead?
- **9.19:** Composite Gauss with \(n=3\) per panel on \(m\) panels: total evaluations and degree of exactness per panel?

### F. Optional challenge

- **9.20:** Show the 2-point Gauss rule on \([-1,1]\) integrates \(x^3\) exactly: compute both sides.



---

# 10. Linear Systems I: Elimination, Pivoting, and Conditioning

**Starting point:** Matrices, determinants, and Gaussian elimination from Volume 5.

**Destination:** Solve \(Ax=b\) by elimination with partial pivoting and LU factorisation, count operations, and separate residual from error via conditioning.

## Readiness check

- **10.R1:** Solve \(x+y=5,\ x-y=1\).
- **10.R2:** What is \(\|A\|_\infty\) (maximum absolute row sum) for \(A=\begin{pmatrix}1&2\\3&4\end{pmatrix}\)?
- **10.R3:** Compute \(\det\begin{pmatrix}1&1\\1&1+\varepsilon\end{pmatrix}\).

## 10.1 Gaussian elimination

Elimination uses row operations (which preserve the solution set) to reach upper-triangular form \(Ux=Pb\) (with row interchanges recorded in \(P\)), then back substitution reads off \(x\). For \(n\) unknowns the operation count is \(\sum_{k}O((n-k)^2)=O(n^3)\); precisely, about \(n^3/3\) multiplications for the elimination phase plus \(n^2\) for the triangular solve. Cubic growth is why matrix factorisation (below) is separated from solving: factor once at \(O(n^3)\), then each additional right-hand side costs \(O(n^2)\).

### Worked example: a \(3\times3\) system

\[
\begin{cases}
x+y+z=6\\
2x-y+z=3\\
x+2y-z=2
\end{cases}
\qquad\Longrightarrow\qquad x=1,\ y=2,\ z=3,
\]

as substitution confirms: \(1+2+3=6\); \(2-2+3=3\); \(1+4-3=2\).

## 10.2 Pivoting: small multipliers, please

Elimination divides by the pivot \(a_{kk}\). If the pivot is tiny, multipliers explode and rounding destroys the result — even when the system itself is harmless.

### Worked example: the \(\varepsilon\) system

\[
10^{-20}x+y=1,\qquad x+y=2\qquad(\text{exact solution }x\approx1,\ y\approx1).
\]

Without pivoting, the multiplier is \(1/10^{-20}=10^{20}\); subtracting \(10^{20}\) times the first row from the second gives \((1-10^{20})y=2-10^{20}\), i.e. \(y=1\) after rounding \(10^{20}-1=10^{20}\) in floating point — and back substitution then gives \(x=(1-y)/10^{-20}=0\). Catastrophic. With **partial pivoting** (swap the largest-magnitude entry in the column into the pivot position), the multiplier is \(10^{-20}\) and the answer is correct to full precision. Partial pivoting is not optional polish; it is the algorithm.

:::figure pivot-magnitudes
In column \(1\) the entries are \(10^{-20}\) and \(1\). Partial pivoting selects \(1\) as pivot, keeping multipliers bounded by \(1\) in magnitude. Without the swap, the elimination multiplier is \(10^{20}\) and the second row's information is rounded away.

:::

## 10.3 LU factorisation

Recording the multipliers used (with row swaps) gives \(PA=LU\), where \(L\) is unit lower-triangular and \(U\) upper-triangular. The factorisation is the expensive part; solving \(Ly=Pb\) then \(Ux=y\) is cheap. The worked \(3\times3\) system factors (with partial pivoting the diagonal pivots of \(U\) are \(2, \tfrac52, \tfrac75\)) — the *existence* theorem is what matters here: \(PA=LU\) always exists with partial pivoting (stated without proof), and for symmetric positive definite \(A\) no pivoting is needed and \(L\) is Cholesky's factor (Chapter 11).

## 10.4 Residual versus error, and conditioning

For a computed \(\hat x\), the **residual** is \(r=b-A\hat x\) (small residual = the equations are nearly satisfied *as computed*). The **error** is \(\hat x-x\). They are linked by \(A(\hat x-x)=-r\), whence, in any consistent norm,

\[
\frac{\|\hat x-x\|}{\|x\|}\le\kappa(A)\,\frac{\|r\|}{\|b\|},
\qquad \kappa(A)=\|A\|\,\|A^{-1}\|.
\]

**Condition number** \(\kappa(A)\ge1\) measures problem sensitivity: data perturbations of relative size \(\delta\) can move the solution by \(\kappa\delta\) relatively. \(\kappa=1\) for orthogonal/scalar systems; \(\kappa\approx748\) (\(\infty\)-norm) for the \(3\times3\) Hilbert matrix — already mediocre digits; \(\kappa\approx4\times10^{8}\) for \(\begin{pmatrix}1&1\\1&1+10^{-8}\end{pmatrix}\) — double precision promises at most about eight digits, and a solver printing sixteen is inventing them.

### Worked example: small residual, large error

Let \(A=\begin{pmatrix}1&1\\1&1+10^{-8}\end{pmatrix}\), \(b=(2,\ 2+10^{-8})\), exact \(x=(1,1)\). The perturbed \(\hat x=(1+10^{-4},\,1-10^{-4})\) has residual \(r=b-A\hat x\): first component \(2-2=0\) exactly; second \((2+10^{-8})-\bigl[(1)(1+10^{-4})+(1+10^{-8})(1-10^{-4})\bigr]=10^{-8}-(10^{-8}-10^{-12})=10^{-12}\) — residual \(\sim10^{-12}\) while the error is \(10^{-4}\). Residual smallness certifies accuracy only through \(\kappa\).

:::figure condition-ellipse
A matrix with large condition number maps the unit circle to a thin ellipse: directions along the long axis are amplified, along the short axis barely moved. Inverting it amplifies errors along the short axis enormously — that amplification is \(\kappa\).

:::

## 10.5 Growth, stability, and honesty

Elimination with partial pivoting is **backward stable** (stated without proof): the computed \(\hat x\) exactly solves a slightly perturbed system \(A+\delta A\). Practical consequence: the forward error is governed by conditioning, not by cumulative blunders, *except* in rare growth-factor pathologies. Complete pivoting and iterative refinement are refinements beyond this book's scope (named, not developed). What is in scope: always pivot, always compute the residual, and never quote more digits than \(\kappa\) allows.

### Guided practice

- **10.G1:** Solve \(2x+y=5,\ x+3y=10\) by elimination.
- **10.G2:** Compute \(\kappa_\infty\) for \(A=\operatorname{diag}(1,1000)\).

## Chapter summary

Elimination with partial pivoting is \(O(n^3)\); LU separates factorisation from cheap solves. Residual and error are different quantities joined by the condition number \(\kappa(A)=\|A\|\|A^{-1}\|\): small residual guarantees small error only when \(\kappa\) is modest. Pivoting is mandatory; digit claims must respect \(\kappa\).

## Independent exercises

### A. Fluency

- **10.01:** Solve \(x+2y=7,\ 3x-y=2\).
- **10.02:** \(\|A\|_\infty\) for \(\begin{pmatrix}2&-1\\1&3\end{pmatrix}\).
- **10.03:** Operation count order for dense elimination in \(n\).
- **10.04:** With an \(LU\) factorisation stored, cost of one extra right-hand side: order?
- **10.05:** In the \(\varepsilon\) system, why does partial pivoting swap rows?
- **10.06:** Residual definition for computed \(\hat x\).

### B. Understanding

- **10.07:** Distinguish residual from error, with the inequality that joins them.
- **10.08:** Why can \(\kappa(A)<1\) never happen (for consistent norms)?
- **10.09:** Explain backward stability in one sentence, and its consequence.

### C. Error analysis

- **10.10:** A solver returns residual \(10^{-14}\) and claims \(14\) correct digits, but \(\kappa(A)=10^{10}\). Correct the claim.
- **10.11:** Elimination without pivoting on the \(\varepsilon\) system returns \(x=0\). Diagnose the step that destroyed information.

### D. Applications

- **10.12:** A \(10^{6}\)-unknown sparse system is posed. Why is dense elimination the wrong tool even though \(O(n^3)\) is "only" cubic? (Order-of-magnitude answer.)
- **10.13:** Many right-hand sides share one \(A\). Which structure exploits this, and what does it save?
- **10.14:** Hilbert's \(3\times3\) matrix has \(\kappa_\infty\approx748\). Data accurate to \(10^{-16}\): how many digits can the solution carry?

### E. Transfer and review

- **10.15:** Verify \((1,2,3)\) solves the Section 10.1 system and compute its residual.
- **10.16:** Compute \(\kappa_\infty\) of \(\begin{pmatrix}1&1\\1&1+10^{-8}\end{pmatrix}\) approximately (entries of \(A^{-1}\) are \(\sim10^{8}\)).
- **10.17:** Show the multiplier with partial pivoting is at most \(1\) in magnitude.
- **10.18:** Why does row scaling not change the exact solution but can change pivoting? (One or two sentences.)
- **10.19:** A computed solution has relative residual \(10^{-15}\) and \(\kappa=10^{6}\). Bound the relative error.

### F. Optional challenge

- **10.20:** For \(A=\operatorname{diag}(1,10^{-6})\), compute \(\kappa_2=\kappa_\infty\) and interpret: what does it do to solution components?



---

# 11. Linear Systems II: Iterative Methods and Conjugate Gradient

**Starting point:** Elimination, LU, residuals, and conditioning from Chapter 10.

**Destination:** Solve large systems by stationary iteration (Jacobi, Gauss–Seidel), state convergence guarantees, and explain the conjugate gradient idea for symmetric positive definite systems.

## Readiness check

- **11.R1:** Solve \(4x+y=6,\ x+3y=7\).
- **11.R2:** What does diagonally dominant mean for a \(2\times2\) matrix \(\begin{pmatrix}a&b\\c&d\end{pmatrix}\)?
- **11.R3:** Compute the spectral radius (largest absolute eigenvalue) of \(\begin{pmatrix}0&0.5\\0.5&0\end{pmatrix}\).

## 11.1 Why iterate?

Chapter 10 eliminates densely: \(O(n^3)\) work, \(O(n^2)\) storage. For sparse systems from discretised PDEs, \(n\) can be \(10^{6}\) with only a handful of nonzeros per row. Iterative methods use only matrix–vector products with the stored sparse matrix, cost \(O(\text{nonzeros})\) per step, and converge to the solution rather than reaching it in finitely many steps. The bargain: cheap steps, convergence to be monitored (residuals again).

Write \(A=M-N\) and iterate \(Mx_{k+1}=Nx_k+b\). Diagonal splitting gives **Jacobi** (\(M=D\), diagonals of \(A\); all components updated simultaneously from the previous iterate) and **Gauss–Seidel** (\(M\) includes the strict lower triangle; newest values used immediately). Error propagates as \(e_{k+1}=T e_k\) with iteration matrix \(T=M^{-1}N\); convergence for every start is equivalent to spectral radius \(\rho(T)<1\) (theorem stated without proof).

### Worked example: Jacobi vs Gauss–Seidel

For \(4x+y=6,\ x+3y=7\) (solution \((1,2)\)) from \((0,0)\):

| Step | Jacobi | Gauss–Seidel |
|---|---|---|
| 1 | \((1.5,\ 2.3333)\) | \((1.5,\ 1.8333)\) |
| 2 | \((0.9167,\ 1.8333)\) | \((1.0417,\ 1.9861)\) |
| 3 | \((1.0417,\ 2.0278)\) | \((1.0035,\ 1.9988)\) |
| 4 | \((0.9931,\ 1.9861)\) | \((1.0003,\ 1.9999)\) |

Gauss–Seidel, reusing fresh values, converges roughly twice as fast here. (For symmetric positive definite \(A\), Gauss–Seidel always converges — theorem stated without proof; Jacobi can fail even then.)

:::figure jacobi-contraction
Jacobi iterates spiral toward \((1,2)\). Each update solves row by row for one variable holding the others at their previous values. The spiral tightens because the iteration matrix contracts (spectral radius \(<1\)).

:::

## 11.2 Convergence guarantees

**Theorem (stated without proof).** If \(A\) is strictly diagonally dominant (\(|a_{ii}|>\sum_{j\ne i}|a_{ij}|\) for all \(i\)), then Jacobi and Gauss–Seidel both converge, from any start. For symmetric positive definite \(A\), Gauss–Seidel converges. These cover most discretised elliptic problems, which is why iteration is a practical method and not a hope.

Failure is easy to manufacture: \(A=\begin{pmatrix}1&2\\2&1\end{pmatrix}\) gives Jacobi matrix \(\begin{pmatrix}0&-2\\-2&0\end{pmatrix}\) with \(\rho=2>1\); iterates diverge in alternating fashion. Checking dominance (cheap) before iterating is the professional habit.

```python
def gauss_seidel(A, b, x, tol=1e-10, max_iter=10000):
    n = len(b)
    for _ in range(max_iter):
        for i in range(n):
            s = b[i] - sum(A[i][j] * x[j] for j in range(n) if j != i)
            x[i] = s / A[i][i]
        if residual_norm(A, b, x) < tol:
            return x, True
    return x, False
```

## 11.3 Conjugate gradient: the idea

For symmetric positive definite \(A\), CG minimises the quadratic \(\phi(x)=\tfrac12x^TAx-b^Tx\) (whose minimiser solves \(Ax=b\)) over expanding **Krylov subspaces** \(\mathcal{K}_k=\operatorname{span}\{r_0,Ar_0,\dots,A^{k-1}r_0\}\), choosing conjugate ( \(A\)-orthogonal) search directions so no direction repeats work. In exact arithmetic CG terminates in at most \(n\) steps with the exact solution (theorem stated without proof); in practice it converges far sooner, at a rate governed by \(\kappa(A)\) (bound stated in references, not proved here). Finite-precision CG can lose conjugacy, so practical implementations restart or monitor the residual honestly. Preconditioning (Chapter 16 mentions) reshapes \(A\) to reduce \(\kappa\) before iterating.

:::figure cg-subspaces
Each CG step minimises over a Krylov subspace one dimension larger than the last. The nested-subspace picture is the whole idea: optimal correction within everything the residual history can express.

:::

### Guided practice

- **11.G1:** One Jacobi step for the Section 11.1 system from \((1,1)\).
- **11.G2:** Is \(\begin{pmatrix}1&2\\2&1\end{pmatrix}\) diagonally dominant? What follows?

## Chapter summary

Splitting methods turn \(Ax=b\) into a fixed-point iteration; convergence is spectral-radius \(<1\), guaranteed by strict diagonal dominance (both methods) or symmetry plus positive definiteness (Gauss–Seidel). CG minimises the associated quadratic over Krylov subspaces with conjugate directions, terminating in \(\le n\) exact steps (stated). Cheap sparse steps and honest residual monitoring are the practical virtues.

## Independent exercises

### A. Fluency

- **11.01:** One Gauss–Seidel step from \((0,0)\) for \(4x+y=6,\ x+3y=7\).
- **11.02:** Define strictly diagonally dominant.
- **11.03:** Jacobi update formula for row \(i\).
- **11.04:** Spectral radius of \(\begin{pmatrix}0&-2\\-2&0\end{pmatrix}\).
- **11.05:** What matrix class does CG require?
- **11.06:** Cost per Jacobi sweep in nonzeros.

### B. Understanding

- **11.07:** Why is Gauss–Seidel often faster than Jacobi? (One sentence.)
- **11.08:** Why does \(\rho(T)<1\) govern convergence for every start?
- **11.09:** What does CG minimise, and why does that solve \(Ax=b\)?

### C. Error analysis

- **11.10:** A learner iterates Jacobi on \(\begin{pmatrix}1&2\\2&1\end{pmatrix}\) for \(10^{5}\) steps and reports divergence as a bug. Diagnose.
- **11.11:** A learner stops Gauss–Seidel at step size \(<10^{-12}\) on an ill-conditioned system and claims \(12\) digits. Correct.

### D. Applications

- **11.12:** A heat-equation discretisation (\(n=10^{6}\), five nonzeros per row) is proposed for direct elimination. Estimate dense memory and contrast with iteration storage.
- **11.13:** Structural mechanics gives SPD \(A\). Which of {Jacobi, Gauss–Seidel, CG} are safe choices, and why?
- **11.14:** A refinement loop needs repeated solves with the same \(A\) but changing \(b\). Iterative vs LU: trade-off?

### E. Transfer and review

- **11.15:** Compute the Jacobi iteration matrix for \(\begin{pmatrix}4&1\\1&3\end{pmatrix}\) and its spectral radius.
- **11.16:** Show one Gauss–Seidel step from \((0,0)\) on Section 11.1's system equals the table's first row step 1.
- **11.17:** In exact arithmetic, why does CG need at most \(n\) steps? (Use conjugate directions.)
- **11.18:** Diagonal dominance of \(\begin{pmatrix}4&1\\1&3\end{pmatrix}\): check both rows.
- **11.19:** Why can finite-precision CG exceed \(n\) steps usefully, and what must still be monitored?

### F. Optional challenge

- **11.20:** For SPD \(2\times2\) with eigenvalues \(1\) and \(100\) (\(\kappa=100\)), explain qualitatively why CG's convergence is driven by \(\kappa\), referencing the \((\sqrt\kappa-1)/(\sqrt\kappa+1)\) rate factor (stated without proof).



---

# 12. Least Squares and Data Fitting

**Starting point:** Linear systems (Chapters 10–11), interpolation (Chapters 5–6).

**Destination:** Fit models to overdetermined data by least squares, compute via normal equations or QR, and recognise conditioning and overfitting traps.

## Readiness check

- **12.R1:** For \(A=\begin{pmatrix}1\\1\end{pmatrix}\), compute \(A^TA\) and \(A^Tb\) symbolically (the normal equations \(A^TAx=A^Tb\) in miniature).
- **12.R2:** Minimise \((x-1)^2+(x-3)^2\) over \(x\).
- **12.R3:** What does orthogonal mean: \(\langle u,v\rangle=0\) expands to what for vectors?

## 12.1 Overdetermined systems have no exact solution

Data rarely satisfy a model exactly: often there are more equations than unknowns (\(m>n\)), and \(Ax=b\) is inconsistent. **Least squares** chooses \(x\) minimising \(\|Ax-b\|_2^2\): the closest point in the column space of \(A\) to \(b\). Geometrically, the residual \(b-Ax\) is orthogonal to every column of \(A\):

\[
A^T(Ax-b)=0\qquad\Longleftrightarrow\qquad A^TAx=A^Tb\quad\text{(normal equations).}
\]

If \(A\) has full column rank, \(A^TA\) is symmetric positive definite and the minimiser is unique (stated without proof; follows from the projection geometry). Normal equations are \(n\times n\) — small — but squaring \(A\) squares the condition number: \(\kappa(A^TA)=\kappa(A)^2\). Solving them by elimination can therefore square your error. QR factorisation avoids the squaring: with \(A=QR\) ( \(Q\) orthogonal columns, \(R\) upper triangular), least squares reduces to \(Rx=Q^Tb\), solved by back substitution. Prefer QR (or SVD) in production; use normal equations here for transparency on small, well-conditioned problems.

### Worked example: fitting a line

Data \((0,1),(1,2),(2,2),(3,4)\); model \(y=a+bx\), so \(A=\begin{pmatrix}1&0\\1&1\\1&2\\1&3\end{pmatrix}\), \(b=(1,2,2,4)^T\).

\[
A^TA=\begin{pmatrix}4&6\\6&14\end{pmatrix},\qquad A^Tb=\begin{pmatrix}9\\18\end{pmatrix}.
\]

Solving: determinant \(4\cdot14-36=20\); \(a=(14\cdot9-6\cdot18)/20=(126-108)/20=0.9\); \(b=(4\cdot18-6\cdot9)/20=(72-54)/20=0.9\). Fit: \(y=0.9+0.9x\). Residuals: \(1-0.9=0.1\); \(2-1.8=0.2\); \(2-2.7=-0.7\); \(4-3.6=0.4\). Sum of squares \(0.01+0.04+0.49+0.16=0.70\). Orthogonality check: residuals dotted with columns: with \(\mathbf1\): \(0.1+0.2-0.7+0.4=0\) ✓.

:::figure least-squares-line
The least-squares line balances residuals so no model direction can reduce the sum of squares: the residual vector is orthogonal to the column space. Vertical gaps are the residuals; their squares sum to \(0.70\) here.

:::

## 12.2 Polynomial fitting and overfitting

Fitting degree \(d\) to \(m\) points by least squares still interpolates the trend best in the \(L^2\) sense, but high degree on wide intervals reproduces Chapter 5's Vandermonde ill-conditioning (columns \(1,x,x^2,\dots\) become nearly parallel), and the fit chases noise: **overfitting**. Symptoms: tiny residuals at data points, wild oscillation between them, and disastrous extrapolation. Defences: keep degree low, centre and scale \(x\) (or use orthogonal polynomial/Chebyshev bases), hold out validation data, and prefer splines (Chapter 6) for local behaviour. Degree is a modelling choice with a bias–variance trade-off, not a dial to maximise.

:::figure overfitting-curves
Low-degree fits smooth noisy data; a high-degree interpolant through the same points matches every point and oscillates wildly between them. Zero residual at the data is a warning sign here, not a success.

:::

## 12.3 Robust alternatives (sketch)

Least squares' squared loss lets outliers dominate: one bad point drags the fit. **Robust regression** replaces squares by a loss growing more slowly (**Huber** loss is quadratic near zero, linear in the tails — named, not developed) and solves by iteratively reweighted least squares (IRLS). The trade: statistical efficiency under clean Gaussian noise for resistance to contamination. Always plot residuals; a single enormous residual is information about the data, not just the fit.

```python
def fit_line(xs, ys):
    n = len(xs)
    sx = sum(xs); sy = sum(ys)
    sxx = sum(x*x for x in xs); sxy = sum(x*y for x, y in zip(xs, ys))
    b = (n*sxy - sx*sy) / (n*sxx - sx*sx)
    a = (sy - b*sx) / n
    return a, b
```

### Guided practice

- **12.G1:** Fit \(y=a+bx\) to \((0,0),(1,1),(2,1)\) by normal equations.
- **12.G2:** For the Section 12.1 fit, verify orthogonality of residuals to the \(x\)-column.

## Chapter summary

Least squares projects \(b\) onto \(\operatorname{col}(A)\); the normal equations encode orthogonality but square the condition number, so QR is preferred in practice. Polynomial degree trades bias for variance and ill-conditioning; overfitting shows as perfect fits that oscillate. Robust losses resist outliers. Plot residuals, always.

## Independent exercises

### A. Fluency

- **12.01:** For \(A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}\), compute \(A^TA\).
- **12.02:** Minimise \((y_1-a)^2+(y_2-a)^2\) over \(a\) (constant fit).
- **12.03:** State the normal equations.
- **12.04:** Why is \(\kappa(A^TA)=\kappa(A)^2\) a practical problem?
- **12.05:** Residual vector for the constant fit in 12.02 when \(y=(2,4)\).
- **12.06:** What does \(QR\) give that normal equations do not?

### B. Understanding

- **12.07:** Explain least squares geometrically (projection).
- **12.08:** Why does squaring the condition number hurt more for large \(\kappa\)?
- **12.09:** Define overfitting for polynomial regression.

### C. Error analysis

- **12.10:** A learner fits degree \(12\) to \(13\) noisy points and reports near-zero residuals as success. Diagnose.
- **12.11:** A learner solves normal equations for a Vandermonde system with \(\kappa(A)=10^{9}\) and trusts \(16\) digits. Correct the digit budget.

### D. Applications

- **12.12:** Calibration: measured \((1,2.1),(2,3.9),(3,6.2)\) fit by \(y=bx\) (through origin). Find \(b\) by least squares.
- **12.13:** A sensor has one wild outlier among \(100\) points. Least squares vs Huber: expected behaviour?
- **12.14:** A degree-3 and a degree-9 polynomial both fit training data; the degree-9 has lower training error. Which do you trust for prediction, and what extra data settles it?

### E. Transfer and review

- **12.15:** Verify \(A^T(b-Ax)=0\) for the Section 12.1 fit in the second component.
- **12.16:** Show the constant-fit solution is the mean: minimise \(\sum(y_i-a)^2\).
- **12.17:** Centre \(x\) before fitting a quadratic: what ill-conditioning does centring remove?
- **12.18:** If \(A\) loses column rank, what happens to the normal equations and the minimiser?
- **12.19:** Compute residuals' sum of squares for 12.G1's fit.

### F. Optional challenge

- **12.20:** From \(A=QR\), derive \(Rx=Q^Tb\) for the least-squares solution. (Minimise \(\|QRx-b\|=\|Rx-Q^Tb\|\) using orthogonality; the component of \(b\) outside \(\operatorname{col}(Q)\) is constant.)



---

# 13. Eigenvalues: Power, Inverse, Rayleigh, and QR

**Starting point:** Matrices and eigenpairs from Volume 5; linear solves from Chapters 10–11.

**Destination:** Extract dominant eigenpairs by power iteration, targeted eigenpairs by inverse iteration, improve estimates by the Rayleigh quotient, and state what the QR algorithm adds.

## Readiness check

- **13.R1:** Find eigenvalues of \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\).
- **13.R2:** Normalise the vector \((3,4)\).
- **13.R3:** If \(Av=\lambda v\) and \(\|v\|=1\), what is \(v^TAv\)?

## 13.1 Power iteration

Repeatedly apply \(A\) and renormalise: \(v_{k+1}=Av_k/\|Av_k\|\). Expanding the start in eigenvectors, components along \(\lambda_1\) grow relative to others by \(|\lambda_2/\lambda_1|\) per step (for the dominant eigenvalue in magnitude, with \(|\lambda_1|>|\lambda_2|\ge\cdots\)). Convergence is linear with rate \(|\lambda_2/\lambda_1|\): a clustered spectrum crawls. The Rayleigh quotient \(\rho(v)=v^TAv/v^Tv\) (for symmetric \(A\)) estimates \(\lambda_1\) with accuracy squared (error \(O(|v_k-v_1|^2)\), stated without proof) — free extra digits.

### Worked example: \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\)

Eigenvalues \(3\) (vector \((1,1)/\sqrt2\)) and \(1\). From \(v_0=(1,0)\):

\[
v_1=\tfrac{(2,1)}{\sqrt5}\approx(0.894,0.447),\quad
v_2\approx(0.781,0.625),\quad
v_3\approx(0.733,0.680),\quad\ldots\to(0.707,0.707).
\]

The error shrinks by about \(1/3=|\lambda_2/\lambda_1|\) per step, exactly as predicted. Rayleigh quotients converge faster still.

:::figure power-iteration-vectors
Power iterates rotate vectors toward the dominant eigenvector \((1,1)/\sqrt2\). Normalisation each step keeps lengths at \(1\); only direction matters. The angle closes geometrically at rate \(|\lambda_2/\lambda_1|=1/3\).

:::

## 13.2 Inverse iteration and shifts

Apply power iteration to \(A^{-1}\) (whose dominant eigenvalue is \(1/\lambda_{\min}\)): each step solves \(Aw=v_k\) instead of multiplying. With a **shift**, \((A-\sigma I)^{-1}\) targets the eigenvalue nearest \(\sigma\), converging at rate \(|\lambda-\sigma|/|\lambda_2-\sigma|\) — arbitrarily fast as \(\sigma\) approaches a target eigenvalue. If \(\sigma\) is *exactly* an eigenvalue, the shifted matrix is singular and the iteration breaks gloriously: the solve explodes along the eigenvector, which is the answer. In practice \(\sigma\) is a good approximation and one or two solves suffice. Cost: one factorisation of \(A-\sigma I\) (Chapter 10), reused for every step.

## 13.3 Rayleigh quotient iteration

Combining shift with the current Rayleigh quotient — shift, solve, update \(\rho\), repeat — gives cubic convergence for symmetric matrices (stated without proof): errors cube each step. It is the eigenvalue analogue of Newton's method, and shares Newton's locality: start reasonably close.

:::figure rayleigh-quotient
Rayleigh-quotient estimates converge with squared (power) or cubed (shifted) accuracy relative to the vector error. The eigenvalue estimate is markedly better than the vector that produced it — a free lunch worth taking.

:::

## 13.4 The QR algorithm (idea)

Power iteration finds one eigenpair; computing *all* eigenvalues needs a unitary reduction. The **QR algorithm** repeatedly factorises \(A_k=QR\) and sets \(A_{k+1}=RQ=Q^TA_kQ\) (similarity), driving \(A_k\) toward Schur (upper-triangular/quasi-triangular) form whose diagonal reveals the eigenvalues. Raw QR converges slowly and breaks on equal-magnitude pairs; production codes add shifts (usually implicit, via Hessenberg reduction) — the Francis double-shift QR step. We state the existence of this machinery without proof: this book's readers should know that `numpy.linalg.eig` (or equivalent) rests on it, and that symmetric problems use the simpler tridiagonalisation variant. Eigenvalue *conditioning* also matters: non-normal matrices can have wildly sensitive eigenvalues even when \(\kappa\) for solves is fine — a stability fact stated here, proved nowhere in this volume.

### Guided practice

- **13.G1:** One power step for \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\) from \(v_0=(0,1)\), normalised.
- **13.G2:** Compute the Rayleigh quotient of \(v=(1,1)/\sqrt2\) for this \(A\).

## Chapter summary

Power iteration extracts the dominant eigenpair at linear rate \(|\lambda_2/\lambda_1|\); inverse iteration with shifts targets any eigenvalue; the Rayleigh quotient sharpens estimates for free, and iterated shifts converge cubically (symmetric case, stated). The QR algorithm computes full spectra via similarity reductions to triangular form, with shifts doing the practical work (stated without proof). Eigenvalue sensitivity is its own conditioning story.

## Independent exercises

### A. Fluency

- **13.01:** Eigenvalues of \(\begin{pmatrix}3&0\\0&-1\end{pmatrix}\).
- **13.02:** One power step from \((1,0)\) for \(\operatorname{diag}(4,1)\), normalised.
- **13.03:** Rayleigh quotient definition (general \(v\ne0\)).
- **13.04:** Rate of power iteration in terms of eigenvalues.
- **13.05:** What does \((A-\sigma I)^{-1}\) power iteration target?
- **13.06:** Why normalise each power step?

### B. Understanding

- **13.07:** Why does power iteration fail (or stall) when \(|\lambda_1|=|\lambda_2|\) with opposite signs?
- **13.08:** Explain why inverse iteration converges fast near a shift.
- **13.09:** In what sense is Rayleigh quotient iteration like Newton?

### C. Error analysis

- **13.10:** A learner runs power iteration \(10\) steps on a matrix with \(|\lambda_2/\lambda_1|=0.99\) and claims convergence. Diagnose.
- **13.11:** A learner reports an eigenvalue to \(16\) digits from a non-normal matrix whose eigenvalues move \(10^{6}\) under \(10^{-16}\) perturbations. Correct the claim.

### D. Applications

- **13.12:** A vibration mode shape is the dominant eigenvector of a stiffness matrix. Which iteration finds it, and why is the sign irrelevant?
- **13.13:** PCA's first component is a dominant eigenvector of a covariance matrix. Rate depends on what?
- **13.14:** PageRank is a dominant eigenvector problem. Power iteration is used despite slow-ish rates — why acceptable?

### E. Transfer and review

- **13.15:** For \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\), show \(v=(1,1)\) is an eigenvector and give \(\lambda\).
- **13.16:** Rayleigh quotient of \(v_0=(1,0)\) for this \(A\): value, and distance to \(\lambda_1=3\).
- **13.17:** If \(\sigma=\lambda_2\) exactly, what happens in inverse iteration, and why is that useful?
- **13.18:** State the QR iteration \(A_{k+1}=RQ\) and why similarity preserves eigenvalues.
- **13.19:** Power iteration from a start orthogonal to \(v_1\): what happens in exact arithmetic? In floating point?

### F. Optional challenge

- **13.20:** Show that for symmetric \(A\) and unit \(v\), \(|v^TAv-\lambda_1|\le C\|v-v_1\|^2\) to second order, by expanding \(v=\sum c_i v_i\) with \(\sum c_i^2=1\). (Sketch-level proof acceptable.)



---

# 14. Optimisation I: Unconstrained Methods

**Starting point:** Derivatives, extrema, and conditioning from Volumes 7 and Chapter 1; linear algebra from Volume 5.

**Destination:** Minimise smooth functions by gradient descent with line search, understand step-size limits from curvature, and state what Newton and quasi-Newton methods add.

## Readiness check

- **14.R1:** Find critical points of \(f(x)=x^2-4x\).
- **14.R2:** State the second-derivative test at a critical point.
- **14.R3:** For \(f(x,y)=x^2+10y^2\), compute \(\nabla f\).

## 14.1 Convexity versus unimodality

A function is **convex** if the region above its graph is convex, equivalently (for smooth \(f\)) \(\nabla^2 f\succeq0\) everywhere. Convexity is strong medicine: every local minimum is global, and first-order conditions are sufficient. **Unimodality** along a search direction is weaker: one minimum along the line, possibly among many local minima globally. Algorithms that "follow the valley" assume unimodality along their path; optimisers that promise global minima need convexity (or exhaustive search). Confusing the two — reporting a local minimum as *the* optimum — is the standard professional error in this chapter's territory.

## 14.2 Gradient descent and step size

Steepest descent iterates \(x_{k+1}=x_k-\alpha_k\nabla f(x_k)\). For a quadratic with Hessian eigenvalues in \([m,M]\) (\(0<m\le M\)), fixed step \(\alpha\) converges iff \(\alpha<2/M\), with worst-case rate \(\max(|1-\alpha m|,|1-\alpha M|)\); the optimal fixed step \(\alpha^\ast=2/(m+M)\) balances the ends. Ill-conditioning (\(M/m\) large — a narrow valley) forces either tiny steps (crawling across the valley) or zigzag (bouncing across it). Both symptoms are curvature, not coding errors.

### Worked example: \(f(x,y)=x^2+10y^2\)

Here \(\nabla f=(2x,20y)\), Hessian \(\operatorname{diag}(2,20)\), \(M=20\). Step \(\alpha=0.09\) from \((1,1)\): \(x\)-factor \(1-0.18=0.82\), \(y\)-factor \(1-1.8=-0.8\) (the \(y\) component flips sign each step — zigzag). Step \(\alpha=0.11>2/M=0.1\): \(y\)-factor \(-1.2\), divergence. Step \(\alpha=0.04\): factors \(0.92\) and \(0.2\): the valley floor is reached quickly but progress along \(x\) crawls at rate \(0.92\). There is no good fixed step when \(M/m=10\); rescaling variables (preconditioning) fixes what step tuning cannot.

:::figure gradient-descent-contours
Steepest descent on \(x^2+10y^2\) with an aggressive step zigzags across the narrow valley: the gradient points mostly across the valley, not along it. Elliptical contours are the geometry of ill-conditioning (\(M/m=10\) here).

:::

## 14.3 Line search

Instead of fixing \(\alpha\), choose it along the direction \(p_k=-\nabla f(x_k)\) by minimising \(\phi(\alpha)=f(x_k+\alpha p_k)\) — unimodality along the line makes this a 1-D problem (bracketing expansions, golden section, or interpolation). Practical codes accept a step satisfying **sufficient decrease** (Armijo): \(f(x_k+\alpha p_k)\le f(x_k)+c\alpha\nabla f(x_k)^Tp_k\) with small \(c\) (e.g. \(10^{-4}\)), backtracking \(\alpha\) until it holds. Any step-size rule must also respect curvature (Wolfe conditions in sophisticated codes; sketched only).

:::figure line-search-line
Along the search direction the objective is a 1-D function \(\phi(\alpha)\). The Armijo condition demands the new value beat the linear prediction \(\phi(0)+\alpha\phi'(0)\) by a fraction — sufficient decrease, checked before accepting the step.

:::

## 14.4 Newton and quasi-Newton

Newton's method for optimisation uses \(x_{k+1}=x_k-H_k^{-1}\nabla f(x_k)\) with true Hessian \(H_k=\nabla^2 f(x_k)\). On quadratics it converges in one step from anywhere; near a minimiser with positive-definite Hessian it converges quadratically (same Taylor mechanism as Chapter 4, stated). Away from there \(H_k\) may be indefinite, and the Newton direction can point uphill — damped/modified Newton fixes this by construction.

**Quasi-Newton (BFGS idea):** maintain an approximation \(B_k\approx H_k\) updated by rank-one corrections so the secant equation \(B_{k+1}s_k=y_k\) holds (\(s_k\) the step, \(y_k\) the gradient change). BFGS builds Hessian information from gradient differences alone, preserving symmetry and positive definiteness under a Wolfe line search (properties stated without proof). Superlinear convergence near the solution is the payoff; the cost is \(O(n^2)\) memory/update per step, limiting dense BFGS to moderate \(n\) (limited-memory L-BFGS stores only recent updates — named, not developed).

```python
def gradient_descent(f, grad, x, alpha=0.04, tol=1e-10, max_iter=10000):
    for _ in range(max_iter):
        g = grad(x)
        if max(abs(gi) for gi in g) < tol:
            return x, True
        x = [xi - alpha*gi for xi, gi in zip(x, g)]
    return x, False
```

For the worked quadratic with \(\alpha=0.04\), this converges linearly; the stopping test is on \(\|\nabla f\|_\infty\), which (convexity aside) certifies stationarity, and Chapter 1's conditioning converts it to distance — carefully.

### Guided practice

- **14.G1:** One gradient step on \(f=x^2+10y^2\) from \((1,1)\) with \(\alpha=0.04\).
- **14.G2:** Newton step for \(f(x)=x^4-2x^2\) at \(x=1.5\) (careful: state the direction).

## Chapter summary

Convexity upgrades local optima to global and first-order conditions to sufficiency; unimodality is only about search lines. Gradient descent's step is capped by \(2/M\): narrow valleys force zigzag or crawl. Line search buys adaptivity with sufficient-decrease tests. Newton uses curvature directly; BFGS builds it from gradients. Every method here is local unless convexity says otherwise.

## Independent exercises

### A. Fluency

- **14.01:** Gradient of \(f(x,y)=x^2+y^2-2x\).
- **14.02:** Hessian eigenvalues of \(\operatorname{diag}(2,20)\) problem: \(m,M\)?
- **14.03:** State the gradient-descent update.
- **14.04:** Condition for fixed-step convergence on a quadratic, in \(\alpha,M\).
- **14.05:** What is a line search?
- **14.06:** Newton optimisation update formula.

### B. Understanding

- **14.07:** Convex versus unimodal: give a function that is unimodal near a local min but not convex globally.
- **14.08:** Why do elliptical contours cause zigzag?
- **14.09:** What does the Armijo condition guarantee that plain decrease does not?

### C. Error analysis

- **14.10:** A learner reports a local minimum of \(f(x)=x^4-2x^2+1\) found from \(x_0=2\) as the global minimum value. Correct with values.
- **14.11:** A learner uses \(\alpha=0.11\) on \(x^2+10y^2\) and blames the code for divergence. Diagnose.

### D. Applications

- **14.12:** Fit-by-optimisation: minimising squared residuals over parameters is convex when the model is linear in parameters. True or false, justify in one line.
- **14.13:** A Rosenbrock-type banana valley has \(M/m\) enormous. Predict gradient descent's behaviour and the remedy class.
- **14.14:** Machine-learning training uses minibatch gradient descent with fixed \(\alpha\). Name the two failure modes from curvature alone.

### E. Transfer and review

- **14.15:** For \(f=x^2+10y^2\), \(\alpha=0.09\), compute two iterates from \((1,1)\).
- **14.16:** Show Newton's method solves a quadratic in one step: \(f=\tfrac12x^THx+c^Tx\) (1-D case \(H>0\)).
- **14.17:** State the BFGS secant equation and what \(s_k,y_k\) are.
- **14.18:** Why does indefinite Hessian break plain Newton for minimisation?
- **14.19:** Optimal fixed step \(\alpha^\ast=2/(m+M)\): evaluate for \(m=2,M=20\) and the worst factor.

### F. Optional challenge

- **14.20:** For strictly convex \(f\) with \(L\)-Lipschitz gradient, gradient descent with \(\alpha=1/L\) satisfies \(f(x_k)-f^\ast=O(1/k)\) (stated). Explain why this is slower than the linear rate of well-conditioned quadratics.



---

# 15. Optimisation II: Constraints, KKT, Penalties, and Linear Programming

**Starting point:** Unconstrained optimisation, convexity, and Lagrange multipliers (Volume 7 preview; developed here).

**Destination:** Handle equality and inequality constraints: Lagrange conditions, KKT conditions with their logical status labelled, penalty methods, and the linear programming picture.

## Readiness check

- **15.R1:** Form the Lagrangian for minimising \(f(x,y)\) subject to \(g(x,y)=0\).
- **15.R2:** Minimise \(x^2+y^2\) subject to \(x+y=4\) (guess by symmetry, then verify).
- **15.R3:** What is a feasible point?

## 15.1 Equality constraints: Lagrange multipliers

To minimise \(f\) subject to \(h(x)=0\), form \(\mathcal{L}=f+\lambda h\). Necessary condition (at a regular local optimum, \(\nabla h\ne0\)): \(\nabla f+\lambda\nabla h=0\) and \(h=0\). The multiplier \(\lambda\) measures the marginal cost of tightening the constraint: \(\lambda\approx df^\ast/d(\text{constraint level})\) (sensitivity interpretation, stated).

### Worked example: closest point on a line

Minimise \(x^2+y^2\) subject to \(x+y=4\). \(\mathcal{L}=x^2+y^2+\lambda(x+y-4)\): \(2x+\lambda=0\), \(2y+\lambda=0\), so \(x=y=2\), value \(8\). Convex problem: this stationary point is the global minimum (sufficiency under convexity, Section 15.2).

:::figure constrained-tangent
At the constrained optimum the objective's contours touch the constraint line tangentially: \(\nabla f\) is parallel to \(\nabla h\). Any feasible move along the line increases \(f\) to second order (convex case).

:::

## 15.2 Inequality constraints and KKT conditions

Add \(g_i(x)\le0\). The **Karush–Kuhn–Tucker conditions** for a local minimum (necessary, under a constraint qualification — labelled, hypotheses in references):

1. Feasibility: \(h=0\), \(g_i\le0\).
2. Stationarity: \(\nabla f+\sum\lambda_i\nabla g_i+\sum\mu_j\nabla h_j=0\).
3. Dual feasibility: \(\mu_i\ge0\) for inequalities.
4. Complementary slackness: \(\mu_i g_i(x)=0\) for each inequality (a constraint is either active or its multiplier is zero).

**Sufficiency (labelled):** for convex \(f\) and convex constraints, KKT is also sufficient for a global minimum (stated without proof). Without convexity, KKT remains necessary (under qualification) but points can satisfy KKT and be maxima or saddles — the constrained analogue of \(f'=0\) at an inflection. Necessary versus sufficient is not pedantry here; it is the difference between a certificate and a hope.

### Worked example: a bound that bites

Minimise \((x-2)^2+(y-2)^2\) subject to \(x+y\le1\). Unconstrained minimiser \((2,2)\) is infeasible, so the constraint is active: minimise on \(x+y=1\). By symmetry \(x=y=0.5\), value \(2(1.5^2)=4.5\). KKT: \(\nabla f=(2x-4,2y-4)=(-3,-3)\); \(g=x+y-1\), \(\nabla g=(1,1)\); stationarity \(-3+\mu=0\Rightarrow\mu=3\ge0\) ✓; complementary slackness \(\mu g=0\) since \(g=0\) ✓. Convex problem ⇒ global minimum (labelled sufficiency).

## 15.3 Penalty and projection ideas

**Penalty method:** replace constraints by a growing penalty and solve unconstrained problems: minimise \(f(x)+\rho\sum\max(0,g_i(x))^2\) (and \(\rho h(x)^2\) for equalities) for increasing \(\rho\). The penalised minimiser approaches feasibility as \(\rho\to\infty\), but the penalised Hessian's conditioning degrades like \(\rho\) (Chapter 1 strikes again). Worked 1-D: minimise \(x^2\) subject to \(x\ge1\). With penalty \(\rho\max(0,1-x)^2\), for \(x<1\) the minimiser solves \(2x-2\rho(1-x)=0\), i.e. \(x=\rho/(1+\rho)\): \(\rho=1\Rightarrow0.5\); \(\rho=9\Rightarrow0.9\); \(\rho=99\Rightarrow0.99\). Convergence to the constrained optimum \(x=1\) is real but slow in \(\rho\), and \(\rho=10^{8}\) would wreck conditioning. Modern interior-point methods (named only) handle this better.

**Projection methods** (idea): take an unconstrained step, then project back onto the feasible set (e.g. clamp violated bounds). Simple and effective for bound constraints (projected gradient); general nonlinear constraints need more machinery (named).

:::figure penalty-contours
Penalised objectives (contours) have minimisers approaching the feasible boundary as \(\rho\) grows, from outside. Conditioning worsens in proportion to \(\rho\): the contours elongate exactly as in gradient descent's narrow valley.

:::

## 15.4 Linear programming: optima at corners

If \(f\) and constraints are linear, the feasible set is a convex polytope and the optimum (if it exists) is attained at a vertex — the **fundamental theorem of LP** (stated without proof). The simplex method walks vertices along edges with improving objective values; each pivot is Gaussian elimination on a small basis system (Chapter 10). LP duality gives optimality certificates: a dual-feasible point whose dual objective matches the primal value proves optimality (stated).

### Worked example

Maximise \(3x+2y\) subject to \(x+y\le4\), \(x+2y\le5\), \(x,y\ge0\). Vertices of the feasible polygon: \((0,0)\to0\); \((4,0)\to12\); \((3,1)\to11\) (intersection of the two lines); \((0,2.5)\to5\). Maximum \(\boxed{12}\) at \((4,0)\). Note the second constraint is slack at the optimum — complementary slackness in action (its LP-dual variable is \(0\)).

### Guided practice

- **15.G1:** Lagrange conditions for minimising \(x^2+y^2\) subject to \(x+y=4\); confirm \((2,2)\).
- **15.G2:** Penalty minimiser for \(\min x^2\) s.t. \(x\ge1\) with \(\rho=3\). (Use \(x=\rho/(1+\rho)\).)

## Chapter summary

Lagrange multipliers characterise equality-constrained optima; KKT adds sign and complementary-slackness conditions for inequalities. Necessity holds generally (under qualification, labelled); sufficiency needs convexity (labelled). Penalty methods trade constraint handling for conditioning; projections handle simple sets. LP optima sit at vertices, certified by duality. State the logical status of every optimality claim.

## Independent exercises

### A. Fluency

- **15.01:** Lagrangian for \(\min f\) s.t. \(h=0\).
- **15.02:** KKT condition list (four items).
- **15.03:** Penalty minimiser for \(\min x^2\) s.t. \(x\ge1\), \(\rho=24\): \(x=\rho/(1+\rho)=\)?
- **15.04:** Feasible set of the Section 15.4 LP: is \((2,2)\) feasible? \((5,0)\)?
- **15.05:** What is an active constraint?
- **15.06:** State LP's vertex optimality (one sentence).

### B. Understanding

- **15.07:** Why is KKT only necessary in general? Give the intuition.
- **15.08:** What does \(\mu_ig_i=0\) mean operationally?
- **15.09:** Why does penalisation hurt conditioning as \(\rho\) grows?

### C. Error analysis

- **15.10:** A learner finds a KKT point of a nonconvex problem and declares a global minimum. Correct the logic.
- **15.11:** A learner uses penalty \(\rho=10^{10}\) and gets garbage from the unconstrained solver. Diagnose.

### D. Applications

- **15.12:** A budget constraint \(x+y\le100\) (costs in thousands) with utility \(xy\) to maximise: solve by Lagrange/KKT logic for the interior optimum.
- **15.13:** Portfolio: minimise variance \(x^2+y^2\) subject to return \(x+2y=3\). Solve.
- **15.14:** Diet problem flavour: minimise cost \(2x+3y\) s.t. \(x+y\ge4\), \(x\le3\), \(x,y\ge0\). Find the LP optimum by vertices.

### E. Transfer and review

- **15.15:** Verify KKT for Section 15.2's worked example (all four conditions).
- **15.16:** For the penalty example, show \(x_\rho=\rho/(1+\rho)\to1\) as \(\rho\to\infty\), and feasibility gap \(1-x_\rho=1/(1+\rho)\).
- **15.17:** In the Section 15.4 LP, why is the constraint \(x+2y\le5\) inactive at the optimum, and what does LP duality say its shadow price is?
- **15.18:** Projection for bound constraints: define the projection onto \([0,1]^2\) and one gradient step with it (conceptual).
- **15.19:** Equality-only KKT reduces to Lagrange conditions: explain which KKT items simplify.

### F. Optional challenge

- **15.20:** Maximise \(xy\) subject to \(x+y\le10\), \(x,y\ge0\) via KKT: write \(g=x+y-10\le0\), set up stationarity, and find the optimum \((5,5)\) with \(\mu\).



---

# 16. Reliability: Verification, Validation, and Professional Practice

**Starting point:** All methods of Chapters 1–15, each with its assumptions and failure modes.

**Destination:** Decide whether to trust a computation: verify the code, validate the model, scale the problem, and report with reproducibility.

## Readiness check

- **16.R1:** Distinguish "solving the equations right" from "solving the right equations" (verification vs validation).
- **16.R2:** A residual is \(10^{-12}\) but \(\kappa=10^{9}\). Bound the relative error.
- **16.R3:** Name one test problem with a known exact answer for quadrature.

## 16.1 Verification and validation

**Verification** asks whether the computation correctly solves the mathematical problem as posed ("solving the equations right"). **Validation** asks whether the equations represent reality ("solving the right equations"). Conflating them hides two independent failure modes: a verified solver for a wrong model produces precise nonsense; a validated model with a buggy solver produces lucky noise.

Verification tools:

- **Known-answer tests:** problems with exact solutions (integrate \(e^x\), solve \(\operatorname{diag}(1,1000)x=b\), root \(\sqrt2\)).
- **Manufactured solutions:** invent an exact solution \(u^\ast\), derive the forcing/data it implies, and check the code reproduces \(u^\ast\). This tests every term of the implementation.
- **Convergence studies:** refine \(h\) and confirm the observed order matches theory (Chapters 7–9). A wrong order is the loudest possible bug alarm — it fired in this book's own Chapter 8 draft exercises and is checked by the accompanying QC suite.
- **Invariants:** residuals, conservation laws, orthogonality (Chapter 12), bracketing (Chapters 3–4).

Validation tools are empirical: compare predictions against held-out measurements, quantify input uncertainty propagation (Chapter 1 conditioning), and state the model's domain of applicability. Extrapolation beyond validated range is speculation (Chapter 6), however verified the code.

:::figure verification-pipeline
Verification (does the code solve these equations?) precedes validation (are these the right equations?). Known-answer tests, manufactured solutions, and order studies attack the code; held-out data attack the model. Both gates must pass.

:::

## 16.2 Scaling, units, and stability

**Scaling:** physical variables with wildly different magnitudes (\(x\sim10^{6}\), \(y\sim10^{-6}\)) wreck pivoting choices, stopping tests, and conditioning \(\kappa\). Non-dimensionalise or rescale variables to \(O(1)\) before computing; use tolerances mixing absolute and relative parts (Chapter 2). **Units:** carry them through every formula — a step size \(h\) in metres and a tolerance in seconds cannot be compared, and unit mismatches are a classic silent bug. **Stability:** distinguish *algorithmic* stability (backward stability, Chapter 10; CG's finite-precision drift, Chapter 11) from *physical* stability (does the modelled system amplify perturbations?). An unstable physical problem needs accurate data more than a clever algorithm.

### Worked example: a scaling repair

Solve \(\operatorname{diag}(10^{6},10^{-6})x=(10^{6},10^{-6})\): exact \(x=(1,1)\). Unscaled, residuals \(\|r\|_\infty<10^{-9}\) look converged while the second component could be off by \(10^{-3}\). Rescale the second equation by \(10^{6}\): \(\operatorname{diag}(10^{6},1)\), residuals now comparable across components, and relative tests meaningful. Same mathematics, honest arithmetic.

## 16.3 The method-choice table

| Problem | First choice | Watch out for |
|---|---|---|
| Root, bracket known | Bisection/hybrid | Discontinuity; even multiplicity |
| Root, derivative cheap | Newton safeguarded | Small \(f'\); cycles; multiple roots |
| Smooth integral | Simpson/Gauss composite | Singularities; roundoff floor |
| High-dim integral | Monte Carlo | Variance; error bars |
| Dense linear system | LU + partial pivoting | \(\kappa\); digit budget |
| Sparse/iterative | GS/CG (SPD) | \(\rho(T)\); preconditioning |
| Data fit | Least squares (QR) | Overfit; outliers; \(\kappa^2\) |
| Eigen dominant | Power/Rayleigh | Gap ratio near 1 (slow) |
| Smooth minimisation | BFGS / Newton | Local vs global; convexity |
| Constrained | KKT-aware solver/interior point | Penalty conditioning |

## 16.4 Reproducibility and reporting

A publishable numerical result records: the mathematical problem (including units and scaling), the method and its parameters (tolerance, step rule, max iterations), test evidence (known-answer and order checks), the error statement (bound or estimate, and which), and the software environment (versions, seeds for Monte Carlo). Randomised methods must fix and report seeds; parallel reductions must note that summation order can move last digits (Chapter 1). If a result cannot be recomputed from the record, it has not been reported — it has been asserted.

:::figure manufactured-solution
Manufactured-solution testing: choose the answer first, compute the data it implies, run the code, and compare. Every term of the discretisation is exercised, and the observed convergence order is the verdict.

:::

### Guided practice

- **16.G1:** From a residual \(10^{-12}\) with \(\kappa=10^{9}\), bound relative error. (Same pattern as 16.R2 — state the rule.)
- **16.G2:** Choose a method + one verification test for: integral of a peaked smooth function on \([0,1]\) to \(10^{-10}\).

## Chapter summary

Verify (known answers, manufactured solutions, order studies, invariants) and validate (held-out data, applicability domain) are separate gates. Scale variables and carry units; separate algorithmic from physical stability. Report problem, method, parameters, tests, error statement, and environment. When in doubt, the table above is the synthesis of this book — and its "watch out for" column is the part to read twice.

## Independent exercises

### A. Fluency

- **16.01:** Define verification in one sentence.
- **16.02:** Define validation in one sentence.
- **16.03:** Residual \(10^{-13}\), \(\kappa=10^{7}\): relative error bound?
- **16.04:** Why non-dimensionalise before solving?
- **16.05:** Name two verification tools.
- **16.06:** What must a Monte Carlo report include beyond the estimate?

### B. Understanding

- **16.07:** Why can a verified code still produce wrong physics?
- **16.08:** Why does a wrong observed convergence order indicate a bug (or broken assumption)?
- **16.09:** Distinguish algorithmic from physical stability with an example each.

### C. Error analysis

- **16.10:** A team reports \(16\) digits for every output of an ill-conditioned (\(\kappa=10^{12}\)) solve. Correct the reporting.
- **16.11:** A convergence study shows order \(1\) where theory promises \(2\), on a smooth problem. List the suspects in order.

### D. Applications

- **16.12:** Design a manufactured-solution test for a trapezoid integrator: pick \(u^\ast\), compute the exact integral, state the check.
- **16.13:** A climate model's grid refinement changes the answer by \(5\%\) each halving at order \(2\). Estimate the error at the finest grid.
- **16.14:** Choose a solver for a \(10^{5}\)-unknown SPD sparse system and justify via the table.

### E. Transfer and review

- **16.15:** Apply the Section 16.3 table: root of \(\cos x=x\) with bracket \([0,1]\) known — method and watch-out?
- **16.16:** A result is reproducible bit-for-bit on one machine but changes in the fourth digit on another. Which chapter's lesson explains this, and what does it imply about reported digits?
- **16.17:** Write the six-item reproducibility record for a Monte Carlo integral.
- **16.18:** Scaling repair: rewrite \(\operatorname{diag}(10^{6},10^{-6})x=b\) so both rows are \(O(1)\), and state the new \(\kappa_\infty\).
- **16.19:** When is it professional to refuse to report a number? Give two situations.

### F. Optional challenge

- **16.20:** A solver passes all known-answer tests but its manufactured-solution order is \(1\) instead of \(2\) on a sub-test. Argue why it must not be trusted for production accuracy claims, referencing Sections 16.1–16.2.



---

# Quick Reference · Glossary and Symbols

## Errors and floating point

\[
\text{abs err}=|\hat x-x|,\qquad \text{rel err}=\frac{|\hat x-x|}{|x|},\qquad
\varepsilon=2^{-52}\approx2.22\times10^{-16}.
\]

Rounding to 53 binary digits: relative error \(\le2^{-53}\). Cancellation: absolute errors of operands survive subtraction. Relative condition number \(\kappa_f=|xf'/f|\).

## Convergence

Linear: \(e_{k+1}\approx\rho e_k\), \(0<\rho<1\). Order \(p\): \(e_{k+1}\approx Ce_k^p\). Bisection: rate \(1/2\). Contraction \(\|g'\|\le L<1\): \(|x_k-x^\ast|\le\frac{L^k}{1-L}|x_1-x_0|\), a-posteriori \(\le\frac{L}{1-L}|x_k-x_{k-1}|\).

## Roots

Newton: \(x_{k+1}=x_k-f/f'\), \(e_{k+1}\approx\frac{f''(x^\ast)}{2f'(x^\ast)}e_k^2\) (simple root, local). Multiplicity \(m\): rate \((m-1)/m\). Secant order \(\varphi\approx1.618\) (stated). Bracket width certifies error; residual certifies only through \(|f'|\).

## Interpolation

Lagrange: \(p=\sum y_i\ell_i\). Newton: divided differences \(f[x_0,\dots,x_k]\). Error: \(\frac{f^{(n+1)}(\xi)}{(n+1)!}\prod(x-x_i)\). Piecewise linear: \(O(h^2)\), bound \(\frac{h^2}{8}\max|f''|\). Cubic spline: \(C^2\), clamped \(O(h^4)\) (stated). Chebyshev nodes on \([-1,1]\). Extrapolation: uncontrolled.

## Differentiation

Forward: \(O(h)\). Central: \(\frac{f(x+h)-f(x-h)}{2h}=f'+\frac{h^2}{6}f'''+O(h^4)\). Roundoff \(\sim\varepsilon/h\); optimal \(h\sim\varepsilon^{1/3}\), best \(\sim\varepsilon^{2/3}\) (central). Second difference: \(f''+\frac{h^2}{12}f^{(4)}\), roundoff \(\sim\varepsilon/h^2\). Richardson: \((4D(h/2)-D(h))/3\).

## Integration

Trapezoid/midpoint \(O(h^2)\): \(|E_T|\le\frac{K_2(b-a)^3}{12n^2}\), \(|E_M|\le\frac{K_2(b-a)^3}{24n^2}\). Simpson \(O(h^4)\), exact for cubics: \(|E_S|\le\frac{K_4(b-a)^5}{180n^4}\). Panelwise \(S=(2M+T)/3\) (\(M\): panel midpoint, \(T\): single-panel trapezoid). Gauss \(n\)-point: degree \(2n-1\); 2-point on \([-1,1]\): \(\pm1/\sqrt3\), weights \(1\). Monte Carlo: error \(\sigma/\sqrt N\) (standard error), dimension-free.

## Linear systems

Elimination \(O(n^3)\); \(LU\) solve \(O(n^2)\) per right-hand side. Residual \(r=b-A\hat x\); \(\frac{\|\hat x-x\|}{\|x\|}\le\kappa(A)\frac{\|r\|}{\|b\|}\), \(\kappa=\|A\|\|A^{-1}\|\ge1\). Partial pivoting: multipliers \(\le1\). Jacobi/Gauss–Seidel converge if strictly diagonally dominant (stated); GS converges for SPD (stated). CG (SPD): \(\le n\) exact steps (stated), Krylov minimisation.

## Least squares

Normal equations \(A^TAx=A^Tb\); \(\kappa(A^TA)=\kappa(A)^2\) — prefer QR: \(Rx=Q^Tb\). Residual orthogonal to \(\operatorname{col}(A)\). Overfitting: degree vs noise. Huber loss: robust (named).

## Eigenvalues

Power iteration rate \(|\lambda_2/\lambda_1|\). Rayleigh quotient \(\rho=v^TAv/v^Tv\) (symmetric: squared accuracy, stated). Inverse iteration targets nearest \(\sigma\). RQI cubic (symmetric, stated). QR: \(A_{k+1}=RQ\) similarity reduction (stated).

## Optimisation

Gradient descent on quadratics: \(\alpha<2/M\); \(\alpha^\ast=2/(m+M)\). Armijo sufficient decrease. Newton: \(x-H^{-1}\nabla f\). BFGS secant: \(B_{k+1}s_k=y_k\) (stated properties). Convex \(\Rightarrow\) local = global; first-order sufficient (labelled). KKT (necessary under qualification, labelled; sufficient under convexity, labelled): feasibility, stationarity, \(\mu_i\ge0\), \(\mu_ig_i=0\). Penalty: conditioning \(\sim\rho\). LP: optima at vertices (stated); duality certificates (stated).

## Glossary

- **Truncation error:** from replacing an infinite process by finitely many steps.
- **Rounding error:** from storing numbers in finite precision.
- **Condition number:** sensitivity of the answer to data perturbations.
- **Residual:** \(b-A\hat x\) (or \(f(\hat x)\)); equation satisfaction, not accuracy.
- **Backward stability:** computed answer exactly solves a nearby problem.
- **Order of convergence:** exponent \(p\) in \(e_{k+1}\approx Ce_k^p\).
- **Contraction:** Lipschitz constant \(<1\); errors shrink geometrically.
- **Overfitting:** fitting noise; training error falls, true error rises.
- **Verification:** code solves the posed equations correctly.
- **Validation:** posed equations represent the real system.

## Proof-status labels used

- **Proved or sketched:** an argument appears in the chapter (e.g. Newton error recursion via Taylor; a-posteriori contraction bound).
- **Used without full proof:** a standard theorem with hypotheses stated (IVT/MVT applications; CG termination; KKT necessity under qualification; spline order \(O(h^4)\); QR algorithm properties; BFGS properties; LP vertex theorem).
- **Numerical check:** a finite computation exhibits behaviour (orders from tables, failure exhibits); it does not prove a general claim.
- **Model assumption:** a formula or choice (penalty growth, extrapolation, loss function) whose validity is empirical.


---

# Worked Solutions


---

## Chapter 1



**1.R1** \(\boxed{0.11_2}\) and \(\boxed{0.01_2}\).

**1.R2** Absolute error \(\approx\boxed{0.00159}\); relative error \(\approx\boxed{5.1\times10^{-4}}\).

**1.R3** \(x=\boxed{\sqrt2>0}\). Its decimal expansion is infinite and non-terminating, so any finite decimal is an approximation with nonzero error.

**1.G1** Near \(4=2^2\) the spacing is \(2^{2-52}=2^{-50}\approx8.9\times10^{-16}\); relative spacing is \(2^{-52}\).

**1.G2** Stable form: \(\dfrac{1}{\sqrt{x+1}+\sqrt{x}}\). At \(x=10^{8}\) direct subtraction gives \(5.00000006\times10^{-5}\); the stable form gives \(5.0000000\times10^{-5}\) with full relative accuracy.

**1.01** \(\boxed{0.11_2}\), \(\boxed{0.101_2}\).

**1.02** \(\varepsilon=2^{-52}\approx\boxed{2.22\times10^{-16}}\).

**1.03** \(|1.414-\sqrt2|\approx\boxed{2.14\times10^{-4}}\); relative \(\approx\boxed{1.51\times10^{-4}}\).

**1.04** \(10^{-15}/2^{-52}\approx4.5\) ulps, so \(\boxed{\text{it is stored above }1}\) (about four to five ulps up), not as \(1\).

**1.05** \(\kappa_f=|xf'/f|=|x\cdot3x^2/x^3|=\boxed{3}\).

**1.06** At \(2^{20}\) the spacing is \(2^{20-52}=2^{-32}\approx\boxed{2.33\times10^{-10}}\); relative spacing remains \(2^{-52}\).

**1.07** Rounding adjusts a number by at most half an ulp, proportional to its size. After cancellation the operands' absolute rounding errors remain while the difference is tiny, so the error relative to the difference explodes.

**1.08** Truncation shrinks with more steps, but each step adds rounding; past the balance point, accumulated rounding dominates. The tension is truncation versus rounding.

**1.09** About \(\boxed{16}\) significant decimal digits at most (53 binary digits \(\approx15.95\) decimal digits). Extra printed digits are artifacts of the stored binary value, not information about \(\sqrt2\).

**1.10** The difference inherits absolute errors of order \(10^{-16}\) times the operands' sizes; if the operands are near \(1\), the difference has only about two reliable digits, not fourteen.

**1.11** Refinement reduces truncation error, but rounding accumulates over more panels; eventually rounding dominates and accuracy stops improving or worsens.

**1.12** Subtracting readings that agree closely destroys digits: relative accuracy of the difference is far worse than \(10^{-6}\). Each reading near \(20^\circ\)C carries absolute uncertainty \(20\times10^{-6}=2\times10^{-5}\) degrees, so report the difference with an absolute uncertainty of that order (\(2\times10^{-5}\) degrees), not to \(10^{-6}\) relative precision.

**1.13** Each multiplication rounds relatively by at most \(2^{-53}\); over \(365\) multiplications the relative error stays of order \(10^{-13}\) or better. There is no cancellation because all factors exceed \(1\).

**1.14** Report about \(\boxed{0.12\text{ m}}\) (two significant digits, matching \(1\%\) data). Extra digits imply knowledge the loads do not contain; conditioning cannot be beaten by printing.

**1.15** \(\dfrac{\sqrt{2+h}-\sqrt2}{h}=\dfrac{1}{\sqrt{2+h}+\sqrt2}\). At \(h=10^{-10}\) this is \(\approx\boxed{0.35355}\) (limit \(1/(2\sqrt2)\)).

**1.16** \(\kappa_f=|xf'/f|=|x(-1/x^2)/(1/x)|=\boxed{1}\).

**1.17** \(\kappa_f=|xe^x/e^x|=|x|=\boxed{1}\) at \(x=1\): relative errors pass through unchanged.

**1.18** Division by the true value \(0\) is undefined. Report absolute error, or a scaled error relative to a typical size of the quantity.

**1.19** Tiny absolute, huge relative: true \(10^{-12}\), estimate \(2\times10^{-12}\) (absolute \(10^{-12}\), relative \(1\)). Huge absolute, tiny relative: true \(10^{12}\), estimate \(10^{12}+10^{3}\) (absolute \(10^{3}\), relative \(10^{-9}\)).

**1.20** With roots \(r_1,r_2\), \(r_1r_2=c/a\). Compute the large-magnitude root \((-b-\operatorname{sgn}(b)\sqrt{b^2-4ac})/(2a)\) without cancellation, then the other as \(\boxed{(c/a)/r_1}\).


---

## Chapter 2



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


---

## Chapter 3



**3.R1** If \(f\) is continuous on \([a,b]\) and \(N\) lies between \(f(a)\) and \(f(b)\), then some \(c\in(a,b)\) has \(f(c)=N\).

**3.R2** \(\cos0=\boxed{1}\); \(\cos(\pi/2)=\boxed{0}\).

**3.R3** \(|g(u)-g(v)|\le\boxed{0.5\,|u-v|}\): \(g\) shrinks distances by at least half.

**3.G1** \(f(1)=-1\), \(f(2)=5\). Midpoint \(1.5\): \(f=0.875>0\), bracket \([1,1.5]\). Midpoint \(1.25\): \(f\approx-0.547<0\), bracket \([1.25,1.5]\). Midpoint \(1.375\): \(f\approx0.372>0\), bracket \(\boxed{[1.25,1.375]}\).

**3.G2** \(g'(x)=-\sin x\), \(|g'(x)|\le\sin1\approx0.84<1\) on \([0,1]\), and \(\cos\) maps \([0,1]\) into \([0,1]\). Contraction holds (rate \(0.84\) worst-case; near the root rate \(\approx0.674\)).

**3.01** e.g. \([1,2]\): \(f(1)=\boxed{-1}\), \(f(2)=\boxed{5}\), opposite signs.

**3.02** \(f(2)=-1\), \(f(3)=4\); mid \(2.5\): \(f=1.25>0\), bracket \([2,2.5]\); mid \(2.25\): \(f=0.0625>0\), bracket \(\boxed{[2,2.25]}\).

**3.03** \(g'(x)=1-2x\); \(|g'|<1\) exactly on \(\boxed{0<x<1}\) (where \(-1<1-2x<1\)).

**3.04** The current bracket always has opposite-sign (or zero) endpoint values, hence always contains a root by the IVT.

**3.05** \(x_1=\cos0=\boxed{1}\); \(x_2=\cos1\approx\boxed{0.5403}\).

**3.06** Need \(4/2^k<10^{-10}\): \(2^k>4\times10^{10}\), \(k>\log_2(4\times10^{10})\approx35.2\), so \(\boxed{36}\) steps.

**3.07** An even-multiplicity root touches zero without changing sign (e.g. \((x-1)^2\)), so no bracket with opposite signs exists around it.

**3.08** Near \(x^\ast\), errors multiply by about \(|g'(x^\ast)|\) each step. If that exceeds \(1\), the staircase steps outward: the cobweb spirals away.

**3.09** Convergence only needs the local behaviour \(|g'(x^\ast)|<1\) (or weaker average contraction). Global \(|g'|\le L<1\) on the whole interval is stronger than needed.

**3.10** \(1/x\) is discontinuous at \(0\); the sign change across \(0\) contains no root. Bisection would shrink toward the singularity and report a spurious "root".

**3.11** The midpoint guarantees error at most half the width, \(\boxed{5\times10^{-9}}\); an endpoint guarantees only the full width \(10^{-8}\).

**3.12** \(f(x)=e^x-x-2\): \(f(1)=e-3\approx-0.28<0\), \(f(2)=e^2-4\approx3.39>0\). Root bracketed in \(\boxed{(1,2)}\).

**3.13** \(h(x)=\ln x-x/2\): \(h(4)=\ln4-2\approx-0.614\); \(h(5)=\ln5-2.5\approx-0.891\). Both negative — no bracket there; the claimed root near \(4.3\) does not exist (\(h\) is negative at its maximum near \(x=2\): \(\ln2-1<0\)). The equation has no solution. (A trap worth checking before iterating.)

**3.14** Bisection. Guaranteed: a root remains bracketed and the bracket width (hence certified error) halves each step, assuming continuity.

**3.15** \(|x_{j+1}-x^\ast|\le L| x_j-x^\ast|\) and \(|x_k-x_{k-1}|\ge|x_k-x^\ast|(1-L)/L\) by the triangle inequality applied to the contraction; equivalently sum \(|x_{k+1}-x_k|\le L^{j}|x_k-x_{k-1}|\) over future steps: error \(\le|x_k-x_{k-1}|\cdot L/(1-L)\).

**3.16** \((x+2/x)/2-\sqrt2=(x^2-2\sqrt2\,x+2)/(2x)=(x-\sqrt2)^2/(2x)\). Error squares each step: quadratic convergence for \(x>0\) near \(\sqrt2\).

**3.17** \(g(1.5)=1.5-(3.375-2)/(3\cdot2.25)=1.5-1.375/6.75=1.5-0.2037=\boxed{1.2963}\). This overshoots \(\sqrt[3]2\approx1.2599\) from above; further steps converge quadratically (Chapter 4).

**3.18** \(|g'(x)|=2|x|\); at \(x_0=2\), \(|g'|=4>1\), and iterates \(3,8,63,\dots\) explode. The fixed point \(\sqrt2\) has \(|g'|=2\sqrt2>1\): repelling.

**3.19** Error \(\le(2-1)/2^{k+1}=2^{-(k+1)}\); at \(k=10\), \(\boxed{\le1/2048\approx4.9\times10^{-4}}\).

**3.20** For an interior root this cannot happen indefinitely: if every midpoint fell strictly on one side of the root, the bracket would shrink toward the *other* endpoint, not the root. The one-sided case is the endpoint root: e.g. \(f(x)=x-1\) on \([0,1]\) has its root at the right endpoint, which never moves, and the midpoints \(0.5, 0.75, 0.875, \dots\) approach it from below only. (Hitting an interior root exactly as a midpoint ends the process there.) Either way the bracket is still a certificate: width bounds error regardless of approach pattern.


---

## Chapter 4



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


---

## Chapter 5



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


---

## Chapter 6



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


---

## Chapter 7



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


---

## Chapter 8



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


---

## Chapter 9



**9.R1** \(x=\pm1/\sqrt3=\boxed{\pm0.5774}\) (roots of \(3x^2-1\)).

**9.R2** Sample mean error scales as \(\sigma/\sqrt N\): the average of \(N\) samples concentrates with standard deviation \(\boxed{\sigma/\sqrt N}\).

**9.R3** \([2\sqrt{x}]_0^1=\boxed{2}\).

**9.G1** Nodes \(0.5\pm1/(2\sqrt3)\), weights \(0.5\): values \(\approx0.2113^3+0.7887^3\) times \(0.5\) each: \(0.5(0.00943+0.4906)=\boxed{0.25}\), exact (\(\int_0^1x^3=1/4\); degree \(3\le2\cdot2-1\)).

**9.G2** Need \(\sigma/\sqrt N<10^{-3}\): \(\sqrt N>200\), \(\boxed{N>40000}\).

**9.01** Nodes \(\boxed{\pm1/\sqrt3}\), weights \(\boxed{1,1}\).

**9.02** Degree \(\boxed{2n-1}\).

**9.03** Error divides by \(\boxed{2}\) (\(1/\sqrt{4N}=\tfrac12/\sqrt N\)).

**9.04** \(x=u^2\), \(dx=2u\,du\), \(x^{-1/2}dx=2\,du\): integral \(=\int_0^1 2\,du=\boxed{2}\).

**9.05** Trapezoid is a closed rule needing \(f(0)=+\infty\), undefined. The integrand cannot be evaluated at the endpoint.

**9.06** The coarse-panel estimate and the refined (two-half-panel) estimate; their difference estimates the error (Richardson).

**9.07** Nodes are roots of orthogonal polynomials, which lie strictly inside the interval. Bonus: endpoint singularities are never sampled.

**9.08** In high dimension \(d\): grids cost \(n^{d}\) evaluations for fixed accuracy, while Monte Carlo error \(N^{-1/2}\) is dimension-independent (for bounded variance).

**9.09** The comparison of two quadrature estimates on sampled points can miss features between samples (a narrow spike) and assumes the observed difference bounds the true error; it is strong evidence, not a theorem.

**9.10** Report \(\hat I\pm\) standard error (e.g. \(\hat I\pm1.96\,\sigma/\sqrt N\) for an approximate \(95\%\) interval). Eight bare digits claim precision \(N=100\) cannot supply.

**9.11** (i) \(f(0)\) is undefined — Simpson cannot start. (ii) Even with an open variant, \(f^{(4)}\) blows up at \(0\), so fourth-order convergence fails.

**9.12** Nodes \(0.5-0.3873=0.1127\), \(0.5\), \(0.8873\); values \(e^{0.1127}\approx1.1193\), \(e^{0.5}\approx1.6487\), \(e^{0.8873}\approx2.4286\). Estimate \(\approx\tfrac{5}{18}(1.1193)+\tfrac{8}{18}(1.6487)+\tfrac{5}{18}(2.4286)\approx\boxed{1.71828}\), matching \(e-1\) to about \(10^{-6}\).

**9.13** Error \(\sim N^{-1/2}\) regardless of dimension (for finite variance). Variance reduction: control variates / antithetic variates / importance sampling (names only).

**9.14** \(20^{10}\approx1.02\times10^{13}\) evaluations — impossible. Monte Carlo for \(10^{-3}\) needs \(N\sim(\sigma/10^{-3})^2\), typically \(10^{6}\)–\(10^{8}\): feasible.

**9.15** Nodes \(\frac{a+b}{2}\pm\frac{b-a}{2\sqrt3}\), weights \(\boxed{(b-a)/2}\) each.

**9.16** From \(n=4\) to \(16\) (factor \(4\)): error ratio \(0.0234/0.00309\approx7.6\), order \(\log_4 7.6\approx1.46\). From \(16\) to \(64\): ratio \(\approx7.8\), order \(\approx1.48\). Observed order \(\approx\boxed{1.5}\), not \(2\): endpoint singularity degrades trapezoid exactly as theory warns.

**9.17** \(N\) must multiply by \(\boxed{100}\) (error \(\propto N^{-1/2}\)).

**9.18** Substitution removes the blow-up by flattening it; a kink \(|x|\) is finite but nonsmooth — splitting the panel at the kink restores smooth-panel assumptions on each side.

**9.19** \(\boxed{3m}\) evaluations; exact for degree \(\le5\) on each panel.

**9.20** Gauss: \(1\cdot(-1/\sqrt3)^3+1\cdot(1/\sqrt3)^3=0\). Exact: \([x^4/4]_{-1}^1=0\). Equal ✓ (odd integrand, degree \(3=2\cdot2-1\)).


---

## Chapter 10



**10.R1** Adding: \(2x=6\); \(\boxed{x=3,\ y=2}\).

**10.R2** Row sums \(3,7\): \(\boxed{7}\).

**10.R3** \(\det=\boxed{\varepsilon}\) (nonsingular but ill-conditioned, §10.4).

**10.G1** Eliminate: second\(-\tfrac12\)first: \((3-\tfrac12)y=10-\tfrac52\), \(y=3\); then \(x=(5-3)/2=\boxed{1}\). Solution \(\boxed{(1,3)}\).

**10.G2** \(\|A\|_\infty=1000\), \(\|A^{-1}\|_\infty=1\), \(\kappa=\boxed{1000}\).

**10.01** From the first equation \(x=7-2y\); substitute: \(3(7-2y)-y=2\Rightarrow21-7y=2\Rightarrow y=19/7\), \(x=7-38/7=11/7\). \(\boxed{x=11/7,\ y=19/7}\) (check: \(11/7+38/7=7\), \(33/7-19/7=2\)).

**10.02** Row sums \(3,4\): \(\boxed{4}\).

**10.03** \(\boxed{O(n^3)}\) (about \(n^3/3\) multiplications for elimination).

**10.04** \(\boxed{O(n^2)}\) per solve (two triangular solves).

**10.05** Column entries \(10^{-20}\) (row 1) and \(1\) (row 2): partial pivoting brings the \(1\) to the pivot, keeping the multiplier \(\le1\).

**10.06** \(r=b-A\hat x\).

**10.07** Residual measures equation satisfaction; error measures distance to the true solution. \(\|\hat x-x\|/\|x\|\le\kappa(A)\|r\|/\|b\|\).

**10.08** \(\kappa=\|A\|\|A^{-1}\|\ge\|AA^{-1}\|=\|I\|=1\) by submultiplicativity.

**10.09** The computed solution exactly satisfies a nearby system; hence forward error is governed by conditioning \(\kappa\), not by accumulated algorithmic blunders.

**10.10** Relative error can be as large as \(\kappa\times10^{-14}=10^{-4}\): at most about \(\boxed{4}\) reliable digits are guaranteed by that residual.

**10.11** The multiplier \(10^{20}\) step: forming \(1-10^{20}\) rounds to \(-10^{20}\), erasing the second row's distinguishing information; back substitution then forces \(x=0\).

**10.12** \(n=10^{6}\) gives \(n^{3}=10^{18}\) operations and \(n^{2}=10^{12}\) stored entries (about \(8\) TB in doubles) — both absurd. Dense methods assume \(n\) in the low thousands at most; sparse/iterative methods (Chapter 11) exploit structure.

**10.13** \(LU\) (or \(PA=LU\)) factorisation: factor once \(O(n^3)\), solve each right-hand side in \(O(n^2)\).

**10.14** Relative error up to \(\kappa\cdot10^{-16}\approx7.5\times10^{-14}\): about \(\boxed{13}\) digits survive (of sixteen).

**10.15** Substitution: \(6,3,2\) matched, so residual \(\boxed{0}\) (exact solution).

**10.16** \(A^{-1}=\frac1{10^{-8}}\begin{pmatrix}1+10^{-8}&-1\\-1&1\end{pmatrix}\), \(\|A^{-1}\|_\infty\approx2\times10^{8}\), \(\|A\|_\infty\approx2\): \(\kappa\approx\boxed{4\times10^{8}}\).

**10.17** Partial pivoting chooses the largest column entry as pivot, so every multiplier \(|a_{ik}/a_{kk}|\le1\).

**10.18** Scaling a row scales both sides of that equation, leaving solutions unchanged. But pivot selection compares magnitudes across rows, so scaling changes which entry is "largest" — hence scaled pivoting strategies exist.

**10.19** Relative error \(\le\kappa\cdot10^{-15}=\boxed{10^{-9}}\).

**10.20** \(\|A\|=1\), \(\|A^{-1}\|=10^{6}\), \(\kappa=\boxed{10^{6}}\). The second component of \(b\) is amplified \(10^{6}\)-fold into \(x_2=b_2/10^{-6}\): data noise \(10^{-16}\) in \(b_2\) becomes \(10^{-10}\) in \(x_2\).


---

## Chapter 11



**11.R1** Multiply first by \(3\), subtract second \(\times1\) appropriately: \(11x=11\); \(\boxed{x=1,\ y=2}\).

**11.R2** \(|a|>|b|\) and \(|d|>|c|\) (strict).

**11.R3** Eigenvalues \(\pm0.5\); \(\rho=\boxed{0.5}\).

**11.G1** \(x=(6-1)/4=1.25\); \(y=(7-1)/3=2\) (Jacobi uses old \(x\) in the second): \(\boxed{(1.25,\ 2)}\).

**11.G2** No: \(|1|<|2|\) in both rows. Jacobi/Gauss–Seidel convergence is not guaranteed; indeed Jacobi diverges (\(T\) has \(\rho=2\)).

**11.01** \(x=6/4=1.5\); then \(y=(7-1.5)/3=\boxed{1.8333}\). Iterate \((1.5,1.8333)\).

**11.02** \(|a_{ii}|>\sum_{j\ne i}|a_{ij}|\) for every row \(i\).

**11.03** \(x_i^{(k+1)}=\bigl(b_i-\sum_{j\ne i}a_{ij}x_j^{(k)}\bigr)/a_{ii}\).

**11.04** Eigenvalues \(\pm2\); \(\rho=\boxed{2}\).

**11.05** \(\boxed{\text{Symmetric positive definite}}\).

**11.06** \(O(\text{nnz})\) — one pass over stored nonzeros per sweep.

**11.07** It reuses the newest components within the same sweep, roughly halving the effective iteration count (for SPD systems GS converges about twice as fast as Jacobi).

**11.08** \(e_k=T^k e_0\); \(T^k\to0\) for all \(e_0\) iff \(\rho(T)<1\) (stated theorem).

**11.09** CG minimises \(\phi(x)=\tfrac12x^TAx-b^Tx\) over Krylov subspaces; \(\nabla\phi=Ax-b\), so the minimiser solves \(Ax=b\).

**11.10** Not a bug: Jacobi's iteration matrix has \(\rho=2>1\) for this \(A\); errors double each sweep in alternating fashion. The matrix is not diagonally dominant; use direct or another method.

**11.11** Small steps under slow/ill-conditioned convergence do not certify small error (Chapter 2: error \(\approx\) step \(\times\rho/(1-\rho)\), and conditioning converts residuals to errors). Monitor the residual and \(\kappa\).

**11.12** Dense storage \(n^2=10^{12}\) doubles \(\approx8\) TB — impossible. Iteration stores only nonzeros (\(5\times10^{6}\) numbers) plus vectors.

**11.13** Gauss–Seidel (converges for SPD, theorem) and CG (designed for SPD). Jacobi is not guaranteed for SPD in general.

**11.14** LU: pay \(O(n^3)\) once, then \(O(n^2)\) per solve with a certificate (triangular solves). Iteration: cheap warm starts from the previous solution often make each re-solve fast, but each needs residual monitoring.

**11.15** \(T_J=-D^{-1}(L+U)=\begin{pmatrix}0&-1/4\\-1/3&0\end{pmatrix}\); eigenvalues \(\pm\sqrt{1/12}\approx\pm0.289\); \(\rho\approx\boxed{0.289<1}\): converges.

**11.16** First row: \(x=6/4=1.5\). Second uses new \(x\): \(y=(7-1.5)/3=1.8333\). Matches §11.1 table ✓.

**11.17** Conjugate directions are \(A\)-orthogonal, hence linearly independent; there are at most \(n\) of them, and minimising along each once reaches the global minimiser of \(\phi\) (exact statement without proof).

**11.18** Row 1: \(4>1\) ✓. Row 2: \(3>1\) ✓. Strictly diagonally dominant ⇒ both splittings converge.

**11.19** Rounding destroys exact conjugacy/orthogonality, so extra steps keep improving the iterate; the residual norm must still be monitored (and a backward-stable stopping test used) — termination in \(\le n\) steps is an exact-arithmetic statement.

**11.20** CG's error bound has per-step factor \(\approx(\sqrt\kappa-1)/(\sqrt\kappa+1)\): for \(\kappa=100\), factor \(9/11\approx0.82\), so error decays but slowly; larger \(\kappa\) pushes the factor toward \(1\). (Bound stated without proof; the practical moral: precondition.) ∎


---

## Chapter 12



**12.R1** \(A^TA=\boxed{2}\) (scalar), \(A^Tb=b_1+b_2\).

**12.R2** Derivative \(2(x-1)+2(x-3)=0\): \(x=\boxed{2}\) (mean).

**12.R3** \(\sum u_iv_i=0\).

**12.G1** \(A^TA=\begin{pmatrix}3&3\\3&5\end{pmatrix}\), \(A^Tb=(2,3)^T\). Determinant \(15-9=6\): \(a=(5\cdot2-3\cdot3)/6=1/6\); \(b=(3\cdot3-3\cdot2)/6=1/2\). Fit \(y=\boxed{1/6+x/2}\).

**12.G2** \(x\)-column \((0,1,2,3)\) dotted with residuals \((0.1,0.2,-0.7,0.4)\): \(0+0.2-1.4+1.2=\boxed{0}\) ✓.

**12.01** \(A^TA=\begin{pmatrix}3&3\\3&5\end{pmatrix}\).

**12.02** \(a=(y_1+y_2)/2\) (the mean).

**12.03** \(\boxed{A^TAx=A^Tb}\).

**12.04** Solving normal equations loses digits relative to \(A\): effective conditioning is squared, so \(\kappa=10^{8}\) becomes \(10^{16}\) — no digits survive in double precision.

**12.05** Mean \(3\); residuals \(\boxed{(-1,1)}\) (data minus fit).

**12.06** A triangular solve with condition number \(\kappa(A)\), not \(\kappa(A)^2\); plus orthogonal \(Q\) is backward stable.

**12.07** \(Ax\) ranges over \(\operatorname{col}(A)\); the minimiser is the projection of \(b\) onto that subspace, characterised by residual \(\perp\operatorname{col}(A)\).

**12.08** Digit loss is \(\log_{10}\kappa\): squaring doubles the digits lost. \(\kappa=10^{4}\) costs \(4\) digits directly but \(8\) via normal equations.

**12.09** Fitting noise features that do not generalise: training residual falls while test error rises, with oscillation between data points.

**12.10** Degree \(12\) through \(13\) points nearly interpolates: residuals \(\approx0\) by construction, but the polynomial oscillates between points (Runge-type) and amplifies noise. Zero training residual is overfitting, not accuracy.

**12.11** Normal equations face \(\kappa^2=10^{18}\): in double precision essentially no digits are certified. Use QR/SVD on a Chebyshev basis instead.

**12.12** Minimise \(\sum(y_i-bx_i)^2\): \(b=\sum x_iy_i/\sum x_i^2=(2.1+7.8+18.6)/(1+4+9)=28.5/14\approx\boxed{2.036}\).

**12.13** Least squares chases the outlier (squared loss); Huber downweights it (linear tail loss). The robust fit stays near the bulk.

**12.14** Trust the lower-degree fit unless held-out data say otherwise; training error always favours higher degree. Validation data (points not used in fitting) settle it.

**12.15** Second component: \(x\)-column \((0,1,2,3)\) dot residuals \((0.1,0.2,-0.7,0.4)\) \(=0.2-1.4+1.2=0\) ✓ (same computation as 12.G2).

**12.16** \(\frac{d}{da}\sum(y_i-a)^2=-2\sum(y_i-a)=0\Rightarrow a=\bar y\). ∎

**12.17** Powers of uncentred \(x\) are highly correlated (\(x\approx x^2\) behaviour over a positive range), making Vandermonde columns nearly parallel; centring (and scaling) decorrelates them and cuts \(\kappa\).

**12.18** \(A^TA\) becomes singular: infinitely many minimisers (or none unique). Minimum-norm solutions need SVD/pseudoinverse machinery (named).

**12.19** Fit \(1/6+x/2\): predictions \(1/6,2/3,7/6\); residuals \(-1/6,1/3,-1/6\); squares sum \(=1/36+1/9+1/36=\boxed{1/6}\).

**12.20** \(\|Ax-b\|^2=\|QRx-b\|^2=\|Rx-Q^Tb\|^2+\|b\|^2-\|Q^Tb\|^2\) (Pythagoras, \(Q\) orthogonal). The last terms are constant in \(x\), so minimise \(\|Rx-Q^Tb\|\): \(Rx=Q^Tb\), upper-triangular solve. ∎


---

## Chapter 13



**13.R1** \(\boxed{3}\) and \(\boxed{1}\), eigenvectors \((1,1)\), \((1,-1)\) directions.

**13.R2** \((3,4)/5=\boxed{(0.6,0.8)}\).

**13.R3** \(\boxed{\lambda}\).

**13.G1** \(Av_0=(1,2)\); normalised \(\boxed{(1,2)/\sqrt5\approx(0.447,0.894)}\).

**13.G2** \(\rho=v^TAv=2\cdot\tfrac12+2\cdot\tfrac12+2\cdot\tfrac12+2\cdot\tfrac12\) — cleaner: \(Av=(3,3)/\sqrt2\), \(v^TAv=\tfrac{3+3}{2}=\boxed{3}\) exactly.

**13.01** Eigenvalues of \(\operatorname{diag}(3,-1)\) are \(\boxed{3,\ -1}\).

**13.02** \(A(1,0)=(4,0)\), normalised \(\boxed{(1,0)}\) (already the eigenvector).

**13.03** \(\rho(v)=\boxed{v^TAv/v^Tv}\).

**13.04** Rate \(\boxed{|\lambda_2/\lambda_1|}\) per step for the vector; the Rayleigh quotient converges with the square of that error (symmetric case).

**13.05** The eigenvalue \(\boxed{\text{nearest }\sigma}\), whose reciprocal dominates \(A-\sigma I\) inverted.

**13.06** To prevent overflow/underflow: components grow like \(|\lambda_1|^k\); only direction carries information.

**13.07** With \(\lambda_2=-\lambda_1\), iterates oscillate between the two eigendirections' combination without settling; no single dominant direction exists for the normalised sequence.

**13.08** Eigenvalues of \((A-\sigma I)^{-1}\) are \(1/(\lambda_i-\sigma)\); the target's reciprocal magnitude dwarfs the rest when \(\sigma\) is near \(\lambda\), so the ratio governing convergence is tiny.

**13.09** Both update a shift/estimate from the current approximation so errors improve superlinearly (Newton: quadratic; RQI symmetric: cubic, stated), and both are local methods needing a decent start.

**13.10** Rate \(0.99\) needs \(\approx\log(10^{-6})/\log(0.99)\approx1374\) steps for six digits. Ten steps leave error \(\approx0.9\) of the start. Slow ratio, not a bug.

**13.11** Eigenvalue conditioning caps attainable digits: sensitivity \(10^{6}\) turns \(10^{-16}\) data noise into \(10^{-10}\) eigenvalue error. At most about ten digits are meaningful regardless of the algorithm.

**13.12** Power iteration (dominant mode often wanted for fundamental vibration). Sign is irrelevant because \(v\) and \(-v\) describe the same mode shape.

**13.13** On the gap ratio \(|\lambda_2/\lambda_1|\) of the covariance spectrum: a dominant first component (large explained-variance share) converges fast.

**13.14** The matrix is (essentially) stochastic with dominant eigenvalue \(1\) and a usable gap; each step is a cheap sparse product, and moderate accuracy suffices for ranking.

**13.15** \(A(1,1)=(3,3)=3(1,1)\): \(\boxed{\lambda=3}\).

**13.16** \(\rho(v_0)=2\) (since \(v_0^TAv_0=2\)); distance to \(3\) is \(\boxed{1}\) — poor, because \(v_0\) is far from \((1,1)/\sqrt2\) (angle \(45^\circ\)).

**13.17** \(A-\sigma I\) is singular; the solve blows up along the eigenvector for \(\lambda_2\) (in floating point, huge in that direction). Normalising the result recovers the eigenvector — failure converted to method.

**13.18** \(A_k=Q_kR_k\), \(A_{k+1}=R_kQ_k=Q_k^TA_kQ_k\); similarity preserves eigenvalues (and Jordan structure). Iterates approach quasi-triangular Schur form.

**13.19** Exact arithmetic: the \(v_1\) component stays \(0\), so iteration converges to \(v_2\) instead. Floating point: rounding injects a \(v_1\) component \(\sim\varepsilon\), which then grows by \(|\lambda_1/\lambda_2|\) per step and eventually takes over.

**13.20** Expand \(v=\sum c_iv_i\) orthonormal eigenbasis, \(\sum c_i^2=1\). \(\rho=\sum\lambda_i c_i^2=\lambda_1-\sum_{i\ge2}(\lambda_1-\lambda_i)c_i^2\). The deviation is a weighted sum of \(c_i^2\ (i\ge2)\), i.e. \(O(\|v-c_1v_1\|^2)\): second order. ∎ (Sketch.)


---

## Chapter 14



**14.R1** \(f'=2x-4=0\): \(\boxed{x=2}\).

**14.R2** \(f''>0\Rightarrow\) local min; \(f''<0\Rightarrow\) local max; \(=0\) inconclusive.

**14.R3** \(\nabla f=\boxed{(2x,20y)}\).

**14.G1** \(x=1-0.04(2)=\boxed{0.92}\); \(y=1-0.04(20)=\boxed{0.2}\).

**14.G2** \(f'=4x^3-4x\), \(f''=12x^2-4\). At \(1.5\): \(f'=13.5-6=7.5\); \(f''=27-4=23\). Step: \(x_1=1.5-7.5/23\approx\boxed{1.174}\), toward the minimiser at \(1\).

**14.01** \(\nabla f=\boxed{(2x-2,\ 2y)}\).

**14.02** \(m=\boxed{2}\), \(M=\boxed{20}\); \(\kappa=10\).

**14.03** \(x_{k+1}=x_k-\alpha\nabla f(x_k)\).

**14.04** \(\boxed{\alpha<2/M}\).

**14.05** Choosing the step length \(\alpha_k\) along a search direction \(p_k\) by (approximately) minimising \(f\) on that line, subject to sufficient-decrease tests.

**14.06** \(x_{k+1}=x_k-H_k^{-1}\nabla f(x_k)\), \(H_k=\nabla^2f(x_k)\).

**14.07** \(f(x)=x^4-2x^2\): a well with local minima at \(\pm1\) (unimodal in each well) but two global minima and nonconvex between them. (Any double-well works.)

**14.08** The gradient is dominated by the steep (short-axis) direction, so steps overshoot across the valley while barely advancing along it; each crossing flips the dominant component.

**14.09** Plain decrease can accept vanishingly small steps with negligible progress; Armijo demands decrease proportional to the predicted linear decrease, giving a quantifiable progress guarantee per step.

**14.10** From \(x_0=2\) descent finds the well at \(x=1\): \(f(1)=0\) — that value happens to be global here, but the *reasoning* is invalid: from \(x_0=-2\) the same algorithm finds \(x=-1\) with the same value by symmetry, while for a tilted double well the found minimum need not be global. Local methods certify local minima only (unless convexity is proved).

**14.11** \(\alpha=0.11>2/M=0.1\): the \(y\)-factor is \(1-0.11\cdot20=-1.2\), magnitude \(>1\): divergence is the theory working, not a bug.

**14.12** True: \(\|Ax-b\|^2\) has Hessian \(2A^TA\succeq0\) (Chapter 12), so the fit problem is convex.

**14.13** Zigzag/crawl: tiny permissible steps along the valley floor, alternating overshoot across it. Remedies: Newton/quasi-Newton curvature, or at least preconditioning/rescaling.

**14.14** Steps too large diverge across sharp directions; steps small enough for sharp directions crawl along flat ones. (Plus stochastic noise effects, beyond curvature.)

**14.15** Step 1: \((1-0.09\cdot2,\ 1-0.09\cdot20)=(0.82,\ -0.8)\). Step 2: \(x=0.82(1-0.18)=0.6724\); \(y=-0.8(1-1.8)=0.64\). Iterates \(\boxed{(0.82,-0.8)}\), \(\boxed{(0.6724,0.64)}\): alternating sign in \(y\).

**14.16** 1-D: \(f'(x)=Hx+c\), \(f''(x)=H\). Newton: \(x_{new}=x-f'(x)/f''(x)=x-(Hx+c)/H=-c/H\), the minimiser (\(f'=0\)), in one step from any \(x\). ∎

**14.17** \(\boxed{B_{k+1}s_k=y_k}\) with \(s_k=x_{k+1}-x_k\), \(y_k=\nabla f(x_{k+1})-\nabla f(x_k)\): the updated Hessian approximation must reproduce the observed gradient change along the step.

**14.18** The Newton direction \(-H^{-1}\nabla f\) need not be a descent direction if \(H\) is indefinite (it can point toward a saddle/maximum), and \(H^{-1}\nabla f\) mis-scales flat directions. Modified Newton alters \(H\) to positive-definiteness.

**14.19** \(\alpha^\ast=2/22=1/11\approx\boxed{0.0909}\); worst factor \(\max(|1-\alpha m|,|1-\alpha M|)=|1-2/11|=|1-20/11|=9/11\approx\boxed{0.82}\).

**14.20** \(O(1/k)\) is sublinear: the constant-step linear rate needs strong convexity (\(m>0\)) in addition to smoothness; with only convexity the guarantee degrades to \(1/k\) (better steps/acceleration improve this — named, not developed).


---

## Chapter 15



**15.R1** \(\mathcal{L}=f+\lambda h\) (sign convention varies; zero of \(\nabla\mathcal{L}\) is what matters).

**15.R2** By symmetry \(x=y=2\); value \(\boxed{8}\).

**15.R3** A point satisfying all constraints.

**15.G1** \(2x+\lambda=0,\ 2y+\lambda=0,\ x+y=4\Rightarrow x=y=\boxed{2}\).

**15.G2** \(x=3/4=\boxed{0.75}\).

**15.01** \(\boxed{\mathcal{L}=f+\lambda h}\).

**15.02** Feasibility; stationarity; dual feasibility (\(\mu_i\ge0\)); complementary slackness (\(\mu_ig_i=0\)).

**15.03** \(x=24/25=\boxed{0.96}\).

**15.04** \((2,2)\): \(2+2=4\le4\) ✓, \(2+4=6>5\) ✗ — infeasible. \((5,0)\): \(5>4\) ✗ — infeasible.

**15.05** A constraint holding with equality at the point (\(g_i(x)=0\) or \(h(x)=0\)).

**15.06** A linear objective over a polytope attains its optimum at a vertex (if bounded) — stated without proof.

**15.07** Stationarity is a first-order (tangential) condition; without convexity, higher-order behaviour along the feasible surface can make the point a maximum or saddle, as with \(f'=0\) unconstrained.

**15.08** Each inequality is either active (\(g_i=0\), multiplier may be positive) or inactive (\(g_i<0\), multiplier forced to \(0\)): inactive constraints exert no force at the optimum.

**15.09** The penalty Hessian adds \(\rho\)-scaled curvature normal to the boundary while tangential curvature stays \(O(1)\): condition number \(\sim\rho\), and Chapter 14's step limits / Chapter 10's digit loss follow.

**15.10** KKT without convexity is necessary, not sufficient. The point is a candidate; global optimality needs convexity (labelled sufficiency) or a global argument (e.g. enumeration/bounds).

**15.11** \(\rho=10^{10}\) makes the penalised problem condition \(\sim10^{10}\): the inner solver loses \(\sim10\) digits and stalls/garbages. Penalty conditioning is the failure, and raising \(\rho\) worsens it.

**15.12** Maximise \(xy\) with \(x+y=100\) active (utility increasing in both): by symmetry/Lagrange \(y=x=50\), value \(\boxed{2500}\); the multiplier \(\lambda\approx y=50\) confirms the constraint bites (sign conventions for maximisation vary; the active constraint and symmetric split are the content).

**15.13** \(\mathcal{L}=x^2+y^2+\lambda(x+2y-3)\): stationarity gives \(2x+\lambda=0\) and \(2y+2\lambda=0\), so \(x=-\lambda/2\) and \(y=-\lambda\). The constraint \(x+2y=3\) becomes \(-\lambda/2-2\lambda=3\), i.e. \(-5\lambda/2=3\), so \(\lambda=-6/5\), \(x=3/5\), \(y=6/5\). Check: \(3/5+12/5=15/5=3\) ✓. Optimum \(\boxed{(0.6,1.2)}\), value \(0.36+1.44=1.8\).

**15.14** Vertices: \((0,4)\to12\); \((3,1)\to9\); \((3,0)\) infeasible (\(3<4\)); \((0,4)\) and intersection of \(x+y=4\) with \(x=3\): \((3,1)\) cost \(6+3=9\). Minimum \(\boxed{9}\) at \((3,1)\).

**15.15** Feasibility: \(0.5+0.5=1\le1\) ✓. Stationarity: \((-3,-3)+\mu(1,1)=0\Rightarrow\mu=3\). Dual: \(\mu=3\ge0\) ✓. Slackness: \(\mu g=3\cdot0=0\) ✓.

**15.16** \(1-x_\rho=1/(1+\rho)\to0\); infeasibility shrinks like \(1/\rho\) while conditioning grows like \(\rho\) (§15.3).

**15.17** At \((4,0)\): \(x+2y=4<5\), inactive. By LP duality/complementary slackness its dual variable (shadow price) is \(\boxed{0}\): relaxing it would not improve the optimum.

**15.18** Projection clamps each coordinate to \([0,1]\): \(P(z)=(\min(\max(z_1,0),1),\min(\max(z_2,0),1))\). A projected-gradient step is \(x_{k+1}=P(x_k-\alpha\nabla f(x_k))\): step, then clamp back to feasibility.

**15.19** Feasibility is \(h=0\); dual feasibility and slackness are vacuous (no inequalities); stationarity is exactly Lagrange's condition. KKT ⊃ Lagrange.

**15.20** \(\mathcal{L}=xy-\mu(x+y-10)\) for maximisation written as minimisation of \(-xy\): stationarity \(y=\mu\), \(x=\mu\) (with sign convention \(\mu\ge0\) for the equivalent minimisation); active constraint \(x+y=10\Rightarrow x=y=5\), \(\mu=5\ge0\) ✓; value \(\boxed{25}\).


---

## Chapter 16



**16.R1** Verification: solving the equations right. Validation: solving the right equations (model matches reality).

**16.R2** Relative error \(\le\kappa\times10^{-12}=\boxed{10^{-3}}\): three digits, not twelve.

**16.R3** e.g. \(\int_0^1e^xdx=e-1\), or \(\int_0^2x^2dx=8/3\).

**16.G1** \(\boxed{10^{-3}}\) by the same rule (error \(\le\kappa\cdot\)relative residual).

**16.G2** Composite Simpson/Gauss with refinement study: verify observed order \(4\) (or Gauss exactness order) against a known-answer integral (\(e^x\)) at the same tolerance, then report error estimate from the last refinement difference.

**16.01** Verification confirms the code correctly solves the mathematical problem as posed.

**16.02** Validation confirms the mathematical problem adequately represents the real system.

**16.03** \(\le10^{7}\cdot10^{-13}=\boxed{10^{-6}}\).

**16.04** To make tolerances, pivoting, and residuals comparable across components; unscaled problems hide componentwise errors behind large-magnitude rows.

**16.05** Any two of: known-answer tests; manufactured solutions; convergence-order studies; invariant/residual checks.

**16.06** The standard error (error bar), sample size/distribution, and seed — the estimate alone overclaims precision.

**16.07** Verification says nothing about the model: a perfectly verified solver of the wrong equations yields precise, wrong predictions (validation failure).

**16.08** Observed order below theory means either the code is wrong or the smoothness/hypothesis assumptions fail where the method is applied; both must be resolved before trusting digits.

**16.09** Algorithmic: backward stability of pivoted elimination (Chapter 10). Physical: a chaotic/unstable ODE amplifies data perturbations regardless of algorithm (Chapter 1 conditioning).

**16.10** With \(\kappa=10^{12}\), double precision certifies at most about \(\boxed{4}\) significant digits. Report \(4\) digits with an error statement, not \(16\) printed digits.

**16.11** Suspects: (1) code bug (e.g. wrong weights/indexing); (2) boundary/singularity assumption broken; (3) error measured against a wrong exact value; (4) roundoff floor reached (refining into noise). Check in that order — bug first is cheapest to exclude via known-answer tests.

**16.12** Pick \(u^\ast(x)=e^x\) on \([0,1]\): exact integral \(e-1\). Run trapezoid at \(n=10,20,40\); require errors \(\to0\) with ratio \(\approx4\) per doubling (order \(2\)). Any other pattern fails the test.

**16.13** Order \(2\): error at finest grid \(\approx\) change from previous refinement \(\times\frac{1}{2^2-1}=\frac{5\%}{3}\approx\boxed{1.7\%}\) (Richardson estimate).

**16.14** CG (SPD, sparse): \(O(\text{nnz})\) per step, no dense \(O(n^3)\); monitor residuals; precondition if \(\kappa\) is large. Gauss–Seidel also converges for SPD but typically slower.

**16.15** Safeguarded Newton/secant inside the bracket, or bisection fallback: watch discontinuous derivatives (here smooth, so Newton from \(0.5\) is safe; bracket certifies throughout).

**16.16** Chapter 1 (rounding/summation order) plus conditioning: if \(\kappa\) is large enough that \(10^{-16}\) perturbations move the fourth digit, cross-machine differences at that level are expected — report at most three reliable digits with an uncertainty statement.

**16.17** Problem \(+\), integrand/data; method (sampling distribution, \(N\)); seed and RNG; estimator formula; standard error; verification evidence (known-answer test at same \(N\) scaling). Any six-item record covering these is acceptable.

**16.18** Multiply row 2 by \(10^{6}\): \(\operatorname{diag}(10^{6},1)\); \(\kappa_\infty=10^{6}\) still (scaling *rows* of a diagonal system does not change \(\kappa\) — it changes residual comparability; to reduce \(\kappa\) rescale *variables*, e.g. \(y=10^{6}x_2\)). Honest statement: row scaling fixes the stopping test, variable scaling fixes \(\kappa\).

**16.19** (i) Conditioning makes the requested accuracy unattainable from the data (report the attainable digits instead, or refuse the precision claim). (ii) Extrapolation beyond validated range with no physical bound (Chapter 6). Reporting a number in either case misleads.

**16.20** Known-answer tests can pass on smooth/low-order cases while a sub-test's wrong order proves a term is discretised incorrectly (verification failure) or applied outside its assumptions. Production accuracy claims rest on the promised order; without it, error estimates (Richardson, tolerance allocation) are unfounded. Fix the bug or the assumption first — scaling (16.2) and hypothesis checks (16.1) distinguish the two.
