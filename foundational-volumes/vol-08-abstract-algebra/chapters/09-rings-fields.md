# 9. Rings: Axioms, Domains, Fields, Characteristic, and Polynomials

**Starting point:** Chapters 2–3; matrices from Volume 5.

**Destination:** Verify ring axioms for standard examples, distinguish domains from fields, compute in \(\mathbb Z_n\) and \(M_2(\mathbb R)\), and use the polynomial division algorithm.

## Readiness check

- **9.R1:** In \(\mathbb Z_6\), find two non-zero elements whose product is \(0\).
- **9.R2:** Is \((2\mathbb Z,+,\cdot)\) a ring? Does it have a \(1\)?
- **9.R3:** Divide \(x^3+2x+1\) by \(x+1\) in \(\mathbb Q[x]\); give quotient and remainder.

## 9.1 Ring axioms

A **ring** \((R,+,\cdot)\) requires:

1. \((R,+)\) is an abelian group (identity \(0\), inverses \(-a\)).
2. Multiplication is associative: \((ab)c=a(bc)\).
3. **Distributivity:** \(a(b+c)=ab+ac\) and \((a+b)c=ac+bc\) for all \(a,b,c\).

A ring is **commutative** when \(ab=ba\); it has **unity** \(1\) when \(1a=a1=a\) for all \(a\) (and \(1\ne0\) in the non-trivial case). This book assumes unity unless stated otherwise (polynomial rings and \(\mathbb Z_n\) included). Subtraction \(a-b=a+(-b)\) is then defined.

### Worked example: \(M_2(\mathbb R)\) is a (non-commutative) ring

Addition of matrices is an abelian group; multiplication is associative (matrix algebra, Volume 5); distributivity holds entrywise. Unity \(I\). Non-commutative: with \(A,B\) from Chapter 1, \(AB\ne BA\). So "ring" does not imply commutative — always specify.

## 9.2 Zero divisors, domains, fields

Non-zero \(a,b\) with \(ab=0\) are **zero divisors**. \(\mathbb Z_6\): \(2\cdot3=0\). A commutative ring with \(1\ne0\) and **no zero divisors** is an **integral domain**. A **field** is a commutative ring in which every non-zero element has a multiplicative inverse.

:::figure zero-divisors
Zero divisors mod \(6\) versus the field \(\mathbb Z_3\). A domain forbids the left; a field also inverts everything non-zero.
:::

Facts: every field is a domain (if \(ab=0\), \(a\ne0\), multiply by \(a^{-1}\)). \(\mathbb Z\) is a domain, not a field (\(2\) has no inverse in \(\mathbb Z\)). \(\mathbb Z_p\) is a field exactly for prime \(p\) (Chapter 2: units are all non-zero residues iff \(p\) prime). \(\mathbb Q,\mathbb R,\mathbb C\) are fields.

**Characteristic:** the smallest \(n>0\) with \(n\cdot1=0\) in \(R\), or \(0\) if none. \(\mathbb Z,\mathbb Q\): characteristic \(0\). \(\mathbb Z_p,\mathbb F_p\): characteristic \(p\). In characteristic \(p\), \((a+b)^p=a^p+b^p\) ("freshman's dream") holds in commutative rings — because binomial coefficients \(\binom{p}{k}\) vanish mod \(p\) for \(0<k<p\). We use it in Chapter 13; here record it as proved-or-derived from the binomial theorem.

## 9.3 Units and cancellation

Units \(R^{\times}\) form a group under multiplication (Chapter 3). In a domain, cancellation holds: \(ab=ac\), \(a\ne0\Rightarrow b=c\) (multiply by \(a^{-1}\) in a field; in a domain use \(a(b-c)=0\Rightarrow b-c=0\)). In \(\mathbb Z_6\) cancellation fails: \(2\cdot1=2\cdot4\) but \(1\ne4\).

### Worked example: characteristic of \(M_2(\mathbb R)\)

\(n\cdot I=0\) only for \(n=0\): entries \(n\) vanish only at \(n=0\). Characteristic \(0\), like \(\mathbb R\).

## 9.4 Polynomial rings and the division algorithm

\(\mathbb Q[x]\) (also \(\mathbb Z[x]\), \(\mathbb F_p[x]\)): polynomials with coefficients in the stated ring, added and multiplied coefficientwise/formally. Degree is additive over a domain: \(\deg(fg)=\deg f+\deg g\) (leading coefficients cannot cancel to zero in a domain — zero divisors would break this; hence the domain hypothesis).

**Division algorithm (proved or derived over a field).** For \(f,g\in F[x]\), \(g\ne0\):

\[
f=qg+r,\qquad r=0\ \text{or}\ \deg r<\deg g.
\]

Over a field, \(q,r\) are unique. Over \(\mathbb Z\) uniqueness/existence can fail for non-monic divisors (dividing by \(2x\) in \(\mathbb Z[x]\) leaves fractions) — the field hypothesis matters. Chapter 11 uses division over \(\mathbb Q\) and mod \(p\).

### Worked example: dividing in \(\mathbb Q[x]\)

