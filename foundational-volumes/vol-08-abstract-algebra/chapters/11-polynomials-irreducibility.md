# 11. Polynomials: Roots, Factorisation, and Irreducibility over ℚ

**Starting point:** Chapter 9 (division algorithm); Chapter 10 (quotients).

**Destination:** Factor polynomials via the factor theorem, decide irreducibility over \(\mathbb Q\) by rational-root, Eisenstein, and mod-\(p\) tests, and compute polynomial GCDs.

## Readiness check

- **11.R1:** Evaluate \(f(x)=x^3-2x+1\) at \(x=1\); is \(1\) a root?
- **11.R2:** Factor \(x^2-5x+6\) over \(\mathbb Q\).
- **11.R3:** Divide \(x^2+1\) by \(x-1\) in \(\mathbb Q[x]\); what does the remainder tell you?

## 11.1 Roots and the factor theorem

\(\alpha\) is a **root** of \(f\) when \(f(\alpha)=0\). By division by \(x-\alpha\):

\[
f(x)=(x-\alpha)q(x)+f(\alpha).
\]

Hence \(\alpha\) is a root exactly when \((x-\alpha)\mid f(x)\) — the **factor theorem**. Over a field, a polynomial of degree \(n\) has at most \(n\) roots (proved or derived by repeated factoring: each root strips a linear factor; leading coefficients cannot vanish in a domain).

### Worked example: factoring a cubic

\(f(x)=x^3-2x+1\). \(f(1)=0\), so \((x-1)\mid f\). Divide: \(f(x)=(x-1)(x^2+x-1)\). The quadratic has roots \((-1\pm\sqrt5)/2\) — irrational, so over \(\mathbb Q\) the factorisation stops there: \((x-1)(x^2+x-1)\) is the \(\mathbb Q\)-factorisation.

## 11.2 The rational root theorem

For \(f(x)=a_nx^n+\cdots+a_0\in\mathbb Z[x]\), any rational root \(p/q\) in lowest terms satisfies \(p\mid a_0\) and \(q\mid a_n\). Candidate lists are finite — the workhorse test for linear factors over \(\mathbb Q\).

### Worked example: the rational root theorem at work

\(g(x)=2x^3+x^2-2x-1\). Candidates \(p/q\): \(p\in\{\pm1\}\), \(q\in\{1,2\}\): \(\pm1,\pm\tfrac12\). Test: \(g(1)=0\). Divide: \(g(x)=(x-1)(2x^2+3x+1)=(x-1)(2x+1)(x+1)\). Full \(\mathbb Q\)-factorisation with three linear factors. Note \(x^2+x-1\)-type quadratics with no rational root are irreducible over \(\mathbb Q\) (a quadratic factoring over \(\mathbb Q\) must have a rational root).

:::figure factor-tree
Factorisation trees: over \(\mathbb Z\) (hence \(\mathbb Q\)) \(x^4-5x^2+4\) splits completely; over \(\mathbb R\) likewise here, but \(x^2+1\) stops over \(\mathbb R\) and splits only over \(\mathbb C\).
:::

## 11.3 Irreducibility tests

\(f\) is **irreducible** over \(F\) when it cannot be written as a product of two non-constant polynomials in \(F[x]\).

