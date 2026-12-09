# 4. Sequences and Limits

**Starting point:** \(\varepsilon\)-\(N\) language (Ch. 1), Archimedean property (Ch. 3).

**Destination:** Prove limits from the definition, use limit algebra, squeeze, and monotone convergence; identify divergent sequences correctly.

## Readiness check

- **4.R1:** Prove \(1/n\to0\) in one line from Archimedean.
- **4.R2:** Does \(a_n\to0\) follow from \(a_n>0\) for all \(n\)? Give a counterexample or proof.
- **4.R3:** State squeeze theorem precisely.

## 4.1 Definition and basic facts (proved)

\(a_n\to L\) iff \(\forall\varepsilon>0\,\exists N\,\forall n\ge N:\ |a_n-L|<\varepsilon\). Facts: uniqueness of limit; convergent \(\Rightarrow\) bounded (§1.2); \(\liminf/\limsup\) deferred to Ch. 5.

**Algebra of limits (proved).** If \(a_n\to A,\ b_n\to B\) then \(a_n+b_n\to A+B\), \(a_nb_n\to AB\), \(a_n/b_n\to A/B\) if \(B\ne0\) and \(b_n\ne0\). Proofs use \(\varepsilon/2\) splitting and boundedness of convergent sequences; product proof: \(|a_nb_n-AB|\le|a_n||b_n-B|+|B||a_n-A|\), bound \(|a_n|\) by \(M\) (boundedness), then choose \(N\) for \(\varepsilon/(M+|B|+1)\).

### Worked example: \((3n+1)/(n+2)\to3\)

\(\bigl|\frac{3n+1}{n+2}-3\bigr|=\frac{5}{n+2}<\varepsilon\) iff \(n+2>5/\varepsilon\). Given \(\varepsilon>0\), Archimedean gives \(N>5/\varepsilon\); then \(n\ge N\) implies the bound. Note: we solve for \(N\) *after* simplifying the difference — the standard workflow.

:::figure sequence-convergence
\(1/n\to0\): the \(\varepsilon\)-band eventually contains the whole tail. Convergence is a tail property; finitely many terms are irrelevant.
:::

## 4.2 Squeeze and standard limits

**Squeeze (proved):** \(a_n\le b_n\le c_n\) for large \(n\), \(a_n,c_n\to L\Rightarrow b_n\to L\). Standard limits (proved from \(1/n\to0\) and Bernoulli): \(r^n\to0\) if \(|r|<1\); \(n r^n\to0\) if \(|r|<1\); \(\sqrt n/n\to0\) via \(0\le\sqrt n/n=1/\sqrt n\).

:::figure oscillating-sequence
\((-1)^n(1-1/(n+2))\) has terms arbitrarily close to both \(1\) and \(-1\); the tail never fits in any band of radius \(<1/2\). It diverges — squeeze fails because even/odd subsequences have different limits (Ch. 5).
:::

**Monotone convergence (proved from completeness).** Increasing and bounded above \(\Rightarrow\) converges to \(\sup\). Proof: let \(L=\sup\{a_n\}\); given \(\varepsilon>0\), some \(a_N>L-\varepsilon\); monotonicity gives \(L-\varepsilon<a_n\le L\) for \(n\ge N\). Decreasing bounded below analogous with \(\inf\).

### Boundary cases and a second worked example

**Second worked example (direct \(\varepsilon\)-\(N\) with a twist).** Prove \(a_n=\frac{n^2+3n}{n^2+1}\to1\). Difference: \(\frac{n^2+3n}{n^2+1}-1=\frac{3n-1}{n^2+1}\). Bound numerator and denominator: for \(n\ge1\), \(0<\frac{3n-1}{n^2+1}<\frac{3n}{n^2}=\frac3n\). Given \(\varepsilon>0\) choose \(N>3/\varepsilon\); then \(n\ge N\) gives \(|a_n-1|<3/n\le3/N<\varepsilon\). The two-step bound (crude then \(\varepsilon\)-\(N\)) is the professional pattern: simplify first, estimate second.