\(x^3+2x+1\) divided by \(x+1\): \(x^3+2x+1=(x+1)(x^2-x+3)-2\). Quotient \(x^2-x+3\), remainder \(-2\) (irreducible constant). Check by expansion — always expand to verify.

## 9.5 Subrings, and what \(\mathbb Z_n[x]\) looks like

A subset closed under \(+,\cdot,-\) containing \(1\) is a **subring** (an analogue of subgroup, for rings). \(\mathbb Z\subseteq\mathbb Q\subseteq\mathbb R\) are subrings. \(\mathbb Z_6[x]\) is a commutative ring with zero divisors (\(2x\cdot3x=6x^2=0\) in \(\mathbb Z_6[x]\)) — coefficient zero divisors propagate.

## 9.6 Common mistakes

- Calling \(\mathbb Z_6\) a domain (it has zero divisors) or \(\mathbb Z\) a field (no inverse for \(2\)).
- Assuming commutativity for matrix rings.
- Dividing polynomials over \(\mathbb Z\) by non-monic divisors and expecting integer quotients.
- Confusing characteristic \(0\) (infinite additive order of \(1\)) with "no characteristic".
- Using degree additivity over \(\mathbb Z_6\) where leading coefficients can annihilate.

## Guided practice

- **9.G1:** Show \(\mathbb Z_6\) is not a domain by finding zero divisors; show \(\mathbb Z_5\) is a field by listing inverses of \(1,2,3,4\).
- **9.G2:** Divide \(2x^3-x^2+3\) by \(x-2\) in \(\mathbb Q[x]\); verify by expansion.

## Chapter summary

A ring layers associative multiplication over an abelian additive group with distributivity. Domains forbid zero divisors; fields invert all non-zero elements. Characteristic measures \(1\)'s additive order. Over fields, polynomial division gives unique quotient and remainder — the Euclidean structure behind Chapters 10–11.

## Independent exercises

### A. Fluency

- **9.01:** In \(\mathbb Z_6\), give two non-zero elements with product \(0\).
- **9.02:** List inverses of \(1,2,3,4\) in \(\mathbb Z_5\).
- **9.03:** Divide \(x^3+2x+1\) by \(x+1\) in \(\mathbb Q[x]\).
- **9.04:** Characteristic of \(\mathbb Z_7\) and of \(\mathbb Q\); justify each.
- **9.05:** Compute \((1+x)(1-x)\) in \(\mathbb Z_2[x]\) and state the result.
- **9.06:** Are matrices \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\) and \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\) commuting in \(M_2(\mathbb Q)\)? Compute both products.

### B. Understanding

- **9.07:** Prove every field is a domain.
- **9.08:** Explain why \(\mathbb Z\) is a domain but not a field, naming the missing inverses.
- **9.09:** A learner claims degree is additive in \(\mathbb Z_6[x]\): \((2x)(3x)=0\). Correct the statement with the domain hypothesis.

### C. Error analysis

- **9.10:** A learner calls \(\mathbb Z_6\) a field "because \(5\) has an inverse". List the non-zero elements lacking inverses.
- **9.11:** A learner divides \(x^2+1\) by \(2x\) in \(\mathbb Z[x]\) and expects integer quotient/remainder. Explain the failure and the fix (work in \(\mathbb Q[x]\)).

### D. Applications

- **9.12:** In \(\mathbb F_2[x]\), compute \((x+1)^2\) and compare with \(x^2+1\); connect to characteristic \(2\).
- **9.13:** Units of \(\mathbb Z_8\): list them, identify the group.
- **9.14:** Show \(2\mathbb Z\) is a ring without \(1\) (the integer unity \(1\notin2\mathbb Z\), and no even integer acts as unity); state which convention of this book ("rings have unity unless stated otherwise") it violates.

### E. Transfer and review

- **9.15:** Prove in a commutative ring of characteristic \(p\) (prime) that \((a+b)^p=a^p+b^p\).
- **9.16:** Prove cancellation in a domain: \(ab=ac\), \(a\ne0\Rightarrow b=c\).
- **9.17:** Divide \(x^4-1\) by \(x^2-1\) in \(\mathbb Q[x]\); remainder?
- **9.18:** Show \(\mathbb Z_p\) is a field iff \(p\) is prime (both directions, using Chapter 2).
- **9.19:** In \(M_2(\mathbb R)\), find \(A\ne0\) with \(A^2=0\) (nilpotent), and conclude \(M_2(\mathbb R)\) is not a domain (also non-commutative).

### F. Optional challenge

- **9.20:** Show that in \(\mathbb Z_6[x]\), \(\deg((2x)(3x))\) breaks additivity, and explain exactly which hypothesis (domain) the degree proof needs.

<!-- SOLUTIONS -->

**9.R1** \(\boxed{2\cdot3\equiv0\pmod6}\).

**9.R2** \(2\mathbb Z\) is a commutative ring, but \(\boxed{1\notin2\mathbb Z}\): no unity (other convention allows rings without \(1\)).

**9.R3** \((x+1)(x^2-x+3)-2\): quotient \(\boxed{x^2-x+3}\), remainder \(\boxed{-2}\).

