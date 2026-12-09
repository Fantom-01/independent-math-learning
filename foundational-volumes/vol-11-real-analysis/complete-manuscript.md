# Real Analysis

**Volume 11 · Mathematics for Independent Learners**

## How to use this book

Calculus (Volume 7) taught you to compute limits, derivatives, and integrals of well-behaved functions. Real analysis asks why those computations are justified: what a limit *is*, why a continuous function on a closed interval attains a maximum, why a bounded monotone sequence converges, and exactly which properties of the real numbers — beyond the field operations — make the theory work. The short answer, proved repeatedly in this book, is **completeness**: every nonempty set of reals bounded above has a least upper bound. Almost every deep theorem here is completeness in disguise.

The route is deliberate. Chapters 1–3 are foundations: quantifiers and proof, the ordered-field axioms, and suprema. Chapters 4–8 build sequences, series, topology of \(\mathbb{R}\), and continuity. Chapters 9–12 treat uniform continuity and the extreme/intermediate value theorems, differentiability, mean value theorems, and Taylor's theorem. Chapters 13–14 construct the Riemann integral and the Fundamental Theorem. Chapters 15–16 treat uniform convergence, power series, and a brief metric-space perspective.

### Prerequisites

Use logic and proof from Volume 4, functions and informal limits, derivatives, integrals, and series from Volume 7, and algebra of inequalities from Volume 2. No prior analysis is assumed; every definition needed is introduced before use. Where a calculus fact from Volume 7 is reused, it is restated with hypotheses.

### The route through the book

- **Chapters 1–3:** quantifiers, negation, direct/contradiction/induction proofs; field and order axioms, absolute value; supremum, infimum, Archimedean property, density of rationals.
- **Chapters 4–5:** sequence limits (\(\varepsilon\)-\(N\)), algebra of limits, squeeze, monotone convergence, subsequences, Cauchy criterion, Bolzano–Weierstrass.
- **Chapters 6–7:** series, absolute vs conditional convergence, comparison/ratio/root/Alexander tests with proofs or labels; open/closed sets, limit points, compactness, Heine–Borel.
- **Chapters 8–12:** continuity and discontinuities, composition; uniform continuity, IVT, EVT, Darboux (labelled); differentiability, MVT family, Taylor with remainder, L'Hôpital (labelled scope).
- **Chapters 13–16:** Darboux upper/lower integrals, integrability criteria, FTC; uniform convergence and termwise operations; power series radii; metric spaces in brief.

### How to study

Analysis is proof-reading and proof-writing, not only computation. For every statement, practise three moves: (1) negate it correctly by flipping quantifiers; (2) test it on boundary cases (\(0\), endpoints, unbounded domains, \((-1)^n\)); (3) name the theorem you invoke and check its hypotheses. Worked examples show the \(\varepsilon\)-\(\delta\) bookkeeping explicitly; exercises ask you to reproduce it with different constants. A solution that says "clearly" where an estimate is needed is incomplete — in this book, estimates are written.

### Questions, solutions, and navigation

Every indexed question has a solution after all chapters and the reference. Click a question label to visit its solution; click the solution label to return. For example, **4.R1** is a readiness check, **4.G1** guided practice, and **4.12** Independent Exercise 12 of Chapter 4. The contents contain actual PDF page numbers, and bookmarks provide further navigation.

### Conventions and proof-status labels

- \(\mathbb{R}\) is assumed to satisfy the completeness axiom (Chapter 2); \(\mathbb{Q}\) does not, and the failure is exhibited, not merely asserted.
- Every theorem used without proof is labelled **Stated without proof** (or **Stated — proof omitted, see references**) with full hypotheses. Theorems proved here say so. No circular appeals: e.g. Taylor's theorem is proved from Cauchy's MVT, which is proved from Rolle's theorem.
- Diagrams are computed from the functions named and illustrate; they never substitute for proof. "Schematic" diagrams are flagged in captions.
- \(a_n\to a\) means the \(\varepsilon\)-\(N\) definition; index sequences are strictly increasing unless stated.

### What this volume does—and does not—promise

It gives a first rigorous course: completeness, sequences and series, topology of \(\mathbb{R}\), continuity, differentiability, Riemann integration, uniform convergence, and power series, each with definitions before use, proofs where feasible, boundary cases, and counterexamples. It does not develop Lebesgue measure/integration, functional analysis, or several-variable analysis (Volume 10). Deep results beyond reach — e.g. the full Heine–Borel proof is sketched, Baire category is stated — are labelled honestly.

### Common mistakes this book trains you to avoid

Negating "\(\forall\varepsilon>0\,\exists N\)" incorrectly; assuming every bounded set attains its supremum; inferring convergence from terms tending to zero; interchanging limits without uniform convergence; applying MVT without continuity on \([a,b]\) and differentiability on \((a,b)\); and treating Riemann integrability of \(f\) as requiring continuity. Each chapter names its own traps.


---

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



---

# 2. Ordered Fields, Absolute Value, and Completeness

**Starting point:** Field operations on \(\mathbb{Q}\) and \(\mathbb{R}\) (Volume 2); quantifiers (Chapter 1).

**Destination:** State the field, order, and completeness axioms; use absolute-value algebra; exhibit why \(\mathbb{Q}\) fails completeness while \(\mathbb{R}\) does not.

## Readiness check

- **2.R1:** List the field axioms you use when solving \(2x+3=7\).
- **2.R2:** Show \(|a+b|\le|a|+|b|\) fails to be an equality in general by an example.
- **2.R3:** Is \(\{x\in\mathbb{Q}:x^2<2\}\) bounded above in \(\mathbb{Q}\)? Does it have a least upper bound in \(\mathbb{Q}\)?

## 2.1 Field axioms (stated)

A **field** is a set with \(+,\cdot\) satisfying: associativity and commutativity of each; distributivity \(a(b+c)=ab+ac\); identities \(0,1\) (\(1\ne0\)); additive inverses; multiplicative inverses for \(a\ne0\). \(\mathbb{Q}\) and \(\mathbb{R}\) are fields. No order information yet: the same field axioms hold in \(\mathbb{C}\), where no compatible order exists (Ch. 14, Vol. 14 context).

## 2.2 Order axioms and absolute value

An **ordered field** adds a total order \(<\) compatible with \(+\): \(a<b\Rightarrow a+c<b+c\); and with \(\cdot\): \(0<a\) and \(0<b\Rightarrow 0<ab\). Consequences proved from these: \(0<1\); squares are \(\ge0\); trichotomy; transitivity. Absolute value: \(|x|=x\) if \(x\ge0\), \(-x\) if \(x<0\).

Key facts (each a short case proof): \(||a|-|b||\le|a-b|\le|a|+|b|\); \(|ab|=|a||b|\); \(|a|<|b|\Rightarrow\) bounds; \(|x|<\varepsilon\iff-\varepsilon<x<\varepsilon\).

### Worked example: reverse triangle inequality

\(|a|=|(a-b)+b|\le|a-b|+|b|\), so \(|a|-|b|\le|a-b|\); swapping \(a,b\) gives \(|b|-|a|\le|a-b|\); combine: \(\bigl||a|-|b|\bigr|\le|a-b|\). This is used constantly to transfer closeness of numbers to closeness of their absolute values.

## 2.3 Completeness: the axiom that defines \(\mathbb{R}\)

**Completeness axiom.** Every nonempty subset of \(\mathbb{R}\) bounded above has a least upper bound (supremum) in \(\mathbb{R}\).

\(\mathbb{Q}\) satisfies field and order axioms but **not** completeness: \(S=\{x\in\mathbb{Q}:x>0,\ x^2<2\}\) is bounded above (by \(2\)) in \(\mathbb{Q}\), but has no least upper bound in \(\mathbb{Q}\) — any rational upper bound \(> \sqrt2\) can be lowered to another rational upper bound still \(>\sqrt2\) (density, Ch. 3), and any rational \(\le\sqrt2\) fails by being \(\le\) some element of \(S\) after squaring argument. The "gap" at \(\sqrt2\) is filled only in \(\mathbb{R}\).

:::figure nested-intervals
Nested rational intervals \([1,2]\supset[1,1.5]\supset[1.25,1.5]\supset\cdots\) with lengths halving have intersection \(\{\sqrt2\}\) in \(\mathbb{R}\) but empty intersection in \(\mathbb{Q}\). Completeness (equivalent forms, Ch. 3) is what forces a common point.
:::

**Equivalent formulations (stated; proofs sketched in Ch. 3):** Archimedean property; nested interval property; monotone convergence; Cauchy completeness of \(\mathbb{R}\); Heine–Borel compactness of \([a,b]\). In this book completeness is taken as the supremum axiom; the others are derived.

### Boundary cases and a second worked example

**Second worked example (absolute value estimate).** Show \(|x-y|\le|x|+|y|\) with equality cases: if \(xy\ge0\) (same sign or zero) equality holds after cases on signs; if \(xy<0\) the inequality is strict unless one is zero. Proof by four sign cases using \(|x|=\pm x\) accordingly — the template for every absolute-value manipulation in Chs. 4–6. Boundary case \(x=0\) belongs to both sign conventions and checks both formulas give \(0\).

**Boundary cases.** (i) \(|x|<\varepsilon\) with \(\varepsilon<0\) has no solutions; with \(\varepsilon=0\) only \(x=0\) fails \(<0\) — vacuous/empty, never used since \(\varepsilon>0\) always. (ii) Bernoulli \((1+x)^n\ge1+nx\) needs \(x>-1\) for the induction step \((1+x)>0\); at \(x=-1\) it reads \(0\ge1-n\), true but the induction breaks — hypothesis scope matters even when conclusion survives. (iii) Trichotomy excludes \(x\ne0\) and \(x<0\) simultaneously; squares of negative numbers are positive via \((-x)^2\).

### Guided practice

- **2.G1:** Prove: if \(0\le a<b\) then \(a^2<b^2\), and conversely for \(a,b\ge0\).
- **2.G2:** Show there is no ordered-field structure on \(\mathbb{C}\) compatible with the axioms above (hint: \(i^2=-1<0\) contradicts squares \(\ge0\)).

## Chapter summary

\(\mathbb{R}\) = field + compatible order + completeness. Absolute-value inequalities are case algebra from the order axioms. \(\mathbb{Q}\) fails only completeness, and the failure is concrete: bounded sets with no rational supremum, Cauchy sequences with no rational limit, nested intervals with empty rational intersection.

## Independent exercises

### A. Fluency

- **2.01:** From order axioms, show \(a<b\Rightarrow -b<-a\).
- **2.02:** Evaluate: if \(|x-3|<0.5\) what interval must \(x\) lie in?
- **2.03:** Prove \(| -a|=|a|\) by cases.
- **2.04:** Give \(a,b\) with \(|a+b|<|a|+|b|\) strict, and \(a,b\) with equality.
- **2.05:** Show \(x^2\ge0\) for all real \(x\) using trichotomy.
- **2.06:** State completeness precisely, including "nonempty" and "bounded above".

### B. Understanding

- **2.07:** Why does \(\mathbb{C}\) having field axioms not make it an ordered field?
- **2.08:** Explain in one paragraph why \(S=\{x\in\mathbb{Q}:x^2<2,x>0\}\) has no supremum in \(\mathbb{Q}\), citing density of \(\mathbb{Q}\) in \(\mathbb{R}\) as the lowering/argument step.
- **2.09:** Which axiom fails if we remove completeness from \(\mathbb{R}\)'s definition, and what pathological sets appear?

### C. Error analysis

- **2.10:** A student claims \(|a-b|=|a|-|b|\). Disprove with numbers and state the correct inequality.
- **2.11:** A student claims order follows from field axioms alone. Refute by naming a field with no compatible order.

### D. Applications

- **2.12:** Use reverse triangle inequality to show: \(||x|-|3||<0.1\) if \(|x-3|<0.1\).
- **2.13:** Show the set \(\{x\in\mathbb{Q}:x^2<2\}\) is bounded above by \(3/2\) in \(\mathbb{Q}\) but its rational "supremum" would have to square to \(2\).
- **2.14:** Prove: \(|a|< \varepsilon\) and \(|b|<\delta\) imply \(|a+b|<\varepsilon+\delta\).

### E. Transfer and review

- **2.15:** Prove \(\bigl||a|-|b|\bigr|\le|a-b|\) (given in §2.2; reproduce).
- **2.16:** Show that in an ordered field, \(1>0\) (hint: \(1=1^2\ge0\) and \(1\ne0\)).
- **2.17:** Give decimal approximations to \(\sqrt2\) from nested intervals to width \(<0.01\), stating the bracket.
- **2.18:** Prove: if \(x>0\) then \(1/x>0\).

### F. Optional challenge

- **2.19:** \((\star)\) Prove there is no rational with square \(2\): if \((p/q)^2=2\) in lowest terms, \(p,q\) both even, contradiction.
- **2.20:** Show \(\mathbb{Q}\) is not Cauchy-complete by exhibiting a rational Cauchy sequence with no rational limit (e.g. decimal approximations to \(\sqrt2\)) and proving any rational limit would square to \(2\).



---

# 3. Supremum, Infimum, and the Archimedean Property

**Starting point:** Completeness axiom (Chapter 2).

**Destination:** Characterise sup/inf, prove the \(\varepsilon\)-characterisation, derive Archimedean property and density of \(\mathbb{Q}\), use sup in proofs.

## Readiness check

- **3.R1:** What are \(\sup\{1-1/n:n\ge1\}\) and \(\inf\{1/n:n\ge1\}\)? Are they in the sets?
- **3.R2:** Is \(0\in S=\{x\in\mathbb{R}:0<x<1\}\) relevant to \(\sup S\)? Why not?
- **3.R3:** State: \(s=\sup S\) iff \(s\) is an upper bound and ___ .

## 3.1 Definitions

Let \(S\subseteq\mathbb{R}\) nonempty. \(u\) is an **upper bound** if \(x\le u\) for all \(x\in S\). \(\sup S\) is the least such \(u\); \(\inf S\) the greatest lower bound. By completeness, \(\sup S\) exists in \(\mathbb{R}\) whenever \(S\) is nonempty and bounded above. \(\inf S=-\sup(-S)\).

**\(\varepsilon\)-characterisation (proved).** \(s=\sup S\) iff (i) \(s\) is an upper bound, and (ii) for every \(\varepsilon>0\) there is \(x\in S\) with \(s-\varepsilon<x\le s\). Proof: (ii) is exactly "no smaller number is an upper bound": if \(s-\varepsilon\) were an upper bound it would contradict leastness.

### Worked example: \(\sup\{1-1/n\}\)

Set \(S=\{0,1/2,2/3,3/4,\dots\}\). Every element \(<1\), so \(1\) is an upper bound. For any \(\varepsilon>0\), choose \(n>1/\varepsilon\); then \(1-1/n>1-\varepsilon\). By (ii), \(\sup S=1\). Note \(1\notin S\): suprema need not be attained.

## 3.2 Archimedean property and density (proved from completeness)

**Archimedean:** for any \(x>0\) there is \(n\in\mathbb{N}\) with \(n>x\); equivalently \(1/n\) arbitrarily small. Proof: otherwise \(S=\mathbb{N}\) bounded above, let \(s=\sup\mathbb{N}\); \(s-1\) is not an upper bound, so some \(n>s-1\), whence \(n+1>s\), contradiction.

**Density of \(\mathbb{Q}\) in \(\mathbb{R}\):** between any two reals there is a rational. Proof sketch: given \(a<b\), choose \(n\) with \(1/n<b-a\) (Archimedean), let \(m\) be the least integer \(>na\); then \(a<m/n<b\).

:::figure open-closed-intervals
\((0,1)\) has \(\inf=0,\sup=1\), neither attained; \([0,2]\) is closed and both extrema are attained. The \(\varepsilon\)-characterisation distinguishes "bound" from "member".
:::

## 3.3 Supremum in proofs: the standard moves

To prove an inequality involving \(\sup S\): (a) show candidate is an upper bound; (b) approximate: for each \(\varepsilon>0\) find an element within \(\varepsilon\). To use \(\sup S=s\) given: elements approach \(s\) arbitrarily closely; any upper bound \(\ge s\); for each \(x\in S\), \(x\le s\).

Common mistake: assuming \(\sup S\in S\). Counterexample §3.1. Another: confusing \(\sup\) with maximum when set unbounded above: then no (finite) sup exists; write \(\sup=+\infty\) by convention only.

### Boundary cases and a second worked example

**Second worked example (sup of a transformed set).** Let \(S=\{x\in\mathbb{R}:0\le x<1\}\cup\{2\}\). Upper bounds: any \(u\ge2\) works (must dominate \(2\in S\)); least is \(\sup S=2\), attained. Infimum \(0\), attained. Contrast \(S\setminus\{2\}=( [0,1) )\): \(\sup=1\) not attained. Adding one far point changes sup from unattained \(1\) to attained \(2\) — suprema are global, not local.

**Boundary cases.** (i) Empty set: every number is vacuously an upper bound, conventions \(\sup\varnothing=-\infty\); excluded by "nonempty" in completeness. (ii) Unbounded above (e.g. \(\mathbb{N}\)): no finite sup; write \(+\infty\) only as extended convention, never as a real bound in \(\varepsilon\)-arguments. (iii) Singleton \(\{c\}\): \(\sup=\inf=c\) attained — the degenerate case where bound and member coincide. (iv) \(S\) bounded above but \(\sup S\notin S\) vs \(\max S\) exists: Ch. 9 EVT is exactly the theorem that compactness forces attainment for continuous images.

### Guided practice

- **3.G1:** Compute \(\sup\{x: x^2<2,\ x\in\mathbb{R}\}\) and \(\inf\) similarly, citing the \(\varepsilon\)-characterisation.
- **3.G2:** Prove: if \(S\subseteq T\) both bounded above then \(\sup S\le\sup T\).

## Chapter summary

Completeness gives suprema; the \(\varepsilon\)-characterisation makes them usable; Archimedean property and \(\mathbb{Q}\)-density follow. Every completeness-driven theorem later (monotone convergence, IVT, EVT) is this chapter applied.

## Independent exercises

### A. Fluency

- **3.01:** Find \(\sup\) and \(\inf\) of \((0,1)\), \([0,1]\), \(\{1/n:n\ge1\}\). Which are attained?
- **3.02:** State the \(\varepsilon\)-characterisation of \(\sup\).
- **3.03:** Is \(\sup\{x\in\mathbb{R}:x<5\}=5\)? Is \(5\) in the set?
- **3.04:** Compute \(\sup\{-1/n:n\ge1\}\) and \(\inf\{-1/n\}\).
- **3.05:** If \(S=\{2-1/n:n\ge2\}\), find \(\sup S\).
- **3.06:** True/false: nonempty bounded sets always contain their sup. Justify.

### B. Understanding

- **3.07:** Prove the Archimedean property from completeness (reproduce §3.2 carefully).
- **3.08:** Why does density of \(\mathbb{Q}\) need Archimedean, not just completeness?
- **3.09:** Explain why \(\sup\mathbb{Q}\cap(-\infty,\sqrt2)\) would be \(\sqrt2\) in \(\mathbb{R}\) but the set has no sup in \(\mathbb{Q}\).

### C. Error analysis

- **3.10:** Student: "\(\sup(0,1)=1\) because \(1\) is the largest element." Correct both halves.
- **3.11:** Student proves \(s=\sup S\) by showing \(s\) is an upper bound only. What is missing?

### D. Applications

- **3.12:** Show \(\sup\{n/(n+1):n\ge1\}=1\) via \(\varepsilon\)-characterisation.
- **3.13:** Find a rational strictly between \(1.414\) and \(1.415\) (density in action).
- **3.14:** Prove \(\inf\{1/n\}=0\).

### E. Transfer and review

- **3.15:** Prove \(\inf S=-\sup(-S)\) for nonempty \(S\) bounded below.
- **3.16:** Prove: if \(s=\sup S\) and \(s\in S\) then \(s=\max S\).
- **3.17:** Show \(S=\{x:0\le x<1\}\cup\{2\}\) has \(\sup=2\), \(\inf=0\).
- **3.18:** Archimedean corollary: for \(\varepsilon>0\) there is \(n\) with \(1/n<\varepsilon\). Prove from \(n>1/\varepsilon\).

### F. Optional challenge

- **3.19:** Prove nested intervals: decreasing \([a_n,b_n]\) with \(b_n-a_n\to0\) have exactly one common point \(x=\sup a_n=\inf b_n\).
- **3.20:** Cantor set: show \(C=\bigcap_n C_n\) is nonempty (nested intervals, §3.19 applied branchwise) and closed (intersection of closed sets). State why each \(C_n\) is a finite union of closed intervals. (Counterpart: \(\mathbb{R}\) is uncountable — proof omitted here; see Ch. 7 remarks.)



---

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



---

# 5. Subsequences, Cauchy Sequences, and Bolzano–Weierstrass

**Starting point:** Sequence limits and monotone convergence (Ch. 4); suprema (Ch. 3).

**Destination:** Extract convergent subsequences, use the Cauchy criterion, state and sketch Bolzano–Weierstrass, and read \(\limsup/\liminf\).

## Readiness check

- **5.R1:** Define subsequence \(a_{n_k}\) with \(n_1<n_2<\cdots\).
- **5.R2:** Does every subsequence of a convergent sequence converge to the same limit? (Proof idea.)
- **5.R3:** Is every Cauchy sequence convergent in \(\mathbb{Q}\)? In \(\mathbb{R}\)?

## 5.1 Subsequences (proved facts)

If \(a_n\to L\) then every subsequence \(a_{n_k}\to L\): given \(\varepsilon\), choose \(N\) for \((a_n)\); since \(n_k\ge k\to\infty\), eventually \(n_k\ge N\). Conversely, if a sequence diverges, some subsequence may still converge — that is the point of extraction.

:::figure subsequence-picture
The even terms of \((-1)^n/n\) (amber) form a subsequence tending to \(0\), as does the odd subsequence. The whole sequence also tends to \(0\) here; with \((-1)^n\) itself the two subsequences tend to different limits and the full sequence diverges.
:::

**\(\limsup/\liminf\) (definitions).** \(\limsup a_n=\inf_N\sup_{n\ge N}a_n\) (possibly \(\pm\infty\)); \(\liminf a_n=\sup_N\inf_{n\ge N}a_n\). Finite case: \(a_n\to L\iff\limsup=\liminf=L\) (stated; the \(\Rightarrow\) direction is a tail-sup argument left as exercise).

## 5.2 Cauchy criterion (proved in \(\mathbb{R}\))

\((a_n)\) is **Cauchy** if \(\forall\varepsilon>0\,\exists N\,\forall m,n\ge N:\ |a_m-a_n|<\varepsilon\). Convergent \(\Rightarrow\) Cauchy (triangle inequality). Cauchy \(\Rightarrow\) convergent in \(\mathbb{R}\): Cauchy implies bounded, let \(L=\sup\) of tail-suprema arguments — sketch: set \(L=\limsup a_n\) finite (boundedness), then \(\varepsilon\)-closeness of tails forces \(a_n\to L\). In \(\mathbb{Q}\) this fails (decimal \(\sqrt2\) approximations, Ex. 2.20) — completeness again.

:::figure cauchy-clustering
For \(a_n=1/n\), tails cluster: beyond \(N\approx1/\varepsilon\) any two terms differ by \(<\varepsilon\). Clustering of tails, not closeness to a named limit, is the Cauchy property.
:::

## 5.3 Bolzano–Weierstrass (sketched proof)

**Theorem.** Every bounded sequence in \(\mathbb{R}\) has a convergent subsequence. *Sketch:* bisect a bounding interval \([a,b]\) repeatedly; infinitely many terms lie in one half (pigeonhole); choose nested intervals \(I_k\) of length \((b-a)/2^k\) each containing infinitely many terms; pick increasing indices inside successive intervals; diagonal terms form a Cauchy sequence (nested intervals), hence convergent in \(\mathbb{R}\) (Ch. 3 nested intervals). Full index bookkeeping is standard and omitted here (**sketched, not fully proved**); the nested-interval core is proved.

### Boundary cases and a second worked example

**Second worked example (extracting via limsup).** Let \(a_n=\sin n\) (radians). Bounded, so BW gives a convergent subsequence, but identifying its limit needs \(\limsup\sin n=1\) — the multiples \(n\bmod2\pi\) are dense (step \(1\) radian never aligns periodically since \(\pi\) irrational — **stated** density fact). This book claims only existence of *some* convergent subsequence (Ex. 5.12), deliberately not the value: BW is an existence theorem, monotone convergence is a value theorem. Confusing the two is a category error.

