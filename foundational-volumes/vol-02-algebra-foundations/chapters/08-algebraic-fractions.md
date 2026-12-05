# 8. Algebraic Fractions and Their Restrictions

**Starting point:** Factorisation, fraction arithmetic, and linear equations (Chapters 3 and 7).

**Destination:** Simplify and combine rational expressions, retain excluded values, and solve simple equations with variable denominators.

## Readiness check

- **8.R1:** Simplify \(12/18\).
- **8.R2:** Factorise \(x^2-9\).
- **8.R3:** Solve \(3x-2=7\).

Review Volume 1's fractions or Chapters 3 and 7 if needed.

## 8.1 The denominator still cannot be zero

An **algebraic fraction**, or rational expression when its numerator and denominator are polynomials, follows the same arithmetic rules as ordinary fractions.

\[
\frac{3x+1}{x-2}
\]

is defined for real \(x\ne2\). The numerator may be zero; the denominator may not.

Write exclusions **before** simplifying. Factorising a denominator makes its zeros visible. For \(1/[x(x-3)]\), the exclusions are \(x\ne0\) and \(x\ne3\).

:::figure excluded-values
Excluded values are holes in the original domain. A simpler formula does not fill them in for the original expression.
:::

## 8.2 Cancel common factors, not terms

### Worked example: \(\frac{6x}{9x}\)

The original requires \(x\ne0\). Factor numerator and denominator:

\[
\frac{6x}{9x}=\frac{3x\cdot2}{3x\cdot3}=\frac23,\qquad x\ne0.
\]

We divided numerator and denominator by the same nonzero **factor** \(3x\).

### Worked example: \(\frac{x^2-9}{x-3}\)

Original restriction: \(x\ne3\). Factor:

\[
\frac{(x-3)(x+3)}{x-3}=x+3,\qquad x\ne3.
\]

At \(x=3\), the original is \(0/0\), undefined. The fact that the simpler expression gives 6 there does not assign a value to the original.

By contrast:

\[
\frac{x+3}{x}\ne1+3\quad\text{in general}.
\]

The \(x\) in the numerator is a term of a sum, not a factor of the complete numerator. You may split correctly as \(1+3/x\), for \(x\ne0\).

### Guided practice

- **8.G1:** Simplify \((x^2-4)/(x+2)\), stating the original exclusion.

## 8.3 Multiplication and division

For multiplication, factor, cancel common nonzero factors, and multiply what remains.

### Worked example: \(\frac{x^2-1}{x}\cdot\frac{x}{x+1}\)

The original restrictions are \(x\ne0,-1\). Factor \(x^2-1=(x-1)(x+1)\), then cancel:

\[
\frac{(x-1)(x+1)}x\cdot\frac{x}{x+1}=x-1,\qquad x\ne0,-1.
\]

Division adds a condition: **the divisor itself must not be zero**, as well as having valid denominators.

### Worked example: \(\frac{x}{x-1}\div\frac{x}{x+2}\)

Original denominator exclusions: \(x\ne1,-2\). The second fraction is zero at \(x=0\), so exclude zero too.

Now invert the divisor:

\[
\frac{x}{x-1}\cdot\frac{x+2}{x}
=\frac{x+2}{x-1},\qquad x\ne1,-2,0.
\]

The simplified expression hides two original restrictions. List restrictions from the original operation, not just its final appearance.

## 8.4 Addition needs a common denominator

### Worked example: \(\frac1x+\frac1{x+1}\)

Original domain: \(x\ne0,-1\). Use \(x(x+1)\) as a common denominator.

- The first denominator needs factor \(x+1\), so multiply its numerator by \(x+1\) too.
- The second needs factor \(x\), so multiply its numerator by \(x\).

\[
\frac1x+\frac1{x+1}
=\frac{x+1}{x(x+1)}+\frac{x}{x(x+1)}
=\frac{2x+1}{x(x+1)}.
\]

Do not simply replace both denominators and leave the numerators unchanged; that changes each fraction's value.

