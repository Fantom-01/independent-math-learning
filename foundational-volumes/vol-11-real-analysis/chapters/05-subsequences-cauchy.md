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

<!-- SOLUTIONS -->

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
