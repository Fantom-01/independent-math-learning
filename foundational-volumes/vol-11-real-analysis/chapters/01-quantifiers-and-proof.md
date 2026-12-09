# 1. Quantifiers, Logic, and Proof for Analysis

**Starting point:** Propositional logic, implication, and elementary proof from Volume 4; informal limits from Volume 7.

**Destination:** Negate quantified statements correctly, choose direct proof, contrapositive, contradiction, and induction appropriately, and read an \(\varepsilon\)-\(N\) statement fluently.

## Readiness check

- **1.R1:** Negate: "For every \(\varepsilon>0\) there is \(N\) such that for all \(n\ge N\), \(|a_n-L|<\varepsilon\)."
- **1.R2:** Is the implication "\(|a_n-L|\to0 \Rightarrow a_n\to L\)" proved by its converse? Explain.
- **1.R3:** State the induction principle and what \(P(1)\) and \(P(k)\Rightarrow P(k+1)\) give.

## 1.1 Quantifiers and negation

Analysis statements are quantified inequalities. The symbols \(\forall\) ("for all") and \(\exists\) ("there exists") bind variables, and **order matters**: \(\forall\varepsilon\,\exists N\) allows \(N\) to depend on \(\varepsilon\); \(\exists N\,\forall\varepsilon\) does not. Negation flips each quantifier and negates the innermost predicate (De Morgan for quantifiers):
\(\neg(\forall x\,P(x))=\exists x\,\neg P(x)\) and \(\neg(\exists x\,P(x))=\forall x\,\neg P(x)\).

### Worked example: negating convergence

\(a_n\to L\) means \(\forall\varepsilon>0\,\exists N\,\forall n\ge N:\ |a_n-L|<\varepsilon\). Its negation is \(\exists\varepsilon>0\,\forall N\,\exists n\ge N:\ |a_n-L|\ge\varepsilon\): some fixed positive gap is escaped infinitely often. Note \(\ge\), not \(>\): negating \(<\) gives \(\ge\). This negated form is exactly what a proof by contradiction assumes.

:::figure sup-inf-interval
Negating a quantified claim produces a witness claim. The number \(1=\sup(0,1)\) is an upper bound that no smaller number beats — the pattern \(\forall\) bounds, \(\exists\) better approximations, used throughout the book.
:::

## 1.2 Proof methods

**Direct proof:** assume hypotheses, derive conclusion. **Contrapositive:** prove \(\neg Q\Rightarrow\neg P\) to get \(P\Rightarrow Q\). **Contradiction:** assume \(P\land\neg Q\), derive a falsehood. **Induction:** prove \(P(1)\) and \(P(k)\Rightarrow P(k+1)\); conclude \(\forall n\ge1\,P(n)\). Strong induction assumes all \(P(1),\dots,P(k)\).

Contrapositive is not proof by contradiction, though they share flavour: contrapositive never assumes \(P\). Choose contradiction when the negation gives a concrete witness (as above); choose contrapositive when \(\neg Q\) is easier to handle than \(Q\).

### Worked example: contrapositive with inequalities

Claim: if \(a_n\to\infty\) is false in the strong sense \(\exists M\,\forall n\,a_n\le M\) (bounded above), then not \(a_n\to L\) for any finite \(L\). Contrapositive direction in practice: if \(a_n\to L\) then \((a_n)\) is bounded. Proof: take \(\varepsilon=1\); beyond some \(N\), \(|a_n-L|<1\), so \(|a_n|\le|L|+1\); finitely many early terms are bounded by their maximum. Hence convergent implies bounded — proved directly, and its negation (unbounded \(\Rightarrow\) divergent-or-infinite) is the contrapositive.

## 1.3 The \(\varepsilon\)-\(N\) and \(\varepsilon\)-\(\delta\) templates

