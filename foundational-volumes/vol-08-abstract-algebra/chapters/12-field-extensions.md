# 12. Field Extensions: Degree, Minimal Polynomials, and Constructions

**Starting point:** Chapters 9–11.

**Destination:** Measure an extension by its degree, describe \(\mathbb Q(\sqrt2)\) concretely, attach a minimal polynomial to an algebraic element, and state the existence of finite fields \(\mathbb F_{p^n}\).

## Readiness check

- **12.R1:** In \(\mathbb Q(\sqrt2)=\{a+b\sqrt2:a,b\in\mathbb Q\}\), write \((3+2\sqrt2)+(1-\sqrt2)\) and \((1+\sqrt2)(1-\sqrt2)\).
- **12.R2:** Is \(x^2-2\) irreducible over \(\mathbb Q\)? (Use Chapter 11.)
- **12.R3:** Express \(1/(1+\sqrt2)\) as \(a+b\sqrt2\) with rational \(a,b\) (multiply by the conjugate).

## 12.1 Extensions and degree

A field extension \(K/F\) is a field \(K\) containing \(F\) (as a subfield, agreeing on \(+,\cdot\)). \(K\) is a vector space over \(F\); the **degree** \([K:F]\) is its dimension (possibly infinite — then \(K/F\) is infinite-degree). **Tower law (proved or derived):** for \(F\subseteq K\subseteq L\),

\[
[L:F]=[L:K]\cdot[K:F].
\]

Degrees multiply up a tower — the single most used equation of this chapter.

:::figure extension-tower
A tower of fields. Each step adjoins one element; degrees multiply.
:::

## 12.2 Algebraic and transcendental elements

\(\alpha\in K\) is **algebraic** over \(F\) when some non-zero \(f\in F[x]\) has \(f(\alpha)=0\); otherwise **transcendental** (\(\pi\) over \(\mathbb Q\) is transcendental — deep theorem, stated; \(e\) likewise). The set of elements algebraic over \(F\) forms a field inside a fixed extension. Finite extensions consist entirely of algebraic elements: if \([K:F]=n<\infty\), then \(1,\alpha,\ldots,\alpha^n\in K\) are \(n+1\) vectors in an \(n\)-dimensional space, hence linearly dependent — a polynomial relation. (Proved or derived.)

## 12.3 Minimal polynomials

For \(\alpha\) algebraic over \(F\), the **minimal polynomial** \(m_\alpha\) is the monic irreducible polynomial of least degree over \(F\) with \(m_\alpha(\alpha)=0\). Uniqueness: any \(f\) with \(f(\alpha)=0\) is divisible by \(m_\alpha\) (division algorithm again). And \(F(\alpha)\cong F[x]/(m_\alpha)\) via evaluation at \(\alpha\) — Chapter 10's first isomorphism theorem at work. \([F(\alpha):F]=\deg m_\alpha\).

### Worked example: \(\sqrt2\) and \(\sqrt[3]{2}\)

\(\sqrt2\): minimal polynomial \(x^2-2\) (irreducible over \(\mathbb Q\), Chapter 11), so \([\mathbb Q(\sqrt2):\mathbb Q]=2\), basis \(\{1,\sqrt2\}\). \(\sqrt[3]{2}\): \(x^3-2\) irreducible (Eisenstein, \(p=2\)), degree \(3\), basis \(\{1,\sqrt[3]{2},\sqrt[3]{4}\}\).

### Worked example: arithmetic in \(\mathbb Q(\sqrt2)\)

Multiply conjugates: \((a+b\sqrt2)(a-b\sqrt2)=a^2-2b^2\in\mathbb Q\). Hence inverses: \((1+\sqrt2)^{-1}=(1-\sqrt2)/(-1)=-1+\sqrt2\). Check: \((1+\sqrt2)(\sqrt2-1)=2-1=1\). Conjugate multiplication is the field's inversion machine.

## 12.4 Simple extensions and towers

\(F(\alpha)\) is a **simple extension** (one generator). Towers adjoin successively: \(\mathbb Q\subseteq\mathbb Q(\sqrt2)\subseteq\mathbb Q(\sqrt2,\sqrt3)\) with degrees \(2,2\), total \(4\). Not every finite extension is simple in general (primitive element theorem — stated later if needed; for our examples simple extensions suffice). Multi-step towers are why degree multiplication matters.

