# 6. Indices, Roots, and Exact Values

**Starting point:** Powers and square roots from Volume 1; algebraic notation and signed arithmetic.

**Destination:** Use index laws with their conditions, simplify square-root expressions, and distinguish exact forms from decimal approximations.

## Readiness check

- **6.R1:** Calculate \(2^4\) and \(2^3\).
- **6.R2:** Evaluate \(\sqrt{49}\).
- **6.R3:** Evaluate \((-3)^2\) and \(-3^2\).

Review powers, principal square roots, and grouping in Volume 1 if needed.

## 6.1 Indices count repeated factors

An **index** is another name for an exponent. For positive integers \(m,n\):

\[
x^m x^n=x^{m+n}.
\]

For example, \(x^3x^2\) contains five factors of \(x\).

Raising a power to a positive integer power repeats the entire group:

\[
(x^m)^n=x^{mn}.
\]

Thus \((x^2)^3=(xx)(xx)(xx)=x^6\). It is not \(x^5\).

For a product, \((xy)^n=x^ny^n\). All factors are repeated. There is no corresponding rule \((x+y)^n=x^n+y^n\) in general.

### Worked example: \((3x^2)^3\)

Cube the coefficient as well as the variable part:

\[
(3x^2)^3=3^3x^6=27x^6.
\]

## 6.2 Division, zero, and negative indices

When \(x\ne0\), cancelling repeated factors gives:

\[
\frac{x^m}{x^n}=x^{m-n}.
\]

The nonzero condition matters because the original denominator must exist.

For nonzero \(x\), consistency gives:

\[
x^0=1,\qquad x^{-n}=\frac1{x^n}.
\]

A negative index gives a reciprocal, not the negative of a power. Thus \(2^{-3}=1/8\), while \(-2^3=-8\).

### Worked example: simplify \(\frac{6x^5}{3x^2}\)

The original requires \(x\ne0\). Divide coefficients and subtract exponents:

\[
\frac{6x^5}{3x^2}=2x^3,\qquad x\ne0.
\]

The simplified expression alone could be evaluated at zero, but it would not give a value to the original fraction there. Keep the restriction.

### Guided practice

- **6.G1:** Simplify \((2a^3)^2/a^2\), stating the original restriction.

## 6.3 Square roots and positive lengths

For \(a\ge0\), \(\sqrt a\) is the nonnegative number whose square is \(a\).

For nonnegative \(a,b\):

\[
\sqrt{ab}=\sqrt a\,\sqrt b.
\]

For \(a\ge0,\ b>0\), \(\sqrt{a/b}=\sqrt a/\sqrt b\).

These real-number conditions prevent misleading calculations with roots of negative numbers.

### Worked example: simplify \(\sqrt{72}\)

Find a perfect-square factor:

\[
\sqrt{72}=\sqrt{36\times2}=6\sqrt2.
\]

The exact answer is \(6\sqrt2\). A calculator gives approximately 8.485, but that rounded number is not an identical replacement.

An irrational square root left in exact form is often called a **surd**. A number is **rational** if it can be written as an integer divided by a nonzero integer; otherwise it is irrational. Numbers such as \(\sqrt2\) are irrational, although proving that fact is beyond what we need here.

:::figure root-squares
A square of area 72 has side √72. Factoring the area as 36 × 2 explains the exact scale factor 6 in 6√2.
:::

## 6.4 Combining root terms

Root terms can be like terms:

\[
3\sqrt2+5\sqrt2=8\sqrt2.
\]

But \(3\sqrt2+5\sqrt3\) cannot be combined by adding coefficients. Their root parts differ.

### Worked example: \(\sqrt{50}+\sqrt8\)

Simplify each first:

\[
\sqrt{50}=5\sqrt2,\qquad\sqrt8=2\sqrt2,
\]

so the sum is \(7\sqrt2\).

Do not write \(\sqrt{50}+\sqrt8=\sqrt{58}\). Root notation does not distribute over addition. The easy test \(\sqrt9+\sqrt{16}=7\), whereas \(\sqrt{25}=5\), disproves that proposed rule.

### Guided practice