**Boundary cases.** (i) \(a_n\) with \(a_1\) wild but tail convergent: limit ignores finite heads (shift invariance Ex. 4.16). (ii) \(|r|=1,r\ne1\): \(r^n\) does not tend to \(0\) (modulus stays \(1\)); squeeze with \(|r|^n\) fails correctly. (iii) Monotone convergence needs boundedness: \(a_n=n\) increasing unbounded diverges to \(+\infty\) (negation: \(\exists M=0\) tail exceeds). (iv) Limit \(L\) can be irrational while every \(a_n\) is rational (\(1/n\) approximations to \(0\) are rational; decimal truncations of \(\sqrt2\) converge to \(\sqrt2\)) — completeness is what allows the limit to exist in \(\mathbb{R}\).

### Guided practice

- **4.G1:** Prove \((-1)^n/n\to0\) using squeeze with \(\pm1/n\).
- **4.G2:** Prove \((2n^2+1)/(n^2+3)\to2\), simplifying the difference first.

## Chapter summary

Limits are \(\varepsilon\)-\(N\) statements about tails. Algebra rules, squeeze, and monotone convergence cover most computations; \(1/n\to0\) plus Bernoulli generates the standard limits. Divergence is proved by exhibiting infinitely many terms outside some band (negation, Ch. 1).

## Independent exercises

### A. Fluency

- **4.01:** Prove \(1/n^2\to0\) directly.
- **4.02:** Prove \(a_n=(n+5)/(2n)\to1/2\).
- **4.03:** Show \(a_n=2+(-1)^n/n\to2\).
- **4.04:** Does \(a_n=1+1/n\) for even \(n\), \(a_n=2+1/n\) for odd \(n\) converge? Justify.
- **4.05:** Prove \(|r|^n\to0\) for \(|r|<1\) is equivalent to \(r^n\to0\) (squeeze).
- **4.06:** Give \(N\) explicitly for \(|1/n-0|<0.001\).

### B. Understanding

- **4.07:** Why does boundedness not imply convergence? Give two examples (one oscillating, one with two limit points via subsequences).
- **4.08:** State monotone convergence and identify exactly where completeness enters.
- **4.09:** A sequence with \(a_n\to0\) has \(a_n>0\) always — is positivity preserved in limits generally? Discuss \(\ge0\) vs \(>0\).

### C. Error analysis

- **4.10:** Error: "\(a_n=(-1)^n\) tends to \(0\) because \(|a_n|\) averages out." Refute via negation with \(\varepsilon=1/2\).
- **4.11:** Error: applying the product rule to \(n\cdot(1/n)\) to conclude something about \(n\to\infty\). Identify the false hypothesis.

### D. Applications

- **4.12:** Show \(\sqrt n/n\to0\) by squeeze.
- **4.13:** Prove \((1+1/n)^n\) is bounded above by \(3\) using the binomial expansion and the crude bound \(1/k!\le1/2^{k-1}\) for \(k\ge1\).
- **4.14:** Prove \(a_n=\frac{3n^2-2}{n^2+5n}\to3\).

### E. Transfer and review

- **4.15:** Prove: if \(a_n\to L\) then \(|a_n|\to|L|\) (reverse triangle, Ch. 2).
- **4.16:** Prove the shift: \(a_n\to L\iff a_{n+k}\to L\) for fixed \(k\).
- **4.17:** Prove \(n/(n^2+1)\to0\) without squeeze (direct \(\varepsilon\)-\(N\)).
- **4.18:** Show \(a_n=\sin(n)/n\to0\) given \(|\sin|\le1\).

### F. Optional challenge

- **4.19:** Prove \(r^n\to0\) (\(|r|<1\)) from Bernoulli: write \(|r|=1/(1+h)\), \((1+h)^n\ge1+nh\).
- **4.20:** Prove: \(a_n\to L\) and \(b_n\to L\) with \(a_n\le b_n\) eventually does not force \(a_n=b_n\) eventually — give example and explain why limits still coincide.

<!-- SOLUTIONS -->

**4.R1** Given \(\varepsilon>0\), choose \(N>1/\varepsilon\); \(n\ge N\Rightarrow 1/n\le1/N<\varepsilon\).

