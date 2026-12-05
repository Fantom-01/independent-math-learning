# 10. Quadratic Equations

**Starting point:** Linear equations, square roots, and factorisation (Chapters 3, 6, and 7).

**Destination:** Solve quadratics by factorisation, square roots, completing the square, or the quadratic formula; count real roots and interpret contextual restrictions.

## Readiness check

- **10.R1:** Factorise \(x^2-5x+6\).
- **10.R2:** Simplify \(\sqrt{20}\).
- **10.R3:** Expand \((x+3)^2\).

Review Chapters 6–7 before continuing if needed.

## 10.1 A squared unknown changes the problem

A **quadratic equation** can be written:

\[
ax^2+bx+c=0,\qquad a\ne0,
\]

where \(a,b,c\) are fixed real numbers. The condition \(a\ne0\) ensures the squared term is really present.

A solution is often called a **root**. A quadratic can have two distinct real roots, one repeated real root, or no real roots.

Before choosing a method, collect all terms on one side. \(x^2+3=4x\) becomes \(x^2-4x+3=0\). Factorisation for solving depends on having a product equal to **zero**, not an arbitrary number.

:::figure quadratic-roots
A quadratic can meet the horizontal zero level twice, touch it once, or never meet it. The algebra determines which real roots exist.
:::

## 10.2 Factorisation and the zero-product property

For real numbers, if \(AB=0\), at least one of \(A\) and \(B\) is zero. If \(A\ne0\), divide by \(A\) to get \(B=0\); otherwise \(A\) itself is zero.

### Worked example: \(x^2-5x+6=0\)

Factor:

\[
(x-2)(x-3)=0.
\]

Thus \(x-2=0\) **or** \(x-3=0\), giving \(x=2\) or \(x=3\). Check both in the original.

The roots are alternatives, not a claim that one value of \(x\) simultaneously equals both 2 and 3.

### Worked example: \(x^2=5x\)

Bring terms together and factor:

\[
x^2-5x=x(x-5)=0.
\]

The roots are 0 and 5. Dividing the original equation by \(x\) without considering zero would lose the root \(x=0\).

### Guided practice

- **10.G1:** Solve \(x^2+x-12=0\) by factorisation, then check both roots.

## 10.3 Square-root solutions and the meaning of ±

For \(x^2=9\), both \(3^2=9\) and \((-3)^2=9\), so \(x=3\) or \(-3\). Write \(x=\pm3\), where **±** means take either the plus or minus choice.

This does not change the definition \(\sqrt9=3\). The square-root symbol names one nonnegative value; solving an equation asks for every possible input.

### Worked example: \((x-2)^2=7\)

\[
x-2=\pm\sqrt7,\qquad x=2\pm\sqrt7.
\]

There are two real roots. For \((x-2)^2=0\), there is only \(x=2\). For \((x-2)^2=-7\), there are no real roots.

## 10.4 Completing the square

Not every quadratic has convenient integer factors. We can rewrite its variable terms as a square plus or minus a constant.

### Worked example: \(x^2+6x+2=0\)

Half the coefficient of \(x\) is 3, and \((x+3)^2=x^2+6x+9\). Add 9 to complete the square, then subtract 9 to preserve value:

\[
x^2+6x+2=(x+3)^2-9+2=(x+3)^2-7.
\]

Therefore:

\[
(x+3)^2=7,\qquad x=-3\pm\sqrt7.
\]

The method comes from the middle term \(2hx\) in \((x+h)^2\): to match \(6x\), use \(h=3\).

:::figure completing-square
For positive x, two strips of area 3x fit beside an x-by-x square. Adding the missing 3-by-3 corner completes a square of side x + 3. The algebraic identity itself is valid for all real x.
:::

### Worked example: a fractional half-coefficient

\[
x^2+3x=\left(x+\frac32\right)^2-\frac94.
\]

The square adds \(9/4\); subtracting the same amount keeps the expression equivalent. Fractions are normal here, not a sign that the method failed.

### Guided practice

