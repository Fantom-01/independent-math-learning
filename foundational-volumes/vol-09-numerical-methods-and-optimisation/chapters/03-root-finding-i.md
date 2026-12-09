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

<!-- SOLUTIONS -->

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