Every limit proof in this book has the same skeleton: *given* \(\varepsilon>0\), *produce* \(N\) (or \(\delta\)) from \(\varepsilon\), *then verify* the inequality for all larger indices (or all \(x\) in range). You may not choose \(\varepsilon\); the adversary does. Your \(N\) may depend on \(\varepsilon\) and on fixed data (\(L\), the sequence), never on \(n\) itself.

Common mistakes: (1) choosing \(\varepsilon\); (2) letting \(N\) depend on \(n\); (3) proving existence of *some* \(n\) with \(|a_n-L|<\varepsilon\) instead of *all* \(n\ge N\) (that is a liminf-type statement, weaker); (4) forgetting the finitely many initial terms when bounding.

:::figure quantifier-band
For \(a_n=1/n\to0\) and \(\varepsilon=1/8\), any \(N>8\) works: every term from \(N\) on lies in the band \(|a_n|<1/8\). The definition demands all large \(n\), not one lucky \(n\).
:::

### Boundary cases and a second worked example

**Second worked example (negation in \(\delta\)-\(\varepsilon\) order).** Statement: \(f(x)\to L\) as \(x\to a\) means \(\forall\varepsilon>0\,\exists\delta>0\,\forall x:\ 0<|x-a|<\delta\Rightarrow|f(x)-L|<\varepsilon\). Its negation is \(\exists\varepsilon>0\,\forall\delta>0\,\exists x:\ 0<|x-a|<\delta\ \text{and}\ |f(x)-L|\ge\varepsilon\). Note \(0<|x-a|\) survives negation unchanged (it is part of the hypothesis being negated as a whole implication \(P\Rightarrow Q\) becomes \(P\land\neg Q\)). Dropping the \(0<\) is a common error: points \(x=a\) are exempted by the limit definition, so a counterexample sequence must use \(x\ne a\).

**Boundary cases.** (i) \(\varepsilon=0\) is never allowed in limit definitions (quantifier is \(\varepsilon>0\)); allowing it would force equality. (ii) \(N\) must be a natural number: from a real bound \(X\) take any integer \(N>X\), existence by Archimedean (Ch. 3) — choosing \(N=X\) when \(X\notin\mathbb{N}\) is meaningless but harmless if cleaned to \(\lceil X\rceil\). (iii) In \(\exists N\forall\varepsilon\) (Ex. 1.05) the conclusion is eventual constancy \(a_n=L\); this is the sharpest way to feel quantifier order.

### Guided practice

- **1.G1:** Negate: "For every \(\delta>0\) there exists \(x\) with \(|x-x_0|<\delta\) and \(|f(x)-f(x_0)|\ge\varepsilon\)" for fixed \(\varepsilon>0\). State the result in words.
- **1.G2:** Prove by induction that \(\sum_{k=1}^{n}k=n(n+1)/2\), showing base, step, and conclusion explicitly.

## Chapter summary

Quantifier order and correct negation are the grammar of analysis. Direct proof, contrapositive, contradiction, and induction are distinct tools; contradiction is efficient when the negated conclusion supplies a witness. Every \(\varepsilon\)-proof begins "let \(\varepsilon>0\) be given" and ends by verifying the bound for *all* sufficiently large indices.

## Independent exercises

### A. Fluency

- **1.01:** Negate \(\forall\varepsilon>0\,\exists\delta>0\,\forall x:\ |x-x_0|<\delta\Rightarrow |f(x)-f(x_0)|<\varepsilon\).
- **1.02:** Write in words: \(\exists M\,\forall n\,\exists\) at least one \(k>n\) with \(a_k>M\) (unbounded above along a subsequence).
- **1.03:** Prove by induction \(2^n>n\) for all \(n\ge1\).
- **1.04:** State the contrapositive of "if \(a_n\to L\) then \((a_n)\) is bounded".
- **1.05:** Is \(\exists N\,\forall\varepsilon>0\,\forall n\ge N:\ |a_n|<\varepsilon\) equivalent to \(a_n\to0\)? Justify in one line.
- **1.06:** Negate: "there is \(N\) such that for all \(n\ge N\), \(a_n\ge0\)".

