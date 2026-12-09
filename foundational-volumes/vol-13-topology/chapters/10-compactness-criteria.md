# 10. Compactness Criteria in Metric Spaces

**Starting point:** Compactness (Ch. 9), sequences (Vol. 11).

**Destination:** Use sequential compactness and total boundedness criteria in metric spaces, with proof-status discipline, and locate Heine–Borel's \(\mathbb{R}^n\) proof boundary.

## Readiness check

- **10.R1:** Sequentially compact (metric) definition.
- **10.R2:** Totally bounded definition.
- **10.R3:** \([0,1]\) in \(\mathbb{R}\): totally bounded? Complete? Compact?

## 10.1 Criteria (stated with \(\mathbb{R}^n\) working proofs)

**Theorems (stated without full proof in general metric spaces):** In a metric space, compact \(\iff\) complete + totally bounded \(\iff\) sequentially compact. This book **uses** the \(\mathbb{R}^n\) case via Heine–Borel (**stated** Ch. 9) and proves sequential compactness for closed bounded \(\mathbb{R}^n\) sets by coordinate Bolzano–Weierstrass + diagonal (**proved for \(\mathbb{R}^n\)** by iteration). General metric proof omitted — flagged, not smuggled.

**Totally bounded:** \(\forall\varepsilon>0\), finitely many \(\varepsilon\)-balls cover \(X\). **Complete:** every Cauchy sequence converges (metric definition, Vol. 11 Ch. 5 pattern, Ch. 16/Vol. 11 synthesis).

### Worked example: diagonal extraction in \(\mathbb{R}^2\)

Bounded sequence \((x_n,y_n)\): BW subsequence in first coordinate \(\to x^\ast\) (indices \(n_k\)); BW again on \((x_{n_k},y_{n_k})\) second coordinates \(\to y^\ast\) (sub-subsequence). Limit \((x^\ast,y^\ast)\); if set closed, limit in set. **Proved** given BW (Vol. 11 sketched). \(n\) coordinates iterate.

:::figure compact-cover-2d-b
Finite \(\varepsilon\)-balls covering a closed rectangle (totally bounded picture): compactness strengthens "finitely many at each scale" with completeness/limit-point control — in \(\mathbb{R}^n\) closed+bounded packages both.
:::

## 10.2 Limit-point compactness flavour

In metric/Hausdorff settings: compact \(\iff\) every infinite subset has a limit point in the set (**stated**). \(\mathbb{R}^n\) version via HB+sequences is the working form. Outside Hausdorff/metric, limit-point formulations diverge — Ch. 11 warnings.

### Boundary cases and a second worked example

**Second worked example (diagonal in \(\mathbb{R}^3\), three steps).** Bounded sequence \((x_n,y_n,z_n)\): BW subsequence \(n_k\) with \(x_{n_k}\to x^*\); BW on \(y_{n_k}\) gives sub-subsequence \(n_{k_j}\) with \(y\to y^*\) (and \(x\) still \(\to x^*\) as subsequence of convergent); repeat for \(z\). Final sub-subsequence converges in all coordinates \(\Rightarrow\) in \(\mathbb{R}^3\) (product/metric convergence). Closedness puts limit in the set. Each step is Bolzano–Weierstrass (**sketched** Vol. 11) — the diagonal bookkeeping is the only new content, fully **proved** here for \(\mathbb{R}^n\).

**Boundary cases.** (i) \(\mathbb{Q}\cap[0,1]\): totally bounded, incomplete, not compact. (ii) \(\mathbb{R}\): complete, not totally bounded, not compact. (iii) Finite metric spaces: all three properties hold (Ex. 10.01). (iv) Totally bounded/completeness are metric, not topological (Ex. 10.16 homeomorphism \(\mathbb{R}\cong(0,1)\)).

### Guided practice

- **10.G1:** \([0,1]\) totally bounded: cover by intervals length \(\varepsilon\) (finitely many). Complete as closed subset of \(\mathbb{R}\) (**stated** closed subsets of complete are complete — Vol. 11 Cauchy argument pattern, flagged).
- **10.G2:** \(\mathbb{Q}\cap[0,1]\) totally bounded but not complete (Cauchy rationals \(\to\sqrt2/2\)) \(\Rightarrow\) not compact — matches Vol. 11 Ch. 7.

