# 10. Divisibility, Primes, and the Euclidean Algorithm

**Starting point:** Integer arithmetic, proof methods, and strong induction.

**Destination:** Reason about divisibility, calculate gcd efficiently, recover Bézout coefficients, and distinguish prime-factorisation existence from uniqueness.

## Readiness check

- **10.R1:** Divide 29 by 6, giving quotient and remainder.
- **10.R2:** List the positive divisors of 18.
- **10.R3:** State what \(a\mid b\) means.

Review integer grouping or Chapter 6 as needed.

## 10.1 Divisibility is an integer-witness claim

\[
a\mid b\quad\text{means}\quad b=ak\text{ for some integer }k.
\]

Thus 3 divides −12 with witness −4. A positive divisor does not require a positive quotient.

Every integer divides zero because \(0=a(0)\). Under this definition, zero divides only zero. We will normally use nonzero or positive divisors when discussing quotients and gcd.

If \(a\mid b\) and \(b\mid c\), then \(a\mid c\): write b = ak and c = bl to obtain c = a(kl).

If \(a\mid b\) and \(a\mid c\), a divides every integer combination ub + vc. This follows from \(ub+vc=a(uk+vl)\).

## 10.2 Division with remainder

For an integer a and positive integer b, there are unique integers q,r such that:

\[
a=bq+r,\qquad0\le r<b.
\]

q is the quotient and r the remainder. The positive-divisor condition and remainder interval fix the convention.

### Worked example: a negative dividend

\[
-17=5(-4)+3.
\]

So the remainder is 3, not −2 under our convention.

