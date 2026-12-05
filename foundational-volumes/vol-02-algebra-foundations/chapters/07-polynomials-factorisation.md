# 7. Polynomials, Products, and Factorisation

**Starting point:** Like terms, distribution, and indices (Chapters 2 and 6).

**Destination:** Expand products, recognise polynomial structure, and reverse distribution to factor common algebraic forms.

## Readiness check

- **7.R1:** Expand \(3(x+4)\).
- **7.R2:** Simplify \(x^2x^3\).
- **7.R3:** Find two integers whose product is 12 and whose sum is 7.

Review distribution, index laws, or integer factors as needed.

## 7.1 What makes an expression a polynomial?

A **polynomial in \(x\)** is a finite sum of terms consisting of a numerical coefficient times a nonnegative integer power of \(x\).

Examples include \(3x^2-2x+7,\ x^5+1,\) and 8.

Expressions \(1/x,\ x^{-2},\) and \(\sqrt x\) are not polynomials in \(x\), because their variable powers do not meet that definition.

For a nonzero polynomial, the **degree** is the highest power with a nonzero coefficient after simplification. Thus \(4x^3-x+2\) has degree 3. A nonzero constant has degree 0. We do not assign a degree to the zero polynomial in this book.

Degree 1 is **linear**, degree 2 **quadratic**, and degree 3 **cubic**. A one-term polynomial is a monomial; two terms make a binomial; three make a trinomial.

These names describe structure. They do not tell you that an equation has already been formed or solved.

## 7.2 Multiply every term in one bracket by every term in the other

### Worked example: \((x+3)(x+2)\)

Distribute the first bracket over the second:

\[
(x+3)(x+2)=x(x+2)+3(x+2).
\]

Expand each product and collect:

\[
x^2+2x+3x+6=x^2+5x+6.
\]

There are four pairwise products. A grid helps prevent missed terms:

| × | \(x\) | \(2\) |
|---|---|---|
| \(x\) | \(x^2\) | \(2x\) |
| \(3\) | \(3x\) | \(6\) |

:::figure product-grid
For positive x, a rectangle with sides x + 3 and x + 2 splits into four regions with areas x², 2x, 3x, and 6.
:::

### Worked example: \((2x-1)(x+4)\)

\[
2x^2+8x-x-4=2x^2+7x-4.
\]

Carry each term's sign. A grid or distribution works regardless of whether factors are written in increasing or decreasing order.

### Guided practice

- **7.G1:** Expand \((x-5)(x+2)\). Check the result at \(x=0\).

## 7.3 Factorising reverses expansion

To **factorise** is to rewrite as a product of factors. The sum \(6x+12\) becomes:

\[
6x+12=6(x+2).
\]

The common factor is 6. Divide each term by 6 to find what remains inside the bracket. Multiplying back checks the result.

### Worked example: \(12x^3-8x^2\)

The numerical GCF is 4. Every term contains at least two factors of \(x\), so the greatest common monomial factor is \(4x^2\):

\[
12x^3-8x^2=4x^2(3x-2).
\]

Unlike simplifying a fraction, writing this identity does not divide the entire expression by \(x^2\). It remains valid at \(x=0\), where both sides are zero.

Always look for a common factor before attempting a more specialised pattern.

## 7.4 Recognise three important product patterns

Expanding gives:

\[
(a+b)^2=a^2+2ab+b^2,
\]

\[
(a-b)^2=a^2-2ab+b^2,
\]

\[
(a+b)(a-b)=a^2-b^2.
\]

The last is the **difference of two squares**. Its middle terms cancel. In a squared sum or difference, they combine instead.

Examples:

\[
x^2-25=(x-5)(x+5),
\qquad x^2+6x+9=(x+3)^2.
\]

The sum \(x^2+25\) does not factor as \((x+5)(x-5)\); that product gives \(x^2-25\). Over real coefficients it has no factorisation into two nonconstant linear factors.

## 7.5 Factor quadratics by matching products and sums

### Worked example: \(x^2+5x+6\)

In \((x+r)(x+s)\), expansion gives:

\[
x^2+(r+s)x+rs.
\]

We need \(r+s=5\) and \(rs=6\). The pair is 2 and 3:

\[
x^2+5x+6=(x+2)(x+3).
\]

For \(x^2-x-6\), the product is \(-6\) and sum is \(-1\). Choose \(-3\) and 2:

\[
x^2-x-6=(x-3)(x+2).
\]

The signs come from both conditions, not from guessing based on the constant term alone.

### Worked example: \(6x^2+11x+3\)

The product of leading and constant coefficients is \(6\times3=18\). Find two numbers with product 18 and sum 11: 9 and 2.

Split the middle term, then factor by grouping:

\[
6x^2+9x+2x+3
=3x(2x+3)+(2x+3)
=(3x+1)(2x+3).
\]

The shared factor is now the whole bracket \(2x+3\). Check by re-expanding.

If no integer pair works, the polynomial may not factor over integers. Do not conclude that every quadratic has two integer factors. Chapter 10 develops methods that do not depend on finding them.

### Guided practice

- **7.G2:** Factorise \(x^2-7x+12\) and check by expansion.

## 7.6 A sensible factorisation strategy