## 12.5 Finite fields \(\mathbb F_p\) and \(\mathbb F_{p^n}\) — existence stated

\(\mathbb F_p=\mathbb Z_p\) is a field for prime \(p\) (degree \(1\) over itself, characteristic \(p\)). Deeper: **for every prime power \(q=p^n\) there exists a field with \(q\) elements, unique up to isomorphism (stated, not proved).** Construction (Chapter 13): \(\mathbb F_{p^n}\cong\mathbb F_p[x]/(f)\) for an irreducible degree-\(n\) polynomial \(f\) — existence of such \(f\) for every \(n\) is part of the stated theorem. Uniqueness (up to iso) also stated. Example: \(\mathbb F_4\cong\mathbb F_2[x]/(x^2+x+1)\) (Chapter 13 computes in it).

## 12.6 Why degree arguments matter

Towers rule out impossibilities cheaply. The classic application (stated here, proved in Galois theory): straightedge-and-compass constructions produce degrees that are powers of \(2\); \(\sqrt[3]{2}\) has degree \(3\), so doubling the cube is impossible — as a degree statement, proved-or-derived here from tower law plus the (stated) compass characterization. We record the degree half rigorously and label the geometric half as stated.

## 12.7 Common mistakes

- Writing \([\mathbb Q(\sqrt2):\mathbb Q]=2\) but treating \(\mathbb Q(\sqrt2)\) as just \(\{a+b\sqrt2\}\) without verifying field axioms/inverses (conjugates give them).
- Confusing transcendental with "very large algebraic": transcendental means *no* polynomial relation.
- Applying finite-degree linear-dependence argument to infinite extensions.
- Claiming \(\mathbb F_6\) exists because \(6\) is a number: only prime powers occur (stated theorem).

## Guided practice

- **12.G1:** Compute \((2+\sqrt2)(3-\sqrt2)\) in \(\mathbb Q(\sqrt2)\) in the form \(a+b\sqrt2\), and its inverse via conjugates.
- **12.G2:** Tower \(\mathbb Q\subseteq\mathbb Q(\sqrt3)\subseteq\mathbb Q(\sqrt3,\sqrt5)\): degrees and total.

## Chapter summary

Extensions are vector spaces; degrees multiply in towers. Algebraic elements have minimal polynomials; \(F(\alpha)\cong F[x]/(m_\alpha)\) with degree equal to \([F(\alpha):F]\). \(\mathbb Q(\sqrt2)\) is the concrete model. Finite fields \(\mathbb F_{p^n}\) exist and are unique up to isomorphism — both stated, not proved.

## Independent exercises

### A. Fluency

- **12.01:** In \(\mathbb Q(\sqrt2)\): \((3+2\sqrt2)+(1-\sqrt2)\) and \((1+\sqrt2)(1-\sqrt2)\).
- **12.02:** Minimal polynomial of \(\sqrt2\) over \(\mathbb Q\); degree \([\mathbb Q(\sqrt2):\mathbb Q]\).
- **12.03:** \(1/(1+\sqrt2)\) as \(a+b\sqrt2\).
- **12.04:** Tower degrees: \(\mathbb Q\subseteq\mathbb Q(\sqrt2)\subseteq\mathbb Q(\sqrt2,\sqrt3)\).
- **12.05:** Minimal polynomial of \(\sqrt[3]{2}\) over \(\mathbb Q\) by Eisenstein.
- **12.06:** How many elements in \(\mathbb F_{2^3}\)? Basis over \(\mathbb F_2\) if \(\mathbb F_8=\mathbb F_2[x]/(f)\), \(\deg f=3\)?

### B. Understanding

- **12.07:** Prove \(\alpha\) algebraic in a finite extension (pigeonhole on \(1,\alpha,\ldots,\alpha^n\)).
- **12.08:** Why is \([\mathbb Q(\sqrt[3]{2}):\mathbb Q]=3\) incompatible with a tower through a quadratic field? (Tower law.)
- **12.09:** A learner says \(\mathbb F_6\) should exist "by the same token as \(\mathbb F_9\)". Correct via prime powers.

### C. Error analysis