**Boundary cases.** (i) Every subsequence converging to \(L\) does not imply \(a_n\to L\) unless every subsequence... precise criterion is Ex. 5.20 (all convergent subsequences \(\to0\) + bounded \(\Rightarrow a_n\to0\), contrapositive via BW). (ii) Cauchy in \(\mathbb{Q}\): decimal truncations of \(\sqrt2\) are Cauchy with no rational limit (Ex. 2.20) — the sequence is Cauchy, the space is incomplete. (iii) \(\limsup=+\infty\) for \(a_n=n\): tail suprema are \(+\infty\); definitions need extended reals, flagged in §5.1. (iv) Subsequence indices must be strictly increasing: constant-index "subsequences" \(a_{n_k}=a_1\) for all \(k\) are not subsequences.

### Guided practice

- **5.G1:** Show \(a_n=(-1)^n\) has subsequences converging to \(1\) and to \(-1\), hence diverges (two subsequences, different limits \(\Rightarrow\) no limit).
- **5.G2:** Prove \(1/n\) is Cauchy directly: \(|1/m-1/n|\le1/\min(m,n)\).

## Chapter summary

Subsequence limits inherit the full limit. Cauchy = tails cluster; in \(\mathbb{R}\) clustering implies convergence to a real limit. Bolzano–Weierstrass (bisection sketch) plus monotone convergence are the extraction tools used for series, EVT (Ch. 9), and compactness (Ch. 7).

## Independent exercises

### A. Fluency

- **5.01:** Give a subsequence of \(a_n=1/n\) converging to \(0\) (e.g. even terms) and prove it.
- **5.02:** Prove every subsequence of \(a_n\to L\) tends to \(L\).
- **5.03:** Show \(a_n=2+(-1)^n\) diverges (two subsequences).
- **5.04:** Prove convergent \(\Rightarrow\) Cauchy.
- **5.05:** Is \(a_n=n\) Cauchy? Justify.
- **5.06:** Compute \(\limsup,\liminf\) of \((-1)^n\) and of \((-1)^n/n\).

### B. Understanding

- **5.07:** Why does "every subsequence converges" (to possibly different limits) not imply convergence? Example required.
- **5.08:** Where does completeness enter Cauchy \(\Rightarrow\) convergent in \(\mathbb{R}\) but not \(\mathbb{Q}\)?
- **5.09:** Explain the bisection idea in Bolzano–Weierstrass in two sentences.

### C. Error analysis

- **5.10:** Student: "\((-1)^n/n\)'s even subsequence \(\to0\) implies \((-1)^n/n\to0\) is false because odd terms exist." Correct the logic (full sequence does \(\to0\) — why?).
- **5.11:** Student claims Cauchy sequences always converge in \(\mathbb{Q}\). Refute with Ex. 2.20 sequence.

### D. Applications

- **5.12:** Show \(a_n=\sin n\) (radians) is bounded hence has a convergent subsequence (BW) — no limit value claimed.
- **5.13:** Prove \(a_n\) Cauchy iff every subsequence Cauchy.
- **5.14:** Monotone bounded sequences: extract via BW or monotone convergence? Compare methods.

### E. Transfer and review

- **5.15:** Prove: if \((a_n)\) bounded and \(\limsup=\liminf=L\) finite, then \(a_n\to L\) (tail-sup argument; may cite §5.1 definitions).
- **5.16:** Show \(\limsup(-1)^n=1,\ \liminf=-1\) from definitions.
- **5.17:** Prove \(a_n=1+1/2+\cdots+1/n\) is not Cauchy (harmonic blocks: terms \(n/2\) to \(n\) sum \(\ge1/2\)... state the block argument).
- **5.18:** If \(a_{n_k}\to L\) for the even subsequence and \(a_n\) is Cauchy, prove \(a_n\to L\).

### F. Optional challenge

- **5.19:** Diagonal selection: from nested intervals produce indices \(n_1<n_2<\cdots\) with \(a_{n_k}\in I_k\); prove \((a_{n_k})\) Cauchy from \(|I_k|\to0\).
- **5.20:** True/false with proof: "If every convergent subsequence of a bounded sequence has limit \(0\), then \(a_n\to0\)." (Use contrapositive + BW.)



---

# 6. Series: Convergence and Tests

**Starting point:** Sequences, squeeze, Cauchy criterion (Chs. 4–5).

**Destination:** Test series for convergence/divergence with proofs where feasible, distinguish absolute from conditional convergence, and avoid the \(a_n\to0\) trap.

## Readiness check

- **6.R1:** Define convergence of \(\sum a_n\) via partial sums.
- **6.R2:** Does \(a_n=1/n\) satisfy \(a_n\to0\)? Does \(\sum 1/n\) converge? (State facts; proof in §6.1/6.2.)
- **6.R3:** What is \(\sum_{k=0}^{\infty}r^k\) for \(|r|<1\)?

## 6.1 Partial sums, geometric and harmonic series

\(\sum_{n\ge1}a_n\) converges to \(S\) iff partial sums \(S_N=\sum_{n\le N}a_n\to S\). Necessary condition: \(a_n\to0\) (since \(a_n=S_n-S_{n-1}\)); **not sufficient**.

**Geometric (proved):** \(\sum r^n\) converges iff \(|r|<1\), sum \(1/(1-r)\) (starting \(n=0\)). Proof via finite geometric formula and \(r^n\to0\).

**Harmonic diverges (proved):** block argument Ex. 5.17: \(H_{2m}-H_m\ge1/2\); partial sums not Cauchy.

:::figure geometric-partial-sums
Partial sums of \(\sum2^{-n}\) increase to \(2\): each step adds half the remaining gap. Convergence is a statement about \(S_N\) as a sequence (Ch. 4).
:::

## 6.2 Tests (proof status explicit)

- **Comparison (proved):** \(0\le a_n\le b_n\), \(\sum b_n\) conv \(\Rightarrow\sum a_n\) conv. Limit comparison variant **stated** with \(a_n/b_n\to c\in(0,\infty)\).
- **Ratio (proved sketch):** \(|a_{n+1}/a_n|\to\rho<1\Rightarrow\) conv; \(\rho>1\Rightarrow\) div; \(\rho=1\) inconclusive. Proof via eventual geometric domination.
- **Root (stated without proof):** \(\limsup|a_n|^{1/n}<1\Rightarrow\) conv, \(>1\Rightarrow\) div. Stronger than ratio; proof omitted (flagged).
- **Alternating (proved):** \(a_n\downarrow0\) with alternating signs \(\Rightarrow\) converges; even/odd partial sums squeeze. \(\sum(-1)^{n+1}/n\) converges conditionally to \(\ln2\) (value **stated**; convergence proved).
- **Integral test (stated without proof):** \(f\) continuous, positive, decreasing on \([1,\infty)\): \(\sum f(n)\) and \(\int_1^\infty f\) converge/diverge together. Used only with hypotheses checked.
- **\(p\)-series (from integral test, labelled):** \(\sum n^{-p}\) converges iff \(p>1\).

:::figure alternating-series
Even partial sums decrease, odd increase, gap \(1/n\to0\): both squeeze to \(\ln2\approx0.693\) (value stated, bracketing proved).
:::

**Absolute vs conditional.** \(\sum|a_n|\) convergent \(\Rightarrow\sum a_n\) convergent (**proved** via Cauchy comparison). Converse false: alternating harmonic. Common mistake: rearranging conditionally convergent series — **rearrangement may change the sum** (Riemann rearrangement theorem, **stated without proof**); absolute convergence permits rearrangement.

### Boundary cases and a second worked example

**Second worked example (condensed diagnosis).** \(\sum\frac1{n\ln n}\) (\(n\ge2\)): integral test (labelled, Ch. 6) with \(\int dx/(x\ln x)=\ln\ln x\to\infty\) diverges. Compare \(\sum\frac1{n(\ln n)^2}\): integral \(\int dx/(x(\ln n)^2)=-1/\ln x\) converges at \(\infty\) \(\Rightarrow\) series converges. Same \(1/n\) skeleton, logarithmic power decides — integral test hypotheses (positive decreasing continuous) hold for both on \([2,\infty)\) (monotonicity of \(1/(x(\ln x)^p)\) check by derivative sign **sketched**).

**Boundary cases.** (i) \(a_n\to0\) with \(a_n\ge0\) monotone decreasing: still may diverge (harmonic). (ii) Ratio \(\rho=1\) with \(a_n=1/(n(\ln n)^2)\) converges while harmonic diverges — ratio test silent both. (iii) Geometric \(r=1\): \(\sum1\) diverges; \(r=-1\): partial sums oscillate, diverge. (iv) Absolute convergence fails for alternating harmonic yet series converges — rearrangement warning (Riemann, **stated** Ex. 6.20) applies exactly here.

### Guided practice

- **6.G1:** Test \(\sum1/(n^2+1)\) by comparison with \(\sum1/n^2\) (convergent by \(p=2\), integral test labelled).
- **6.G2:** Test \(\sum(-1)^n/(n+1)\) for convergence and absolute convergence.

## Chapter summary

Series convergence = partial-sum convergence. Geometric and \(p\)-series are benchmarks; comparison/ratio/alternating are proved (ratio sketched); root and integral tests are stated without proof with hypotheses. Absolute convergence is strictly stronger than convergence.

## Independent exercises

### A. Fluency

- **6.01:** Sum \(\sum_{k=0}^\infty (1/3)^k\).
- **6.02:** Does \(\sum (2/3)^n\) converge? \(\sum (3/2)^n\)?
- **6.03:** Test \(\sum 2^{-n}/n\) by comparison.
- **6.04:** Test \(\sum (-1)^n/n^2\): convergence and absolute?
- **6.05:** Ratio test on \(\sum n!/10^n\): verdict?
- **6.06:** Does \(\sum 1/(2n)\) converge? Justify without computing.

### B. Understanding

- **6.07:** Prove \(a_n\to0\) is necessary but not sufficient (harmonic).
- **6.08:** Why is ratio test inconclusive at \(\rho=1\)? Two examples, one convergent, one divergent.
- **6.09:** Explain conditional convergence and why rearrangement is dangerous.

### C. Error analysis

- **6.10:** Student: "\(a_n\to0\Rightarrow\sum a_n\) conv." Refute.
- **6.11:** Student applies ratio test with \(\rho=1\) on harmonic series and declares convergence. Correct it.

### D. Applications

- **6.12:** Show \(\sum_{n\ge1}1/(n(n+1))=1\) by telescoping partial sums \(1-1/(N+1)\).
- **6.13:** Test \(\sum \ln(n)/n^2\) via limit comparison with \(n^{-3/2}\) (state limit used).
- **6.14:** Estimate tail: for \(\sum2^{-n}\), bound \(|\sum_{n>N}2^{-n}|\).

### E. Transfer and review

- **6.15:** Prove absolute \(\Rightarrow\) conditional convergence via Cauchy criterion.
- **6.16:** Ratio test: \(\sum 3^n/n!\) verdict?
- **6.17:** Integral test hypotheses for \(\sum1/n^p\): verify monotonicity/positivity, conclude \(p\)-series claim.
- **6.18:** Show \(\sum(-1)^{n+1}/n\) converges (alternating) but \(\sum1/n\) diverges — same terms, signs matter.

### F. Optional challenge

- **6.19:** Root test (stated) on \(\sum (n/(n+1))^n /2^n\): compute \(\lim\) and verdict. (Hint: \(|a_n|^{1/n}\to1/2\).)
- **6.20:** \((\star)\) Rearrangement: give the standard warning example in words — conditionally convergent series can be rearranged to any prescribed sum (Riemann, **stated without proof**); state what absolute convergence protects.



---

# 7. Topology of \(\mathbb{R}\): Open, Closed, Compact

**Starting point:** Sup/inf, sequences (Chs. 3–5).

**Destination:** Work with open/closed sets, interiors, closures, limit points; characterise compactness in \(\mathbb{R}\) and use Heine–Borel with proof status.

## Readiness check

- **7.R1:** Is \((0,1)\) open in \(\mathbb{R}\)? Is \([0,1]\)? Define open via neighbourhoods.
- **7.R2:** Does every sequence in \([0,1]\) have a convergent subsequence with limit in \([0,1]\)?
- **7.R3:** State Heine–Borel for \(\mathbb{R}\).

## 7.1 Open and closed sets, limit points

\(U\subseteq\mathbb{R}\) is **open** if every \(x\in U\) has \((x-\delta,x+\delta)\subseteq U\) for some \(\delta>0\). \(F\) is **closed** if its complement is open, equivalently \(F\) contains all its limit points (sequential formulation **proved** in this setting via neighbourhoods). **Limit point** of \(S\): every neighbourhood contains a point of \(S\) distinct from the point itself.

Facts (proved by \(\varepsilon\)-\(\delta\)/unions): arbitrary unions and finite intersections of opens are open; finite unions/intersections of closeds closed; \(\varnothing,\mathbb{R}\) both open and closed. **Boundary** \(\partial S=\bar S\setminus\operatorname{int}S\).

### Worked example: \((0,1)\cup(1,2)\) is open, \(\mathbb{Q}\) is neither

Each point lies in a component interval fully inside the set. \(\mathbb{Q}\): any neighbourhood of a rational contains irrationals, so not open; any neighbourhood of an irrational contains rationals, so \(\mathbb{Q}\) contains no neighbourhood of its limit points outside itself — not closed (its closure is \(\mathbb{R}\)).

:::figure compact-cover
\([0,2]\) covered by three open intervals: compactness asserts *some* finite subcover works for *every* cover. Finiteness is the content, not the picture alone.
:::

## 7.2 Compactness and Heine–Borel

\(K\) is **compact** if every open cover has a finite subcover. **Heine–Borel for \(\mathbb{R}\) (one direction sketched, converse stated):** \(K\subseteq\mathbb{R}\) compact \(\iff\) closed and bounded. *Sketch (\(\Rightarrow\) boundedness):* cover by \((-n,n)\)... finite subcover bounds \(K\). Closedness: complement open via distance to \(K\)... *Sketched.* *(\(\Leftarrow\)):* bisection argument extracts convergent subsequences of centres — **sketched here**; full cover-to-subcover bookkeeping omitted and flagged. Sequential compactness (BW, Ch. 5) is the working criterion in \(\mathbb{R}\): closed+bounded \(\Rightarrow\) every sequence has subsequence converging in \(K\).

:::figure cantor-schematic
Cantor set: start \([0,1]\), remove middle open thirds repeatedly. Intersection \(C\) is closed, bounded (hence compact), perfect, nowhere dense — yet uncountable. First removal step shown; later steps iterate.
:::

### Boundary cases and a second worked example

**Second worked example (closure vs interior of a punctured set).** \(S=(0,1)\cup(1,2)\) in \(\mathbb{R}\). Interior: \(S\) itself (open). Closure: \([0,2]\) (limit points \(0,1,2\) plus points of \(S\)). Boundary: \(\{0,1,2\}\). Note \(1\notin S\) is a boundary point that is a limit point from both sides — boundary points need not belong to \(S\) nor to the complement interior.

**Boundary cases.** (i) \(\mathbb{R}\) and \(\varnothing\) clopen: boundary empty, consistent with §2 Ex. 2.17 preview. (ii) \(\mathbb{Q}\): interior \(\varnothing\), closure \(\mathbb{R}\), boundary \(\mathbb{R}\) — every point boundary, set neither open nor closed. (iii) \([0,1]\) compact but \((0,1)\) not: adding two endpoints destroys compactness failure (cover by \((1/n,2)\)-type sets, Ex. 7.G2). (iv) Infinite intersection of closeds closed; infinite union of closeds need not (\( \bigcup[0,1-1/n]=[0,1)\)).

### Guided practice

- **7.G1:** Prove \([a,b]\) contains all its limit points, hence closed, directly from \(\sup\) arguments.
- **7.G2:** Show \((0,1)\) is not compact by covering with \((1/n,2)\)-type intervals with no finite subcover (give the cover).

## Chapter summary

Open = neighbourhoods inside; closed = contains limits. In \(\mathbb{R}\), compact = closed and bounded (Heine–Borel, sketched). Sequential compactness (Bolzano–Weierstrass) is the practical tool; Cantor set warns that closed+bounded+perfect need not contain intervals.

## Independent exercises

### A. Fluency

- **7.01:** Classify open/closed/neither: \((0,1),[0,1],(0,1],[0,\infty),\mathbb{Z}\).
- **7.02:** Limit points of \(\{1/n\}\cup\{0\}\) and of \(\{1/n\}\)?
- **7.03:** Closure of \((0,1)\)? Interior of \([0,1]\)?
- **7.04:** Is \([0,1)\) compact as a subset of \(\mathbb{R}\)? Justify via Heine–Borel.
- **7.05:** Union of two closed sets closed? Infinite union? Counterexample for the latter.
- **7.06:** Boundary of \((0,1)\)?

### B. Understanding

- **7.07:** Why is \(\varnothing\) both open and closed, with no contradiction?
- **7.08:** Explain sequential vs cover compactness in \(\mathbb{R}\): which is proved here, which sketched?
- **7.09:** Give a closed unbounded set and a bounded non-closed set; neither is compact. Why?

### C. Error analysis

- **7.10:** Student: "\([0,1)\) is compact because bounded and 'almost closed'." Correct via Heine–Borel and a sequence with no convergent subsequence in the set.
- **7.11:** Student claims arbitrary intersections of open sets are open. Counterexample \(\bigcap_n(-1/n,1/n)=\{0\}\)-type: give one.

### D. Applications

- **7.12:** Show \(\mathbb{Q}\cap[0,1]\) is not compact (not closed in \(\mathbb{R}\); sequence of rationals \(\to\sqrt2/2\notin\mathbb{Q}\)).
- **7.13:** Prove finite union of compact sets is compact (cover argument).
- **7.14:** Show \(\{0\}\cup\{1/n\}\) is compact in \(\mathbb{R}\) (closed+bounded, or direct cover).

### E. Transfer and review

- **7.15:** Prove: subset \(K\) of compact \([a,b]\) closed (in \(\mathbb{R}\)) \(\Rightarrow\) compact. (Heine–Borel route.)
- **7.16:** Interior/closure duality: \(\operatorname{int}S=\mathbb{R}\setminus\overline{\mathbb{R}\setminus S}\). State without proof or prove briefly.
- **7.17:** Cantor set: why nonempty? (Nested intervals, Ch. 3.)
- **7.18:** Show limit points of a set \(S\) form a closed set (sketch).

### F. Optional challenge

- **7.19:** Baire category theorem (**stated without proof**): a complete metric space (in particular \([0,1]\)) is not a countable union of nowhere dense closed sets. State precisely what this implies for \(\mathbb{Q}\) (a countable union of singletons) in \(\mathbb{R}\).
- **7.20:** Claim: every infinite bounded subset of \(\mathbb{R}\) has infinitely many distinct limit points. Refute or correct it (consider \(\{1/n:n\ge1\}\)), and state the true theorem about limit points of infinite bounded sets.



---

# 8. Continuity and Discontinuities

**Starting point:** \(\varepsilon\)-\(\delta\) language (Ch. 1), topology of \(\mathbb{R}\) (Ch. 7).

**Destination:** Prove continuity from the definition, classify discontinuities, and use sequential continuity correctly.

## Readiness check

- **8.R1:** Write the \(\varepsilon\)-\(\delta\) definition of \(f\) continuous at \(x_0\).
- **8.R2:** Is \(f(x)=x^2\) continuous at \(2\)? Give \(\delta(\varepsilon)\) or argue via limits.
- **8.R3:** Define right-continuity at \(x_0\).

## 8.1 Definition and sequential criterion

\(f\) defined near \(x_0\) is **continuous at \(x_0\)** if \(\forall\varepsilon>0\,\exists\delta>0\,\forall x:\ |x-x_0|<\delta\Rightarrow|f(x)-f(x_0)|<\varepsilon\). **Sequential criterion (proved for \(\mathbb{R}\to\mathbb{R}\)):** \(f\) continuous at \(x_0\) iff \(x_n\to x_0\Rightarrow f(x_n)\to f(x_0)\) for every sequence. \((\Rightarrow)\) is direct; \((\Leftarrow)\) by contrapositive using the negation (Ch. 1): if discontinuous at \(x_0\), some \(\varepsilon_0\) has points arbitrarily close with \(|f(x)-f(x_0)|\ge\varepsilon_0\); choose \(x_n\) within \(1/n\) to build a counterexample sequence.

Continuity on a set means at every point of the set (one-sided at endpoints relative to the domain).

### Worked example: \(f(x)=x^2\) at \(x_0=2\)

\(|x^2-4|=|x-2||x+2|\). Restrict \(\delta\le1\) so \(|x+2|\le5\); then \(|x^2-4|<5\delta\). Given \(\varepsilon>0\) take \(\delta=\min(1,\varepsilon/5)\). The \(\min\) trick — first confine, then estimate — is the standard polynomial proof pattern.

:::figure continuity-epsilon-delta
At \(x_0=1\) for \(f(x)=x^2-1\), \(\varepsilon=0.9\) is met by \(\delta=0.4\): the \(\delta\)-band around \(1\) maps into the \(\varepsilon\)-band around \(0\). Smaller \(\varepsilon\) may need smaller \(\delta\) — pointwise, \(\delta\) may depend on \(x_0\).
:::

## 8.2 Algebra and composition (proved via sequential criterion or \(\varepsilon\)-\(\delta\))

Sums, products, quotients (\(g(x_0)\ne0\)), and compositions of continuous functions are continuous. Polynomials and rational functions are continuous on their domains; \(\sin,\cos,\exp,\log\) continuity is assumed from Volume 7 constructions (**stated**; their limits were established there — flagged here).

## 8.3 Discontinuity types

At \(x_0\) where \(f\) defined: **removable** if \(\lim_{x\to x_0}f(x)\) exists finite but \(f(x_0)\) differs/absent limit mismatch fixable by redefinition; **jump** if both one-sided limits exist finite but unequal; **essential** otherwise (oscillation like \(\sin(1/x)\) at \(0\), or infinite blow-up like \(1/x\)).

:::figure discontinuity-types
Left: jump discontinuity (\(x\) for \(x<0\), \(x+1\) for \(x\ge0\)) — one-sided limits \(0\) and \(1\). Right: \(\sin(1/x)\), essential oscillation with no one-sided limit at \(0\). Both computed from the named functions (right panel omits \(|x|<0.05\) where oscillation is too rapid to draw faithfully — axis values still exact).
:::

Common mistake: "\(f\) continuous at \(x_0\)" requires \(f\) defined at \(x_0\) and limit equals value; a limit existing nearby is not enough.

### Boundary cases and a second worked example

**Second worked example (sequential test in action).** Prove \(\sin x\) continuous at \(0\) sequentially: assume \(x_n\to0\); then \(\sin x_n\to\sin0=0\) by standard limit \(\sin h/h\to1\) (**stated** Vol. 7) and squeeze \(|\sin x_n|\le|x_n|\) (**stated** \(|\sin t|\le|t|\)): \(|\sin x_n-\sin0|\le|x_n|\to0\). Sequential criterion then gives continuity — no \(\delta\) needed once squeeze for \(\sin\) is available. Boundary: the estimate \(|\sin t|\le|t|\) for all real \(t\) is exactly what fails for \(\sin(1/x)\)-type oscillation at the level of limits (Ex. 8.10 sequences).