Uniqueness: if \(bq+r=bq'+r'\), then \(b(q-q')=r'-r\). The right side has magnitude less than b, so the only possible multiple of b is zero. Thus r = r′ and q = q′.

Existence can be justified by taking \(q=\lfloor a/b\rfloor\), which places the remaining amount in the stated interval.

### Guided practice

- **10.G1:** Divide −23 by 7 using the nonnegative-remainder convention, and check the equation.

## 10.3 Greatest common divisors

For nonnegative integers a,b not both zero, \(\gcd(a,b)\) is their greatest positive common divisor.

\(\gcd(0,b)=b\) for b > 0. We leave \(\gcd(0,0)\) outside this book's definition.

If \(a=bq+r\), a and b have exactly the same common divisors as b and r:

- A divisor of a and b divides \(r=a-bq\).
- A divisor of b and r divides \(a=bq+r\).

Therefore:

\[
\gcd(a,b)=\gcd(b,r).
\]

### Worked example: gcd of 252 and 198

\[
252=198+54,\quad198=3(54)+36,
\]

\[
54=36+18,\quad36=2(18)+0.
\]

The last nonzero remainder is 18, so the gcd is 18.

:::figure euclidean-chain
Each remainder step preserves the common divisors. The positive remainders strictly decrease, so the procedure reaches zero.
:::

This **Euclidean algorithm** avoids listing all factors. Termination follows from a decreasing nonnegative integer remainder, not from merely observing a few examples stop.

### Guided practice

- **10.G2:** Find \(\gcd(84,30)\) by the Euclidean algorithm.

## 10.4 Bézout's identity comes from reversing the steps

The gcd can be written as an integer combination:

\[
\gcd(a,b)=ua+vb
\]

for some integers u,v. This is **Bézout's identity**.

For the worked example:

\[
18=54-36=54-(198-3\cdot54)=4\cdot54-198,
\]

and \(54=252-198\), so:

\[
18=4(252)-5(198).
\]

Back-substitution produces coefficients; it does not require guessing them.

Two integers are **coprime** when their gcd is 1. Coprime does not mean that either integer is prime: 8 and 15 are coprime composites.

## 10.5 A prime divisor cannot hide in both factors

If prime p divides ab, then p divides a or p divides b. This is **Euclid's lemma**.

If p does not divide a, then \(\gcd(p,a)=1\), because a prime's only positive divisors are 1 and p. Bézout gives up + va = 1. Multiply by b:

\[
upb+vab=b.
\]

Both left terms are divisible by p, so p divides b.

The statement fails for arbitrary composite divisors: 6 divides \(2\cdot3\), but divides neither factor.

Strong induction in Chapter 7 established prime-factorisation existence for every integer n ≥ 2. Euclid's lemma supplies uniqueness: in two prime products for n, a prime in the first must divide a prime in the second, hence equal it. Cancel that matching prime and repeat. The multisets of prime factors agree.

## 10.6 Infinitely many primes

Suppose a finite list \(p_1,\ldots,p_k\) contained every prime. Consider:

\[
N=p_1p_2\cdots p_k+1.
\]

N > 1 has a prime divisor. None of the listed primes divides N, since each would leave remainder 1. Contradiction.

The proof does **not** say N itself is always prime. It needs only a prime divisor outside the proposed complete list.

:::figure prime-factor-tree
The factorisation 84 = 2 × 2 × 3 × 7 has prime leaves. Existence and uniqueness are separate claims with separate arguments.
:::

To test whether n ≥ 2 is prime by trial division, it is enough to test possible divisors through \(\sqrt n\). If n = ab is composite, both factors cannot exceed \(\sqrt n\), or their product would exceed n.

## Chapter summary

Divisibility uses integer witnesses. Division has a precise remainder convention. Euclid preserves gcd and terminates; reversing it gives Bézout coefficients. Euclid's lemma supports unique factorisation and later modular inverses.

## Independent exercises

### A. Fluency

- **10.01:** Does 4 divide −20? Give the integer witness.
- **10.02:** Divide 47 by 9.
- **10.03:** Divide −14 by 5 with nonnegative remainder.
- **10.04:** Find \(\gcd(48,18)\) by Euclid.
- **10.05:** Find \(\gcd(0,7)\).
- **10.06:** Prime-factorise 90.

### B. Understanding

- **10.07:** Why do a,b and b,r have the same gcd when a = bq + r?
- **10.08:** Why does decreasing positive remainder prove Euclid terminates?
- **10.09:** Does coprime mean both numbers are prime?

### C. Error analysis

- **10.10:** A learner reports remainder −2 for −17 divided by 5. Correct it under our convention.
- **10.11:** A learner says a divisor of ab must divide a or b, even when the divisor is composite. Give a counterexample.

### D. Applications

- **10.12:** Use 84 identical red items and 30 identical blue items to form the greatest number of identical complete packs. Find pack count and contents.
- **10.13:** Find integer u,v with \(1=5u+3v\), using Euclid or inspection.
- **10.14:** To trial-test 97 for primality, which prime divisors need checking, and what is the result?

### E. Transfer and review

- **10.15:** Find \(\gcd(105,42)\).
- **10.16:** Express 6 as an integer combination of 84 and 30.
- **10.17:** Explain why a common divisor of a,b divides a − b.
- **10.18:** Are 8 and 15 coprime?
- **10.19:** Verify that \(2\cdot3\cdot5\cdot7\cdot11\cdot13+1=30,031=59\cdot509\). What does this correct about the infinite-primes proof?

### F. Optional challenge

- **10.20:** Prove that if \(\gcd(a,b)=1\) and \(a\mid bc\), then \(a\mid c\), using Bézout. Assume positive a,b and integer c.

<!-- SOLUTIONS -->

**10.R1** \(29=6(4)+5\): quotient 4, remainder 5.

**10.R2** \(\{1,2,3,6,9,18\}\).

**10.R3** There is an integer k with b = ak.

**10.G1** \(-23=7(-4)+5\). Quotient \(\boxed{-4}\), remainder \(\boxed5\).

**10.G2** \(84=2(30)+24,\ 30=24+6,\ 24=4(6)\). Gcd \(\boxed6\).

**10.01** **Yes**, since \(-20=4(-5)\).

**10.02** \(47=9(5)+2\).

**10.03** \(-14=5(-3)+1\).

**10.04** \(48=2(18)+12,\ 18=12+6,\ 12=2(6)\), giving \(\boxed6\).

**10.05** \(\boxed7\).

**10.06** \(\boxed{2\cdot3^2\cdot5}\).

**10.07** Each common divisor divides the other's remainder combination, so the positive common-divisor sets coincide.

**10.08** A strictly descending sequence of nonnegative integers cannot continue forever.

**10.09** **No.** For example, 8 and 15 share only divisor 1.

**10.10** \(-17=5(-4)+3\), so the remainder is \(\boxed3\).

**10.11** \(6\mid2\cdot3\), but 6 divides neither 2 nor 3.

**10.12** Gcd 6 gives **6 packs**, each with **14 red and 5 blue** items.

**10.13** \(\boxed{u=-1,v=2}\), since −5 + 6 = 1.

**10.14** Primes at most \(\sqrt{97}<10\): **2,3,5,7**. None divides 97, so it is prime.

**10.15** \(105=2(42)+21\), \(42=2(21)\), so \(\boxed{21}\).

**10.16** \(6=30-24=30-(84-2\cdot30)=\boxed{-84+3\cdot30}\).

**10.17** If a = dk and b = dl, then a − b = d(k − l).

**10.18** **Yes**, gcd 1.

**10.19** The products both give 30,031. Thus “product of listed primes plus one is always prime” is false. The proof needs a new prime **divisor**, not primality of the whole new number.

**10.20** Bézout gives ua + vb = 1. Multiply by c: \(uac+vbc=c\). Both left terms are divisible by a, the second using the hypothesis. Thus a divides c.