**9.G1** \(\mathbb Z_6\): \(2\cdot3=0\) (zero divisors, not a domain). \(\mathbb Z_5\) inverses: \(1^{-1}=1,2^{-1}=3\) (\(6\equiv1\)), \(3^{-1}=2,4^{-1}=4\) (\(16\equiv1\)). All non-zero invertible: \(\boxed{\text{field}}\).

**9.G2** \(2x^3-x^2+3=(x-2)(2x^2+3x+6)+15\). Check: \((x-2)(2x^2+3x+6)=2x^3+3x^2+6x-4x^2-6x-12=2x^3-x^2-12\); \(+15\) gives \(2x^3-x^2+3\). Quotient \(\boxed{2x^2+3x+6}\), remainder \(\boxed{15}\).

**9.01** \(\boxed{2,3}\) (also \(3\cdot4=12\equiv0\); any such pair).

**9.02** \(1,3,2,4\) respectively: \(\boxed{1^{-1}=1,2^{-1}=3,3^{-1}=2,4^{-1}=4}\).

**9.03** Quotient \(x^2-x+3\), remainder \(-2\) (R3).

**9.04** \(\mathbb Z_7\): \(7\cdot1=0\), none smaller: characteristic \(\boxed{7}\). \(\mathbb Q\): \(n\cdot1=n\ne0\) for all \(n>0\): characteristic \(\boxed{0}\).

**9.05** \(1-x^2=1+x^2\) in \(\mathbb Z_2[x]\) (since \(-1=1\)): \(\boxed{1+x^2}\).

**9.06** \(AB=\begin{pmatrix}1&1\\1&0\end{pmatrix}\); \(BA=\begin{pmatrix}0&1\\1&1\end{pmatrix}\). Different: \(\boxed{\text{do not commute}}\).

**9.07** If \(ab=0\) and \(a\ne0\), multiply by \(a^{-1}\): \(b=0\). No zero divisors: a field is a domain.

**9.08** \(\mathbb Z\) has no zero divisors, but e.g. \(2\) has no \(x\in\mathbb Z\) with \(2x=1\). Domain, not field.

**9.09** \((2x)(3x)=6x^2=0\) in \(\mathbb Z_6[x]\): degrees \(1+1=2\) but product is \(0\) (degree \(-\infty\) by convention). Degree additivity needs a domain so leading coefficients \(2,3\) cannot annihilate.

**9.10** Non-units non-zero mod \(6\): \(2,3,4\) have no inverses. One invertible element does not make a field; every non-zero element must invert.

**9.11** Dividing by \(2x\) forces coefficients \(\tfrac12\): no integer quotient exists. Fix: work in \(\mathbb Q[x]\) (a field coefficient ring), where division always works.

**9.12** \((x+1)^2=x^2+2x+1=x^2+1\) in \(\mathbb F_2[x]\): the cross term \(2x\) vanishes in characteristic \(2\) — the freshman's dream (9.15).

**9.13** \(\mathbb Z_8^{\times}=\{1,3,5,7\}\), each its own inverse: the group is \(\boxed{\mathbb Z_2\times\mathbb Z_2}\) (Klein), of order \(4\).

**9.14** \(2\mathbb Z\) is closed under \(+,\cdot,-\). A unity would need \(e\cdot2=2\) with \(e\in2\mathbb Z\): writing \(e=2k\) gives \(4k=2\), i.e. \(k=\tfrac12\notin\mathbb Z\). The integer unity \(1\notin2\mathbb Z\), so \(2\mathbb Z\) has no unity (other conventions allow such rings; this book assumes unity).

**9.15** Binomial expansion: \((a+b)^p=\sum\binom{p}{k}a^{p-k}b^k\). For \(0<k<p\), \(p\mid\binom{p}{k}\), so those terms vanish in characteristic \(p\). Left with \(a^p+b^p\).

**9.16** \(ab=ac\Rightarrow a(b-c)=0\). Domain has no zero divisors and \(a\ne0\), so \(b-c=0\), \(b=c\).

**9.17** \(x^4-1=(x^2-1)(x^2+1)+0\): quotient \(x^2+1\), remainder \(\boxed{0}\) (exact division).

**9.18** If \(p\) prime: \(\gcd(a,p)=1\) for \(a\not\equiv0\), Bézout gives inverse. If \(n\) composite: \(d\mid n\), \(1<d<n\), gives \(d\cdot(n/d)=0\) mod \(n\) with both factors non-zero — zero divisors, not a field (need not even be a domain).

**9.19** \(A=\begin{pmatrix}0&1\\0&0\end{pmatrix}\): \(A^2=0\) but \(A\ne0\). Zero divisors abound; also non-commutative.

**9.20** \((2x)(3x)=6x^2=0\) in \(\mathbb Z_6[x]\). The proof \(\deg fg=\deg f+\deg g\) needs leading coefficients' product \(\ne0\); here \(2\cdot3=0\) mod \(6\), exactly the zero-divisor failure. Domain hypothesis is essential.