1. Collect like terms if necessary.
2. Take out a common factor.
3. Check for a difference of squares or perfect square.
4. For a quadratic, test product-and-sum pairs or grouping.
5. Expand the proposed result to verify it.

For \(2x^2-18\), take out 2 before using squares:

\[
2x^2-18=2(x^2-9)=2(x-3)(x+3).
\]

The equality is a statement about expressions. Finding factors is not the same as solving an equation; the zero-product connection comes in Chapter 10.

## Chapter summary

Polynomials use nonnegative integer powers. Expand by distributing all term pairs. Factor by reversing distribution, starting with common factors. Special patterns and product-and-sum matching help, but every proposed factorisation should expand back correctly.

## Independent exercises

### A. Fluency

- **7.01:** Expand \((x+4)(x+3)\).
- **7.02:** Expand \((2x-3)(x+5)\).
- **7.03:** Factorise \(8x+12\).
- **7.04:** Factorise \(15x^3-10x^2\).
- **7.05:** Factorise \(x^2-49\).
- **7.06:** Factorise \(x^2+7x+12\).

### B. Understanding

- **7.07:** Why is \(x^2+1/x\) not a polynomial in \(x\)?
- **7.08:** Explain why factorising \(x^2+3x\) as \(x(x+3)\) remains valid at zero.
- **7.09:** Why is checking only the constant term insufficient when proposing factors of a quadratic?

### C. Error analysis

- **7.10:** A learner writes \((x+5)^2=x^2+25\). Correct the expansion.
- **7.11:** A learner writes \(x^2+16=(x-4)(x+4)\). Check and correct the claim.

### D. Applications

- **7.12:** A rectangle has sides \(x+2\) and \(x+5\) metres, with \(x>0\). Express its area as an expanded polynomial.
- **7.13:** A square's side increases from \(x\) to \(x+3\) metres, with \(x>0\). Express the increase in area in simplified form.
- **7.14:** A cost expression is \(6n+9\) naira. Factor it to show a common numerical unit.

### E. Transfer and review

- **7.15:** Factorise \(x^2-2x-15\).
- **7.16:** Factorise \(2x^2+7x+3\).
- **7.17:** Factorise \(3x^2-27\) fully over integers.
- **7.18:** Simplify \(2x^3+4x-x^3+5\), then state its degree.
- **7.19:** Factorise \(ax+ay+bx+by\) by grouping.

### F. Optional challenge

- **7.20:** Show that the difference between the squares of two consecutive integers \(n+1\) and \(n\) is odd. Use expansion and explain what the resulting form tells you.

<!-- SOLUTIONS -->

**7.R1** \(\boxed{3x+12}\).

**7.R2** Add indices: \(\boxed{x^5}\).

**7.R3** **3 and 4**, because \(3\times4=12\) and \(3+4=7\).

**7.G1** \(x^2+2x-5x-10=\boxed{x^2-3x-10}\). At zero, both forms give \(-10\).

**7.G2** Need product 12 and sum \(-7\): \(-3,-4\). Hence \(\boxed{(x-3)(x-4)}\), which expands to \(x^2-7x+12\).

**7.01** \(x^2+3x+4x+12=\boxed{x^2+7x+12}\).

**7.02** \(2x^2+10x-3x-15=\boxed{2x^2+7x-15}\).

**7.03** GCF 4: \(\boxed{4(2x+3)}\).

**7.04** Common factor \(5x^2\): \(\boxed{5x^2(3x-2)}\).

**7.05** Difference of squares: \(\boxed{(x-7)(x+7)}\).

**7.06** Product 12 and sum 7 give 3 and 4: \(\boxed{(x+3)(x+4)}\).

**7.07** \(1/x=x^{-1}\) uses a negative variable exponent and is undefined at zero. It does not meet the polynomial definition.

**7.08** It is distribution in reverse, not division of the entire expression by \(x\). At zero, both sides evaluate to zero.

**7.09** The middle coefficient depends on the cross-products too. For example, \((x+1)(x+6)\) and \((x+2)(x+3)\) both have constant 6 but different middle coefficients.

**7.10** \((x+5)(x+5)=x^2+5x+5x+25=\boxed{x^2+10x+25}\).

**7.11** The proposed product is \(x^2-16\), not \(x^2+16\). The stated sum does not have a factorisation into nonconstant real linear factors.

**7.12** \((x+2)(x+5)=\boxed{x^2+7x+10}\) square metres.

**7.13** \((x+3)^2-x^2=x^2+6x+9-x^2=\boxed{6x+9}\) square metres.

**7.14** \(\boxed{3(2n+3)}\) naira. Both terms are multiples of 3.

**7.15** Product \(-15\), sum \(-2\): \(-5,3\). Thus \(\boxed{(x-5)(x+3)}\).

**7.16** Split \(7x\) into \(6x+x\): \(2x(x+3)+(x+3)=\boxed{(2x+1)(x+3)}\).

**7.17** \(3(x^2-9)=\boxed{3(x-3)(x+3)}\).

**7.18** \(\boxed{x^3+4x+5}\), with degree **3**.

**7.19** \(a(x+y)+b(x+y)=\boxed{(a+b)(x+y)}\).

**7.20** \((n+1)^2-n^2=n^2+2n+1-n^2=\boxed{2n+1}\). For integer \(n\), this is one more than an even integer, so it is odd.