- **6.G2:** Simplify \(\sqrt{75}-\sqrt{12}\) exactly.

## 6.5 The square root of a square

It is tempting to say \(\sqrt{x^2}=x\). That fails at \(x=-4\):

\[
\sqrt{(-4)^2}=\sqrt{16}=4,\quad\text{not }-4.
\]

The correct identity for real \(x\) is:

\[
\sqrt{x^2}=\lvert x\rvert.
\]

Absolute value selects the nonnegative distance from zero. If a problem states \(x\ge0\), the simpler answer \(x\) is then valid.

Similarly, \(\sqrt{9x^2}=3\lvert x\rvert\). A diagram of a positive length alone would not justify silently assuming all algebraic variables are positive.

## 6.6 Fractional indices: a controlled introduction

For \(x\ge0\), define \(x^{1/2}=\sqrt x\). For nonnegative \(x\):

\[
x^{3/2}=(\sqrt x)^3.
\]

Thus \(16^{3/2}=4^3=64\).

A cube root is a number whose cube gives the original. Since \(2^3=8\), \(\sqrt[3]8=2\); since \((-2)^3=-8\), \(\sqrt[3]{-8}=-2\).

For positive \(x\), a rational exponent \(m/n\), with integer \(m\) and positive integer \(n\), means take the \(n\)th root and then the \(m\)th power. Negative \(m\) adds the reciprocal. Positive bases keep these laws unambiguous in this chapter.

Do not extend every rule for positive bases carelessly to negative bases and arbitrary fractional exponents. For example, the real square root of \(-4\) does not exist. We will state positive-base assumptions when using general fractional powers.

### Worked example: \(27^{2/3}\)

The cube root of 27 is 3; squaring it gives 9:

\[
27^{2/3}=3^2=9.
\]

## 6.7 Dividing by a root without rounding

An exact answer may contain a root in its denominator. Multiplying numerator and denominator by the same nonzero root can give an equivalent form with a rational denominator, called **rationalising the denominator**.

### Worked example: \(\frac3{\sqrt2}\)

Since \(\sqrt2\ne0\), multiplying by \(\sqrt2/\sqrt2=1\) preserves the value:

\[
\frac3{\sqrt2}
=\frac{3\sqrt2}{\sqrt2\,\sqrt2}
=\frac{3\sqrt2}{2}.
\]

Both the first and final forms are exact. Rationalising is a useful rewriting convention, not a claim that the original form is invalid. A denominator containing a sum needs a different factor; do not cancel a root across an addition sign.

## Chapter summary

Index laws describe repeated products and quotients, with nonzero restrictions for division and reciprocals. Extract perfect-square factors from roots, combine matching root parts, and remember \(\sqrt{x^2}=\lvert x\rvert\), not automatically \(x\).

## Independent exercises

### A. Fluency

- **6.01:** Simplify \(x^4x^3\).
- **6.02:** Simplify \((2a^2)^3\).
- **6.03:** Simplify \(12y^5/(3y^2)\), giving its restriction.
- **6.04:** Write \(x^{-3}\) without a negative index, giving its restriction.
- **6.05:** Simplify \(\sqrt{48}\).
- **6.06:** (a) Simplify \(\sqrt{18}+\sqrt8\). (b) Rationalise the denominator of \(2/\sqrt5\).

### B. Understanding

- **6.07:** Why does multiplying same-base powers add indices, whereas raising a power to a power multiplies indices?
- **6.08:** Explain why the restriction \(x\ne0\) remains when \(x^2/x\) simplifies to \(x\).
- **6.09:** Explain why \(\sqrt{x^2}\) may differ from \(x\).

### C. Error analysis

- **6.10:** A learner writes \((3x)^2=3x^2\). Correct it.
- **6.11:** A learner writes \(\sqrt9+\sqrt{16}=\sqrt{25}=5\). Correct the computation and the proposed rule.

### D. Applications

- **6.12:** A square has area \(50\text{ cm}^2\). Give its side length exactly.
- **6.13:** A positive length is multiplied by 3. By what factor is the square of that length multiplied?
- **6.14:** A population doubles each round from 5 units. Give an expression for its count after \(n\) rounds and find the count after 4 rounds, assuming \(n\) is a nonnegative integer.