### B. Understanding

- **1.07:** Explain why \(\forall\varepsilon\,\exists N\) is weaker than \(\exists N\,\forall\varepsilon\) using \(a_n=1/n\).
- **1.08:** When is proof by contradiction preferable to the contrapositive here? Give the criterion used in §1.2.
- **1.09:** A student proves \(a_n\to0\) by showing for each \(k\) some \(n\) has \(|a_n|<1/k\). What is wrong?

### C. Error analysis

- **1.10:** Identify the error: "Negation of \(|a_n-L|<\varepsilon\) is \(|a_n-L|>\varepsilon\)."
- **1.11:** A "proof" chooses \(\varepsilon=0.001\) and finds \(N\). Correct its quantifier error.

### D. Applications

- **1.12:** Formalise " \(f(x)=x^2\) is continuous at \(0\)" with quantifiers, then verify it for given \(\varepsilon\) by exhibiting \(\delta=\sqrt\varepsilon\).
- **1.13:** Formalise " \(( (-1)^n )\) does not converge to \(0\)" via the negation from §1.1, with \(\varepsilon=1/2\).
- **1.14:** Prove by induction that \(a_n=1+1/2+\cdots+1/2^{n-1}=2-1/2^{n-1}\).

### E. Transfer and review

- **1.15:** Prove the contrapositive form: if \((a_n)\) is unbounded above then \(a_n\not\to L\) for any finite \(L\).
- **1.16:** Prove Bernoulli's inequality \((1+x)^n\ge1+nx\) for \(x>-1\) by induction.
- **1.17:** Show \(\forall\varepsilon>0\,\exists N\,\forall n\ge N:\ |1/n|<\varepsilon\) by taking \(N\) to be any integer \(>1/\varepsilon\) (Archimedean existence assumed; proved in Ch. 3).
- **1.18:** Negate " \(f\) is uniformly continuous on \(S\)": \(\forall\varepsilon>0\,\exists\delta>0\,\forall x,y\in S:\ |x-y|<\delta\Rightarrow|f(x)-f(y)|<\varepsilon\).

### F. Optional challenge

- **1.19:** Prove by strong induction that every \(n\ge2\) is prime or a product of primes.
- **1.20:** Show convergence is unique: if \(a_n\to L\) and \(a_n\to M\) then \(L=M\), by contradiction with \(\varepsilon=|L-M|/3\) (handle \(L=M\) separately).

<!-- SOLUTIONS -->

**1.R1** \(\exists\varepsilon>0\,\forall N\,\exists n\ge N:\ |a_n-L|\ge\varepsilon\).

**1.R2** No. The converse is \(a_n\to L\Rightarrow |a_n-L|\to0\), a different statement; proving the converse does not prove the original (affirming the consequent).

**1.R3** Base \(P(1)\); step \(P(k)\Rightarrow P(k+1)\); conclusion \(\forall n\ge1\,P(n)\).

**1.G1** \(\forall\delta>0\,\forall x:\ |x-x_0|<\delta\Rightarrow |f(x)-f(x_0)|<\varepsilon\): however close \(x\) is to \(x_0\), the value stays within \(\varepsilon\) — continuity at \(x_0\).

**1.G2** Base \(n=1\): \(1=1\cdot2/2\). Step: if true for \(k\), sum to \(k+1\) is \(k(k+1)/2+(k+1)=(k+1)(k+2)/2\). Hence all \(n\).

**1.01** \(\exists\varepsilon>0\,\forall\delta>0\,\exists x:\ |x-x_0|<\delta\ \text{and}\ |f(x)-f(x_0)|\ge\varepsilon\).

**1.02** Arbitrarily far out there are terms exceeding any bound: \(\sup\) of tails is \(+\infty\).

**1.03** Base \(2^1>1\). Step \(2^{k+1}=2\cdot2^k>2k\ge k+1\) for \(k\ge1\).