## Chapter summary

Metric compactness = complete + totally bounded = sequential compactness (**stated generally**; \(\mathbb{R}^n\) sequential case proved by diagonal BW). Heine–Borel \(\mathbb{R}^n\) remains **stated**. Do not cite general metric criteria as proved here.

## Independent exercises

### A. Fluency

- **10.01:** Finite metric space totally bounded? Compact?
- **10.02:** \((0,1)\) totally bounded in \(\mathbb{R}\)? Complete? Compact?
- **10.03:** \(\varepsilon\)-net for \([0,1]\), \(\varepsilon=0.1\): how many balls radius \(0.1\) suffice (intervals)?
- **10.04:** Bounded in \(\mathbb{R}\) \(\Rightarrow\) totally bounded (cover segment by small intervals — argument).
- **10.05:** Closed bounded in \(\mathbb{R}^2\) sequentially compact (diagonal sketch reproduced).
- **10.06:** Cauchy sequence in compact metric converges (subsequence limit + Cauchy forces whole sequence — standard argument, **sketch**).

### B. Understanding

- **10.07:** Why completeness needed separately: \(\mathbb{Q}\cap[0,1]\) totally bounded, not compact.
- **10.08:** Why total boundedness needed: \(\mathbb{R}\) complete, not totally bounded, not compact.
- **10.09:** Diagonal argument: why subsequences of subsequences still converge in first coordinate (subsequence of convergent).

### C. Error analysis

- **10.10:** Student cites "compact \(\iff\) complete+totally bounded" as proved here. Correct status: **stated** for general metric; \(\mathbb{R}^n\) sequential proved, HB **stated**.
- **10.11:** Student: totally bounded \(\Rightarrow\) compact. Refute \(\mathbb{Q}\cap[0,1]\).

### D. Applications

- **10.12:** \(S^1\subseteq\mathbb{R}^2\) sequentially compact: bounded sequence, diagonal to limit, continuity of norm \(\Rightarrow\) limit on circle (**stated** norm continuity standard).
- **10.13:** Infinite discrete metric \(d=1\): not totally bounded for \(\varepsilon=1/2\) (balls singletons, infinitely many needed) \(\Rightarrow\) not compact.
- **10.14:** \([0,\infty)\) in \(\mathbb{R}\): complete (closed), not totally bounded, not compact.

### E. Transfer and review

- **10.15:** Prove bounded \(\Rightarrow\) totally bounded in \(\mathbb{R}\) (segment cover).
- **10.16:** Totally bounded is topological? No — metric property (homeomorphic \(\mathbb{R}\cong(0,1)\) totally bounded vs \(\mathbb{R}\) not under usual metrics — both? \((0,1)\) totally bounded, \(\mathbb{R}\) usual not: homeomorphic spaces differ \(\Rightarrow\) not topological invariant. Argue.)
- **10.17:** Sequential compactness + Hausdorff \(\Rightarrow\) compact in metric (**stated** equivalence, no new proof).
- **10.18:** Cantor-set diagonal flavour: nested intervals totally bounded+complete (**stated** compact by HB in \(\mathbb{R}\)).

### F. Optional challenge

- **10.19:** Arzelà–Ascoli (**stated without proof**): equicontinuous pointwise bounded sequence of functions on compact interval has uniformly convergent subsequence. State hypotheses precisely; used only as named criterion (proof beyond scope, flagged).
- **10.20:** \([0,1]\)-valued functions with sup metric: is the whole space compact? (No: \(x^n\) sequence no uniform subsequence to continuous limit — pointwise limit discontinuous; Arzelà–Ascoli hypotheses fail equicontinuity. Analysis only, flag.)

<!-- SOLUTIONS -->

**10.R1** Every sequence has subsequence converging in space.

**10.R2** Finite \(\varepsilon\)-ball covers for all \(\varepsilon>0\).

**10.R3** All three yes in \(\mathbb{R}\).