- **Rational-root test (above):** for degrees \(2,3\), no rational root \(\iff\) irreducible over \(\mathbb Q\).
- **Mod \(p\) test (proved or derived from Gauss's lemma, stated).** If \(\bar f\) (coefficients mod \(p\)) is irreducible over \(\mathbb F_p\) and \(\deg\bar f=\deg f\ge1\), then \(f\) is irreducible over \(\mathbb Q\). The proof uses Gauss's lemma (a factorisation over \(\mathbb Q\) clears to one over \(\mathbb Z\), then reduces mod \(p\)); Gauss's lemma itself is **stated without proof** in this book (Exercise 11.17).
- **Eisenstein's criterion (stated, standard proof omitted but short to describe).** If a prime \(p\) divides all coefficients except the leading (\(p\nmid a_n\)), \(p\) does not divide \(a_0\) by \(p^2\), then \(f\) is irreducible over \(\mathbb Q\).

### Worked example: \(x^4+1\) — a caution about the mod-\(p\) test

Mod \(2\): \(x^4+1=(x+1)^4\) in \(\mathbb F_2[x]\) — reducible, so the mod-\(p\) test is inconclusive there. In fact \(x^4+1\) is irreducible over \(\mathbb Q\) (it is the cyclotomic polynomial \(\Phi_8\); the \(\mathbb R\)-factorisation \((x^2+\sqrt2\,x+1)(x^2-\sqrt2\,x+1)\) uses coefficients outside \(\mathbb Q\)). Lesson: a failed test proves nothing — use a test whose hypothesis holds. For \(x^4+2\), Eisenstein with \(p=2\) applies (\(2\) divides \(0,0,0,2\); \(4\nmid2\)), hence irreducible over \(\mathbb Q\).

### Worked example: mod-\(p\) success

\(h(x)=x^3+x+1\) over \(\mathbb F_2\): no roots (\(h(0)=h(1)=1\)), degree \(3\), so irreducible over \(\mathbb F_2\) (a cubic factors only via a linear factor). Lifted: \(x^3+x+1\) is irreducible over \(\mathbb Q\) by the mod-\(2\) test. Same polynomial, two rings — keep the ring named.

## 11.4 GCDs in \(F[x]\) and unique factorisation

\(F[x]\) is Euclidean (division algorithm), hence a PID and a **UFD**: every polynomial factors uniquely into irreducibles up to units (non-zero constants) and order. \(\gcd\) is computed by the Euclidean algorithm with polynomial division, exactly as integers in Chapter 2.

### Worked example: \(\gcd(x^3-1,x^2-1)\) in \(\mathbb Q[x]\)

\(x^3-1=(x-1)(x^2+x+1)\); \(x^2-1=(x-1)(x+1)\). Euclidean algorithm (or common factors) gives \(\gcd=\boxed{x-1}\) (monic). Verify both divisions leave remainder \(0\) against \(x-1\).

## 11.5 Roots of unity warning (boundary case)

\(x^n-1\) splits in \(\mathbb C\) into \(n\) linear factors but over \(\mathbb Q\) its irreducibles are cyclotomic polynomials. Factorisation always depends on the coefficient ring — the single most repeated lesson of this chapter.

## 11.6 Common mistakes

- Declaring \(x^2+x-1\) reducible over \(\mathbb Q\) because it has real roots: real \(\ne\) rational.
- Applying the mod-\(p\) test when \(\bar f\) is reducible and concluding \(f\) reducible over \(\mathbb Q\) (false: \(x^4+1\)).
- Forgetting to check degree preserved mod \(p\) (leading coefficient not divisible by \(p\)).
- Testing Eisenstein with \(p^2\mid a_0\) missed.

## Guided practice

- **11.G1:** Factor \(x^3-6x^2+11x-6\) over \(\mathbb Q\) by finding rational roots.
- **11.G2:** Show \(x^4+2\) is irreducible over \(\mathbb Q\) by Eisenstein, listing the coefficient checks for \(p=2\).

## Chapter summary

Factor theorem turns roots into linear factors. Rational-root candidates are finite. Irreducibility over \(\mathbb Q\) is certified by Eisenstein or by irreducibility mod \(p\) (with Gauss's lemma, stated). \(F[x]\) is a UFD; GCDs come from the Euclidean algorithm. Every verdict names its coefficient ring.

## Independent exercises

### A. Fluency

- **11.01:** Factor \(x^2-5x+6\) over \(\mathbb Q\).
- **11.02:** Is \(1\) a root of \(x^3-2x+1\)? Factor accordingly.
- **11.03:** Rational-root candidates for \(2x^3+x^2-2x-1\): list them; find the root.
- **11.04:** Show \(x^4+2\) irreducible over \(\mathbb Q\) by Eisenstein.
- **11.05:** \(\gcd(x^3-1,x^2-1)\) in \(\mathbb Q[x]\).
- **11.06:** Is \(x^2+x+1\) irreducible over \(\mathbb Q\)? Over \(\mathbb F_2\)? Justify each (roots).

### B. Understanding

- **11.07:** Why does a cubic with no rational root factor irreducibly over \(\mathbb Q\)?
- **11.08:** Explain why mod-\(p\) reducibility of \(\bar f\) does not imply \(f\) reducible over \(\mathbb Q\) (example \(x^4+1\) mod \(2\)).
- **11.09:** A learner calls \(x^2-2\) reducible over \(\mathbb Q\) "because \(\sqrt2\) is a root". Correct the ring language.

### C. Error analysis

- **11.10:** A learner applies Eisenstein to \(x^2+4x+4\) with \(p=2\) (leading coeff \(1\), others divisible by \(2\), \(a_0=4\) divisible by \(4\)). Which hypothesis fails, and is the polynomial irreducible? Factor it.
- **11.11:** A learner concludes \(x^4+1\) reducible over \(\mathbb Q\) from mod-\(2\) reducibility. Refute by statement of the mod-\(p\) test's direction.

### D. Applications

- **11.12:** Factor \(x^4-5x^2+4\) over \(\mathbb Q\) completely; over \(\mathbb R\) state whether more splitting is possible/needed.
- **11.13:** Show \(x^3+x+1\) irreducible over \(\mathbb Q\) via mod \(2\).
- **11.14:** Find \(\gcd(x^4-1,x^3-1)\) in \(\mathbb Q[x]\).

### E. Transfer and review

- **11.15:** Prove a degree-\(n\) polynomial over a field has at most \(n\) roots (induction via factor theorem).
- **11.16:** Prove the rational-root theorem's divisibility claims (sketch: clear denominators, prime dividing \(q\) must divide \(a_n\)-term...).
- **11.17:** State Gauss's lemma precisely; explain its role in the mod-\(p\) test.
- **11.18:** Factor \(6x^2-5x-6\) over \(\mathbb Q\) (rational roots \(\pm\tfrac23,\tfrac32,\ldots\) — test \(\tfrac32\): value?).
- **11.19:** Show \(x^n-1\) has exactly \(n\) roots in \(\mathbb C\) but factorisation over \(\mathbb Q\) has cyclotomic factors; illustrate \(n=4\): \(x^4-1=(x-1)(x+1)(x^2+1)\) over \(\mathbb Q\).

### F. Optional challenge

- **11.20:** Show \(x^4-2\) is irreducible over \(\mathbb Q\), and explain why \((x-1)^4-2\) (expanded) is also irreducible over \(\mathbb Q\) via the shift \(x\mapsto x+1\).

<!-- SOLUTIONS -->

**11.R1** \(f(1)=1-2+1=0\): \(\boxed{\text{yes, root}}\).

**11.R2** \(\boxed{(x-2)(x-3)}\).

**11.R3** \(x^2+1=(x-1)(x+1)+2\): remainder \(\boxed{2}=f(1)\), consistent with factor theorem; \(1\) is not a root.

**11.G1** Test \(1,2,3\): \(f(1)=0\). Divide: \((x-1)(x^2-5x+6)=(x-1)(x-2)(x-3)\). \(\boxed{(x-1)(x-2)(x-3)}\).

**11.G2** Eisenstein \(p=2\) for \(x^4+2\): coefficients \((1,0,0,0,2)\): \(2\) divides all non-leading (\(0,0,0,2\)), \(2\nmid1\), \(4\nmid2\). Hence \(\boxed{\text{irreducible over }\mathbb Q}\).

**11.01** \(\boxed{(x-2)(x-3)}\).

**11.02** \(f(1)=0\), so \(\boxed{(x-1)(x^2+x-1)}\).

**11.03** Candidates \(\pm1,\pm\tfrac12\); \(g(1)=0\): root \(\boxed{1}\); factorisation \((x-1)(2x+1)(x+1)\).

**11.04** Eisenstein \(p=2\) as in G2: irreducible.

**11.05** \(\boxed{x-1}\).

**11.06** Over \(\mathbb Q\): no rational roots (candidates \(\pm1\): values \(3,1\)), degree \(2\): \(\boxed{\text{irreducible over }\mathbb Q}\). Over \(\mathbb F_2\): values at \(0,1\) are \(1,1\): no roots, \(\boxed{\text{irreducible over }\mathbb F_2}\) too.

**11.07** A cubic factoring over \(\mathbb Q\) must have a linear factor (degrees \(1+2\)), whose root is rational. Contrapositive gives irreducibility.

**11.08** The test is one-directional: \(\bar f\) irreducible \(\Rightarrow f\) irreducible. Mod \(2\), \(x^4+1=(x+1)^4\) reducible, yet \(x^4+1\) is irreducible over \(\mathbb Q\) (cyclotomic \(\Phi_8\)). Reducibility mod \(p\) gives no conclusion over \(\mathbb Q\).

**11.09** \(\sqrt2\notin\mathbb Q\), so \((x-\sqrt2)\notin\mathbb Q[x]\): \(x^2-2\) is \(\boxed{\text{irreducible over }\mathbb Q}\) (it splits in \(\mathbb R[x]\) / \(\mathbb R(\sqrt2)[x]\)).

**11.10** \(p^2=4\mid a_0=4\) violates Eisenstein (strict: \(p^2\nmid a_0\) required). Indeed \(x^2+4x+4=(x+2)^2\): reducible. Failed hypothesis, correctly no conclusion — and direct factoring decides.

**11.11** Direction: irreducible mod \(p\) \(\Rightarrow\) irreducible over \(\mathbb Q\). The learner used the converse, which is false (\(x^4+1\)).

**11.12** \(x^4-5x^2+4=(x^2-1)(x^2-4)=(x-1)(x+1)(x-2)(x+2)\) over \(\mathbb Q\); already split over \(\mathbb R\) (all roots real).

**11.13** Mod \(2\) no roots, cubic: irreducible over \(\mathbb F_2\); by mod-\(p\) test irreducible over \(\mathbb Q\).

**11.14** Common roots: \(x=1\) only (roots of unity common: \(1\) iff orders \(4,3\) gcd \(1\)). \(\gcd=\boxed{x-1}\). (Euclidean algorithm confirms.)

**11.15** Induction: root \(\alpha\) gives \((x-\alpha)\) factor with lower-degree quotient; quotient has at most \(n-1\) roots; distinct roots of \(f\) beyond \(\alpha\) are roots of quotient.

**11.16** Root \(p/q\) in lowest terms: \(a_np^n+a_{n-1}p^{n-1}q+\cdots+a_0q^n=0\). Every term except \(a_np^n\) is divisible by \(q\), so \(q\mid a_np^n\); since \(\gcd(p,q)=1\), Euclid's lemma (2.15, applied repeatedly) gives \(q\mid a_n\). Symmetrically every term except \(a_0q^n\) is divisible by \(p\), so \(p\mid a_0q^n\) and hence \(p\mid a_0\). ∎ (Sketch: the coprimality step is where lowest terms is used.)

**11.17** Gauss's lemma: the product of primitive polynomials in \(\mathbb Z[x]\) is primitive; consequently a primitive polynomial in \(\mathbb Z[x]\) that factors over \(\mathbb Q\) also factors over \(\mathbb Z\) (into primitive factors, up to units \(\pm1\)). Role: a \(\mathbb Q\)-factorisation of primitive (e.g. monic) \(f\) gives a \(\mathbb Z\)-factorisation, which reduces mod \(p\) to an \(\mathbb F_p\)-factorisation of \(\bar f\); contrapositive is the mod-\(p\) test. Stated, not proved, in this book.

**11.18** Test \(\tfrac32\): \(6\cdot\tfrac94-5\cdot\tfrac32-6=\tfrac{54}{4}-\tfrac{15}{2}-6=13.5-7.5-6=0\). Root \(\tfrac32\). Other root: sum \(=5/6\): \(\tfrac32+r=5/6\Rightarrow r=-2/3\). Factorisation \(\boxed{(2x-3)(3x+2)}\) up to unit.

**11.19** Over \(\mathbb Q\): \(x^4-1=(x-1)(x+1)(x^2+1)\) with \(x^2+1\) irreducible over \(\mathbb Q\). Over \(\mathbb C\): \(x^2+1=(x-i)(x+i)\): four linear factors. Ring determines factorisation.

**11.20** \(x^4-2\): Eisenstein \(p=2\) directly. Shifting \(x\mapsto x+1\) is an automorphism of \(\mathbb Q[x]\) (inverse shift by \(-1\)), so factorisations correspond bijectively: \((x-1)^4-2\) is irreducible iff \(x^4-2\) is (apply Eisenstein to \(x^4-2\) *after* the shift — i.e. in the variable \(y=x-1\) — then transport the verdict back).