- **10.G2:** Solve \(x^2-4x-1=0\) by completing the square. Give exact roots.

## 10.5 Deriving and using the quadratic formula

Start with \(ax^2+bx+c=0\), \(a\ne0\). Divide by \(a\) and move the constant:

\[
x^2+\frac ba x=-\frac ca.
\]

Half the coefficient of \(x\) is \(b/(2a)\). Add its square to both sides:

\[
\left(x+\frac b{2a}\right)^2=\frac{b^2-4ac}{4a^2}.
\]

Taking the two square-root branches and rearranging gives the familiar root set:

\[
\boxed{x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}}.
\]

In the intermediate square root, \(\sqrt{4a^2}=2\lvert a\rvert\). Replacing the absolute value by \(a\) in the final two-branch formula does not change the root set: if \(a<0\), it simply exchanges which branch is called plus and which minus.

The formula produces real roots only when the quantity inside the square root is nonnegative.

### Worked example: \(2x^2+3x-2=0\)

Identify \(a=2,\ b=3,\ c=-2\), keeping the negative sign in \(c\):

\[
x=\frac{-3\pm\sqrt{3^2-4(2)(-2)}}4
=\frac{-3\pm5}{4}.
\]

Roots: \(x=1/2\) or \(x=-2\). Check the original, or factor as \((2x-1)(x+2)=0\).

## 10.6 The discriminant

The number \(D=b^2-4ac\) is the **discriminant**:

| Value of \(D\) | Real-root behaviour |
|---|---|
| \(D>0\) | Two distinct real roots |
| \(D=0\) | One repeated real root |
| \(D<0\) | No real roots |

For \(x^2+4x+4=0\), \(D=0\) and \(x=-2\) is repeated. For \(x^2+1=0\), \(D=-4\), so there are no **real** roots. A later extension to complex numbers changes the number system, not this real-number conclusion.

## 10.7 Interpret the roots in a model

### Worked example: rectangle dimensions

A rectangle's width is \(x\) metres, its length \(x+3\) metres, and area \(40\text{ m}^2\). Require \(x>0\).

\[
x(x+3)=40,\qquad x^2+3x-40=0.
\]

Factor: \((x+8)(x-5)=0\), giving algebraic candidates \(-8\) and 5. Only 5 satisfies the length domain. The rectangle is **5 m by 8 m**.

Both candidates solve the algebraic equation, but only one solves the physical problem. Distinguish an algebraic root from an admissible model answer.

## Chapter summary

Put a quadratic into zero form. Use factors when convenient, keep both square-root branches, and use completing the square or the formula when needed. The discriminant counts real roots. Check original equations and contextual domains.

## Independent exercises

### A. Fluency

- **10.01:** Solve \(x^2-7x+12=0\).
- **10.02:** Solve \(x^2-9=0\).
- **10.03:** Solve \(x^2+5x=0\).
- **10.04:** Solve \((x-1)^2=5\).
- **10.05:** Solve \(x^2+4x-1=0\) by completing the square.
- **10.06:** Solve \(2x^2-x-3=0\).

### B. Understanding

- **10.07:** Why does dividing \(x^2=4x\) by \(x\) risk losing a solution?
- **10.08:** Explain the difference between \(\sqrt{16}\) and solving \(x^2=16\).
- **10.09:** What does a negative discriminant establish when the domain is real numbers?

### C. Error analysis

- **10.10:** A learner solves \((x-2)(x+3)=6\) by setting the factors equal to zero. Correct the starting step and solve.
- **10.11:** A learner substitutes \(c=5\) into the formula for \(x^2+2x-5=0\). Correct the coefficients and solve exactly.

### D. Applications

- **10.12:** A rectangle has width \(x\), length \(x+2\), and area \(24\text{ m}^2\). Find its positive dimensions.
- **10.13:** Two consecutive positive integers have product 56. Find them using an equation.
- **10.14:** A square's side is \(x\) metres. Increasing it by 2 metres increases area by \(28\text{ m}^2\). Find the original side using algebra.

### E. Transfer and review