### Worked example: subtraction and a grouped numerator

\[
\frac2x-\frac3{x+1}
=\frac{2(x+1)-3x}{x(x+1)}
=\frac{2-x}{x(x+1)},\qquad x\ne0,-1.
\]

Keep the subtracted numerator in parentheses until its signs are handled.

When denominators share a factor, their product is a valid common denominator but may not be the simplest choice. For \(1/x+1/(2x)\), use \(2x\), giving \(3/(2x)\), for \(x\ne0\).

### Guided practice

- **8.G2:** Combine \(2/(x-1)+1/(x+1)\) into one fraction and state the restrictions.

## 8.5 Equations with variable denominators

### Worked example: \(\frac2{x-1}=3\)

First exclude \(x=1\). On the remaining domain, multiply by nonzero \(x-1\):

\[
2=3(x-1),\qquad2=3x-3,\qquad x=\frac53.
\]

Check in the original: denominator \(5/3-1=2/3\), so \(2/(2/3)=3\). The value is allowed.

### Worked example: \(\frac1{x-1}=\frac{x}{x-1}\)

First \(x\ne1\). Multiplying by \(x-1\) gives \(1=x\). But the candidate \(x=1\) is excluded, so there is **no solution**.

The issue is not that multiplying by a known nonzero denominator is invalid. The issue is forgetting the domain when interpreting the transformed equation.

Always finish in two stages: find candidates, then test their restrictions and the original equation.

## 8.6 Equal on a domain is not identical everywhere

The expression \((x^2-1)/(x-1)\) and the expression \(x+1\) agree wherever the first is defined. They do not have the same natural domain.

When algebra is used in software, an “optimised” formula may accidentally accept an input that the original specification excluded. Retaining conditions is part of preserving meaning, not an optional footnote.

## Chapter summary

Record original exclusions. Cancel whole factors only. Division requires a nonzero divisor. Addition and subtraction need equivalent fractions with a common denominator. Check all equation candidates in the original domain.

## Independent exercises

### A. Fluency

- **8.01:** Simplify \(8x/(12x)\), including its restriction.
- **8.02:** Simplify \((x^2-16)/(x-4)\), including its restriction.
- **8.03:** Simplify \((x^2+5x+6)/(x+2)\), including its restriction.
- **8.04:** Multiply \((3/x)(x^2/6)\), including its restriction.
- **8.05:** Combine \(1/x+2/x\), including its restriction.
- **8.06:** Combine \(1/x+1/(x+2)\), including its restrictions.

### B. Understanding

- **8.07:** Why is zero allowed as a numerator but not as a denominator?
- **8.08:** Explain why \(x/x=1\) must retain \(x\ne0\).
- **8.09:** What additional condition is needed when dividing by a rational expression?

### C. Error analysis

- **8.10:** A learner simplifies \((x+5)/x\) to 6. Correct the reasoning.
- **8.11:** A learner solves \(1/(x-2)=x/(x-2)\) and gives \(x=1\). Is this answer valid? Check rather than assuming every denominator equation creates an excluded answer.

### D. Applications

- **8.12:** A rectangle has area \(x^2+3x\) square metres and width \(x\) metres, with \(x>0\). Find its length in simplified form.
- **8.13:** A fixed job takes \(120/r\) hours at rate \(r\) units per hour. Evaluate the time at \(r=15\) and state the physically suitable domain of \(r\).
- **8.14:** A group shares a ₦6,000 fee equally among \(n\) members. If the fee per member is ₦750, form and solve an equation for \(n\).

### E. Transfer and review

- **8.15:** Solve \(3/(x+1)=2\).
- **8.16:** Solve \(2/(x-3)=x/(x-3)\).
- **8.17:** Solve \(4/(x-2)=2/(x-2)\).
- **8.18:** Simplify \([x/(x+1)]\div[x/(x-2)]\), recording every restriction.
- **8.19:** Combine \(3/(x-1)-2/(x+1)\).