**4.R2** No: constant \(a_n=1>0\) does not tend to \(0\).

**4.R3** If \(a_n\le b_n\le c_n\) eventually and \(a_n,c_n\to L\) then \(b_n\to L\).

**4.G1** \(-1/n\le(-1)^n/n\le1/n\) (check parity cases), both bounds \(\to0\); squeeze.

**4.G2** Difference \(=\frac{2n^2+1}{n^2+3}-2=\frac{-5}{n^2+3}\), absolute \(<5/n^2<\varepsilon\) for \(n>\sqrt{5/\varepsilon}\).

**4.01** \(0<1/n^2\le1/n<\varepsilon\) for \(n>1/\varepsilon\).

**4.02** Difference \(=(n+5)/(2n)-1/2=5/(2n)\); \(< \varepsilon\) for \(n>5/(2\varepsilon)\).

**4.03** \(2-1/n\le a_n\le2+1/n\); squeeze.

**4.04** No: even terms \(\to1\), odd terms \(\to2\); for \(\varepsilon=1/4\) no tail fits in one band. Divergence.

**4.05** \(-|r|^n\le r^n\le|r|^n\) since \(r^n\) is \(\pm|r|^n\); squeeze with \(|r|^n\to0\).

**4.06** Any \(N>1000\); e.g. \(N=1001\).

**4.07** \((-1)^n\) bounded, divergent. \(a_n=0\) even, \(1\) odd: bounded, subsequences \(\to0\) and \(\to1\).

**4.08** Increasing bounded \(\Rightarrow\to\sup\): completeness supplies \(\sup\) in \(\mathbb{R}\); proof §4.2.

**4.09** Non-strict inequalities pass to limits (\(a_n\ge0\Rightarrow L\ge0\)); strict \(>0\) does not: \(1/n>0\to0\).

**4.10** Negation: \(\exists\varepsilon=1/2\,\forall N\,\exists n\ge N:\ |(-1)^n|\ge1/2\). True: every term has \(|\cdot|=1\). So hypothesis of "for all large \(n\)" fails.

**4.11** \(n\not\to\) finite limit; the algebra rules require both sequences convergent (finite limits). Product rule inapplicable.

**4.12** \(0\le\sqrt n/n=1/\sqrt n\), and \(1/\sqrt n\to0\) directly: \(1/\sqrt n<\varepsilon\iff n>1/\varepsilon^2\). (Note \(1/\sqrt n\le1/n\) is false for \(n>1\); squeeze with \(0\) and \(1/\sqrt n\) instead.)

**4.13** Binomial: \((1+1/n)^n=\sum_{k=0}^n\binom{n}{k}n^{-k}\le\sum_{k=0}^n1/k!\le1+1+1/2+1/4+\cdots<3\) using \(k!\ge2^{k-1}\). Hence bounded.

**4.14** Difference: \(\frac{3n^2-2}{n^2+5n}-3=\frac{-15n-2}{n^2+5n}\), absolute \(\le(15n+2)/n^2\le17/n\) for \(n\ge1\); \(<\varepsilon\) for \(n>17/\varepsilon\).

**4.15** \(\bigl||a_n|-|L|\bigr|\le|a_n-L|\to0\); given \(\varepsilon\), choose \(N\) for \(|a_n-L|<\varepsilon\).

**4.16** Tail property: shifting by fixed \(k\) changes only finitely many initial comparisons; \(N\) adjusts by \(k\).

**4.17** \(0\le n/(n^2+1)<1/n<\varepsilon\) for \(n>1/\varepsilon\): indeed \(n/(n^2+1)\le1/n\iff n^2\le n^2+1\), true for all \(n\).

**4.18** \(-1/n\le\sin n/n\le1/n\); squeeze.

**4.19** \(|r|^n=1/(1+h)^n\le1/(1+nh)<1/(nh)\to0\).

**4.20** Example \(a_n=0,\ b_n=1/n\): \(a_n\le b_n\), both \(\to0\), never equal for finite \(n\) ( \(b_n>0\) ). Limits coincide by hypothesis, not by equality.
