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

<!-- SOLUTIONS -->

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