- **12.10:** A learner writes \(\pi\) algebraic over \(\mathbb Q\) "because it satisfies approximations". Distinguish approximation from exact polynomial relation.
- **12.11:** A learner computes \((1+\sqrt2)^{-1}=1-\frac{\sqrt2}{2}\) by "distributing" the inverse. Correct via conjugates.

### D. Applications

- **12.12:** Solve \((a+b\sqrt2)(c+d\sqrt2)=1\) for the inverse of \(2+3\sqrt2\) (conjugate method).
- **12.13:** \([\mathbb Q(\sqrt2,\sqrt3,\sqrt5):\mathbb Q]\): give the tower computation (each \(\sqrt p\) degree \(2\) step — assume independence of steps as here by repeated quadratic irreducibility; state the assumption).
- **12.14:** Compass-degree (stated geometric half): why does degree \(3\) obstruct doubling the cube? State which half is proved here.

### E. Transfer and review

- **12.15:** Prove \(F(\alpha)\cong F[x]/(m_\alpha)\) (evaluation kernel + first isomorphism theorem).
- **12.16:** Prove tower law for finite degrees (basis product argument, sketch).
- **12.17:** Show \(\mathbb Q(\sqrt2)\) is a field: closure under inverse via conjugates for \(a+b\sqrt2\ne0\).
- **12.18:** Minimal polynomial of \(1+\sqrt2\) over \(\mathbb Q\) (find \(f\) with rational coefficients vanishing there).
- **12.19:** Is \(\sqrt2+\sqrt3\) algebraic over \(\mathbb Q\)? Degree of \(\mathbb Q(\sqrt2+\sqrt3)\)? (Hint: it generates the biquadratic field — degree \(4\); justify via minimal polynomial computation or tower: \((\sqrt2+\sqrt3)^2=5+2\sqrt6\) gives \(\mathbb Q(\sqrt6)\subseteq\)... give degree \(4\) with reasoning.)

### F. Optional challenge

- **12.20:** State the primitive element theorem (every finite separable extension is simple) — no proof required — and give an example where two generators simplify to one: \(\mathbb Q(\sqrt2,\sqrt3)=\mathbb Q(\sqrt2+\sqrt3)\).

<!-- SOLUTIONS -->

**12.R1** Sum \(4+\sqrt2\); product \((1+\sqrt2)(1-\sqrt2)=1-2=\boxed{-1}\).

**12.R2** \(x^2-2\) has no rational root, degree \(2\): \(\boxed{\text{irreducible}}\).

**12.R3** \(\frac1{1+\sqrt2}=\frac{1-\sqrt2}{-1}=\boxed{-1+\sqrt2}\).

**12.G1** \((2+\sqrt2)(3-\sqrt2)=6-2\sqrt2+3\sqrt2-2=4+\sqrt2\). Inverse of \(2+\sqrt2\): conjugate \(2-\sqrt2\), norm \(4-2=2\): inverse \(=\boxed{(2-\sqrt2)/2}\).

**12.G2** Degrees \(2\) then \(2\): total \(\boxed{4}\) by tower law.

**12.01** \(\boxed{4+\sqrt2}\); \(\boxed{-1}\).

**12.02** \(\boxed{x^2-2}\), degree \(\boxed{2}\).

**12.03** \(\boxed{-1+\sqrt2}\) (R3).

**12.04** \(2\), then \(2\), total \(\boxed{4}\).

**12.05** \(\boxed{x^3-2}\) (Eisenstein \(p=2\)), degree \(3\).

**12.06** \(\boxed{8}\) elements; basis \(\{1,\theta,\theta^2\}\) for \(\theta\) the root class of \(f\) (dimension \(3\) over \(\mathbb F_2\)).

**12.07** \(1,\alpha,\ldots,\alpha^n\) are \(n+1\) vectors in an \(n\)-dim space: linear dependence \(\sum c_i\alpha^i=0\) with \(c_i\in F\), not all zero: algebraic.

**12.08** If \(\mathbb Q\subseteq K\subseteq\mathbb Q(\sqrt[3]{2})\) with \([K:\mathbb Q]=2\), tower law gives \(2\mid[\mathbb Q(\sqrt[3]{2}):\mathbb Q]=3\): contradiction. No quadratic intermediate field.