**Boundary cases.** (i) \(f\) defined only on one side of \(x_0\) in its domain: continuity is relative to domain (one-sided at endpoints). (ii) Removable discontinuity is the only type fixable by redefining one value. (iii) \(f(x)=x^2\sin(1/x)\) continuous at \(0\) (squeeze, Ex. 8.16) but derivative discontinuous there (Ch. 10) — continuity of \(f\) vs \(f'\) separate. (iv) Composition needs \(f\) continuous *at* \(g(x_0)\), not merely somewhere (Ex. 8.09 constant-\(g\) counterexample shows hypothesis sharpness in one direction).

### Guided practice

- **8.G1:** Prove \(f(x)=1/x\) continuous at \(x_0=2\) with explicit \(\delta(\varepsilon)\).
- **8.G2:** Classify the discontinuity of \(f(x)=\sin(1/x)\) (define \(f(0)=0\)) at \(0\) using sequences \(x_n=1/(2\pi n)\) and \(1/(2\pi n+\pi/2)\).

## Chapter summary

Continuity is \(\varepsilon\)-\(\delta\) (equivalently sequential in \(\mathbb{R}\)). Algebra/composition preserve it. Removable/jump/essential discontinuities are distinguished by one-sided limits; \(\sin(1/x)\) shows limits can fail by oscillation, not just by mismatch.

## Independent exercises

### A. Fluency

- **8.01:** Prove \(f(x)=3x+1\) continuous everywhere (\(\delta=\varepsilon/3\)).
- **8.02:** Classify at \(0\): \(f(x)=x^2/x\) for \(x\ne0\), \(f(0)=5\).
- **8.03:** Classify at \(0\): \(f(x)=1\) if \(x<0\), \(2\) if \(x\ge0\) (jump? value?).
- **8.04:** Show \(f(x)=|x|\) continuous at \(0\) directly.
- **8.05:** Is \(f(x)=\lfloor x\rfloor\) continuous at \(1\)? At \(1/2\)?
- **8.06:** Prove \(f(x)=x^3-2x\) continuous at \(1\) (factor or bound).

### B. Understanding

- **8.07:** Prove the sequential criterion \((\Leftarrow)\) direction carefully (§8.1 sketch — reproduce with negation).
- **8.08:** Why must \(\delta\) be allowed to depend on \(x_0\)? Contrast with uniform continuity (Ch. 9) via \(1/x\).
- **8.09:** Composition: give a continuous \(g\) and \(f\) discontinuous at \(g(x_0)\) with \(f\circ g\) continuous — why no contradiction?

### C. Error analysis

- **8.10:** Student: "\(\lim_{x\to0}\sin(1/x)=0\) since \(\sin\) is bounded and \(1/x\) ... " Refute with sequences.
- **8.11:** Student finds \(\delta\) for one \(\varepsilon\) and declares continuity. Correct the quantifiers.

### D. Applications

- **8.12:** Prove \(f(x)=e^x\) continuity at \(0\) *assuming* \(\lim_{h\to0}e^h=1\) (stated from Vol. 7): composition/algebra step only.
- **8.13:** Thomae-type function: \(f(x)=1/q\) if \(x=p/q>0\) in lowest terms, \(f(x)=0\) if \(x\) irrational or \(x\le0\). Prove \(f\) is discontinuous at each rational \(x_0>0\) (use irrational sequences \(x_n\to x_0\) with \(f(x_n)=0\ne f(x_0)\)).
- **8.14:** Prove quotient rule continuity: \(f/g\) continuous where \(g\ne0\) (sequential criterion).

### E. Transfer and review

- **8.15:** Prove: continuous at \(x_0\) \(\Rightarrow\) \(|f|\) continuous at \(x_0\) (reverse triangle).
- **8.16:** \(f(x)=x^2\sin(1/x)\), \(f(0)=0\): prove continuous at \(0\) by squeeze (\(|f|\le x^2\)).
- **8.17:** Show \(f(x)=1/x\ (x\ne0), f(0)=0\) discontinuous at \(0\) (essential/infinite type).
- **8.18:** Right-continuous but not left at \(0\): example and one-sided \(\varepsilon\)-\(\delta\) statement.

### F. Optional challenge

- **8.19:** Prove the set of discontinuities of a monotone function on \([a,b]\) is countable (**stated sketch**: jumps sum \(\le f(b)-f(a)\); only finitely many jumps \(>1/k\) for each \(k\)). Flag proof level honestly.
- **8.20:** Dirichlet function \(1_{\mathbb{Q}}\): discontinuous everywhere. Prove via sequences (rationals and irrationals both \(\to x_0\)).



---

# 9. Uniform Continuity, IVT, and EVT

**Starting point:** Continuity (Ch. 8), compactness (Ch. 7).

**Destination:** Distinguish pointwise from uniform continuity, prove continuous-on-compact is uniform, and prove IVT/EVT from completeness.

## Readiness check

- **9.R1:** Write uniform continuity on \(S\) with quantifiers; compare with pointwise.
- **9.R2:** Is \(f(x)=1/x\) uniformly continuous on \((0,1)\)? On \([1,2]\)?
- **9.R3:** State EVT and IVT with hypotheses.

## 9.1 Uniform continuity

\(f\) on \(S\) is **uniformly continuous** if \(\forall\varepsilon>0\,\exists\delta>0\,\forall x,y\in S:\ |x-y|<\delta\Rightarrow|f(x)-f(y)|<\varepsilon\). One \(\delta\) for all locations. Uniform \(\Rightarrow\) pointwise (fix \(x_0=y\)); converse false in general.

:::figure uniform-continuity
\(1/x\) on \((0,1]\): near \(0\) the graph steepens so no single \(\delta\) works for \(\varepsilon=1\) — points can be \(\delta\)-close yet values far apart. On \([1,2]\) the same \(f\) is uniformly continuous (slope bounded).
:::

**Heine–Cantor (proved sketch).** Continuous on compact \([a,b]\) \(\Rightarrow\) uniformly continuous. *Sketch:* if not, some \(\varepsilon_0\) and pairs \(|x_n-y_n|<1/n\) with \(|f(x_n)-f(y_n)|\ge\varepsilon_0\); BW subsequences \(x_{n_k},y_{n_k}\to x^\ast\) (same limit since \(|x_n-y_n|\to0\)); continuity at \(x^\ast\) contradicts \(\varepsilon_0\)-separation. Main steps given; full subsequence bookkeeping flagged as routine.

## 9.2 IVT and EVT (proved from completeness)

**IVT.** \(f\) continuous on \([a,b]\), \(f(a)<0<f(b)\) (signs ordered; general intermediate value by same argument) \(\Rightarrow\exists c:\ f(c)=0\). *Proof:* let \(c=\sup\{x\in[a,b]:f<0\text{ on }[a,x]\text{-side}\}\) — precisely \(S=\{x:f(x)<0\}\), \(c=\sup S\cap[a,b]\) argument: show \(f(c)=0\) by squeezing from both sides using continuity (sequences from below in \(S\), from above not in \(S\)). Details: if \(f(c)<0\), continuity keeps \(f<0\) slightly right of \(c\), contradicting sup; if \(f(c)>0\), continuity keeps \(f>0\) slightly left, contradicting approximation from below. **Proved.**

**EVT.** Continuous \(f\) on \([a,b]\) attains max and min. *Proof:* \(f\) bounded (else sequence \(|f(x_n)|\to\infty\), BW subsequence \(\to x^\ast\), continuity contradicts blow-up); let \(M=\sup\) of range; sequence \(f(x_n)\to M\), BW subsequence \(x_{n_k}\to x^\ast\), continuity gives \(f(x^\ast)=M\). **Proved.**

:::figure extreme-value
Continuous on \([0,\pi]\): \(f(x)=\sin x+0.4x\) attains its maximum at an interior/interior-limit point guaranteed by EVT — computed graph, theorem guarantees existence, graph only illustrates.
:::

### Boundary cases and a second worked example

**Second worked example (uniform continuity via Lipschitz).** \(f(x)=e^x\) on \([0,1]\) is uniformly continuous by Heine–Cantor (continuous on compact). Direct Lipschitz route: \(|e^x-e^y|=e^y|e^{x-y}-1|\le e\cdot|e^{|x-y|}-1|\)-type estimates are messier — compactness theorem is the professional tool when it applies. On \(\mathbb{R}\), \(e^x\) is not uniformly continuous: pairs \(x=n,\ y=n+\delta/2\) with fixed \(\delta\) give gap \(e^n(e^{\delta/2}-1)\to\infty\) (**stated** estimates; formal negation as Ex. 9.18 pattern).

**Boundary cases.** (i) EVT fails if interval open \((0,1)\) (no max for \(x\)) or unbounded \([0,\infty)\) (no max for \(x\)) — separate hypotheses, separate counterexamples. (ii) IVT needs continuity on the *closed* interval: \(f(x)=\sin(1/x)\) on \((0,1]\) takes values skipping by oscillation near \(0\) with no endpoint to anchor signs. (iii) Uniform continuity on bounded sets can fail at missing endpoint (\(1/x\) near \(0\)) or at infinity (\(x^2\)). (iv) \(\sqrt{x}\) on \([0,1]\) is uniformly continuous despite infinite slope at \(0\) (Ex. 9.17 \(\delta=\varepsilon^2\)) — vertical tangent does not obstruct uniformity.

### Guided practice

- **9.G1:** Prove \(f(x)=x^2\) uniformly continuous on \([0,1]\) directly: \(|x^2-y^2|=|x-y||x+y|\le2|x-y|\); choose \(\delta=\varepsilon/2\).
- **9.G2:** Show \(1/x\) is not uniformly continuous on \((0,1)\) (take \(\varepsilon=1\) and suitable pairs \(x_n,y_n\) with \(|x_n-y_n|\to0\) but \(|1/x_n-1/y_n|=1\)).

## Chapter summary

Uniform continuity removes \(x_0\)-dependence of \(\delta\); compactness supplies it (Heine–Cantor). IVT and EVT are completeness theorems: suprema of sign sets and of ranges, with sequences/BW doing the attainment. Hypotheses (closed *and* bounded interval, continuity on the whole interval) are load-bearing.

## Independent exercises

### A. Fluency

- **9.01:** Prove \(f(x)=3x\) uniformly continuous on \(\mathbb{R}\).
- **9.02:** Is \(f(x)=x^2\) uniformly continuous on \(\mathbb{R}\)? On \([0,1]\)? Justify each.
- **9.03:** State IVT for general value \(w\) between \(f(a),f(b)\).
- **9.04:** Give \(f\) continuous on \((0,1)\) with no maximum.
- **9.05:** \(f(x)=e^x\) on \([0,1]\): why uniformly continuous? Name theorem.
- **9.06:** Show \(f(x)=\sin x\) uniformly continuous on \(\mathbb{R}\) (mean value bound \(|\sin x-\sin y|\le|x-y|\) — MVT is Ch. 11; here cite Lipschitz fact **stated**: \(|\sin|\le1\) derivative bound assumed from Vol. 7, flagged).

### B. Understanding

- **9.07:** Reproduce Heine–Cantor sketch identifying where compactness (BW) is used.
- **9.08:** Why does EVT fail on \((0,1)\) and on \([0,\infty)\)? One example each.
- **9.09:** IVT needs continuity on the *closed* interval including endpoints. Counterexample if endpoint behaviour wild: \(f\) on \((0,1]\)... give \(f(x)=1/x\) on \((0,1]\), values skip \(0\) though "crosses"? Discuss.

### C. Error analysis

- **9.10:** Student: "continuous \(\Rightarrow\) uniformly continuous on any domain." Refute with \(1/x\) on \((0,1)\).
- **9.11:** Student applies EVT on \((0,1)\) to \(f(x)=x\). Correct: sup \(1\) not attained.

### D. Applications

- **9.12:** IVT: \(f(x)=x^3+x-1\) has a root in \((0,1)\) (signs \(f(0)=-1,f(1)=1\), polynomial continuous).
- **9.13:** Show \(f(x)=1/x\) uniformly continuous on \([1,2]\) directly (Lipschitz: \(|1/x-1/y|=|x-y|/(xy)\le|x-y|\)).
- **9.14:** EVT application: distance from point to closed bounded set attained — state without full proof (sketch via continuous distance function + EVT).

### E. Transfer and review

- **9.15:** Prove IVT zero case following §9.2 (reproduce sup argument).
- **9.16:** Prove EVT boundedness step: continuous on \([a,b]\) is bounded (BW contradiction sketch).
- **9.17:** Uniform continuity of \(f(x)=\sqrt x\) on \([0,1]\): use \(|\sqrt x-\sqrt y|=|x-y|/(\sqrt x+\sqrt y)\) and prove the bound \(|\sqrt x-\sqrt y|\le\sqrt{|x-y|}\).
- **9.18:** Show \(f(x)=x^2\) on \(\mathbb{R}\) not uniformly continuous: \(\varepsilon=1\), \(x=n,\ y=n+1/(2n)\) for large \(n\)... \(|x-y|\) small, \(|x^2-y^2|\approx1\). Formalise.

### F. Optional challenge

- **9.19:** Darboux property (**stated without proof**): derivatives have IVP even if discontinuous. State hypotheses precisely and give \(f(x)=x^2\sin(1/x)\) flavour example as named, not proved.
- **9.20:** Show \(f(x)=\sin(x^2)\) is continuous but not uniformly continuous on \(\mathbb{R}\). Use pairs \(x_n=\sqrt{2\pi n},\ y_n=\sqrt{2\pi n+\pi/2}\): show \(|x_n-y_n|\to0\) but \(|f(x_n)-f(y_n)|=1\).



---

# 10. Differentiability

**Starting point:** Continuity (Ch. 8); limits of difference quotients (Vol. 7 informal, now rigorous).

**Destination:** Define derivative rigorously, prove algebra/composition rules, and separate differentiability from continuity with sharp counterexamples.

## Readiness check

- **10.R1:** Define \(f'(x_0)\) as a limit.
- **10.R2:** Does differentiable at \(x_0\) imply continuous at \(x_0\)? Sketch.
- **10.R3:** Is \(|x|\) differentiable at \(0\)? Why not?

## 10.1 Definition, one-sided derivatives, algebra

\(f'(x_0)=\lim_{h\to0}\frac{f(x_0+h)-f(x_0)}{h}\) when the limit exists (two-sided). One-sided derivatives \(f'_-,f'_+\) (one-sided \(h\)). **Theorem (proved).** Differentiable at \(x_0\) \(\Rightarrow\) continuous at \(x_0\): \(f(x_0+h)-f(x_0)=h\cdot\frac{f(x_0+h)-f(x_0)}h\to0\cdot f'(x_0)=0\).

**Algebra/composition (stated with proof sketches via limit algebra, Ch. 4):** sum, product, quotient (\(g(x_0)\ne0\)), chain rule: if \(f\) differentiable at \(g(x_0)\) and \(g\) at \(x_0\), then \((f\circ g)'(x_0)=f'(g(x_0))g'(x_0)\). The naive difference-quotient multiplication proof has a gap when \(g(x_0+h)=g(x_0)\) (division by zero in intermediate step); the correct proof uses the \(o(h)\) form \(g(x_0+h)=g(x_0)+g'(x_0)h+o(h)\). Flagged here; the \(o(h)\) characterisation: differentiable iff \(f(x_0+h)=f(x_0)+f'(x_0)h+\varepsilon(h)h\) with \(\varepsilon(h)\to0\).

### Worked example: \(|x|\) not differentiable at \(0\)

Right difference quotient: \(h>0\): \((|h|-0)/h=1\). Left: \(h<0\): \(|h|/h=-1\). One-sided limits differ \(\Rightarrow\) derivative at \(0\) does not exist (but \(|x|\) is continuous there).

:::figure corner-nondifferentiable
\(|x|\) has a corner at \(0\): left slope \(-1\), right slope \(+1\). Continuity holds; differentiability fails — the standard separation example, computed exactly.
:::

## 10.2 Differentiable but badly behaved derivative

\(f(x)=x^2\sin(1/x)\) (\(f(0)=0\)) is differentiable everywhere: at \(0\), difference quotient \(=x\sin(1/x)\to0\), so \(f'(0)=0\); off \(0\), \(f'(x)=2x\sin(1/x)-\cos(1/x)\), discontinuous at \(0\). So derivatives need not be continuous (but they do have Darboux property, Ch. 9 Ex. 9.19, **stated**).

Also \(f(x)=x^{1/2}\) at \(0^+\): infinite derivative (vertical tangent) — derivative does not exist finite; \(x\mapsto x^2\) at \(0\) has zero derivative with horizontal tangent.

### Boundary cases and a second worked example

**Second worked example (one-sided derivatives decide).** Clean case: \(f(x)=|x-1|\) at \(x_0=1\): difference quotient for \(h>0\) is \(1\), for \(h<0\) is \(-1\) (shift \(|x|\) case). Hence not differentiable at \(1\), differentiable elsewhere with \(f'(x)=\pm1\) by side — derivative function is the sign function off \(1\), discontinuous at \(1\) where it does not exist. This mirrors \(x^2\sin(1/x)\) (exists everywhere, discontinuous derivative) — two distinct ways \(f'\) can misbehave at a point.

**Boundary cases.** (i) \(f'(x_0)=0\) does not imply local extremum (\(x^3\) at \(0\), Ex. 10.17). (ii) Infinite one-sided derivative (\(x^{1/2}\) at \(0^+\)) is not differentiability in the finite sense. (iii) Differentiability at endpoints of \([a,b]\) means one-sided derivative relative to interval (Ch. 11 Rolle hypotheses). (iv) \(f\) differentiable everywhere \(\Rightarrow\) continuous everywhere (proved), converse false (\(|x|\)).

### Guided practice

- **10.G1:** Prove \(\frac{d}{dx}x^n=nx^{n-1}\) at \(x_0\) for \(n=2,3\) directly from the definition (factor \(h\)), general \(n\) stated.
- **10.G2:** Show \(f(x)=\sqrt{|x|}\) is not differentiable at \(0\) (difference quotient unbounded).

## Chapter summary

Differentiability is existence of the difference-quotient limit; it implies continuity, strictly stronger. Algebra and chain rule hold (chain proof needs \(o(h)\) care). Corners kill differentiability; \(x^2\sin(1/x)\) shows derivatives can be discontinuous.

## Independent exercises

### A. Fluency

- **10.01:** Compute derivative of \(x^2-3x\) at \(x_0=2\) from definition.
- **10.02:** Left/right derivatives of \(|x+1|\) at \(-1\)?
- **10.03:** Is \(f(x)=x+|x|\) differentiable at \(0\)? One-sided quotients.
- **10.04:** Derivative of \(\sin x\) at \(0\) from definition uses \(\lim_{h\to0}\sin h/h=1\) (**stated** from Vol. 7): compute.
- **10.05:** Show \(f(x)=5\) (constant) has derivative \(0\) everywhere.
- **10.06:** \(f(x)=x\) for \(x\ne0\), \(f(0)=1\): differentiable at \(0\)? Continuous?

### B. Understanding

- **10.07:** Prove differentiable \(\Rightarrow\) continuous (reproduce).
- **10.08:** Why is the elementary chain-rule proof incomplete? State the \(o(h)\) fix.
- **10.09:** Continuous \(\not\Rightarrow\) differentiable: two examples with different failure modes (corner; infinite slope \(\sqrt{|x|}\)).

### C. Error analysis

- **10.10:** Student: "\(f'(0)\) exists because \(|x|\) has slopes \(\pm1\)." Correct via one-sided limits.
- **10.11:** Student differentiates \(1/x\) at \(0\) by formula. What fails?

### D. Applications

- **10.12:** Tangent line to \(y=x^2\) at \((2,4)\): equation via derivative \(4\).
- **10.13:** Chain rule: derivative of \(\sin(x^2)\) at \(x=0\) via stated chain rule (needs \(\cos\) at \(0\), \(\sin h/h\to1\) ingredients flagged).
- **10.14:** Show \(f(x)=|x|^3\) differentiable at \(0\) with \(f'(0)=0\) (quotient \(|h|^2\to0\) with sign).

### E. Transfer and review

- **10.15:** Product rule at a point from definition for \(x\cdot x^2\) explicitly.
- **10.16:** Prove \(f(x)=x^2\sin(1/x)\) differentiable at \(0\) with \(f'(0)=0\).
- **10.17:** Show \(f'(x_0)=0\) does not imply a local extremum: \(f(x)=x^3\) at \(0\) has \(f'(0)=0\) but \(0\) is neither a local max nor a local min (Fermat converse is false).
- **10.18:** Show \(f(x)=\lfloor x\rfloor\) not differentiable (not continuous) at integers.

### F. Optional challenge

- **10.19:** Prove: if \(f'_-(x_0)=f'_+(x_0)\) (finite) then \(f'(x_0)\) exists equal to them (definition chase).
- **10.20:** Weierstrass-adjacent warning: continuous nowhere differentiable functions exist (**stated without proof** — Weierstrass function named; no construction here). State precisely what is being claimed and why Ch. 4–9 examples do not provide one.



---

# 11. Mean Value Theorems and Consequences

**Starting point:** EVT (Ch. 9), differentiability (Ch. 10).

**Destination:** Prove Rolle \(\to\) Lagrange \(\to\) Cauchy MVT in order, derive monotonicity and Lipschitz conclusions, and state L'Hôpital with exact hypotheses.

## Readiness check

- **11.R1:** State Rolle's theorem with all hypotheses.
- **11.R2:** Fermat: interior max + differentiable \(\Rightarrow f'=0\). Where is EVT used?
- **11.R3:** If \(f'=0\) everywhere on an interval, what follows? (Name the theorem.)

## 11.1 Rolle, Lagrange, Cauchy (proved in sequence)

**Fermat (proved):** interior local max at \(c\), differentiable \(\Rightarrow f'(c)=0\) (one-sided quotients have opposite signs \(\le0,\ge0\), limit must be both). **Rolle (proved):** \(f\) continuous on \([a,b]\), differentiable on \((a,b)\), \(f(a)=f(b)\) \(\Rightarrow\exists c:\ f'(c)=0\). Proof: EVT gives max/min; if interior, Fermat; else both extremes at endpoints equal \(\Rightarrow f\) constant, any \(c\) works.

**Lagrange MVT (proved from Rolle):** apply Rolle to \(g(x)=f(x)-f(a)-\frac{f(b)-f(a)}{b-a}(x-a)\); get \(c\) with \(f'(c)=\frac{f(b)-f(a)}{b-a}\).

**Cauchy MVT (proved similarly):** \(g(x)=f(x)-\frac{f(b)-f(a)}{g_2(b)-g_2(a)}(g_2(x)-g_2(a))\) gives \(f'(c)(g_2(b)-g_2(a))=g_2'(c)(f(b)-f(a))\) under hypotheses (\(g_2'\) not both... precisely \(g_2(b)\ne g_2(a)\)).

:::figure mean-value-theorem
For \(f(x)=x^2\) on \([0,2]\), secant slope \(=2\), attained as tangent slope at \(x=1\) (amber). MVT guarantees such a \(c\); Rolle's proof exhibits the mechanism via EVT.
:::

## 11.2 Consequences (proved)

- \(f'\equiv0\) on interval \(\Rightarrow f\) constant (MVT on each \([a,x]\)).
- \(f'>0\) \(\Rightarrow\) strictly increasing; \(f'\ge0\) + ... (nondecreasing; strict needs care: \(f'\ge0\) alone gives nondecreasing, example \(x^3\) at \(0\) shows strict can still hold).
- \(|f'|\le M\Rightarrow |f(b)-f(a)|\le M|b-a|\) (Lipschitz).
- \(f'=g'\) everywhere \(\Rightarrow f-g\) constant.

**L'Hôpital's rule (stated without proof).** If \(f,g\) differentiable on punctured neighbourhood, \(g'\ne0\) there, \(\lim f=\lim g=0\) (or both \(\pm\infty\)), and \(\lim f'/g'\) exists (finite or infinite), then \(\lim f/g\) equals it. Hypotheses are essential; proof omitted by flag (uses Cauchy MVT repeatedly).

### Boundary cases and a second worked example

**Second worked example (Cauchy MVT in action).** On \([0,1]\), \(f(x)=x^2\), \(g(x)=x^3\): Cauchy gives \(c\in(0,1)\) with \(f'(c)(g(1)-g(0))=g'(c)(f(1)-f(0))\), i.e. \(2c=3c^2\), so \(c=2/3\) (exclude \(c=0\)). Check Lagrange separately: secant for \(f\) slope \(1\) at \(c=1/2\); for \(g\) slope \(1\) at \(c=1/\sqrt3\). Cauchy MVT interpolates ratios — the mechanism behind L'Hôpital (**stated**) and Taylor (Ch. 12 **proved** from it).

**Boundary cases.** (i) Rolle fails without \(f(a)=f(b)\): \(f(x)=x\) on \([0,1]\) has \(f'\equiv1\), no zero. (ii) MVT fails if differentiability fails inside: \(f(x)=|x|\) on \([-1,1]\), secant slope \(0\), but \(f'=\pm1\) never \(0\) — single bad point destroys conclusion. (iii) \(f'\equiv0\) on disconnected domain does not imply constant (different constants per component; interval hypothesis essential, Ex. 11.03 note). (iv) L'Hôpital converse false (Ex. 11.09 \((x+\sin x)/x\)).

### Guided practice

- **11.G1:** Apply Rolle to \(f(x)=x^2-3x+2\) on \([1,2]\): find \(c\).
- **11.G2:** Use MVT to bound \(|\sin x-\sin y|\le|x-y|\) (derivative \(\cos\), \(|\cos|\le1\) stated from Vol. 7).

## Chapter summary

Rolle (via EVT+Fermat) \(\Rightarrow\) Lagrange \(\Rightarrow\) Cauchy \(\Rightarrow\) Taylor remainder (Ch. 12). Monotonicity and Lipschitz bounds are MVT corollaries. L'Hôpital is powerful but hypothesis-bound and **stated without proof** here.

## Independent exercises

### A. Fluency

- **11.01:** Verify Rolle hypotheses and find \(c\) for \(f(x)=x^2-4\) on \([-2,2]\).
- **11.02:** MVT on \(f(x)=x^2\) on \([0,1]\): find \(c\).
- **11.03:** If \(f'(x)=0\) for all \(x\in(0,1)\), show \(f\) constant on \([0,1]\) (continuity at ends assumed).
- **11.04:** Bound \(|e^{0.5}-1|\) via MVT with \(|e^x|\le e^{0.5}\) on \([0,0.5]\)... give numeric bound \(\le0.5e^{0.5}\).
- **11.05:** Fermat fails at endpoint: \(f(x)=x\) on \([0,1]\), max at \(1\), \(f'=1\ne0\). Explain hypothesis.
- **11.06:** Cauchy MVT: \(f(x)=x^2,g(x)=x\) on \([0,1]\) gives which \(c\)?

### B. Understanding

- **11.07:** Prove Lagrange from Rolle by exhibiting \(g\) (§11.1).
- **11.08:** Why does \(f'\ge0\) not immediately give strictly increasing? Example where \(f'=0\) at a point yet strictly increasing (\(x^3\)).
- **11.09:** State L'Hôpital hypotheses and give a failure when \(f'/g'\) limit does not exist (\(f=x+\sin x\)-type \(\infty/\infty\) flavour: \((x+\sin x)/x\)).

### C. Error analysis

- **11.10:** Student applies MVT to \(f(x)=1/x\) on \([-1,1]\). Which hypotheses fail?
- **11.11:** Student concludes \(f'=0\) at interior max without differentiability (\(|x|\) min at \(0\)). Correct.

### D. Applications

- **11.12:** Show \(e^x\ge1+x\) for all real \(x\) via MVT/convexity argument (define \(g=e^x-1-x\), \(g'=e^x-1\) sign analysis).
- **11.13:** \(\ln(1+x)\le x\) for \(x>0\) via MVT on \(\ln\).
- **11.14:** Limit \(\lim_{x\to0}(\sin x)/x=1\) is standard (**stated**); L'Hôpital consistency check: \(\cos x/1\to1\). (No circularity: L'Hôpital stated, limit earlier flagged as standard.)

### E. Transfer and review

- **11.15:** Prove \(|f(b)-f(a)|\le M(b-a)\) from \(|f'|\le M\) (MVT).
- **11.16:** If \(f'=g'\) on interval, prove \(f-g\) constant.
- **11.17:** Mean value inequality trap: \(f(x)=x^{1/3}\) on \([-1,1]\) — hypotheses fail at \(0\) (not differentiable); MVT conclusion? Discuss.
- **11.18:** L'Hôpital: \(\lim_{x\to0}(e^x-1-x)/x^2=1/2\) using stated rule twice (flags: hypotheses checked each time).

### F. Optional challenge

- **11.19:** Prove Cauchy MVT from Rolle (§11.1 \(g\) construction) with hypotheses listed.
- **11.20:** Taylor preview: derive \(|R_1|\le \frac{M_2}{2}(x-a)^2\) shape from Cauchy MVT applied twice (**stated-as-derived**: full proof Ch. 12).



---

# 12. Taylor's Theorem with Remainder

**Starting point:** Cauchy MVT (Ch. 11).

**Destination:** Prove Taylor's theorem with Lagrange remainder from Cauchy MVT, and use it for estimates with explicit error control.

## Readiness check

- **12.R1:** Write the degree-\(n\) Taylor polynomial of \(f\) at \(a\).
- **12.R2:** For \(e^x\) at \(0\), degree \(2\) polynomial is?
- **12.R3:** What does \(R_n=O((x-a)^{n+1})\) mean as \(x\to a\)?

## 12.1 Statement and proof (proved)

**Taylor's theorem.** Let \(f\) be \(n\) times differentiable on an interval \(I\) containing \(a,x\), with \(f^{(n+1)}\) existing on the interior segment. Then

\[
f(x)=\sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x-a)^k+R_n,\qquad
R_n=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}
\]
for some \(\xi\) strictly between \(a\) and \(x\) (Lagrange remainder).

*Proof (sketched induction via Cauchy MVT, main steps).* Define \(R_n(x)\) as \(f(x)-P_n(x)\). Fix \(x\); auxiliary \(F(t)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(t)}{k!}(x-t)^k\), \(G(t)=(x-t)^{n+1}\). \(F(x)=0\); \(F(a)=R_n(x)\); \(G(x)=0\), \(G(a)=(x-a)^{n+1}\). Cauchy MVT: \(F'(\xi)/G'(\xi)=F(a)/G(a)\) form gives \(F'(t)=-\frac{f^{(n+1)}(t)}{n!}(x-t)^n\) (telescoping derivatives), \(G'(t)=-(n+1)(x-t)^n\); substitute: \(R_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}\). Telescoping computation shown; interval hypotheses (continuity/differentiability of \(F,G\) on \([a,x]\)) must be checked — flagged as the routine-but-essential step. **Proof level: sketched with computations given.**

:::figure taylor-approximations
\(e^x\) (black) with degree-2 Taylor \(1+x+x^2/2\) (dashed, diverges from \(e^x\) for \(|x|\) large) and degree-4 (amber, tracks on a wider interval). Theorem quantifies the gap via \(e^\xi x^{5}/5!\).
:::

## 12.2 Uses and limits

Remainder bounds require bounding \(f^{(n+1)}\) on the segment: \(|R_n|\le\frac{M_{n+1}}{(n+1)!}|x-a|^{n+1}\). Analyticity (remainder \(\to0\) for fixed \(x\) as \(n\to\infty\)) is a separate question (Ch. 16 power series); Taylor polynomial \(\ne\) series sum without that check. Classic caution: \(f(x)=e^{-1/x^2}\) (\(f(0)=0\)) has all derivatives \(0\) at \(0\) yet \(f\not\equiv0\) (**stated example**; derivative computations omitted — flagged).

### Boundary cases and a second worked example

**Second worked example (choosing degree by remainder).** Approximate \(\ln(1.2)\) to guaranteed error \(<10^{-4}\) using degree \(n\) at \(0\), \(x=0.2\): \(R_n=\frac{(-1)^n}{n+1}\frac{x^{n+1}}{(1+\xi)^{n+1}}\)-form via \(f^{(n+1)}(\xi)=(-1)^n n!/(1+\xi)^{n+1}\), so \(|R_n|\le x^{n+1}/(n+1)\) (since \((1+\xi)^{-(n+1)}\le1\)). Need \(0.2^{\,n+1}/(n+1)<10^{-4}\): \(n+1=4\): \(0.0016/4=4\times10^{-4}\) too big; \(n+1=5\): \(0.00032/5=6.4\times10^{-5}\) works. Degree \(4\) suffices by this bound (alternating refinements could sharpen, **stated**).

**Boundary cases.** (i) Remainder at endpoint \(x\) where \(f^{(n+1)}\) blows up (e.g. \(\ln(1+x)\) at \(x=-1\) side): theorem requires differentiability on segment including approach to endpoint. (ii) \(x=a\): \(R_n=0\) trivially; \(\xi\) degenerate — statement is for \(x\ne a\). (iii) Large \(|x-a|\): Taylor polynomial is a local object; degree \(4\) for \(e^x\) at \(x=10\) is useless (Fig. 12.1 divergence). (iv) \(C^\infty\) non-analytic \(e^{-1/x^2}\) (**stated**): all Taylor polynomials \(0\) at \(0\), function nonzero — Taylor data need not determine \(f\) without analyticity (Ch. 16).

### Guided practice

- **12.G1:** Taylor-expand \(\sin x\) at \(0\) to degree \(3\) with remainder form.
- **12.G2:** Bound \(|\,e^{0.1}-(1+0.1+0.1^2/2)\,|\) using \(|R_2|\le e^{0.1}(0.1)^3/6\) numerically.

## Chapter summary

Taylor with Lagrange remainder is proved (sketch + telescoping computation) from Cauchy MVT — no circular appeal to series. Always bound the \((n+1)\)-st derivative on the whole segment; polynomial approximation without remainder control is numerology.

## Independent exercises

### A. Fluency

- **12.01:** Degree-1 Taylor of \(\ln(1+x)\) at \(0\) with \(R_1\) exact form via \(\xi\).
- **12.02:** \(e^x\) degree-3 at \(0\): polynomial and \(R_3\).
- **12.03:** \(\cos x\) degree-2 at \(0\) with remainder.
- **12.04:** Bound \(|\sqrt{1.01}-1.005|\) via Taylor of \(\sqrt{1+x}\) at \(0\), \(x=0.01\), degree 1 (\(M_2\) bound on segment).
- **12.05:** Verify \(R_0\) is exactly MVT.
- **12.06:** \((1+x)^\alpha\) degree-1 at \(0\) remainder shape.

### B. Understanding

- **12.07:** Why Cauchy MVT, not Lagrange MVT, in the proof? (Auxiliary ratio.)
- **12.08:** Remainder \(\to0\) as \(x\to a\) for fixed \(n\): rate? As \(n\to\infty\) for fixed \(x\): different question — explain.
- **12.09:** \(e^{-1/x^2}\) caution: what does it refute? (Flagged stated example.)

### C. Error analysis

- **12.10:** Student sums infinite Taylor series of \(\sin\) at \(x=10\) claiming equality. What check is missing? (Convergence to \(f\) — here true eventually, but must be verified; radius \(=\infty\) is Ch. 16.)
- **12.11:** Student bounds \(R_n\) using \(f^{(n+1)}(a)\) instead of \(\sup\) on segment. Correct it.

### D. Applications

- **12.12:** \(\ln(1.1)\approx0.1-0.005=0.095\) with alternating remainder bound \(|R_2|\le x^3/3\)-type estimate for \(x=0.1\) (derive via \(\xi\)).
- **12.13:** Degree needed: \(e^{0.1}\) to error \(<10^{-6}\) using \(M=e^{0.1}\), find \(n\).
- **12.14:** Show \(\sin x=x-x^3/6+O(x^5)\) as \(x\to0\) (remainder form).

### E. Transfer and review

- **12.15:** Prove \(R_1=\frac{f''(ξ)}2(x-a)^2\) is the natural sharpening of MVT (compare Ch. 11).
- **12.16:** Taylor for \(1/(1-x)\) at \(0\), degree 2, remainder \(x^3/(1-ξ)^2\) form.
- **12.17:** Bound \(\ln2\) using degree-3 Taylor at \(0\) for \(\ln(1+x)\) at \(x=1\)? Remainder segment \([0,1]\), \(f^{(4)}(\xi)=-6/(1+\xi)^4\); compute bound.
- **12.18:** Peano form: \(f(x)=P_n(x)+o((x-a)^n)\) — state hypotheses (only \(n\) derivatives at \(a\)) vs Lagrange (needs \(n+1\) on segment). (**Stated.**)

### F. Optional challenge

- **12.19:** Reproduce the telescoping \(F'(t)\) computation (§12.1) in full.
- **12.20:** \((\star)\) Analyticity: \(f\) analytic at \(a\) if Taylor series converges to \(f\) near \(a\). \(\sin,e^x\) are (**stated**); \(e^{-1/x^2}\) is not at \(0\). Distinguish from \(C^\infty\).



---

# 13. The Riemann Integral: Darboux Sums

**Starting point:** Suprema (Ch. 3), continuity (Ch. 8).

**Destination:** Define upper/lower integrals via partitions, prove integrability criterion, and compute integrals of standard functions.

## Readiness check

- **13.R1:** For partition \(P\) of \([a,b]\), define \(M_i,m_i\) and \(U(f,P),L(f,P)\).
- **13.R2:** Why \(L(f,P)\le U(f,P)\) always (bounded \(f\))?
- **13.R3:** What refinement does to \(U,L\)? (Monotonicity direction.)

## 13.1 Darboux construction

Fix bounded \(f\) on \([a,b]\). Partition \(P:a=x_0<\cdots<x_n=b\). \(M_i=\sup f|_{[x_{i-1},x_i]}\), \(m_i=\inf\). \(U(f,P)=\sum M_i\Delta x_i\), \(L(f,P)=\sum m_i\Delta x_i\). Refinement increases \(L\), decreases \(U\) (**proved** by splitting one interval). \(\underline\int=\sup_P L\), \(\overline\int=\inf_P U\). \(f\) **Riemann integrable** if equal; common value \(\int_a^b f\).

**Integrability criterion (proved).** \(f\) integrable iff \(\forall\varepsilon>0\,\exists P:\ U(f,P)-L(f,P)<\varepsilon\). Proof: (\(\Rightarrow\)) choose \(P_1,P_2\) nearly attaining sup/inf, common refinement; (\(\Leftarrow\)) sandwiched integrals differ \(<\varepsilon\) for all \(\varepsilon\), hence equal.

### Worked example: lower sum for \(f(x)=x\) on \([0,1]\), \(n\) equal parts

\(L=\sum_{i=1}^n\frac{i-1}{n}\cdot\frac1n=\frac{n-1}{2n}\to\frac12\); \(U=\frac{n+1}{2n}\to\frac12\); gap \(1/n\to0\); integrable with integral \(1/2\) by criterion. (Matches Vol. 7 antiderivative answer — now justified as limit of sums.)

:::figure riemann-rectangles
Lower rectangles for \(f(x)=x+0.5\) on \([0,3]\) with 6 panels: rectangles sit under the graph (increasing \(f\)). Upper rectangles would sit above. Gap shrinks under refinement for reasonable \(f\).
:::

## 13.2 Sufficient conditions (proved/sketched)

Continuous on \([a,b]\) \(\Rightarrow\) integrable (**proved sketch**: uniform continuity (Ch. 9) gives oscillation \(< \varepsilon/(b-a)\) on fine partitions). Bounded with finitely many discontinuities \(\Rightarrow\) integrable (isolate bad intervals with small total length; bound oscillation crudely elsewhere — sketch flagged). Linearity, monotonicity of integral, additivity over subintervals: standard, proved from sums (flagged routine).

:::figure integrable-jump
Step function with jumps at \(x=1,2\) only: integrable despite discontinuity. Finitely many bad points can be fenced into intervals of arbitrarily small total length.
:::

### Boundary cases and a second worked example

**Second worked example (oscillation bound).** \(f(x)=\sin x\) on \([0,2\pi]\): uniform continuity route (§13.2). Direct oscillation estimate: on intervals of length \(\delta\), \(|\sin x-\sin y|\le|x-y|<\delta\) (Lipschitz \(|\sin'|\le1\) **stated** from Vol. 7 derivative bound), so \(U-L\le\sum\delta\cdot\Delta x_i=\delta(2\pi)\); choose mesh \(\delta<\varepsilon/(2\pi)\). Integrable. The same Lipschitz idea proves every Lipschitz function on \([a,b]\) integrable (oscillation \(\le L\Delta x_i\)) — **proved** by this estimate.

**Boundary cases.** (i) Unbounded \(f\): Darboux sums undefined (Ex. 13.05) — improper integrals are a separate limit notion (Ch. 14). (ii) Dirichlet \(1_{\mathbb{Q}}\): \(U-L=b-a\) for every partition (Ex. 13.20). (iii) Finite discontinuities integrable: fence each bad point in interval of total length \(<\varepsilon/(2M)\) with \(M\) oscillation bound. (iv) Integrable \(f\) can have \(f^2\) non-integrable? For Riemann with bounded \(f\), \(f\) integrable \(\Rightarrow f^2\) integrable needs proof via oscillation (\(\mathrm{osc}(f^2)\le2M\,\mathrm{osc}(f)\) on intervals where \(|f|\le M\) — **sketched**; flagged).

### Guided practice

- **13.G1:** Compute \(U-L\) for \(f(x)=1\) (constant) on \([a,b]\), any \(P\).
- **13.G2:** Show \(f(x)=x^2\) integrable on \([0,b]\) via continuity theorem (cite Ch. 9 uniform continuity route).

## Chapter summary

Integrability = upper/lower gap arbitrarily small. Continuity suffices; finite discontinuities allowed. The integral is defined directly, without antiderivatives — FTC (Ch. 14) then connects the two constructions.

## Independent exercises

### A. Fluency

- **13.01:** \(U,L\) for \(f\equiv2\) on \([0,3]\) with any partition.
- **13.02:** Monotonicity: if \(f\le g\) both integrable, \(\int f\le\int g\). (One-line via \(L,U\).)
- **13.03:** \(\int_0^1x\,dx\) via §13.1 sums: value?
- **13.04:** Additivity: statement for \(a<c<b\).
- **13.05:** Is \(f(x)=1/x\) (\(x>0\)), \(f(0)=0\) bounded on \([0,1]\)? Integrable there (Riemann)? Justify boundedness first.
- **13.06:** Refinement: \(P'\supset P\Rightarrow L(f,P')\ge L(f,P)\). Why (one interval split)?

### B. Understanding

- **13.07:** Prove criterion (\(\Leftarrow\)) direction (§13.1).
- **13.08:** Continuous \(\Rightarrow\) integrable: where does uniform continuity enter?
- **13.09:** Bounded is necessary: \(L,U\) undefined (infinite sup) otherwise. Example \(1/x\) at \(0\) on \([0,1]\) unbounded.

### C. Error analysis

- **13.10:** Student: "integrable \(\Rightarrow\) continuous." Refute (step function, jumps at 1,2).
- **13.11:** Student computes \(\int_0^1 1/x\,dx\) by improper formula \(=+\infty\) and calls \(f\) Riemann integrable on \([0,1]\). Correct the category error (unbounded \(\Rightarrow\) not Riemann integrable in Darboux sense; improper integral separate, Ch. 14).

### D. Applications

- **13.12:** \(\int_0^2 (x+1)\,dx=4\) via sums or linearity from \(\int x\) computations (show steps from \(L,U\) for \(x\) on \([0,2]\) scaled).
- **13.13:** Estimate \(\int_0^1 e^x dx\) bounds via \(U-L\) on partition \([0,\tfrac12,1]\) (monotone \(e^x\): \(M_i\) right endpoints, \(m_i\) left).
- **13.14:** Area interpretation: integrable \(f\ge0\) integral \(=\) area (state; rectangles).

### E. Transfer and review

- **13.15:** Prove refinement monotonicity for one split interval.
- **13.16:** Linearity: \(\int (cf)=c\int f\) from \(U,L\) (case \(c\ge0\); \(c<0\) swaps sup/inf — handle).
- **13.17:** \(f\) integrable on \([a,b]\) \(\Rightarrow\) \(|f|\) integrable? And converse? (One true, one false: \(|f|\) integrable always if \(f\) is — via \(|\,|f|\)-oscillation \(\le\) oscillation; converse false \(\sin(1/x)\)-flavour / Dirichlet-type signed example \(\pm1\)... give \(f(x)=1\) rationals, \(-1\) irrationals: \(|f|\equiv1\) integrable, \(f\) not. State argument.)
- **13.18:** Bounded monotone function on \([a,b]\) integrable (uniform partition: \(U-L=\frac{b-a}{n}(f(b)-f(a))\)). Prove formula.

### F. Optional challenge

- **13.19:** Lebesgue criterion (**stated without proof**): bounded \(f\) on \([a,b]\) Riemann integrable iff discontinuous set has measure zero. State what this explains (Thomae integrable, Dirichlet not).
- **13.20:** Dirichlet \(1_{\mathbb{Q}}\) on \([0,1]\): \(U=1,L=0\) for every \(P\); not integrable. Prove every subinterval has sup \(1\), inf \(0\) (density of both sets).



---

# 14. Fundamental Theorem of Calculus and Improper Integrals

**Starting point:** Riemann integral (Ch. 13), continuity/differentiability (Chs. 8, 10).

**Destination:** Prove both FTC parts under exact hypotheses, handle improper integrals as limits, and state where continuity is essential.

## Readiness check

- **14.R1:** State FTC Part 1 (\(F(x)=\int_a^x f\)) and Part 2 (\(\int_a^b f'=F(b)-F(a)\)).
- **14.R2:** Does FTC1 need \(f\) continuous at \(x\)? What if merely integrable?
- **14.R3:** Define \(\int_0^\infty e^{-x}dx\) as a limit. Value?

## 14.1 FTC Part 1 (proved for continuous \(f\))

Let \(f\) continuous on \([a,b]\), \(F(x)=\int_a^x f\). Then \(F'(x)=f(x)\). *Proof:* \(\frac{F(x+h)-F(x)}h-f(x)=\frac1h\int_x^{x+h}(f(t)-f(x))dt\); bound by \(\sup|f-f(x)|\to0\) (continuity). **Continuity at \(x\) is used.** If \(f\) merely integrable, \(F\) is continuous everywhere and differentiable at continuity points of \(f\) with \(F'=f\) there (**stated** extension; proof via Lebesgue points omitted — flagged).

:::figure integral-function
\(F(x)=\int_0^x(0.5t+1)dt=x^2/4+x\) (red, value \(3\) at \(x=2\), green dot) accumulates area under \(f\) (black). FTC1: slope of red at \(x\) equals height of black graph.
:::

## 14.2 FTC Part 2 (proved)

If \(F'=f\) on \([a,b]\) with \(f\) continuous (or merely integrable with \(F\) differentiable everywhere — hypotheses stated precisely in proof), then \(\int_a^b f=F(b)-F(a)\). *Proof for continuous \(f\):* \(G(x)=F(x)-\int_a^x f\) has \(G'=0\) (FTC1) \(\Rightarrow G\) constant \(=0\). The general version (integrals of derivatives) needs care (e.g. \(F\) differentiable everywhere, \(f=F'\) integrable): **stated** with hypotheses; this book uses continuous case plus explicitly checked cases.

**Warning example (stated):** \(F(x)=x^2\sin(1/x^2)\) type derivatives can fail Riemann integrability (unbounded near \(0\)) — FTC2 cannot be invoked blindly. Flagged; construction details omitted.

## 14.3 Improper integrals

\(\int_a^\infty f=\lim_{R\to\infty}\int_a^R f\) if limit exists finite; similarly at singular endpoints. **Comparison (sketch-proved via monotonicity of integrals):** \(0\le f\le g\) eventually, \(\int g\) conv \(\Rightarrow\int f\) conv. \(p\)-integrals: \(\int_1^\infty x^{-p}\) converges iff \(p>1\); \(\int_0^1x^{-p}\) converges iff \(p<1\) (antiderivative computations, **proved** by evaluation).

### Boundary cases and a second worked example

**Second worked example (FTC1 fails at a jump, precisely where).** \(f(t)=0\) for \(t<0\), \(f(t)=1\) for \(t\ge0\) on \([-1,1]\), \(F(x)=\int_{-1}^x f\). For \(x<0\): \(F(x)=0\), slope \(0=f(x)\). For \(x>0\): \(F(x)=x\), slope \(1=f(x)\). At \(x=0\): left slope \(0\), right slope \(1\), \(F'(0)\) does not exist, and \(f\) is discontinuous at \(0\) — exactly as FTC1's continuity hypothesis predicts. \(F\) is still continuous everywhere (Ex. 14.15 Lipschitz for bounded \(f\)).

**Boundary cases.** (i) Improper at both ends: \(\int_{-\infty}^{\infty}\) needs independent limits both tails (PV symmetric limit can exist while improper diverges, Ex. 14.20). (ii) \(p=1\) diverges at both \(0\) and \(\infty\) logarithmically — the borderline case. (iii) FTC2 with \(f\) continuous is proved; with \(F'=f\) \(f\) unbounded near endpoint, Riemann integral may not exist (warning §14.2 **stated**). (iv) Comparison for improper integrals needs eventual sign control or absolute comparison (\(|f|\le g\)).

### Guided practice

- **14.G1:** \(F(x)=\int_0^x\cos t\,dt\); find \(F'\) and \(F(2\pi)\) (use FTC1 + Vol. 7 integral \(\sin\)).
- **14.G2:** Evaluate \(\int_1^\infty x^{-2}dx\) as improper limit.

## Chapter summary

FTC1 (continuity \(\Rightarrow F'=f\), proved) and FTC2 (antiderivative evaluation, proved in continuous case) identify Darboux integral with Vol. 7 antiderivative calculus — under hypotheses. Improper integrals are limits; comparison and \(p\)-tests govern them.

## Independent exercises

### A. Fluency

- **14.01:** \(\frac{d}{dx}\int_0^x t^2dt\) at \(x=3\).
- **14.02:** \(\int_0^1 3x^2dx\) via FTC2.
- **14.03:** \(\int_0^\infty e^{-x}dx\) value.
- **14.04:** \(\int_0^1 x^{-1/2}dx\) (improper at \(0\)): converge? value?
- **14.05:** \(\int_1^\infty 1/x\,dx\): converge?
- **14.06:** \(F(x)=\int_2^x\frac{dt}{t}\); \(F'(1)\)? Domain care: \(x>0\).

### B. Understanding

- **14.07:** Prove FTC1 bound step (§14.1 integral average estimate).
- **14.08:** Why does FTC1 conclusion fail (\(F'=f\) everywhere) for merely integrable \(f\)? Give step-function example: \(F\) piecewise linear, corners at jumps.
- **14.09:** Comparison test for improper integrals: state hypotheses (positivity essential?).

### C. Error analysis

- **14.10:** Student: "\(\int_0^1 1/x^2 dx = [-1/x]_0^1\) finite." Correct (diverges; antiderivative blow-up).
- **14.11:** Student applies FTC2 to unbounded derivative-type \(F\) without integrability check. State the missing hypothesis.

### D. Applications

- **14.12:** \(\int_0^\pi\sin x\,dx=2\) via antiderivative \(-\cos\).
- **14.13:** Area between \(y=x^2\) and \(y=x\) on \([0,1]\): \(\int_0^1(x-x^2)=1/6\) (setup + FTC2).
- **14.14:** \(\int_1^e\frac{dx}{x}=1\) via \(\ln\).

### E. Transfer and review

- **14.15:** Prove: \(F(x)=\int_a^x f\) continuous if \(f\) integrable (**sketch**: \(|F(x+h)-F(x)|\le\int_x^{x+h}|f|\le M|h|\) for bounded \(f\) — Lipschitz, proved here for bounded case).
- **14.16:** \(p\)-test at \(\infty\): \(\int_1^\infty x^{-p}\) iff \(p>1\) (antiderivative cases \(p=1\) log diverge, \(p\ne1\) power).
- **14.17:** \(\int_0^1x^{-p}\) iff \(p<1\) similarly; boundary \(p=1\) both diverge (log).
- **14.18:** If \(f\) continuous and \(F'=f\), \(F\) unique up to constant on interval (MVT, Ch. 11).

### F. Optional challenge

- **14.19:** Length/arc (**stated**): \(L=\int_a^b\sqrt{1+(f')^2}\) for \(C^1\) \(f\) — formula stated, derivation (sup of polygonal lengths) omitted. State hypotheses.
- **14.20:** Cauchy principal value warning: \(\int_{-1}^1 dx/x\) symmetric limit \(0\) exists as PV but improper integral diverges (both sides \(+\infty\) magnitude). Explain why PV \(\ne\) convergence.



---

# 15. Sequences of Functions and Uniform Convergence

**Starting point:** Continuity, integration of continuous functions (Chs. 8, 13–14).

**Destination:** Define pointwise vs uniform convergence, prove preservation theorems, and diagnose failures with \(x^n\) and moving tents.

## Readiness check

- **15.R1:** Define pointwise convergence of \(f_n\to f\) on \(S\); uniform convergence.
- **15.R2:** Limit of \(x^n\) on \([0,1]\) pointwise? Uniformly?
- **15.R3:** \(\sup_S|f_n-f|\to0\) equivalent to uniform convergence? (State.)

## 15.1 Definitions and the sup criterion (proved equivalence)

Pointwise: \(\forall x\,\forall\varepsilon\,\exists N(x,\varepsilon)\,\forall n\ge N:\ |f_n(x)-f(x)|<\varepsilon\). Uniform: \(N\) independent of \(x\). Criterion: uniform \(\iff\) \(M_n:=\sup_{x\in S}|f_n(x)-f(x)|\to0\) (when \(M_n\) finite; if \(M_n=\infty\) infinitely often, cannot converge uniformly). Proof is definition unpacking both ways.

:::figure xn-uniform
\(x^n\) on \([0,1]\) (\(n=1,2,4,8\)): pointwise \(\to0\) for \(x<1\), \(\to1\) at \(x=1\); limit discontinuous. Near \(x=1\), \(x^n\) stays near \(1\) for each fixed \(n\): \(\sup\) gap \(=1\) for all \(n\), so convergence is not uniform. Computed graphs.
:::

## 15.2 What uniform convergence preserves (proved)

- **Continuity:** \(f_n\) continuous, \(f_n\to f\) uniformly \(\Rightarrow f\) continuous. *Proof:* \(3\varepsilon\) argument: approximate \(f\) by \(f_N\) uniformly within \(\varepsilon/3\), use continuity of \(f_N\) at \(x_0\) within \(\varepsilon/3\), triangle inequality. **Proved.**
- **Termwise integration:** \(f_n\) continuous on \([a,b]\), uniform \(\Rightarrow\int f_n\to\int f\) (bound \(|\int(f_n-f)|\le(b-a)M_n\to0\)). **Proved.**
- **Termwise differentiation fails in general** — needs uniform convergence of \(f_n'\) (plus one-point convergence). Counterexample flavour: \(f_n(x)=\sin(nx)/n\to0\) uniformly, \(f_n'(x)=\cos(nx)\) diverges. Stated here as diagnosis; positive theorem (**stated with proof sketch** via MVT) in exercises.

:::figure weierstrass-spikes
Moving tent of height \(1\) shrinking/moving: \(f_n\to0\) pointwise (each \(x\) eventually missed), \(\sup|f_n-0|=1\) for all \(n\): not uniform. Schematic spikes are triangular tents computed in the figure code (centres/widths as captioned by construction, not a named theorem's graph).
:::

### Boundary cases and a second worked example

**Second worked example (uniform Cauchy criterion).** \(f_n(x)=\sum_{k=1}^n x^k/k!\) (partial sums of \(e^x\)) on \([-1,1]\): uniform Cauchy because tail \(\sum_{k>n}|x|^k/k!\le\sum_{k>n}1/k!\to0\) uniformly in \(x\) (Weierstrass M-test **stated** Ex. 15.13). Hence \(f_n\) converges uniformly to a continuous limit — which is \(e^x\) by pointwise identification \(f_n(x)\to e^x\). M-test is the workhorse: dominate uniformly by a convergent numerical series.

**Boundary cases.** (i) Uniform on \([0,r]\) (\(r<1\)) but not \([0,1]\) for \(\sum x^n\): radius/domain matters (Ch. 16). (ii) \(f_n\to f\) uniformly on every \([0,1-1/k]\) but not \([0,1]\) (\(x^n\) on subintervals \([0,r]\): \(\sup=r^n\to0\) uniform there!) — local uniformity vs global. (iii) Pointwise limit discontinuous \(\Rightarrow\) not uniform (contrapositive, Ex. 15.G2 pattern) is often the fastest non-uniformity proof. (iv) Uniform convergence of \(f_n'\) plus pointwise \(f_n\) \(\Rightarrow\) derivative limit (Ex. 15.20 **sketch**); \(f_n\) uniform alone insufficient (\(\sin(nx)/n\)).

### Guided practice

- **15.G1:** Show \(f_n(x)=x/n\) on \(\mathbb{R}\) converges uniformly to \(0\)? — No: \(\sup_{\mathbb{R}}|x/n|=\infty\). Restrict to \([-1,1]\): \(\sup=1/n\to0\), uniform. Contrast domains.
- **15.G2:** \(f_n(x)=1/(1+nx^2)\) on \([0,1]\): pointwise limit (\(0\) for \(x>0\), \(1\) at \(0\)) discontinuous \(\Rightarrow\) not uniform (contrapositive of continuity preservation). No \(\sup\) computation needed.

## Chapter summary

Uniform = sup-gap \(\to0\). It preserves continuity and integrals; it does not come free with differentiation. Pointwise limits of continuous functions can be discontinuous (\(x^n\), \(1/(1+nx^2)\)); sup-gap diagnosis decides uniformity.

## Independent exercises

### A. Fluency

- **15.01:** \(f_n=1/n\) (constant functions) on \(\mathbb{R}\): uniform to \(0\)? \(\sup\) gap.
- **15.02:** \(f_n(x)=x^n/n\) on \([0,1]\): pointwise? uniform? (\(\sup=1/n\) at \(x=1\).)
- **15.03:** \(f_n(x)=e^{-nx}\) on \([0,1]\): pointwise limit? uniform?
- **15.04:** Show \(|\int_0^1(f_n-f)|\le M_n\) form of termwise integration bound.
- **15.05:** Moving tent \(f_n\) height \(1\) supported in \((1/(n+1),1/n)\): pointwise limit on \([0,1]\)? sup gap?
- **15.06:** \(f_n(x)=\sin(nx)/n\) on \(\mathbb{R}\): uniform to \(0\)? \(f_n'\) behaviour?

### B. Understanding

- **15.07:** Prove continuity preservation (3\(\varepsilon\) argument, reproduce).
- **15.08:** Why does \(x^n\) on \([0,1]\) not converge uniformly, two ways (sup gap; discontinuous limit)?
- **15.09:** Differentiation needs \(f_n'\) uniform: explain with \(\sin(nx)/n\).

### C. Error analysis

- **15.10:** Student claims: "the integral of the pointwise limit always equals the limit of the integrals." Give a counterexample (a spike sequence \(f_n\) on \([0,1]\) with \(f_n\to0\) pointwise but \(\int_0^1 f_n\not\to0\)), and state the corrected hypothesis (uniform convergence, §15.2) under which termwise integration is valid.
- **15.11:** Student claims \(x/n\to0\) uniformly on \(\mathbb{R}\). Refute via sup \(=\infty\).

### D. Applications

- **15.12:** \(\sum_{k\ge0}x^k\) on \([0,r]\), \(r<1\): partial sums uniform? (\(M_n\le r^{n+1}/(1-r)\) geometric tail.) Conclude limit \(1/(1-x)\) continuous there — consistent.
- **15.13:** Weierstrass M-test (**stated**): \(|f_n|\le M_n\) with \(\sum M_n\) convergent \(\Rightarrow\) series of functions converges uniformly. Apply to \(\sum x^n/n!\) on \([-1,1]\).
- **15.14:** \(f_n(x)=x/(1+nx^2)\) on \([0,1]\): pointwise \(0\); uniform? (\(\sup\) at \(x=1/\sqrt n\): value \(\approx1/(2\sqrt n)\to0\): uniform — show bound \(|f_n|\le1/(2\sqrt n)\) by AM-GM or calculus-free \(1+nx^2\ge2\sqrt n x\).)

### E. Transfer and review

- **15.15:** Prove sup criterion equivalence (§15.1).
- **15.16:** If \(f_n\to f\) uniformly and \(f_n\to g\) pointwise... uniqueness: \(f=g\). (One line via sup.)
- **15.17:** Cauchy criterion uniform: \(\forall\varepsilon\,\exists N\,\forall m,n\ge N\,\forall x:\ |f_m-f_n|<\varepsilon\). State and relate to sup.
- **15.18:** Show a uniform limit of differentiable functions need not be differentiable: take piecewise-linear \(f_n\to|x|\) uniformly (constructed below in the solution), with \(|x|\) not differentiable at \(0\). Conclude differentiation cannot be preserved without hypotheses on \(f_n'\).

### F. Optional challenge

- **15.19:** Dini's theorem (**stated without proof**): monotone sequence of continuous functions to continuous limit on compact \(\Rightarrow\) uniform. State hypotheses; \(x^n\) fails monotonicity in \(n\)? (Decreasing in \(n\) for \(x\in(0,1)\) but limit discontinuous — hypothesis fails, so no contradiction.)
- **15.20:** Termwise differentiation positive form (**sketch**): if \(f_n\) differentiable, \(f_n'\to g\) uniformly, \(f_n(x_0)\) converges at one \(x_0\), then \(f_n\to F\) uniformly on interval with \(F'=g\). Proof via MVT/integration of derivatives — main steps; full details flagged.



---

# 16. Power Series and a Metric-Space Perspective

**Starting point:** Series (Ch. 6), uniform convergence (Ch. 15), Taylor (Ch. 12).

**Destination:** Determine radii of convergence, justify termwise operations inside the radius, and glimpse metric spaces as the general setting (full theory: Volume 13).

## Readiness check

- **16.R1:** Radius of \(\sum x^n/n!\)? \(\sum x^n\)?
- **16.R2:** Inside its interval of convergence, can a power series be differentiated termwise? (Answer with hypotheses.)
- **16.R3:** Define metric \(d\) on a set \(X\) (three axioms).

## 16.1 Radius of convergence

For \(\sum a_n(x-a)^n\), let \(R\) be supremum of \(r\) such that convergence holds for \(|x-a|<r\) (possibly \(0,\infty\)). Inside \((-R,R)\) (shifted): absolute convergence (**stated**; proof via comparison with geometric majorant once one term good — sketch), continuity, termwise differentiation/integration with same radius (**stated**; differentiation proof uses uniform convergence on compact subintervals \([-r,r]\), \(r<R\) — main idea, flagged). Boundary \(x=a\pm R\) examined case by case.

**Cauchy–Hadamard (stated without proof):** \(1/R=\limsup|a_n|^{1/n}\). Ratio form for \(|a_{n+1}/a_n|\to L\) gives \(R=1/L\) (from ratio test, Ch. 6, proved cases).

:::figure power-series-disk
A power series about a centre converges absolutely inside its radius, diverges outside; the boundary circle must be tested point by point. (One-dimensional analogue: interval \((a-R,a+R)\).)
:::

### Worked example: \(\sum x^n/n!\) radius \(\infty\)

Ratio \(|x|/(n+1)\to0\) for every fixed \(x\): converges for all \(x\); sum \(=e^x\) (identification via Taylor remainder \(n\to\infty\): \(R_n=e^\xi x^{n+1}/(n+1)!\to0\) for fixed \(x\) since exponential beats polynomial — **stated limit**, Ch. 4 toolkit). Hence \(e^x\) analytic after all (cf. Ch. 12).

## 16.2 Metric spaces in brief (general setting; Volume 13 develops this)

A **metric space** \((X,d)\): \(d(x,y)\ge0\), \(=0\iff x=y\); symmetric; triangle inequality. \(d(x,y)=|x-y|\) on \(\mathbb{R}\) is the model. Convergence, Cauchy, completeness, continuity, compactness generalise verbatim with balls for intervals (Ch. 7 intuitions carry over; proofs need care — Volume 13). \(\mathbb{R}^n\) Euclidean metric is the next example (Volume 10 uses it).

:::figure metric-balls
In \(\mathbb{R}^2\): Euclidean ball (disk) vs sup-metric ball (square) about the same centre — different shapes, same topology in finite dimensions (Volume 13 theorem, **stated** here). Diagram schematic to scale for radius \(1\) shapes.
:::

### Boundary cases and a second worked example

**Second worked example (endpoint analysis).** \(\sum\frac{z^n}{n}\) (complex \(z\) allowed, real \(x=z\) for intuition): radius \(1\) (ratio). At \(x=1\): harmonic diverges. At \(x=-1\): alternating converges (Ch. 6). At complex \(|z|=1,z\ne1\): Dirichlet-type convergence **stated** (Abel test beyond scope — flagged); at \(z=1\) diverges (terms \(1/n\) real positive partial sums harmonic). Boundary is genuinely point-by-point; radius alone decides nothing there.

**Boundary cases.** (i) \(R=0\): \(\sum n!z^n\) diverges for every \(z\ne0\) (terms unbounded). (ii) \(R=\infty\): entire functions \(e^z,\sin z\) — no boundary. (iii) Metric \(d(x,y)=|x-y|^2\) fails triangle (Ex. 16.09): balls still intervals but axioms used in Ch. 13 Vol. 13 proofs can fail. (iv) Completeness of \(\mathbb{R}\) vs \(\mathbb{Q}\) in metric language: Cauchy sequences converge iff space complete — \(\mathbb{Q}\) incomplete (Ex. 2.20), \(\mathbb{R}\) complete by Ch. 5.

### Guided practice

- **16.G1:** Radius of \(\sum (x-1)^n/n^2\)? Boundary points?
- **16.G2:** Verify \(d(x,y)=|x-y|\) satisfies metric axioms on \(\mathbb{R}\) (triangle = Ch. 2).

## Chapter summary

Power series converge absolutely inside radius \(R\) (Cauchy–Hadamard stated; ratio cases proved), differentiate/integrate termwise there (stated with compact-subinterval idea), and must be checked at endpoints. Metric spaces frame all of Chs. 4–9 generally — Volume 13 takes over.

## Independent exercises

### A. Fluency

- **16.01:** Radius of \(\sum x^n/2^n\)? Interval?
- **16.02:** Radius of \(\sum n!x^n\)?
- **16.03:** \(\sum (-1)^n x^n/n\): radius, boundary \(x=1,-1\) behaviour?
- **16.04:** Sum \(\sum_{n\ge0}x^n\) for \(|x|<1\) and derivative termwise check.
- **16.05:** Is \(d(x,y)=|x^3-y^3|\) a metric on \(\mathbb{R}\)? (Monotone \(x^3\) — yes/no with axioms.)
- **16.06:** \(e^x\) series to \(x=1\): partial sum \(1+1+1/2+1/6\) value approx?

### B. Understanding

- **16.07:** Why termwise differentiation inside radius needs uniform convergence on subintervals, not just pointwise?
- **16.08:** Boundary behaviour separate: \(\sum x^n/n\) at \(\pm1\).
- **16.09:** Metric axioms: which fails for \(d(x,y)=|x-y|^2\)? (Triangle: \((x-z)^2\le(x-y)^2+(y-z)^2\) false e.g. \(0,1,2\).)

### C. Error analysis

- **16.10:** Student differentiates \(\sum x^n\) termwise at \(x=2\). Correct (outside radius).
- **16.11:** Student claims radius \(\infty\) from \(a_n\to0\). Correct via Cauchy–Hadamard focus on \(|a_n|^{1/n}\).

### D. Applications

- **16.12:** \(\ln(1+x)=\sum(-1)^{n+1}x^n/n\) on \((-1,1)\) by integrating geometric series termwise (state justification: §16.1).
- **16.13:** \((1-x)^{-2}=\sum(n+1)x^n\) for \(|x|<1\) (differentiate geometric, stated termwise rules).
- **16.14:** Approximate \(e^{0.5}\) by series to degree 4 with remainder discussion (Taylor Ch. 12 comparison).

### E. Transfer and review

- **16.15:** Ratio radius: \(\sum (2^n/n!)x^n\) radius? \(\lim|a_{n+1}/a_n|=0\Rightarrow R=\infty\).
- **16.16:** Show \(\sum x^n\) diverges for \(|x|\ge1\) (terms \(\not\to0\) for \(|x|>1\); boundary \(\pm1\) terms \(\not\to0\) / oscillate).
- **16.17:** Metric: balls \(B(x,r)\) open in \(\mathbb{R}\) coincide with intervals. (Direct.)
- **16.18:** Cauchy–Hadamard (**stated**, §16.1) where the ratio test is inconclusive to apply directly: for \(\sum (n/2)^n x^n\), compute \(|a_n|^{1/n}=n/2\to\infty\), conclude \(R=0\), and justify divergence for every \(x\ne0\) via the stated root-test form.

### F. Optional challenge

- **16.19:** Uniqueness of coefficients (**stated**): power series agreeing on any interval have equal coefficients (differentiate at centre repeatedly). State precisely.
- **16.20:** Synthesis: completeness \(\to\) sup \(\to\) monotone/Cauchy/BW \(\to\) IVT/EVT \(\to\) MVT \(\to\) Taylor \(\to\) integral \(\to\) uniform \(\to\) power series. Write the dependency chain and mark which links are **proved** vs **stated** in this book.



---

# Quick Reference · Glossary and Symbols

## Core definitions

\[
a_n\to L \iff \forall\varepsilon>0\ \exists N\ \forall n\ge N:\ |a_n-L|<\varepsilon.
\]

\[
f\text{ continuous at }x_0 \iff \forall\varepsilon>0\ \exists\delta>0\ \forall x:\ |x-x_0|<\delta\Rightarrow |f(x)-f(x_0)|<\varepsilon.
\]
\(s=\sup S\) iff \(s\) is an upper bound and every smaller number fails to be one. Cauchy: \(\forall\varepsilon>0\ \exists N\ \forall m,n\ge N:\ |a_m-a_n|<\varepsilon\).

## Theorems: proof status

- **Proved here:** algebra of limits; squeeze; monotone convergence (from completeness); Cauchy criterion in \(\mathbb{R}\); Bolzano–Weierstrass (sketched via bisection); comparison, ratio, root, alternating, integral (labelled scope) series tests; continuity of compositions; IVT and EVT (proved from completeness/supremum arguments); Rolle, Lagrange, Cauchy MVT; Taylor with Lagrange remainder (from Cauchy MVT); Darboux integrability criterion; FTC parts 1–2 (continuity hypotheses); uniform limits of continuous functions are continuous; power-series radius (Cauchy–Hadamard stated in limsup form, elementary ratio form proved for the cases used).
- **Stated without proof:** Heine–Borel (proof sketched by bisection in Ch. 7 in one direction); Darboux property of derivatives; L'Hôpital's rule (proof omitted; hypotheses listed); Baire category (named in Ch. 16 only); Weierstrass approximation (named only).

## Key inequalities and rates

Bernstein/Bernoulli \((1+x)^n\ge1+nx\ (x>-1)\); \(1/n\to0\), \(r^n\to0\ (|r|<1)\), \(n/r^n\to0\); geometric sum \(\sum_{k=0}^{n}r^k=(1-r^{n+1})/(1-r)\). MVT: \(|f(b)-f(a)|\le M(b-a)\) if \(|f'|\le M\). Taylor: \(f(x)=P_n(x)+R_n\), \(R_n=f^{(n+1)}(\xi)(x-a)^{n+1}/(n+1)!\). Upper–lower gap: \(U-L\le\varepsilon(b-a)\) characterises Riemann integrability.

## Glossary

- **Supremum / infimum:** least upper / greatest lower bound (may not belong to the set).
- **Limit point:** every neighbourhood contains a point of the set distinct from it.
- **Compact (in \(\mathbb{R}\)):** closed and bounded (Heine–Borel); every open cover has a finite subcover.
- **Uniform continuity:** one \(\delta\) works for all \(x\) in the domain for given \(\varepsilon\).
- **Cauchy sequence:** terms eventually pairwise close; in \(\mathbb{R}\), equivalent to convergent.
- **Absolute convergence:** \(\sum|a_n|\) converges; implies convergence, converse false.
- **Uniform convergence:** \(\sup_x|f_n-f|\to0\); permits termwise continuity/integration under stated hypotheses.

## Symbols

\(\mathbb{N},\mathbb{Z},\mathbb{Q},\mathbb{R}\); \(\sup,\inf\); \(\limsup,\liminf\) (Ch. 5); \(f_n\to f\) pointwise vs uniformly; \(U(f,P),L(f,P)\) upper/lower Darboux sums; \(|I|\) length of interval \(I\).

## Proof-status labels used

- **Proved:** argument in the chapter.
- **Sketched:** key idea given, routine steps left as exercise.
- **Stated without proof:** hypotheses in full; see a reference text for proof.
- **Schematic figure:** shape illustrative, not to scale; caption says so.


---

# Worked Solutions


---

## Chapter 1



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


---

## Chapter 2



**2.R1** Associativity/commutativity to regroup, distributivity is not needed, additive inverse to isolate \(2x\), multiplicative inverse of \(2\) to divide.

**2.R2** \(a=1,b=-1\): \(|a+b|=0<2=|a|+|b|\). Equality fails in general; only \(\le\) holds.

**2.R3** Yes, bounded by \(2\). No least upper bound in \(\mathbb{Q}\) (see §2.3).

**2.G1** \(b^2-a^2=(b-a)(b+a)>0\): \(b-a>0\) by hypothesis, and \(b+a>0\) since \(b>a\ge0\) gives \(b>0\), hence \(b+a\ge b>0\) (also handles \(a=0\)). Converse: if \(a\ge0\), \(b\ge0\) and \(b^2>a^2\), then \(b\le a\) would give \(b^2\le a^2\) by the forward direction, contradiction; hence \(b>a\).

**2.G2** In any ordered field squares are \(\ge0\). In \(\mathbb{C}\), \(i^2=-1<0\) in the real ordering, contradiction; more generally any purported order on \(\mathbb{C}\) gives \(-1=i^2\ge0\) but also \(-1<0\) since \(1>0\). Hence no compatible order.

**2.01** Add \(-a-b\) to both sides of \(a<b\): \(a+(-a-b)<b+(-a-b)\), i.e. \(-b<-a\).

**2.02** \(2.5<x<3.5\).

**2.03** Cases: if \(a\ge0\), \(|-a|=-a\)'s absolute: \(-a\le0\) so \(|-a|=a=|a|\). If \(a<0\), \(|-a|=-a=|a|\).

**2.04** Strict: \(a=1,b=-1\). Equality: \(a=2,b=3\) (same sign, both \(\ge0\)).

**2.05** Trichotomy: \(x>0\Rightarrow x^2>0\) (product of positives); \(x<0\Rightarrow -x>0\Rightarrow x^2=(-x)^2>0\); \(x=0\Rightarrow0\).

**2.06** Every nonempty \(S\subseteq\mathbb{R}\) bounded above has \(\sup S\in\mathbb{R}\) which is \(\ge\) every element and \(\le\) every upper bound.

**2.07** Compatibility requires squares \(\ge0\); \(-1=i^2\) would be both \(\ge0\) and \(<0\). Field axioms alone do not determine order.

**2.08** Any rational upper bound \(u\) has \(u^2\ne2\) (Ex. 2.19). If \(u^2<2\) then \(u\notin\) bound (density gives larger element); if \(u^2>2\) then by density of \(\mathbb{Q}\) in \(\mathbb{R}\) there is rational \(u'\) with \(\sqrt2<u'<u\), still an upper bound but smaller. So no least upper bound in \(\mathbb{Q}\).

**2.09** Completeness. Without it, Dedekind gaps like \(\sqrt2\) in \(\mathbb{Q}\) exist inside the number system; bounded sets lack suprema, Cauchy sequences lack limits.

**2.10** Counterexample \(a=1,b=-2\): \(|a-b|=3\), \(|a|-|b|=-1\). Correct: \(\bigl||a|-|b|\bigr|\le|a-b|\).

**2.11** \(\mathbb{C}\) is a field with no compatible order (2.G2). Hence order is extra structure.

**2.12** By reverse triangle: \(\bigl||x|-|3|\bigr|\le|x-3|<0.1\). (Note \(|3|=3\).)

**2.13** If \(x^2<2\) and \(x>0\) rational then \(x<3/2\) since \((3/2)^2=9/4>2\). A rational supremum \(s\) would satisfy \(s^2=2\) by density squeeze — impossible by 2.19.

**2.14** \(|a+b|\le|a|+|b|<\varepsilon+\delta\) by triangle inequality.

**2.15** As in Worked example §2.2: \(|a|\le|a-b|+|b|\) gives \(|a|-|b|\le|a-b|\); swap for the other side.

**2.16** \(1=1\cdot1\); \(1\ne0\); if \(1<0\) then \(-1>0\) and \((-1)(-1)=1>0\) contradiction. Trichotomy gives \(1>0\).

**2.17** \([1,2]\to[1,1.5]\to[1.25,1.5]\to[1.375,1.5]\to[1.375,1.4375]\to[1.40625,1.4375]\to[1.40625,1.421875]\to[1.4140625,1.421875]\): width \(0.0078125<0.01\). So \(\sqrt2\) lies in \([1.4140625,1.421875]\) (check: \(1.4140625^2\approx1.9996<2<1.421875^2\approx2.0217\)).

**2.18** \(x>0\Rightarrow 1/x\ne0\); if \(1/x<0\) then \(x\cdot(1/x)=1<0\) as product of positive and negative, contradicting \(1>0\).

**2.19** \(p^2=2q^2\) forces \(p\) even, \(p=2r\Rightarrow 4r^2=2q^2\Rightarrow q^2=2r^2\), \(q\) even — contradicts lowest terms.

**2.20** Decimal truncations of \(\sqrt2\) are rational Cauchy (differences \(<10^{-k}\) eventually). If limit \(q\in\mathbb{Q}\), continuity of squaring (proved Ch. 8; elementary squeeze here) gives \(q^2=2\), impossible by 2.19.


---

## Chapter 3



**3.R1** \(\sup=1\notin S\); \(\inf=0\notin\{1/n\}\).

**3.R2** No: sup concerns upper bounds; \(0=\inf(0,1)\) is not in the set either, but irrelevant to sup.

**3.R3** any smaller number is not an upper bound.

**3.G1** \(\sup=\sqrt2\), \(\inf=-\sqrt2\): \(\sqrt2\) bounds \(\{x:x^2<2\}\) above, and rationals/reals \(x\) with \(x^2<2\) approach arbitrarily close below \(\sqrt2\) (take \(\sqrt{\,2-\delta\,}\)).

**3.G2** \(\sup T\) is an upper bound for \(T\), hence for \(S\subseteq T\); least upper bound of \(S\) is \(\le\) it.

**3.01** \((0,1)\): sup \(1\), inf \(0\), neither in set. \([0,1]\): both in set. \(\{1/n\}\): sup \(1\) (in set, at \(n=1\)), inf \(0\notin\) set.

**3.02** \(s\) upper bound and \(\forall\varepsilon>0\,\exists x\in S:\ s-\varepsilon<x\le s\).

**3.03** Yes, \(\sup=5\); \(5\notin\) set ("\(x<5\)").

**3.04** \(\sup=0\) (elements \(-1,-1/2,\dots\) approach \(0\) from below; \(0\notin\) set). \(\inf=-1\in\) set.

**3.05** \(\sup=2\notin S\) (values \(3/2,5/3,\dots<2\)).

**3.06** False: \((0,1)\) sup \(1\notin\) set.

**3.07** Suppose \(\mathbb{N}\) bounded above; \(s=\sup\mathbb{N}\); \(s-1\) not upper bound \(\Rightarrow\exists n>s-1\Rightarrow n+1>s\), contradiction. Hence unbounded: \(\forall x\,\exists n>x\).

**3.08** Density proof chooses \(n\) with \(1/n<b-a\) — precisely Archimedean. Completeness alone gives suprema but the fine scale \(1/n\) needs Archimedean (itself derived from completeness, but the step is essential).

**3.09** In \(\mathbb{R}\), \(\sqrt2\) is least upper bound by the \(\varepsilon\)-characterisation (rationals approach \(\sqrt2\) from below). In \(\mathbb{Q}\) the candidate \(\sqrt2\) is absent, and no rational is least (Ch. 2 argument).

**3.10** \(1\) is not in \((0,1)\) at all; it is sup as least upper bound: every \(x<1\) in set, and any \(u<1\) fails to bound (take \(x\) between \(u\) and \(1\)).

**3.11** Leastness: must also show every smaller number fails to be an upper bound, i.e. the \(\varepsilon\)-approximation property.

**3.12** Each \(n/(n+1)<1\) so \(1\) bounds above. Given \(\varepsilon>0\), pick \(n>1/\varepsilon\); then \(1-n/(n+1)=1/(n+1)<\varepsilon\).

**3.13** E.g. \(1.4145=2829/2000\), or \(99/70\approx1.41428\). Any decimal between works.

**3.14** \(0\) is a lower bound; given \(\varepsilon>0\), \(1/n<\varepsilon\) for \(n>1/\varepsilon\) (Archimedean), so no positive lower bound works; \(\inf=0\).

**3.15** \(x\ge m\ \forall x\in S \iff -x\le -m\ \forall x\in S\); greatest lower bound of \(S\) negates to least upper bound of \(-S\).

**3.16** If \(\max=s\in S\): \(s\) is an upper bound in \(S\) and belongs to \(S\), so it is the least upper bound (any upper bound \(\ge s\) since \(s\in S\)).

**3.17** Upper bounds must be \(\ge2\) (element \(2\)) and \(2\) works: sup \(2\in S\). Inf: \(0\le\) all elements, \(0\in S\), and any lower bound \(\le0\) (elements arbitrarily close to \(0\) from above in \([0,1)\)): inf \(0\).

**3.18** Archimedean gives \(n>1/\varepsilon\); reciprocals reverse: \(1/n<\varepsilon\).

**3.19** \(a_n\) increasing bounded by \(b_1\); \(x=\sup a_n\). Then \(a_n\le x\le b_n\) for all \(n\) ( \(x\le b_n\) since \(b_n\) bounds all \(a_k,k\ge n\)... and \(a_k\le b_k\le b_n\) for \(k\ge n\); for \(k<n\), \(a_k\le a_n\le b_n\)). Lengths \(\to0\) force \(x=\inf b_n\) and uniqueness.

**3.20** Nested nonempty compact intervals (Ch. 7 Cantor intersection) have nonempty intersection; each stage removes open middle thirds, leaving a closed set; intersection of closed is closed. Uncountability is Ch. 7 optional remark — not asserted here beyond nested-interval existence.


---

## Chapter 4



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


---

## Chapter 5



**5.R1** \(n_1<n_2<\cdots\) integers; subsequence is \((a_{n_k})_{k\ge1}\).

**5.R2** Yes — proof §5.1.

**5.R3** No in \(\mathbb{Q}\); yes in \(\mathbb{R}\).

**5.G1** Even terms \(n=2k\): \(1\). Odd: \(-1\). If \((-1)^n\to L\) both subsequences \(\to L\), so \(1=-1\), contradiction.

**5.G2** \(|1/m-1/n|\le\max(1/m,1/n)=1/\min(m,n)\); for \(m,n\ge N>1/\varepsilon\) this is \(<\varepsilon\).

**5.01** \(a_{2k}=1/(2k)\to0\): subsequence of convergent \(1/n\).

**5.02** Given \(\varepsilon\), \(N\) for \((a_n)\); \(n_k\ge k\) (strictly increasing positive integers), so \(k\ge N\Rightarrow n_k\ge N\Rightarrow |a_{n_k}-L|<\varepsilon\).

**5.03** Even subsequence \(\to3\), odd \(\to1\); different limits \(\Rightarrow\) diverge.

**5.04** \(|a_m-a_n|\le|a_m-L|+|a_n-L|<\varepsilon\) for \(m,n\ge N\) with each \(<\varepsilon/2\).

**5.05** No: \(|a_{n+1}-a_n|=1\); take \(\varepsilon=1/2\), fails for all \(N\).

**5.06** \((-1)^n\): limsup \(1\), liminf \(-1\). \((-1)^n/n\): both \(0\).

**5.07** \((-1)^n\): even \(\to1\), odd \(\to-1\), full diverges. Convergence needs *the whole* sequence; subsequential limits must all coincide (and exhaust behaviour) for convergence.

**5.08** Convergent limit \(\limsup\) exists in \(\mathbb{R}\) by completeness; in \(\mathbb{Q}\) the putative limit may be irrational (absent).

**5.09** Repeatedly halve, keep a half containing infinitely many terms; nested intervals shrink to a point; pick one term from each stage with increasing indices — Cauchy by shrinking lengths.

**5.10** The inference "subsequence \(\to0\Rightarrow\) whole \(\to0\)" is invalid in general, but here the conclusion is true by squeeze (\(|(-1)^n/n|=1/n\)). Student's reason is wrong; conclusion happens true for another reason.

**5.11** Decimal approximations to \(\sqrt2\) in \(\mathbb{Q}\) are Cauchy with no rational limit (would square to \(2\)).

**5.12** \(|\sin n|\le1\) bounded; BW gives a convergent subsequence. No closed-form limit asserted.

**5.13** (\(\Rightarrow\)) A subsequence of a Cauchy sequence is Cauchy (restrict the two indices). (\(\Leftarrow\)) Contrapositive: if \((a_n)\) is not Cauchy, choose \(\varepsilon_0>0\) and indices \(p_1<q_1<p_2<q_2<\cdots\) with \(|a_{p_k}-a_{q_k}|\ge\varepsilon_0\) and \(p_k\) beyond all previous indices (possible since non-Cauchy gives such pairs arbitrarily far out). The interlaced subsequence \((a_{p_1},a_{q_1},a_{p_2},a_{q_2},\dots)\) is then not Cauchy (its consecutive cross-pairs witness \(\varepsilon_0\)), proving the contrapositive.

**5.14** Monotone convergence gives limit directly with value \(\sup\); BW gives existence of *some* convergent subsequence without identifying limit — monotone is stronger here.

**5.15** Let \(\varepsilon>0\). By the definitions \(L=\inf_N\sup_{n\ge N}a_n=\sup_N\inf_{n\ge N}a_n\), choose \(N\) with \(\sup_{n\ge N}a_n<L+\varepsilon\) and \(\inf_{n\ge N}a_n>L-\varepsilon\) (possible: the first by infimum property applied to \(\sup_{n\ge N}a_n\downarrow L\)... precisely, some tail-sup is \(<L+\varepsilon\) and all later tail-sups are \(\le\) it; similarly for tail-infs). Then \(L-\varepsilon<a_n<L+\varepsilon\) for all \(n\ge N\), i.e. \(|a_n-L|<\varepsilon\). Hence \(a_n\to L\).

**5.16** Tail sup of \((-1)^n\) is always \(1\) (attained at every even \(n\) in every tail), tail inf is always \(-1\) (attained at every odd \(n\)); inf/sup of the constant tail bounds are those values.

**5.17** Block \(H_{2m}-H_m=\sum_{k=m+1}^{2m}1/k\ge m\cdot\frac1{2m}=1/2\). For \(\varepsilon=1/2\), pairs arbitrarily far out differ by \(\ge1/2\); not Cauchy, hence diverges (also unbounded).

**5.18** Let \(b_k=a_{n_k}\to L\), \((a_n)\) Cauchy. Given \(\varepsilon\), choose \(N_1\) Cauchy (\(\varepsilon/2\)) and \(K\) with \(|b_k-L|<\varepsilon/2\) for \(k\ge K\); pick \(n^*=n_K\ge N_1\). For \(n\ge\max(N_1,n^*)\): \(|a_n-L|\le|a_n-b_K|+|b_K-L|<\varepsilon\).

**5.19** \(I_k\) nested, \(a_{n_k}\in I_k\), indices chosen increasing since each \(I_k\) holds infinitely many terms. For \(j,k\ge K\): both terms in \(I_K\) (nested), difference \(\le|I_K|=(b-a)/2^K\to0\); Cauchy.

**5.20** True. Contrapositive: if \(a_n\not\to0\), \(\exists\varepsilon_0\) and subsequence with \(|a_{n_k}|\ge\varepsilon_0\); bounded (BW applies to subsequence) \(\Rightarrow\) further subsequence converges to \(L\) with \(|L|\ge\varepsilon_0\), so \(L\ne0\) — a convergent subsequence not tending to \(0\). Hypothesis needed: boundedness, given.


---

## Chapter 6



**6.R1** \(S_N=\sum_{n=1}^N a_n\to S\).

**6.R2** \(1/n\to0\) yes; harmonic diverges (block proof).

**6.R3** \(1/(1-r)\).

**6.G1** \(0<1/(n^2+1)<1/n^2\); \(\sum n^{-2}\) converges (\(p=2>1\), integral test labelled); comparison \(\Rightarrow\) converges.

**6.G2** Alternating with \(1/(n+1)\downarrow0\): converges. Absolute \(\sum1/(n+1)\) diverges (harmonic): conditionally convergent only.

**6.01** \(1/(1-1/3)=3/2\).

**6.02** \((2/3)^n\): conv (geometric \(|r|<1\)). \((3/2)^n\): div (\(a_n\not\to0\)).

**6.03** \(2^{-n}/n\le2^{-n}\); geometric converges; comparison.

**6.04** Absolute \(\sum1/n^2\) converges; hence \(\sum(-1)^n/n^2\) converges absolutely.

**6.05** Ratio \(=(n+1)/10\to\infty>1\): diverges.

**6.06** No: \(\sum1/(2n)=\tfrac12\sum1/n\), harmonic diverges.

**6.07** Necessary: \(a_n=S_n-S_{n-1}\to S-S=0\). Not sufficient: \(1/n\to0\) but harmonic diverges (§6.1).

**6.08** \(\rho=1\) for both \(\sum1/n\) (div) and \(\sum1/n^2\) (conv) — ratio \(n^p/(n+1)^p\to1\). Test gives no verdict.

**6.09** Conditional = converges but \(\sum|a_n|\) diverges. Rearrangement can change sum (Riemann, stated); absolute convergence forbids this pathology.

**6.10** Harmonic series counterexample.

**6.11** Ratio \(=n/(n+1)\to1\): inconclusive. Harmonic diverges by block/integral argument.

**6.12** Partial sum \(\sum_{n=1}^N(1/n-1/(n+1))=1-1/(N+1)\to1\).

**6.13** Compare directly with \(n^{-3/2}\): \(\ln n=\int_1^n dt/t\le\int_1^n dt/\sqrt t=2(\sqrt n-1)<2\sqrt n\) (using \(1/t\le1/\sqrt t\) for \(t\ge1\)), so \(0\le\ln n/n^2<2/n^{3/2}\). Since \(\sum n^{-3/2}\) converges (\(p=3/2>1\)), comparison gives convergence of \(\sum\ln(n)/n^2\).

**6.14** Tail \(=2^{-N}\) (sum from \(N+1\): total \(2\) minus \(2-2^{-N}\)). In general geometric tail formula.

**6.15** Partial sums of \(|a_n|\) Cauchy \(\Rightarrow\) tail blocks of \(a_n\) bounded by blocks of \(|a_n|\) via triangle inequality \(\Rightarrow\) \((S_N)\) Cauchy \(\Rightarrow\) convergent in \(\mathbb{R}\).

**6.16** Ratio \(=3/(n+1)\to0<1\): converges (absolutely).

**6.17** \(f(x)=x^{-p}\) positive decreasing continuous on \([1,\infty)\); integral \(\int_1^\infty x^{-p}\) converges iff \(p>1\) (antiderivative). Integral test (stated) \(\Rightarrow\) \(p\)-series claim.

**6.18** Alternating test applies to \((-1)^{n+1}/n\); absolute harmonic diverges. Signs create cancellation convergence needs.

**6.19** \(|a_n|^{1/n}= \frac{n}{n+1}\cdot\frac12\to1/2<1\); root test (stated) \(\Rightarrow\) converges.

**6.20** Riemann's theorem (stated without proof): a conditionally convergent series can be rearranged to converge to any real number (or diverge). Absolute convergence guarantees all rearrangements share the sum — never rearrange conditionally without this warning.


---

## Chapter 7



**7.R1** \((0,1)\) open (neighbourhoods inside); \([0,1]\) not open at endpoints (\(0\) has no neighbourhood inside), closed.

**7.R2** Yes: bounded \(\Rightarrow\) BW subsequence \(\to L\in[0,1]\) since \([0,1]\) closed.

**7.R3** In \(\mathbb{R}\): compact \(\iff\) closed and bounded.

**7.G1** Let \(x\) be a limit point, \(x\notin[a,b]\) say \(x>b\): neighbourhood \((x-\delta,x+\delta)\) with \(\delta<x-b\) contains no point of \([a,b]\), contradiction. Similarly \(x<a\). Limit points inside \([a,b]\) trivially. Hence closed.

**7.G2** Cover \((0,1)\) by \(U_k=(1/(k+2),2)\) for \(k\ge1\) (intersected with \((0,1)\)). Any finite subcollection has a largest index \(K\), so its union is \((1/(K+2),1)\), missing e.g. \(1/(K+3)\in(0,1)\). Hence no finite subcover and \((0,1)\) is not compact.

**7.01** \((0,1)\) open; \([0,1]\) closed; \((0,1]\) neither; \([0,\infty)\) closed; \(\mathbb{Z}\) closed in \(\mathbb{R}\) (limit points: none in \(\mathbb{R}\)... \(\mathbb{Z}\) contains all its limit points vacuously — \(\mathbb{Z}\) has no limit points in \(\mathbb{R}\), and \(\mathbb{Z}\) is closed since complement is open union of intervals).

**7.02** \(\{1/n\}\cup\{0\}\): limit point \(\{0\}\). \(\{1/n\}\): limit point \(\{0\}\notin\) set (set not closed).

**7.03** Closure \((0,1)\) is \([0,1]\); interior \([0,1]\) is \((0,1)\).

**7.04** No: not closed (\(1\) is a limit point outside), Heine–Borel fails.

**7.05** Finite unions of closed: closed (complement finite intersection of opens). Infinite: \(\bigcup_n[0,1-1/n]=[0,1)\) not closed.

**7.06** \(\{0,1\}\).

**7.07** \(\varnothing\)'s complement \(\mathbb{R}\) is open (vacuously/neighbourhoods trivial) and vice versa. "Open" and "closed" are not opposites; intervals like \((0,1]\) are neither (in \(\mathbb{R}\)).

**7.08** Sequential compactness via BW is the proved working tool here; cover compactness \(\iff\) closed+bounded is Heine–Borel, sketched in §7.2 with bookkeeping omitted — flagged.

**7.09** \([0,\infty)\) closed unbounded; \((0,1)\) bounded not closed. Compact requires both.

**7.10** \([0,1)\) not closed: sequence \(1-1/n\in\) set \(\to1\notin\) set; no subsequence converges inside \([0,1)\). "Almost" is not a topological property.

**7.11** \(\bigcap_{n\ge1}(-1/n,1+1/n)=[0,1]\), not open. Infinite intersections of opens need not be open (finite intersections are).

**7.12** \(\mathbb{Q}\cap[0,1]\) not closed in \(\mathbb{R}\) (rationals \(\to\sqrt2/2\) irrational in \([0,1]\)); hence not compact by Heine–Borel.

**7.13** Given cover \(\mathcal U\) of \(A\cup B\), finite subcovers for \(A\) and for \(B\) union to a finite subcover of \(A\cup B\).

**7.14** Closed (contains limit point \(0\)) and bounded \(\Rightarrow\) compact by Heine–Borel. Direct cover proof also possible.

**7.15** \(K\) closed in \(\mathbb{R}\) and \(K\subseteq[a,b]\) bounded \(\Rightarrow\) closed+bounded \(\Rightarrow\) compact (HB \(\Leftarrow\), sketched status inherited).

**7.16** \(x\in\operatorname{int}S\iff\) neighbourhood in \(S\iff\) \(x\notin\overline{S^c}\) (neighbourhood meets complement iff \(x\) in closure). Brief proof from definitions; duality as stated.

**7.17** Stages are nested finite unions of closed intervals with lengths \(\to0\) at each branch; nested-interval property (Ch. 3) gives points in the intersection; branches give \(2^{\aleph_0}\) points (uncountability stated; diagonal argument in references — flagged).

**7.18** Complement of limit-point set is open: if \(x\) is not a limit point, some neighbourhood contains no point of \(S\) except possibly \(x\); that neighbourhood lies in the complement of the limit-point set... (standard argument; neighbourhood can be shrunk to exclude... — flagged sketched).

**7.19** Baire category theorem (**stated without proof**): a complete metric space (in particular \([0,1]\)) is not a countable union of nowhere dense closed sets. Consequence: \(\mathbb{Q}\) (countable union of singletons, nowhere dense in \(\mathbb{R}\)) is meagre; \([0,1]\) is not.

**7.20** Refuted as stated: \(\{1/n\}\) infinite bounded with exactly one limit point \(0\). True statement: infinite bounded \(S\subseteq\mathbb{R}\) has at least one limit point in \(\mathbb{R}\) (BW: sequence of distinct points has convergent subsequence whose limit is a limit point of \(S\)).


---

## Chapter 8



**8.R1** As in §8.1.

**8.R2** Yes: §8.1 pattern with \(x_0=2\): \(|x^2-4|=|x-2||x+2|\), \(\delta=\min(1,\varepsilon/5)\) works (\(|x+2|\le5\) when \(\delta\le1\) near \(2\) up to \(|x-2|<1\)).

**8.R3** \(\forall\varepsilon>0\,\exists\delta>0\,\forall x\in(x_0-\delta,x_0]:\) ... precisely \(x_0\le x<x_0+\delta\Rightarrow|f(x)-f(x_0)|<\varepsilon\).

**8.G1** \(|1/x-1/2|=|x-2|/(2|x|)\). For \(|x-2|<1\), \(|x|>1\), so \(<|x-2|/2<\varepsilon\) if \(\delta=\min(1,2\varepsilon)\).

**8.G2** \(x_n=1/(2\pi n)\to0\), \(f=0\); \(y_n=1/(2\pi n+\pi/2)\to0\), \(f=1\). Sequential limits differ \(\Rightarrow\) no limit \(\Rightarrow\) essential discontinuity at \(0\) (even though \(f(0)=0\) matches one sequence).

**8.01** \(|(3x+1)-(3x_0+1)|=3|x-x_0|<\varepsilon\) if \(\delta=\varepsilon/3\).

**8.02** For \(x\ne0\), \(f=x\to0\); \(f(0)=5\ne0\): removable discontinuity (redefine \(f(0)=0\) fixes).

**8.03** Jump (one-sided limits \(1\) vs \(2\) unequal); value \(2\) equals right limit.

**8.04** \(||x|-|0||=|x|<\varepsilon\) if \(\delta=\varepsilon\).

**8.05** At \(1\): jump discontinuity (left limit \(0\), value/right \(1\)). At \(1/2\): continuous (locally constant \(0\)).

**8.06** \(|x^3-2x-(1-2)|=|x-1||x^2+x-1|\); for \(|x-1|<1\), \(|x^2+x-1|\le\) bounded by \(5\) say; \(\delta=\min(1,\varepsilon/5)\).

**8.07** Suppose sequential continuity holds but \(f\) discontinuous at \(x_0\): some \(\varepsilon_0>0\) and for each \(n\) a point \(x_n\) with \(|x_n-x_0|<1/n\) and \(|f(x_n)-f(x_0)|\ge\varepsilon_0\). Then \(x_n\to x_0\) but \(f(x_n)\not\to f(x_0)\), contradiction.

**8.08** For \(1/x\) at \(x_0\to0^+\), required \(\delta\) shrinks with \(x_0\) (steeper graph). Pointwise continuity allows \(\delta(x_0,\varepsilon)\); uniform (Ch. 9) forbids dependence on \(x_0\).

**8.09** Example: \(g\equiv0\) constant (continuous), \(f=\sin(1/x)\) discontinuous at \(0=g(x)\); \(f\circ g\) constant \(f(0)\) is continuous. Composition theorem needs \(f\) continuous *at* \(g(x_0)\) (or \(g\) constant-type exceptions); no contradiction.

**8.10** \(x_n=1/(2\pi n)\Rightarrow f=0\); \(y_n=1/(2\pi n+\pi/2)\Rightarrow f=1\). Different sequential limits, no limit. Boundedness of \(\sin\) does not force limit \(0\).

**8.11** Continuity is \(\forall\varepsilon\,\exists\delta\). One \(\varepsilon\) shows nothing; must produce \(\delta(\varepsilon)\) for arbitrary given \(\varepsilon>0\).

**8.12** \(e^{x_0+h}=e^{x_0}e^h\) (exponent law, Vol. 7); \(|e^{x_0+h}-e^{x_0}|=e^{x_0}|e^h-1|<\varepsilon\) for \(|h|\) small since \(e^h\to1\) assumed. Hence continuous everywhere given the stated limit.

**8.13** At rational \(x_0=p/q>0\), \(f(x_0)=1/q>0\). Choose irrationals \(x_n\to x_0\); then \(f(x_n)=0\not\to1/q\), so \(f\) is discontinuous at \(x_0\) by the sequential criterion. (Remark: \(f\) is in fact continuous at irrationals — proof: rationals in a bounded interval with denominator \(<1/\varepsilon\) are finite in number, so some \(\delta\)-neighbourhood of an irrational \(x_0\) contains none of them; flag: continuity at irrationals stated here as remark, discontinuity at rationals proved as asked.)

**8.14** Sequential: \(x_n\to x_0\Rightarrow f(x_n)\to f(x_0), g(x_n)\to g(x_0)\ne0\); algebra of sequence limits (Ch. 4) gives \((f/g)(x_n)\to f(x_0)/g(x_0)\). Hence continuous by sequential criterion.

**8.15** \(\bigl||f(x)|-|f(x_0)|\bigr|\le|f(x)-f(x_0)|<\varepsilon\) for \(|x-x_0|<\delta\).

**8.16** \(|x^2\sin(1/x)|\le x^2\to0\); sequential squeeze; \(f(0)=0\). Continuous at \(0\) (though not differentiable there — Ch. 10 remark).

**8.17** \(x_n=1/n\to0\), \(f(x_n)=n\to\infty\); no finite limit. Essential (infinite) discontinuity.

**8.18** Take \(f(x)=1\) for \(x<0\), \(f(x)=0\) for \(x\ge0\). At \(0\): right-hand limit \(0=f(0)\) (constant \(0\) on \([0,\delta)\) for any \(\delta\)), so \(f\) is right-continuous at \(0\); left-hand limit is \(1\ne0\), so \(f\) is not left-continuous, hence discontinuous at \(0\). Right-continuity is the \(\varepsilon\)-\(\delta\) condition restricted to \(x\in[0,\delta)\).

**8.19** Monotone \(f\) on \([a,b]\): at each interior \(x\), \(f(x^-)\le f(x)\le f(x^+)\) exist (sup/inf of values); jump \(j(x)=f(x^+)-f(x^-)\ge0\). Sum of jumps over any finite set \(\le f(b)-f(a)\); hence \(\{x:j(x)>1/k\}\) finite for each \(k\); discontinuities \(=\) countable union over \(k\) of finite sets \(=\) countable. **Sketch-level**: one-sided limit existence uses monotone convergence (Ch. 4) — main steps given, details flagged.

**8.20** At any \(x_0\): rationals \(r_n\to x_0\) with \(f=1\); irrationals \(s_n\to x_0\) with \(f=0\). Sequential limits \(1\ne0\); discontinuous everywhere.


---

## Chapter 9



**9.R1** \(\forall\varepsilon\,\exists\delta\,\forall x,y\in S:\ |x-y|<\delta\Rightarrow|f(x)-f(y)|<\varepsilon\); pointwise allows \(\delta\) to depend on the point \(x_0\).

**9.R2** No on \((0,1)\); yes on \([1,2]\) (Ex. 9.13).

**9.R3** EVT: continuous on \([a,b]\) attains \(\max,\min\). IVT: intermediate values attained (see §9.2).

**9.G1** \(|x^2-y^2|=|x-y|(x+y)\le2|x-y|\) on \([0,1]\); \(\delta=\varepsilon/2\).

**9.G2** Correct statement: suppose uniform with \(\delta\) for \(\varepsilon=1\). Choose \(n\) large with \(x=1/n,\ y=1/(n+1)\) — \(|x-y|=1/(n(n+1))<\delta\) for large \(n\), but \(|1/x-1/y|=1\not<1\). Contradiction. (The pair stated works for every \(\delta\) eventually.)

**9.01** \(|3x-3y|=3|x-y|<\varepsilon\) if \(\delta=\varepsilon/3\), independent of location.

**9.02** On \(\mathbb{R}\): no (Ex. 9.18). On \([0,1]\): yes (9.G1 or Heine–Cantor).

**9.03** If \(w\) strictly between \(f(a),f(b)\), \(\exists c\in(a,b)\) with \(f(c)=w\). Apply zero case to \(f-w\).

**9.04** \(f(x)=x\) on \((0,1)\): sup \(1\) not attained, no maximum.

**9.05** \([0,1]\) compact, \(e^x\) continuous \(\Rightarrow\) Heine–Cantor.

**9.06** \(|\sin x-\sin y|\le|x-y|\) uses MVT (Ch. 11) or sum-to-product \(|\sin x-\sin y|=2|\cos\frac{x+y}2||\sin\frac{x-y}2|\le2\cdot|x-y|/2\) using \(|\sin t|\le|t|\) (**stated** from Vol. 7). Flagged as stated ingredient; \(\delta=\varepsilon/2\) with that route, \(\delta=\varepsilon\) with Lipschitz.

**9.07** BW subsequence of \(x_n\to x^\ast\in[a,b]\) (compactness: closed+bounded); continuity forces values together, contradicting \(\varepsilon_0\)-separation built from non-uniformity. Without compactness subsequence may escape (\(1/x\) near \(0\)).

**9.08** \((0,1)\): \(f(x)=x\) no max. \([0,\infty)\): \(f(x)=x\) unbounded, no max. Both hypotheses (bounded domain attained sup-compactness) fail differently.

**9.09** \(1/x\) on \((0,1]\) takes values \(\ge1\), never crosses \(0\); IVT on a non-interval-at-\(0\) domain inapplicable: domain must be an interval \([a,b]\) with \(f\) continuous throughout, including the left endpoint limit behaviour. The "crossing" intuition requires the interval to include the crossing region.

**9.10** \(1/x\) continuous on \((0,1)\), not uniformly (§9.1 figure, Ex. 9.G2 proof).

**9.11** EVT requires closed bounded interval; \((0,1)\) not closed. \(\sup=1\) unattained.

**9.12** Polynomial continuous on \([0,1]\); IVT gives root \(c\in(0,1)\) with \(f(c)=0\).

**9.13** \(|1/x-1/y|=|x-y|/(xy)\le|x-y|\) since \(xy\ge1\) on \([1,2]\); \(\delta=\varepsilon\).

**9.14** Distance \(d(x)=\sqrt{(x-x_0)^2+(y-y_0)^2}\) continuous; set closed+bounded \(\Rightarrow\) compact; EVT attains minimum distance. **Sketch** (distance to a point in plane is Vol. 10 territory; flagged).

**9.15** \(S=\{x\in[a,b]:f(x)<0\}\) nonempty (\(a\)), bounded; \(c=\sup S\). Sequences in \(S\to c\) give \(f(c)\le0\) (continuity, limits preserve \(\le\)); sequences outside \(S\) approaching \(c\) from above give \(f(c)\ge0\); hence \(f(c)=0\). (Approximation both sides is the \(\varepsilon\)-characterisation, Ch. 3.)

**9.16** If unbounded, \(x_n\) with \(|f(x_n)|>n\); BW \(x_{n_k}\to x^\ast\); continuity \(\Rightarrow f(x_{n_k})\to f(x^\ast)\) finite, contradicting \(|f|>n_k\to\infty\).

**9.17** For \(x>y\ge0\): \(\sqrt x-\sqrt y=(x-y)/(\sqrt x+\sqrt y)\le(x-y)/\sqrt{x-y}=\sqrt{x-y}\) (since \(\sqrt x+\sqrt y\ge\sqrt{x-y}\)... verify: \((\sqrt x+\sqrt y)^2\ge x-y\) because \(\sqrt x^2=x\ge x-y\)). Hence \(|x-y|<\varepsilon^2\Rightarrow|\sqrt x-\sqrt y|<\varepsilon\): \(\delta=\varepsilon^2\), uniform. Works at \(0\) too.

**9.18** \(\varepsilon=1\). Given \(\delta>0\), choose \(n>1/\delta\) large; \(x=n,\ y=n+\frac1{2n}\): \(|x-y|=1/(2n)<\delta\), \(y^2-x^2=2n\cdot\frac1{2n}+\frac1{4n^2}=1+\frac1{4n^2}>1\). Not uniformly continuous.

**9.19** Darboux (**stated without proof**): if \(f\) differentiable on \([a,b]\) (one-sided at ends), \(f'\) has the intermediate value property. Example flavour: \(f(x)=x^2\sin(1/x)\), \(f(0)=0\), has discontinuous derivative at \(0\) yet Darboux — proof via EVT on auxiliary function, omitted here (flagged).

**9.20** \(f(x_n)=\sin(2\pi n)=0\); \(f(y_n)=\sin(2\pi n+\pi/2)=1\); difference \(1\). \(|y_n-x_n|=\frac{\pi/2}{y_n+x_n}\to0\). For \(\varepsilon=1/2\), every \(\delta\) admits such a pair eventually: not uniformly continuous. Continuous as composition of continuous functions.


---

## Chapter 10



**10.R1** \(\lim_{h\to0}[f(x_0+h)-f(x_0)]/h\).

**10.R2** Yes: §10.1 factorisation \(f(x_0+h)-f(x_0)=h\cdot(\text{quotient})\to0\).

**10.R3** No: one-sided slopes \(-1\ne+1\).

**10.G1** \(n=2\): \([(x_0+h)^2-x_0^2]/h=2x_0+h\to2x_0\). \(n=3\): expand, terms with \(h\) vanish. General \(n\) by binomial theorem (**stated** step).

**10.G2** Quotient \(=\sqrt{|h|}/h\); \(h>0\): \(1/\sqrt h\to\infty\); no finite limit.

**10.01** \(f(2+h)-f(2)=(4+4h+h^2)-6-3h-(-2)=h^2+h\); dividing by \(h\) and letting \(h\to0\) gives \(1\). Value \(\boxed1\).

**10.02** Left \(-1\), right \(+1\) at \(-1\) (shift of \(|x|\) case).

**10.03** \(h>0\): \((h+h)/h=2\). \(h<0\): \((h-h)/h=0\). Differ \(\Rightarrow\) not differentiable at \(0\).

**10.04** \([\sin h-\sin0]/h=\sin h/h\to1\): \(f'(0)=1\) using stated standard limit.

**10.05** Quotient \(0/h=0\to0\).

**10.06** Not continuous at \(0\) (limit \(0\ne f(0)=1\)); hence not differentiable.

**10.07** As §10.1.

**10.08** Splitting \([f(g(x_0+h))-f(g(x_0))]/[g(x_0+h)-g(x_0)]\cdot[g(x_0+h)-g(x_0)]/h\) divides by \(g(x_0+h)-g(x_0)\), possibly \(0\). Fix: \(o(h)\) expansions multiply correctly (differentiability \(\iff f(x_0+h)=f(x_0)+f'(x_0)h+o(h)\)).

**10.09** \(|x|\) corner (finite unequal one-sided); \(\sqrt{|x|}\) infinite slope. Both continuous, neither differentiable at \(0\).

**10.10** Existence requires *equal* one-sided limits; \(\pm1\) unequal proves non-existence.

**10.11** \(f\) undefined at \(0\); derivative formula \(-1/x^2\) applies only on domain \(x\ne0\). At \(0\) no derivative (not even continuous).

**10.12** Slope \(2x|_{x=2}=4\); line \(y-4=4(x-2)\).

**10.13** Stated chain rule: \(\cos(0)\cdot2\cdot0=0\).

**10.14** \(||h|^3|/|h|=h^2\to0\) (sign: \(|h|^3/h=h|h|\to0\)). \(f'(0)=0\).

**10.15** \(x^3\) at \(x_0\): quotient \([(x_0+h)^3-x_0^3]/h=3x_0^2+3x_0h+h^2\to3x_0^2\), matching product rule \(1\cdot x_0^2+x_0\cdot2x_0\).

**10.16** Quotient \(=h\sin(1/h)\); \(|h\sin(1/h)|\le|h|\to0\).

**10.17** \(f(x)=x^3\): \(f'(0)=0\) but \(f\) strictly increasing, \(0\) neither local max nor min. Fermat (max/min \(\Rightarrow f'=0\)) needs interior + differentiability; converse false.

**10.18** At integer \(k\): discontinuous (jump), hence not differentiable.

**10.19** Given \(\varepsilon\), each one-sided limit gives \(\delta_\pm\); take \(\delta=\min\); two-sided quotient within \(\varepsilon\) of common value for \(0<|h|<\delta\).

**10.20** Claim (**stated without proof**): there exists \(f:\mathbb{R}\to\mathbb{R}\) continuous everywhere and differentiable nowhere (Weierstrass, 1872). Our examples (\(|x|\), \(\sqrt{|x|}\)) fail differentiability at single points only.


---

## Chapter 11



**11.R1** Continuous on \([a,b]\), differentiable on \((a,b)\), \(f(a)=f(b)\Rightarrow\exists c\in(a,b):f'(c)=0\).

**11.R2** \(f'(c)=0\). EVT attainment at interior point is the input.

**11.R3** \(f\) constant on the interval.

**11.G1** \(f(1)=0=f(2)\); \(f'=2x-3=0\) at \(c=3/2\in(1,2)\).

**11.G2** MVT: \((\sin x-\sin y)= \cos(c)(x-y)\); \(|\cos c|\le1\).

**11.01** \(f(\pm2)=0\); \(f'=2x=0\) at \(c=0\).

**11.02** Secant slope \(1\); \(2c=1\Rightarrow c=1/2\).

**11.03** For \(x\in(0,1)\), MVT on \([0,x]\) (continuity on closed, differentiability inside): \(f(x)-f(0)=f'(c)x=0\).

**11.04** \(e^{0.5}-1=e^{c}\cdot0.5\) for some \(c\in(0,0.5)\); \(e^c\le e^{0.5}\); bound \(0.5e^{0.5}\approx0.824\). (True value \(\approx0.649\); bound valid, not sharp.)

**11.05** Fermat requires interior extremum; endpoint max gives no Fermat conclusion.

**11.06** Cauchy: \(f'(c)(1-0)=g'(c)(1-0)\Rightarrow2c=1\Rightarrow c=1/2\).

**11.07** §11.1 construction \(g(x)=f(x)-f(a)-K(x-a)\), \(K\) secant slope; \(g(a)=g(b)=0\); Rolle gives \(g'(c)=0\), i.e. \(f'(c)=K\).

**11.08** \(f'\ge0\) gives nondecreasing via MVT sign; strictness can fail (\(f\) constant on subinterval has \(f'=0\) there) — \(x^3\) shows \(f'(0)=0\) compatible with strict increase, so pointwise \(f'=0\) decides neither way alone.

**11.09** Hypotheses §11.2. \((x+\sin x)/x\to1\) exists, but \(f'/g'=(1+\cos x)/1\) has no limit: converse of L'Hôpital false; rule inapplicable, limit found by algebra (\(\sin x/x\to1\) stated).

**11.10** \(1/x\) discontinuous/not defined at \(0\in[-1,1]\); continuity on \([a,b]\) and differentiability on \((a,b)\) fail.

**11.11** Fermat needs differentiability at \(c\); \(|x|\) not differentiable at its minimiser \(0\). EVT still gives attainment; derivative conclusion unavailable.

**11.12** \(g(0)=0\); \(x>0\): \(g'>0\) \(\Rightarrow g>0\) (increasing, Ch. 11.2); \(x<0\): \(g'<0\) on \((x,0)\) \(\Rightarrow g(x)>g(0)=0\). Hence \(e^x\ge1+x\).

**11.13** \(\ln(1+x)-\ln1=\frac{x}{1+c}\) for \(c\in(0,x)\) (MVT, \((\ln)'=1/(1+\cdot)\) stated); \(\frac{x}{1+c}<x\).

**11.14** Both give \(1\); the standard limit was flagged as stated in Vol. 7; no new circularity introduced because L'Hôpital is only consistency-checked here, not used to prove \(\sin x/x\).

**11.15** \(f(b)-f(a)=f'(c)(b-a)\); absolute values.

**11.16** \((f-g)'=0\) everywhere \(\Rightarrow f-g\) constant by 11.03 pattern.

**11.17** \(f\) continuous on \([-1,1]\), differentiable except at \(0\) (vertical tangent). MVT conclusion \(f'(c)=1\) (secant slope \((1-(-1))/2\)) still holds with \(c\ne0\) appropriately — but the theorem *as stated* does not apply because differentiability on all of \((-1,1)\) fails. Direct solve: \(f'(c)=\frac13c^{-2/3}=1\Rightarrow c^{2/3}=1/3\Rightarrow c=\pm(1/3)^{3/2}\), so the conclusion happens to hold here — but hypothesis failure means MVT cannot be *cited* to prove it. (Stated honestly.)

**11.18** \(0/0\) forms; \(f'/g'=(e^x-1)/(2x)\to\) apply again: \(e^x/2\to1/2\). Hypotheses (differentiability, denominator derivative nonzero near \(0\)) hold on punctured neighbourhood. Rule **stated**, applications valid.

**11.19** \(K=\frac{f(b)-f(a)}{g_2(b)-g_2(a)}\) (denominator \(\ne0\) by hypothesis); \(h(x)=f(x)-f(a)-K(g_2(x)-g_2(a))\); \(h(a)=h(b)=0\); Rolle \(\Rightarrow h'(c)=0\Rightarrow f'(c)=Kg_2'(c)\), rearrange.

**11.20** Apply Cauchy MVT twice to \(f\) and quadratic auxiliaries starting from \(R_1(x)=f(x)-f(a)-f'(a)(x-a)\); full induction is Ch. 12 (**proved there**); here the shape \(R_n=O((x-a)^{n+1})\) with constant \(M_{n+1}/(n+1)!\) is announced.


---

## Chapter 12



**12.R1** \(\sum_{k=0}^n f^{(k)}(a)(x-a)^k/k!\) with \(f^{(0)}=f\).

**12.R2** \(1+x+x^2/2\).

**12.R3** \(|R_n|\le C|x-a|^{n+1}\) near \(a\).

**12.G1** \(x-x^3/6+R_3\) with degree \(n=3\): the remainder uses \(f^{(4)}=\sin\), so \(R_3=\frac{\sin(\xi)}{4!}x^4=\sin(\xi)x^4/24\) for some \(\xi\) between \(0\) and \(x\).

**12.G2** \(|R_2|\le e^{0.1}(0.001)/6\approx1.84\times10^{-4}\); true error \(e^{0.1}-1.105\approx1.70\times10^{-4}\), consistent.

**12.01** \(P_1=x\); \(R_1=-\frac{x^2}{2(1+\xi)^2}\), \(\xi\) between \(0,x\).

**12.02** \(1+x+x^2/2+x^3/6\); \(R_3=e^\xi x^4/24\).

**12.03** \(1-x^2/2\); degree-2 remainder uses \(f'''=\sin\): \(R_2=\sin(\xi)x^3/6\). (Cleaner: degree-3 polynomial equals degree-2 since odd coefficient is \(0\), with \(R_3=-\cos(\xi)x^4/24\).)

**12.04** \(\sqrt{1+x}=1+x/2+R_1\), \(R_1=-\frac{x^2}{8(1+\xi)^{3/2}}\), \(|R_1|\le x^2/8=1.25\times10^{-5}\) at \(x=0.01\). So \(\sqrt{1.01}=1.005\pm1.25\times10^{-5}\) bound.

**12.05** \(n=0\): \(R_0=f'(\xi)(x-a)\) — Lagrange MVT exactly.

**12.06** \(1+\alpha x+\frac{\alpha(\alpha-1)}2(1+\xi)^{\alpha-2}x^2\) (degree-1 remainder).

**12.07** The auxiliary construction yields a ratio \(F(a)/G(a)=F'(\xi)/G'(\xi)\) with *two* functions \(F,G\); Cauchy MVT is exactly the ratio form. Lagrange alone compares one function to a line, insufficient for the \((x-t)^{n+1}\) denominator.

**12.08** Fixed \(n\), \(x\to a\): \(R_n=O((x-a)^{n+1})\) (needs \(f^{(n+1)}\) bounded near \(a\)). Fixed \(x\ne a\), \(n\to\infty\): terms \((x-a)^{n+1}/(n+1)!\) involve growing derivatives — convergence to \(f(x)\) is analyticity, Ch. 16. Different limits.

**12.09** Refutes "all derivatives zero \(\Rightarrow f\equiv0\) near \(a\)" / Taylor polynomial determines \(f\). Example **stated without derivative computations** (flagged); Taylor series at \(0\) is identically \(0\ne f\).

**12.10** Missing: proof that remainder \(\to0\) as \(n\to\infty\) at that \(x\) (radius/analyticity). For \(\sin\) radius \(=\infty\) (**stated**, Ch. 16) so conclusion holds — but the *check* is required in general.

**12.11** Lagrange remainder has \(f^{(n+1)}(\xi)\) for unknown \(\xi\) in segment; bound needs \(\sup|f^{(n+1)}|\) over segment (or an explicit enclosure), not the endpoint value.

**12.12** \(\ln(1+x)=x-x^2/2+\frac{x^3}{3(1+\xi)^3}\) (\(f'''(\xi)=2/(1+\xi)^3\), \(R_2=f'''x^3/6=x^3/(3(1+\xi)^3)\)). At \(x=0.1\): \(0\le R_2\le0.001/3\approx3.3\times10^{-4}\) (since \((1+\xi)^{-3}\le1\) for \(\xi>0\) and \(R_2\ge0\)), so \(\ln1.1\in[0.095,\,0.09534]\). True value \(\ln1.1\approx0.0953102\): consistent.

**12.13** Need \(e^{0.1}(0.1)^{n+1}/(n+1)!<10^{-6}\). \(n+1=4\): \(1.105\times10^{-4}/24\approx4.6\times10^{-6}\) too big. \(n+1=5\): \(\approx9.2\times10^{-8}<10^{-6}\). So degree \(n=4\) suffices by this bound.

**12.14** Degree-4 Taylor of \(\sin\): \(x-x^3/6+0x^4+R_4\), \(R_4=\sin(\xi)x^5/120\); \(|R_4|\le|x|^5/120=O(x^5)\).

**12.15** \(R_0=f'(a)(x-a)+R_1\) with \(R_1=\frac12f''(\xi)(x-a)^2\): MVT linear approximation plus quadratic error — exactly the refinement.

**12.16** \(1+x+x^2+R_2\) with \(f(x)=(1-x)^{-1}\), \(f'''(x)=6(1-x)^{-4}\), so \(R_2=f'''(\xi)x^3/3!=x^3/(1-\xi)^4\), \(\xi\) between \(0\) and \(x\).

**12.17** \(\ln(1+x)\) degree 3 at \(x=1\): \(1-1/2+1/3=5/6\approx0.8333\). \(R_3=f^{(4)}(\xi)/4!\), \(f^{(4)}=-6/(1+\xi)^4\), \(|R_3|\le6/24=0.25\) crude (true \(\ln2\approx0.6931\), error \(\approx0.1402\le0.25\) valid). Sharper bound uses \(\xi\in(0,1)\Rightarrow(1+\xi)^{-4}\le1\) same crude; alternating refinement omitted.

**12.18** Peano (**stated without proof**): \(f\) \(n\)-times differentiable at \(a\) ( derivatives at point) \(\Rightarrow f(x)=P_n(x)+o((x-a)^n)\). Lagrange needs \(f^{(n+1)}\) on segment for exact \(\xi\) form. Hypotheses differ; do not conflate.

**12.19** \(F(t)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(t)}{k!}(x-t)^k\). Differentiate: terms telescope: derivative of \(\frac{f^{(k)}(t)}{k!}(x-t)^k\) is \(\frac{f^{(k+1)}(t)}{k!}(x-t)^k-\frac{f^{(k)}(t)}{(k-1)!}(x-t)^{k-1}\) (for \(k\ge1\)); sum collapses to \(-\frac{f^{(n+1)}(t)}{n!}(x-t)^n\) with sign conventions per §12.1 (all intermediate cancel). Full line-by-line expansion is the exercise; result as stated.

**12.20** Analytic \(\Rightarrow C^\infty\) with Taylor convergence; converse false: \(e^{-1/x^2}\) \(C^\infty\) at \(0\) (all derivatives \(0\), **stated**) but not analytic there. \(\sin,e^x\) analytic everywhere (**stated**, proved via remainder \(n\to\infty\) in Ch. 16 for \(e^x\) sketch).


---

## Chapter 13



**13.R1** §13.1.

**13.R2** \(m_i\le M_i\) each term, sum preserves inequality.

**13.R3** Refinement: \(L\) up, \(U\) down.

**13.G1** \(M_i=m_i=1\); \(U-L=0\).

**13.G2** \(x^2\) continuous on \([0,b]\); Heine–Cantor uniform \(\Rightarrow\) oscillation small \(\Rightarrow\) gap \(<\varepsilon(b-a)\)-scaled criterion.

**13.01** \(U=L=6\); integral \(6\).

**13.02** \(U(f,P)\le U(g,P)\) etc.; pass to sup/inf.

**13.03** \(1/2\) (§13.1).

**13.04** \(\int_a^b=\int_a^c+\int_c^b\) for integrable \(f\).

**13.05** Unbounded near \(0\) (\(1/x\to\infty\)); Darboux sums undefined/infinite; not Riemann integrable on \([0,1]\) in the proper sense.

**13.06** Splitting \([x_{i-1},x_i]\) at \(t\): suprema on pieces \(\le M_i\); weighted sum \(\le M_i\Delta x_i\) with equality only if...; sum decreases (or stays). Similarly \(L\) increases.

**13.07** If gap \(<\varepsilon\) for each \(\varepsilon\), then \(0\le\overline\int-\underline\int<\varepsilon\) for all \(\varepsilon>0\), hence equality \(0\).

**13.08** Uniform continuity: mesh small \(\Rightarrow\) oscillation on each piece \(<\varepsilon/(b-a)\); total gap \(\le\sum \text{osc}_i\Delta x_i<\varepsilon\).

**13.09** \(M_i=\sup\) must be finite for sums to exist; unbounded \(f\) gives \(+\infty\) on intervals touching singularity. Proper Riemann theory requires boundedness.

**13.10** Step function Ex. (§13 fig.): two jumps, integrable by finite-discontinuity criterion, discontinuous at jumps.

**13.11** Improper integrals are limits over expanding/truncated domains, a different definition. Unbounded \(1/x\) on \([0,1]\) has no Darboux integral; its improper integral diverges to \(+\infty\) anyway.

**13.12** \(\int_0^2x=2\) (scale §13.1: \(U-L=(2)(2)/n\to0\), value \(2\)), \(\int_0^2 1=2\), linearity sum \(4\). Antiderivative check agrees.

**13.13** \(f=e^x\) increasing: \(U=\tfrac12(e^{0.5}+e^1)\), \(L=\tfrac12(1+e^{0.5})\). Numerically \(U\approx(1.6487+2.7183)/2=2.1835\), \(L\approx(1+1.6487)/2=1.3244\); true \(e-1\approx1.7183\) inside — gap \(0.859\) (coarse partition, valid bounds).

**13.14** For \(f\ge0\) integrable, integral is area under graph (rectangles \(\to\) region); signed area otherwise (**stated interpretation**).

**13.15** One split: \([p,q]\) split at \(t\): \(M'\le M,\ M''\le M\); contribution \(M'(t-p)+M''(q-t)\le M(q-p)\). Sum over intervals.

**13.16** \(c\ge0\): \(M_i(cf)=cM_i(f)\); sums scale. \(c<0\): \(\sup(cf)=c\inf f\); \(U(cf)=cL(f)\) etc.; equality of integrals still follows. \(c=0\) trivial.

**13.17** \(f\) integrable \(\Rightarrow|f|\) integrable: oscillation of \(|f|\) on interval \(\le\) oscillation of \(f\) (reverse triangle); criterion transfers. Converse false: \(f=\pm1\) on \(\mathbb{Q}/\mathbb{R}\setminus\mathbb{Q}\), \(|f|\equiv1\) integrable, \(f\) has \(U-L=1\cdot(b-a)\) always, not integrable (cf. 13.20).

**13.18** Increasing \(f\): \(M_i=f(x_i), m_i=f(x_{i-1})\) on uniform mesh \(h=(b-a)/n\): \(U-L=h\sum(f(x_i)-f(x_{i-1}))=h(f(b)-f(a))\to0\). Criterion \(\Rightarrow\) integrable. Decreasing analogous.

**13.19** Lebesgue criterion (**stated without proof**): bounded \(f\) Riemann integrable \(\iff\) set of discontinuities has Lebesgue measure zero. Explains: Thomae (discontinuous only at rationals, measure zero) integrable; Dirichlet (continuous nowhere) not; finite discontinuities integrable.

**13.20** Every interval contains rationals and irrationals (density): \(M_i=1,m_i=0\); \(U= (b-a), L=0\) for all \(P\); gap never \(<\varepsilon\) for \(\varepsilon<b-a\); not integrable.


---

## Chapter 14



**14.R1** §14.1–14.2 statements.

**14.R2** FTC1 \(F'(x)=f(x)\) needs continuity at \(x\) (proved); merely integrable gives \(F'=f\) only at continuity points (**stated**).

**14.R3** \(\lim_{R\to\infty}\int_0^R e^{-x}=1\).

**14.G1** \(F'(x)=\cos x\); \(F(2\pi)=\sin2\pi-\sin0=0\).

**14.G2** \(\lim_R\int_1^R x^{-2}=[-1/x]_1^R=1-1/R\to1\).

**14.01** \(x^2\) at \(3\): \(9\).

**14.02** \([x^3]_0^1=1\).

**14.03** \(1\).

**14.04** Converges: \([2\sqrt x]_0^1=2\) as \(\lim_{\varepsilon\to0^+}\int_\varepsilon^1=2\).

**14.05** Diverges: \(\ln R\to\infty\).

**14.06** \(F'(x)=1/x\) for \(x>0\); at \(x=1\): \(1\). (Lower limit \(2>0\), interval stays positive.)

**14.07** \(\left|\frac1h\int_x^{x+h}(f(t)-f(x))dt\right|\le\sup_{|t-x|\le|h|}|f(t)-f(x)|\to0\) by continuity (for \(h>0\); \(h<0\) similar with interval reversed).

**14.08** Step \(f=1\) on \([0,1)\), \(2\) on \([1,2]\): \(F\) is \(x\) then \(2x-1\); at \(x=1\), left slope \(1\), right slope \(2\); \(F'(1)\) does not exist. Continuity of \(f\) at the point is exactly what's needed.

**14.09** \(0\le f\le g\) on \([A,\infty)\), \(\int_A^\infty g\) converges \(\Rightarrow\int f\) converges. Positivity gives monotone partial integrals bounded above \(\Rightarrow\) limit exists. Without sign control, cancellation needs absolute comparison.

**14.10** \(\int_\varepsilon^1 x^{-2}dx=1/\varepsilon-1\to\infty\): diverges. Antiderivative evaluation at singular endpoint invalid.

**14.11** FTC2 needs \(f=F'\) *integrable* (boundedness in Riemann sense) plus \(F\) differentiable appropriately; unbounded derivatives break Darboux integrability (§14.2 warning, stated).

**14.12** \([-\cos x]_0^\pi=1-(-1)=2\).

**14.13** \(\int_0^1(x-x^2)=[x^2/2-x^3/3]_0^1=1/2-1/3=1/6\).

**14.14** \([\ln x]_1^e=1-0=1\).

**14.15** \(|F(x+h)-F(x)|=|\int_x^{x+h}f|\le\int_x^{x+h}|f|\le M|h|\) (\(h>0\)); continuity (even Lipschitz) follows. Uses \(|f|\le M\) boundedness + integral monotonicity (Ch. 13).

**14.16** \(p>1\): \(\int_1^R=\frac{1-R^{1-p}}{p-1}\to\frac1{p-1}\). \(p=1\): \(\ln R\to\infty\). \(p<1\): \(R^{1-p}/(1-p)\to\infty\).

**14.17** \(p<1\): \(\int_\varepsilon^1=\frac{1-\varepsilon^{1-p}}{1-p}\to\frac1{1-p}\). \(p\ge1\): diverges (\(\varepsilon^{1-p}\) blows up; \(p=1\) log).

**14.18** Difference \(H=F-G\) has \(H'=0\) \(\Rightarrow H\) constant (Ch. 11). On disconnected domains constants may differ per component — interval hypothesis essential.

**14.19** **Stated without proof:** for \(f\in C^1[a,b]\), arc length \(\int_a^b\sqrt{1+f'(x)^2}dx\). Hypotheses: \(f'\) continuous. Derivation via polygonal supremum omitted (flagged).

**14.20** PV: \(\lim_{\varepsilon\to0^+}\bigl(\int_{-1}^{-\varepsilon}+\int_\varepsilon^1\bigr)dx/x=0\) by odd cancellation, but each side diverges separately (\(\pm\infty\)). Improper convergence requires *independent* limits; PV is a weaker symmetric notion, not convergence.


---

## Chapter 15



**15.R1** §15.1.

**15.R2** Pointwise: \(0\) (\(x<1\)), \(1\) (\(x=1\)). Uniform: no (sup gap \(1\)).

**15.R3** Yes, when suprema finite (§15.1).

**15.G1** On \(\mathbb{R}\): \(\sup=\infty\), not uniform. On \([-1,1]\): \(\sup_x|x/n|=1/n\to0\): uniform. Domain matters.

**15.G2** Pointwise limit \(f(0)=1,\ f(x>0)=0\) discontinuous at \(0\); continuous \(f_n\) with discontinuous limit cannot converge uniformly (contrapositive, §15.2).

**15.01** Yes: \(M_n=1/n\to0\).

**15.02** Pointwise \(\to0\) on \([0,1]\) (at \(1\): \(1/n\to0\)). Uniform: \(M_n=\sup x^n/n=1/n\to0\). Yes.

**15.03** Pointwise: \(1\) at \(0\), \(0\) for \(x>0\); discontinuous limit; not uniform (sup gap near \(0\) is \(1\)... \(M_n=\sup|e^{-nx}-f|=1\) attained in limit \(x\to0^+\)).

**15.04** \(|\int_0^1(f_n-f)|\le\int_0^1|f_n-f|\le M_n\cdot1\).

**15.05** For \(x>0\), eventually \(x\notin\) support \(\Rightarrow f_n(x)=0\) eventually; at \(0\), \(f_n(0)=0\). Pointwise \(\to0\). \(M_n=1\) (peak), not uniform.

**15.06** \(|f_n|\le1/n\): uniform to \(0\) on \(\mathbb{R}\). \(f_n'=\cos(nx)\): no pointwise limit at most \(x\) (oscillates); differentiation not preserved.

**15.07** §15.2 three-\(\varepsilon\) proof reproduced: \(|f(x)-f(x_0)|\le|f-f_N|+|f_N(x)-f_N(x_0)|+|f_N(x_0)-f(x_0)|<\varepsilon\) with \(N\) uniform-close and \(\delta\) from \(f_N\) continuity.

**15.08** Sup: \(M_n=\sup_{[0,1]}|x^n-f|=1\) (approach \(x\to1^-\) with \(f=0\) there, values \(\to1\); at \(x=1\) gap \(0\)). Also limit discontinuous, contradicting preservation if uniform.

**15.09** \(f_n=\sin(nx)/n\to0\) uniformly, derivatives \(\cos(nx)\) do not converge; limit \(0\) has derivative \(0\ne\) (non-existent) \(\lim f_n'\). Termwise differentiation needs uniform convergence of derivatives.

**15.10** Use moving tents of height \(n^2\) and base width \(2/n^2\) centred at \(c_n=1/n\), zero elsewhere (continuous, supported inside \((0,1)\) for large \(n\)). Area \(=\tfrac12\cdot(2/n^2)\cdot n^2=1\) for all \(n\). Pointwise: for each fixed \(x>0\), eventually the support lies left of \(x\), so \(f_n(x)=0\) eventually; \(f_n(0)=0\). Hence \(f_n\to0\) pointwise but \(\int_0^1f_n=1\not\to0=\int_0^1 0\). Termwise integration fails without uniform convergence — the uniform hypothesis in §15.2 is essential.

**15.11** \(\sup_{\mathbb{R}}|x/n|=\infty\) for each \(n\); \(M_n\not\to0\).

**15.12** Tail bound: \(|\sum_{k>n}x^k|\le\sum_{k>n}r^k=r^{n+1}/(1-r)\to0\) uniformly on \([0,r]\). Limit continuous ✓.

**15.13** M-test (**stated**): on \([-1,1]\), \(|x^n/n!|\le1/n!\), \(\sum1/n!\) converges (ratio test) \(\Rightarrow\sum x^n/n!\) uniform; sum \(e^x\) continuous — consistent, no new proof of continuity of \(e^x\) claimed beyond M-test hypotheses (**stated** theorem).

**15.14** \(1+nx^2\ge2\sqrt n\,x\) (AM-GM: \(a+b\ge2\sqrt{ab}\) with \(ab=nx^2\)) \(\Rightarrow x/(1+nx^2)\le1/(2\sqrt n)\) for \(x>0\); at \(0\) value \(0\). \(M_n\le1/(2\sqrt n)\to0\): uniform.

**15.15** Uniform \(\Rightarrow M_n\to0\): given \(\varepsilon\), \(N\) uniform \(\Rightarrow M_n\le\varepsilon\) for \(n\ge N\) (sup of quantities each \(<\varepsilon\)). Converse: \(M_n\to0\) gives, for \(\varepsilon\), \(N\) with \(M_n<\varepsilon\), \(n\ge N\Rightarrow|f_n(x)-f(x)|\le M_n<\varepsilon\) all \(x\). (Finiteness handled: if some \(M_n=\infty\), direction is direct.)

**15.16** \(|f(x)-g(x)|\le|f-f_n|+|f_n-g|\); \(n\to\infty\) pointwise: RHS \(\to|f-g|\)... precisely fix \(x\), let \(n\to\infty\): \(|f(x)-g(x)|\le0+0\). Hence \(f=g\).

**15.17** Cauchy form (§15 statement); equivalent to uniform convergence when limit exists (completeness pointwise + uniform Cauchy \(\Rightarrow\) uniform to pointwise limit; **sketch** via \(m\to\infty\) fixed \(n,x\)).

**15.18** \(|x|\) continuous, not differentiable at \(0\); piecewise linear \(f_n\) agreeing with \(|x|\) outside \([-1/n,1/n]\) and linear inside converge uniformly (\(M_n\le1/n\)). Uniform limit of differentiable (a.e./piecewise) functions need not be differentiable. Smoothing formula omitted (flagged sketch); logical point stands with piecewise-linear \(f_n\) differentiable except at corners — even stronger caution noted honestly.

**15.19** Dini (**stated without proof**): \(f_n\) continuous on compact \(K\), monotone in \(n\) (each \(x\)), pointwise \(\to f\) continuous \(\Rightarrow\) uniform. \(x^n\): decreasing in \(n\) for \(x\in(0,1)\), but limit \(1_{x=1}\) discontinuous on \([0,1]\); continuity hypothesis on limit fails, Dini inapplicable — no contradiction.

**15.20** Sketch: \(f_n(x)-f_n(x_0)=\int_{x_0}^x f_n'\) (FTC2, Ch. 14, continuous-derivative case); uniform \(f_n'\to g\) \(\Rightarrow\) integrals converge uniformly to \(\int g\); plus \(f_n(x_0)\to F(x_0)\) gives uniform \(f_n\to F\); \(F'=g\) by FTC1. Hypotheses (contin. derivatives) essential — flagged.


---

## Chapter 16



**16.R1** \(\infty\); \(1\).

**16.R2** Yes inside radius (strict), **stated** termwise rules §16.1; boundary not included.

**16.R3** Definiteness, symmetry, triangle (§16.2).

**16.G1** Ratio \(\to|x-1|\): \(R=1\). At \(x=2\) (\(x-1=1\)): \(\sum1/n^2\) converges. At \(x=0\): \(\sum(-1)^n/n^2\) converges absolutely. Interval \([0,2]\), radius about \(1\).

**16.G2** Nonnegativity/definiteness from \(|\cdot|\); symmetry \(|x-y|=|y-x|\); triangle Ch. 2.

**16.01** \(R=2\) (ratio \(1/2\)); converges \(|x|<2\); boundary \(x=2\): \(\sum1\) diverges; \(x=-2\): \(\sum(-1)^n\) diverges (terms \(\not\to0\)). Open interval \((-2,2)\).

**16.02** \(R=0\): ratio \(n+1\to\infty\); diverges for all \(x\ne0\) (terms unbounded).

**16.03** \(R=1\). \(x=1\): alternating harmonic converges (\(\ln2\), Ch. 6). \(x=-1\): \(\sum-1/n\) diverges (harmonic). Conditional at right endpoint only.

**16.04** \(1/(1-x)\); derivative \(1/(1-x)^2=\sum(n+1)x^n\) termwise for \(|x|<1\) (**stated** rules).

**16.05** Yes: \(d\ge0\), \(=0\iff x=y\) (injectivity of cube), symmetric, triangle: \(|x^3-z^3|\le|x^3-y^3|+|y^3-z^3|\) is Ch. 2 triangle for reals \(x^3,y^3,z^3\). Metric (generates same topology as usual? — Volume 13; here only axioms checked).

**16.06** \(1+1+0.5+0.1667=2.6667\); \(e\approx2.7183\) (remainder \(\approx0.0516\), degree-4 term \(1/24\approx0.0417\) more \(\to2.7083\)).

**16.07** Termwise differentiation is a limit operation on functions; §15 shows pointwise limits need not preserve differentiation/continuity. Inside radius, uniform on \([-r,r]\) (\(r<R\)) rescues it — differentiation theorem's proof (stated here) uses that uniformity.

**16.08** \(x=1\): \(\sum1/n\) diverges. \(x=-1\): alternating converges. Radius \(1\) but interval \([-1,1)\).

**16.09** Triangle fails: \(d(0,2)=4\not\le d(0,1)+d(1,2)=2\).

**16.10** Series diverges at \(x=2\); termwise operations meaningless outside radius.

**16.11** \(a_n\to0\) is necessary for convergence at centre-rel endpoints but radius is governed by growth of \(|a_n|^{1/n}\) (Cauchy–Hadamard, **stated**); e.g. \(a_n=1/n\) (radius \(1\) about \(0\) for \(\sum x^n/n\)) despite \(a_n\to0\).

**16.12** Integrate \(\sum(-t)^{n}\) termwise on \([0,x]\subset(-1,1)\) using §16.1 termwise integration; constant \(0\) at \(0\). Result for \(-1<x<1\) (at \(x=1\) Abel-type extension **not** proved here — flagged boundary caution).

**16.13** Differentiate \(\sum x^n=1/(1-x)\) termwise (\(|x|<1\), §16.1 stated rules): \(\sum nx^{n-1}=1/(1-x)^2\); reindex \(\sum(n+1)x^n\).

**16.14** \(1+0.5+0.125+0.020833+0.002604=1.648437\); \(e^{0.5}\approx1.648721\); remainder \(\approx0.000284\) (next term \(0.5^5/120\approx0.00026\), consistent). Taylor bound Ch. 12 gives rigorous enclosure via \(M\).

**16.15** \(|a_{n+1}/a_n|=2/(n+1)\to0\Rightarrow R=\infty\) (ratio form, proved case via ratio test).

**16.16** \(|x|>1\): \(|x|^n\not\to0\). \(x=1\): terms \(1\). \(x=-1\): terms \((-1)^n\not\to0\). Diverges all \(|x|\ge1\).

**16.17** \(B(x,r)=\{y:|y-x|<r\}=(x-r,x+r)\) by definition of \(|\cdot|<\!r\).

**16.18** Root test (**stated**, Ch. 6): \(\limsup|a_nx^n|^{1/n}=|x|\limsup (n/2)=\infty\) for \(x\ne0\Rightarrow\) diverges. \(R=0\) by Cauchy–Hadamard (**stated**).

**16.19** **Stated:** if \(\sum a_n(x-a)^n=\sum b_n(x-a)^n\) on some interval about \(a\) with positive radius, then \(a_n=b_n\) (evaluate derivatives at \(a\): \(a_n=f^{(n)}(a)/n!\)). Proof uses termwise differentiation (§16.1 stated) — flagged dependency.

**16.20** Chain: completeness (axiom, Ch. 2) \(\to\) sup/Archimedean/density (**proved**, Ch. 3) \(\to\) monotone convergence/Cauchy/BW (**proved**, BW sketched, Chs. 4–5) \(\to\) Heine–Borel (**sketched**, Ch. 7) \(\to\) IVT/EVT (**proved**, Heine–Cantor sketched, Ch. 9) \(\to\) Rolle/MVT/Cauchy (**proved**, Ch. 11) \(\to\) Taylor (**sketched computation**, Ch. 12) \(\to\) Darboux integral + criterion (**proved**, continuous-case FTC **proved**, Chs. 13–14) \(\to\) uniform convergence theorems (**proved** continuity/integration, Ch. 15) \(\to\) power series termwise rules + Cauchy–Hadamard (**stated**, Ch. 16). Root/integral tests, L'Hôpital, Dini, Lebesgue criterion, Darboux property: **stated throughout** — see reference.md.