### E. Transfer and review

- **6.15:** Evaluate \(25^{3/2}\).
- **6.16:** Evaluate \(32^{2/5}\).
- **6.17:** Simplify \(2\sqrt{27}-\sqrt{12}\).
- **6.18:** Simplify \(\sqrt{16x^2}\) for real \(x\).
- **6.19:** Simplify \((a^3b^2)^2/(ab)\), stating all original restrictions.

### F. Optional challenge

- **6.20:** Is \((x+y)^2=x^2+y^2\) an identity? Give a counterexample and find an expression for the difference between its two sides by expanding the product \((x+y)(x+y)\) using distribution.

<!-- SOLUTIONS -->

**6.R1** \(2^4=\boxed{16}\), \(2^3=\boxed8\).

**6.R2** \(\boxed7\), the nonnegative number whose square is 49.

**6.R3** \((-3)^2=\boxed9\); \(-3^2=-(3^2)=\boxed{-9}\).

**6.G1** The denominator requires \(a\ne0\). The numerator is \(4a^6\), so the quotient is \(\boxed{4a^4}\), retaining \(\boxed{a\ne0}\).

**6.G2** \(\sqrt{75}=5\sqrt3\) and \(\sqrt{12}=2\sqrt3\). Difference: \(\boxed{3\sqrt3}\).

**6.01** Add indices: \(\boxed{x^7}\).

**6.02** Cube both factors: \(2^3a^6=\boxed{8a^6}\).

**6.03** \(\boxed{4y^3}\), with \(\boxed{y\ne0}\) from the original denominator.

**6.04** \(\boxed{1/x^3}\), requiring \(\boxed{x\ne0}\).

**6.05** \(\sqrt{48}=\sqrt{16\times3}=\boxed{4\sqrt3}\).

**6.06** (a) \(3\sqrt2+2\sqrt2=\boxed{5\sqrt2}\). (b) Multiply by \(\sqrt5/\sqrt5\): \(\boxed{2\sqrt5/5}\).

**6.07** A product concatenates the repeated factors, giving \(m+n\) factors. A power of a power repeats a group of \(m\) factors \(n\) times, giving \(mn\).

**6.08** The original expression is undefined at zero. Simplification gives an equivalent expression on the original domain; it does not create a value for the original at an excluded input.

**6.09** The square-root symbol must return a nonnegative value. At \(x=-3\), it gives 3 rather than \(-3\). The general result is \(\lvert x\rvert\).

**6.10** \((3x)^2=(3x)(3x)=\boxed{9x^2}\). The coefficient is squared too.

**6.11** \(\sqrt9+\sqrt{16}=3+4=\boxed7\). Roots do not generally distribute across addition.

**6.12** Side \(=\sqrt{50}=\boxed{5\sqrt2\text{ cm}}\). Squaring recovers \(50\text{ cm}^2\).

**6.13** \((3l)^2=9l^2\), so the factor is \(\boxed9\).

**6.14** Count \(=\boxed{5\cdot2^n}\). At \(n=4\), it is \(5\times16=\boxed{80}\).

**6.15** \(25^{3/2}=(\sqrt{25})^3=5^3=\boxed{125}\).

**6.16** The fifth root of 32 is 2. Squaring gives \(\boxed4\).

**6.17** \(2(3\sqrt3)-2\sqrt3=\boxed{4\sqrt3}\).

**6.18** \(\boxed{4\lvert x\rvert}\). If \(x\ge0\) were additionally given, this would be \(4x\).

**6.19** Original denominator \(ab\ne0\), so **\(a\ne0\) and \(b\ne0\)**. The numerator is \(a^6b^4\); divide to obtain \(\boxed{a^5b^3}\), retaining both restrictions.

**6.20** Not an identity: at \(x=y=1\), the sides are 4 and 2. Distribution gives

\[
(x+y)(x+y)=x^2+xy+yx+y^2=x^2+2xy+y^2.
\]

The left side of the proposed equality minus its right side is therefore \(\boxed{2xy}\). It vanishes for some pairs, but not for all.