**10.G1** Intervals of length \(<\varepsilon\) finite cover \([0,1]\); closed in complete \(\mathbb{R}\) \(\Rightarrow\) complete (**stated** closed-subset fact).

**10.G2** Bounded interval cover argument; Cauchy rationals to irrational: not complete; hence not compact by stated criteria / HB (not closed in \(\mathbb{R}\)).

**10.01** Finite metric: balls of any \(\varepsilon\) — finitely many singletons cover (balls radius small are singletons or finite cover trivially): totally bounded; complete (Cauchy eventually constant? In finite metric min distance \(>0\) off diagonal \(\Rightarrow\) Cauchy eventually constant \(\Rightarrow\) converges): compact.

**10.02** Totally bounded (subset of \([0,1]\) cover traces); not complete (\(1/n\) Cauchy \(\to0\notin\)); not compact.

**10.03** Open balls of radius \(0.1\) are intervals of radius \(0.1\) (length \(0.2\)), so centres must be spaced \(<0.2\) apart: e.g. centres \(0.05,0.24,0.43,0.62,0.81,0.98\) — six open balls \((-0.05,0.15),(0.14,0.34),(0.33,0.53),(0.52,0.72),(0.71,0.91),(0.88,1.08)\) cover \([0,1]\) (overlaps are essential: spacing exactly \(0.2\) would leave the shared endpoints uncovered, since balls are open).

**10.04** Segment \([a,b]\) cover by \(n\) intervals length \(<\varepsilon\) for \(n>(b-a)/\varepsilon\).

**10.05** §10.1 diagonal reproduced for \(\mathbb{R}^2\); \(\mathbb{R}^n\) iterate.

**10.06** Compact \(\Rightarrow\) subsequence \(\to L\); Cauchy + subsequence \(\Rightarrow\) whole \(\to L\) (Vol. 11 pattern: \(|x_n-L|\le|x_n-x_{n_k}|+|x_{n_k}-L|\)). **Sketch given; standard.**

**10.07** \(\mathbb{Q}\cap[0,1]\) example.

**10.08** \(\mathbb{R}\) example: balls radius \(1\) centres must be \(1\)-separated infinitely many points needed.

**10.09** Subsequence of convergent sequence converges same limit (Vol. 11 Ch. 5 proved).

**10.10** Status correction §10.1.

**10.11** \(\mathbb{Q}\cap[0,1]\) refutation.

**10.12** Diagonal limit \(L\) with \(\|L\|=\lim\|p_{n_k}\|=1\) (norm continuity **stated** standard): \(L\in S^1\) closed anyway.

**10.13** \(\varepsilon=1/2\) balls are singletons; infinite space needs infinitely many.

**10.14** Closed in \(\mathbb{R}\) complete; points \(n\in\mathbb{N}\) pairwise distance \(\ge1\): \(\varepsilon=1/2\) balls need infinitely many centres essentially (each ball contains at most one integer): not TB.

**10.15** 10.04 argument (segment).

**10.16** \(\mathbb{R}\) usual not TB (10.14 pattern on whole line); \((0,1)\) TB and homeomorphic (tan, **stated** Ch. 4): TB not homeomorphism-invariant. Completeness likewise (Ch. 1).

**10.17** Restated (**stated** equivalence §10.1).

**10.18** Cantor set closed bounded in \(\mathbb{R}\) \(\Rightarrow\) compact HB (Vol. 11 status); TB via interval covers.

**10.19** Arzelà–Ascoli (**stated without proof**): \(f_n\) on compact interval, pointwise bounded, equicontinuous \(\Rightarrow\) uniformly convergent subsequence. Hypotheses must be checked before citing; proof beyond scope flagged.

**10.20** Space of \([0,1]\)-valued functions sup metric not compact: \(f_n(x)=x^n\) has no uniform convergent subsequence (any uniform limit continuous; pointwise limit discontinuous on \([0,1]\); uniform subsequence would force...). Equicontinuity fails near \(1\). Analysis uses Ch. 15 Vol. 11 facts + stated AA contrapositive flavour — flagged as application sketch.