### F. Optional challenge

- **8.20:** Simplify \((x^2-4)/(x^2+x-6)\) and state every original exclusion. Explain why finding exclusions only from the simplified expression would miss a value.

<!-- SOLUTIONS -->

**8.R1** Divide numerator and denominator by 6: \(\boxed{2/3}\).

**8.R2** \(\boxed{(x-3)(x+3)}\).

**8.R3** \(3x=9\), so \(\boxed{x=3}\).

**8.G1** Factor numerator: \((x-2)(x+2)/(x+2)=\boxed{x-2}\), with \(\boxed{x\ne-2}\).

**8.G2** Exclude \(x=1,-1\). Common denominator \((x-1)(x+1)\); numerator \(2(x+1)+(x-1)=3x+1\). Answer:

\[
\boxed{\frac{3x+1}{(x-1)(x+1)}},\qquad x\ne1,-1.
\]

**8.01** \(\boxed{2/3}\), with \(\boxed{x\ne0}\).

**8.02** \((x-4)(x+4)/(x-4)=\boxed{x+4}\), with \(\boxed{x\ne4}\).

**8.03** \((x+2)(x+3)/(x+2)=\boxed{x+3}\), with \(\boxed{x\ne-2}\).

**8.04** \(3x^2/(6x)=\boxed{x/2}\), with \(\boxed{x\ne0}\).

**8.05** \(\boxed{3/x}\), with \(\boxed{x\ne0}\).

**8.06** Numerator \((x+2)+x=2x+2\), giving \(\boxed{(2x+2)/[x(x+2)]}\), with \(\boxed{x\ne0,-2}\).

**8.07** Zero divided by a nonzero number is zero. A zero denominator would require division by zero, which does not define a number in this arithmetic.

**8.08** The original denominator is zero at \(x=0\). The constant 1 matches the fraction on its original domain, but cannot assign a value to that undefined input.

**8.09** The divisor must itself be **nonzero**, in addition to all original denominators being nonzero.

**8.10** There is no common factor \(x\) in the whole numerator. Correct splitting gives \(\boxed{1+5/x}\), for \(x\ne0\), not 6. At \(x=5\), the original is 2.

**8.11** **Yes, \(x=1\) is valid.** The exclusion is \(x=2\). Substituting 1 gives \(-1=-1\). Multiplying by \(x-2\) correctly gives \(1=x\), and this candidate is allowed.

**8.12** \(x(x+3)/x=\boxed{x+3\text{ metres}}\). The physical condition \(x>0\) permits cancellation.

**8.13** \(120/15=\boxed{8\text{ hours}}\). A physically suitable rate satisfies \(\boxed{r>0}\).

**8.14** \(6000/n=750\), with positive integer \(n\). Multiply by \(n\): \(6000=750n\), giving \(\boxed{n=8}\).

**8.15** \(x\ne-1\). \(3=2(x+1)\), giving \(\boxed{x=1/2}\). Check: \(3/(3/2)=2\).

**8.16** Exclude 3. Multiplication gives \(2=x\), so \(\boxed{x=2}\), allowed. Both original sides are \(-2\).

**8.17** Exclude 2. Multiplication gives \(4=2\), impossible. **No solution.**

**8.18** Original denominators exclude \(-1,2\); the divisor is zero at 0. Invert and cancel:

\[
\frac{x}{x+1}\cdot\frac{x-2}{x}=\boxed{\frac{x-2}{x+1}},\qquad x\ne-1,2,0.
\]

**8.19** Exclude \(1,-1\). The numerator is \(3(x+1)-2(x-1)=x+5\), giving \(\boxed{(x+5)/[(x-1)(x+1)]}\).

**8.20** Numerator \((x-2)(x+2)\); denominator \((x+3)(x-2)\). Thus

\[
\boxed{\frac{x+2}{x+3}},\qquad x\ne-3,2.
\]

The cancelled factor \(x-2\) hid the original exclusion \(x=2\), which must remain.
