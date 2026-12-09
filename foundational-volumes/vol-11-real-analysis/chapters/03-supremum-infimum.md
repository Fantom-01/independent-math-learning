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

<!-- SOLUTIONS -->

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