- **10.15:** State the real-root count for \(3x^2+2x+1=0\), using the discriminant.
- **10.16:** Solve \(x^2-6x+9=0\).
- **10.17:** Solve \(3x^2=12\).
- **10.18:** Solve \(x^2=2x+8\).
- **10.19:** Solve \(x^2+x-1=0\) exactly.

### F. Optional challenge

- **10.20:** Solve \((x+1)^2=3(x+1)\) without expanding everything first. Explain which factor would be lost by an unsafe division.

<!-- SOLUTIONS -->

**10.R1** Product 6, sum \(-5\): \(\boxed{(x-2)(x-3)}\).

**10.R2** \(\sqrt{20}=\sqrt{4\times5}=\boxed{2\sqrt5}\).

**10.R3** \(\boxed{x^2+6x+9}\).

**10.G1** \((x+4)(x-3)=0\), so \(\boxed{x=-4\text{ or }3}\). Checks: \(16-4-12=0\) and \(9+3-12=0\).

**10.G2** \(x^2-4x-1=(x-2)^2-5\). Thus \((x-2)^2=5\), giving \(\boxed{x=2\pm\sqrt5}\).

**10.01** \((x-3)(x-4)=0\), giving \(\boxed{x=3\text{ or }4}\).

**10.02** \((x-3)(x+3)=0\), so \(\boxed{x=\pm3}\).

**10.03** \(x(x+5)=0\), so \(\boxed{x=0\text{ or }-5}\).

**10.04** \(x-1=\pm\sqrt5\), hence \(\boxed{x=1\pm\sqrt5}\).

**10.05** \((x+2)^2-5=0\), hence \(\boxed{x=-2\pm\sqrt5}\).

**10.06** \((2x-3)(x+1)=0\), giving \(\boxed{x=3/2\text{ or }-1}\).

**10.07** Zero solves the original but division by zero is not allowed. Factoring \(x(x-4)=0\) retains both roots, 0 and 4.

**10.08** \(\sqrt{16}\) is the single nonnegative value **4**. The equation asks for every input whose square is 16, so its roots are **4 and \(-4\)**.

**10.09** **No real roots.** It does not claim that no solutions exist in every possible extended number system.

**10.10** The zero-product rule requires zero on the right. Expand and subtract 6:

\[
x^2+x-6=6,\quad x^2+x-12=0=(x+4)(x-3).
\]

Therefore \(\boxed{x=-4\text{ or }3}\). Substituting gives product 6 in each case.

**10.11** \(a=1,\ b=2,\ c=-5\). Then

\[
x=\frac{-2\pm\sqrt{4+20}}2=\boxed{-1\pm\sqrt6}.
\]

**10.12** \(x(x+2)=24\) gives \((x+6)(x-4)=0\). Reject \(-6\) for a width; dimensions are **4 m by 6 m**.

**10.13** Let the smaller positive integer be \(n\). \(n(n+1)=56\), giving \((n+8)(n-7)=0\). The positive choice is \(n=7\), so **7 and 8**.

**10.14** \((x+2)^2-x^2=28\) gives \(4x+4=28\), so \(\boxed{x=6\text{ m}}\). Although squares appear, their cancellation leaves a linear equation.

**10.15** \(D=2^2-4(3)(1)=-8<0\): **no real roots**.

**10.16** \((x-3)^2=0\): \(\boxed{x=3}\), one repeated real root.

**10.17** Divide by 3: \(x^2=4\), so \(\boxed{x=\pm2}\).

**10.18** \(x^2-2x-8=(x-4)(x+2)=0\), so \(\boxed{x=4\text{ or }-2}\).

**10.19** Formula with \(a=1,\ b=1,\ c=-1\):

\[
\boxed{x=\frac{-1\pm\sqrt5}{2}}.
\]

**10.20** Move all terms together and factor:

\[
(x+1)[(x+1)-3]=(x+1)(x-2)=0.
\]

Thus \(\boxed{x=-1\text{ or }2}\). Dividing by \(x+1\) would discard the valid root \(-1\).