**1.04** If \((a_n)\) is unbounded then \(a_n\not\to L\) for every finite \(L\).

**1.05** No, not equivalent. The \(\exists N\forall\varepsilon\) form is strictly stronger: it forces \(a_n=0\) for all \(n\ge N\) (take \(\varepsilon\to0\)). Counterexample to converse: \(1/n\to0\) in the \(\forall\varepsilon\exists N\) sense, but no single \(N\) works for all \(\varepsilon\) since \(a_N=1/N\ne0\).

**1.06** \(\forall N\,\exists n\ge N:\ a_n<0\): negative terms occur arbitrarily far out.

**1.07** \(\forall\varepsilon\exists N\) lets \(N\) grow as \(\varepsilon\) shrinks (for \(1/n\), \(N>1/\varepsilon\)); \(\exists N\forall\varepsilon\) freezes one \(N\) for all \(\varepsilon\), forcing \(a_n=0\) eventually.

**1.08** When \(\neg Q\) provides a concrete witness/object to work with (e.g. a fixed \(\varepsilon_0\) escaped infinitely often); contrapositive when \(\neg Q\) is a tractable hypothesis but no witness is produced.

**1.09** That shows \(\liminf|a_n|=0\) (terms come arbitrarily close infinitely often), not that *all* large terms are close. \((-1)^n\) itself is not the example; \(a_n=1\) if \(n\) odd, \(1/n\) if \(n\) even satisfies the student's property but does not tend to \(0\).

**1.10** Negation of \(<\) is \(\ge\). Using \(>\) omits the equality case \(|a_n-L|=\varepsilon\), so the "negation" is weaker than the true negation.

**1.11** \(\varepsilon\) is universally quantified; a proof must work for arbitrary given \(\varepsilon>0\), producing \(N(\varepsilon)\). Fixing \(\varepsilon=0.001\) proves only that one instance.

**1.12** \(\forall\varepsilon>0\,\exists\delta>0\,\forall x:\ |x|<\delta\Rightarrow x^2<\varepsilon\). Take \(\delta=\sqrt\varepsilon\); then \(|x|<\delta\) gives \(x^2<\varepsilon\).

**1.13** Suppose \((-1)^n\to0\). Take \(\varepsilon=1/2\) in the negation form: need eventually \(|(-1)^n|<1/2\), but \(|(-1)^n|=1\) for all \(n\) — contradiction.

**1.14** Induction: base \(n=1\): \(1=2-1\). Step adds \(1/2^k\): \(2-1/2^{k-1}+1/2^k=2-1/2^k\).

**1.15** This is exactly the contrapositive of §1.2's theorem (convergent \(\Rightarrow\) bounded). Directly: if \(a_n\to L\) then bounded, contradiction with unbounded.

**1.16** Base equality. Step: \((1+x)^{k+1}=(1+x)^k(1+x)\ge(1+kx)(1+x)=1+(k+1)x+kx^2\ge1+(k+1)x\) since \(1+x>0\) and \(kx^2\ge0\).

**1.17** Given \(\varepsilon>0\), choose integer \(N>1/\varepsilon\). For \(n\ge N\), \(0<1/n\le1/N<\varepsilon\).

**1.18** \(\exists\varepsilon>0\,\forall\delta>0\,\exists x,y\in S:\ |x-y|<\delta\ \text{and}\ |f(x)-f(y)|\ge\varepsilon\).

**1.19** Strong induction: \(2\) is prime. For \(k+1\): if prime done; else \(k+1=ab\) with \(1<a,b\le k\), each prime/product by strong hypothesis, hence so is the product.

**1.20** If \(L\ne M\) put \(\varepsilon=|L-M|/3>0\). For large \(n\), both \(|a_n-L|,|a_n-M|<\varepsilon\), so \(|L-M|\le|a_n-L|+|a_n-M|<2\varepsilon<|L-M|\), contradiction. Hence \(L=M\).