**12.09** \(9=3^2\) is a prime power, \(6\) is not. (Stated theorem: fields exist exactly at prime powers.)

**12.10** Approximations are not exact relations \(f(\pi)=0\). Transcendence of \(\pi\) (stated deep theorem) says no non-zero polynomial with rational coefficients vanishes at \(\pi\).

**12.11** Correct: \((1+\sqrt2)^{-1}=-1+\sqrt2\) (conjugate \(-1\) norm). The learner's distribution is false: inverses do not distribute over sums.

**12.12** Inverse of \(2+3\sqrt2\): conjugate \(2-3\sqrt2\), norm \(4-18=-14\): inverse \(=\boxed{(2-3\sqrt2)/(-14)}\).

**12.13** Steps of degree \(2,2,2\) (each quadratic irreducible over the previous field — assumed/verified by the standard square-root-not-in-field argument): total \(\boxed{8}\).

**12.14** Compass constructions yield towers of quadratic extensions, so degrees are powers of \(2\) (stated geometric characterization). \([\mathbb Q(\sqrt[3]{2}):\mathbb Q]=3\) (proved here) is not a power of \(2\): obstruction. Half proved (degree), half stated (geometry).

**12.15** Evaluation \(\mathrm{ev}_\alpha:F[x]\to F(\alpha)\) is surjective ring hom with kernel \((m_\alpha)\) (division: \(f(\alpha)=0\Rightarrow m_\alpha\mid f\)). First isomorphism theorem: \(F[x]/(m_\alpha)\cong F(\alpha)\).

**12.16** Bases: \(\{u_i\}\) for \(K/F\), \(\{v_j\}\) for \(L/K\); products \(\{u_iv_j\}\) are linearly independent over \(F\) and span \(L\): \([L:F]=[L:K][K:F]\).

**12.17** Non-zero \(a+b\sqrt2\): inverse \(=(a-b\sqrt2)/(a^2-2b^2)\); denominator \(\ne0\) since \(a^2=2b^2\) with rationals forces \(a=b=0\) (else \(\sqrt2\) rational). Closed under \(+,\cdot\) by form. Field.

**12.18** Let \(\alpha=1+\sqrt2\): \((\alpha-1)^2=2\Rightarrow\alpha^2-2\alpha-1=0\): \(\boxed{x^2-2x-1}\) (irreducible: roots \(1\pm\sqrt2\notin\mathbb Q\)).

**12.19** \(\alpha=\sqrt2+\sqrt3\): \(\alpha^2=5+2\sqrt6\), so \(\sqrt6=(\alpha^2-5)/2\in\mathbb Q(\alpha)\) and \([\mathbb Q(\alpha):\mathbb Q]\ge[\mathbb Q(\sqrt6):\mathbb Q]=2\). But \(\alpha\notin\mathbb Q(\sqrt6)\): if \(\alpha=a+b\sqrt6\) with \(a,b\in\mathbb Q\), squaring gives \(a^2+6b^2=5\) and \(2ab=2\); then \(ab=1\) and \(a^4-5a^2+6=0\), so \(a^2\in\{2,3\}\), neither a rational square — contradiction. Hence \([\mathbb Q(\alpha):\mathbb Q(\sqrt6)]=2\) (the tower \(\mathbb Q\subsetneq\mathbb Q(\sqrt6)\subsetneq\mathbb Q(\alpha)\) with \(\alpha\) satisfying a quadratic over \(\mathbb Q(\sqrt6)\)), so \([\mathbb Q(\alpha):\mathbb Q]=4\). From \((\alpha^2-5)^2=(2\sqrt6)^2=24\), \(\alpha\) satisfies \(x^4-10x^2+1=0\); a degree-4 monic polynomial vanishing at \(\alpha\) with \([\mathbb Q(\alpha):\mathbb Q]=4\) is the minimal polynomial: \(\boxed{x^4-10x^2+1}\) (irreducible over \(\mathbb Q\) by the degree argument).

**12.20** Primitive element (stated): a finite extension (separable, char \(0\) suffices) is generated by one element. Example as stated: \(\mathbb Q(\sqrt2,\sqrt3)=\mathbb Q(\sqrt2+\sqrt3)\) (12.19). Proof omitted, labelled.
