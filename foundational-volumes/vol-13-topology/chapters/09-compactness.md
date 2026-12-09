# 9. Compactness

**Starting point:** Open covers (Ch. 2), \(\mathbb{R}\) compactness preview (Vol. 11 Ch. 7).

**Destination:** Define compactness by covers, prove invariance under continuous maps and homeomorphisms, and use Heine–Borel in \(\mathbb{R}\) with honest proof status.

## Readiness check

- **9.R1:** Define open cover and compact space.
- **9.R2:** Finite space compact? Discrete infinite?
- **9.R3:** Continuous image of compact is compact (statement).

## 9.1 Covers and compactness (proved invariance)

\(X\) **compact** if every open cover has finite subcover. **Theorem (proved):** continuous image of compact is compact (pull back cover, finite subcover pushes forward); hence homeomorphic spaces share compactness; compact subsets of Hausdorff spaces are closed (proved Ch. 11 separation argument — forward reference; in Hausdorff/metric setting proved via points outside separated). Finite unions of compacts compact; closed subset of compact compact (**proved**: extend cover by complement).

:::figure compact-cover-2d
Closed rectangle covered by overlapping opens (schematic boxes): compactness says finitely many always suffice. Boxes drawn as rectangles covering the filled rectangle; the finiteness assertion is the theorem, picture illustrates the pattern.
:::

### Worked example: \((0,1)\) not compact

Cover \((1/n,1)\)-type as Vol. 11 Ex. 7.G2 generalised: \(U_k=(1/(k+2),2)\cap(0,1)\) covers; any finite subfamily misses points near \(0\). Hence not compact. \([0,1]\) compact: **Heine–Borel in \(\mathbb{R}\)** (Vol. 11 sketched bisection proof; here **cited as Vol. 11 Ch. 7 sketched theorem**, proof status inherited and flagged).

## 9.2 Heine–Borel and sequential compactness

**Heine–Borel for \(\mathbb{R}^n\) (stated; \(\mathbb{R}\) case sketched Vol. 11):** \(K\subseteq\mathbb{R}^n\) compact \(\iff\) closed and bounded. **Sequential compactness in metric spaces (stated):** compact \(\iff\) every sequence has convergent subsequence with limit in space (proof uses metric first-countability; **stated without proof** here though \(\mathbb{R}\) case is Bolzano–Weierstrass **sketched Vol. 11**).

Finite products of compacts compact (**proved** for metric/\(\mathbb{R}^n\) via Heine–Borel + sequences; general finite product proof via tube lemma **sketched in exercises**, flagged).

### Boundary cases and a second worked example

**Second worked example (finite subcover extraction, [0,1]).** Cover \([0,1]\) by \(U_n=(0,1+1/n)\) for \(n\ge1\) plus \((-1,1/2)\). Any finite subfamily: let \(N\) be largest index chosen; \(U_N\) alone covers \((0,1]\) (since \(1+1/N>1\)) — actually one set suffices here. Sharper example: cover by intervals \((k/2-0.6,k/2+0.6)\) stepping along \([0,3]\): finite subcover needs \(\approx4\) intervals, and compactness (Heine–Borel **sketched** Vol. 11) guarantees some finite choice works however fine the cover. The theorem's content is uniformity over all covers.

**Boundary cases.** (i) Finite spaces compact (Ex. 9.01). (ii) Open subset of compact need not be compact (\((0,1)\subset[0,1]\), Ex. 9.08). (iii) Compact \(\Rightarrow\) closed needs Hausdorff (Sierpiński finite compact non-closed singleton, Ex. 11.11). (iv) Product \([0,1]\times[0,1]\) compact by Heine–Borel \(\mathbb{R}^2\) (**stated**, Ex. 9.16).

### Guided practice

- **9.G1:** Prove continuous image of compact compact (full argument).
- **9.G2:** Show infinite discrete space not compact (cover by singletons).

## Chapter summary

Compactness = finite subcovers for all covers. Preserved by continuous images and homeomorphisms (proved). In \(\mathbb{R}^n\): closed+bounded (Heine–Borel **stated**, \(\mathbb{R}\) sketched earlier). Sequential compactness coincides in metric spaces (**stated**).

## Independent exercises

### A. Fluency

- **9.01:** Finite topological space compact? (Cover pick one per point... finite subcover = whole finite family of chosen opens, one per point.)
- **9.02:** \(S^1\) compact: continuous image of \([0,1]\) compact (9.G1).
- **9.03:** \([0,2]\) compact cite Heine–Borel \(\mathbb{R}\) (sketch status).
- **9.04:** \((0,1]\) compact? Cover argument / closedness in \(\mathbb{R}\).
- **9.05:** Closed subset of \([0,1]\) compact? (Closed in \(\mathbb{R}\)+bounded \(\Rightarrow\) HB; also closed-subset-of-compact general fact.)
- **9.06:** \(\mathbb{R}\) not compact: cover \((-n,n)\) has no finite subcover overshooting all...

### B. Understanding

- **9.07:** Prove continuous image compact (reproduce 9.G1).
- **9.08:** Open subset of compact need not be compact: \((0,1)\subseteq[0,1]\).
- **9.09:** Compact \(\Rightarrow\) bounded in \(\mathbb{R}^n\) (cover by balls \(B(0,n)\)): finite subcover gives bound. Converse needs closed.

### C. Error analysis

- **9.10:** Student: "one finite subcover for one cover \(\Rightarrow\) compact." Correct: must work for *every* cover.
- **9.11:** Student: "bounded \(\Rightarrow\) compact in \(\mathbb{R}\)." Refute \((0,1)\).

### D. Applications

- **9.12:** \([0,1]\not\cong(0,1)\): compactness invariant (Ch. 4 preview discharged: \([0,1]\) compact HB, \((0,1)\) not).
- **9.13:** \(f:[0,1]\to\mathbb{R}\) continuous bounded (compact image compact in \(\mathbb{R}\) hence bounded+closed... image compact \(\Rightarrow\) EVT attainment restated topologically).
- **9.14:** Finite union of compacts compact (cover restricts).

### E. Transfer and review

- **9.15:** Closed subset of compact is compact (**proved** sketch §9.1: add complement open to cover, drop it).
- **9.16:** \([0,1]\times[0,1]\) compact in \(\mathbb{R}^2\) via HB \(\mathbb{R}^2\) (**stated** HB; product finite case).
- **9.17:** Sequential compactness in metric spaces (**stated** equivalence §9.2): apply to \([0,1]^2\) sequences (coordinate BW subsequences diagonal — argument for this case given).
- **9.18:** Compact Hausdorff \(\Rightarrow\) every continuous real function attains max (EVT topological form: image compact in \(\mathbb{R}\) closed bounded, sup attained since compact contains... attainment: sup in image because image closed (compact in Hausdorff \(\mathbb{R}\)) — **proved with Ch. 11 closed fact flagged**).

### F. Optional challenge

- **9.19:** Tube lemma (**stated sketch**): compact slice product neighbourhoods — used for finite products of compacts in general spaces; state precisely, proof omitted (flagged). Finite products in metric/\(\mathbb{R}^n\) avoided needing it via HB.
- **9.20:** One-point compactification flavour (**stated**): \(\mathbb{R}\cup\{\infty\}\) reparametrised \(\cong S^1\) (**stated homeomorphism** via stereographic/angle — construction named, proof **stated**). Compactification makes non-compact spaces compact by adding point at infinity.

<!-- SOLUTIONS -->

**9.R1** §9.1.

**9.R2** Finite: yes. Infinite discrete: no (singleton cover).

**9.R3** §9.1 theorem.

**9.G1** Given cover \(\mathcal V\) of \(f(X)\), \(\{f^{-1}(V)\}\) covers \(X\); finite subcover \(f^{-1}(V_{i_1}),\dots\); corresponding \(V_{i_k}\) cover \(f(X)\).

**9.G2** Singletons open discrete; finite subfamily covers only finitely many points of infinite set.

**9.01** Yes: for each point choose one cover set containing it; finitely many points \(\Rightarrow\) finite subcover.

**9.02** \([0,1]\) compact (HB \(\mathbb{R}\), sketched status) + continuous wrap (**stated** map) \(\Rightarrow\) \(S^1\) compact.

**9.03** Closed+bounded in \(\mathbb{R}\) \(\Rightarrow\) compact by HB (Vol. 11 sketch).

**9.04** No: not closed in \(\mathbb{R}\) (\(0\) limit point missing); cover as \((0,1)\) argument adapted.

**9.05** Yes both routes (HB directly; closed subset of compact generally).

**9.06** Cover \(\{(-n,n)\}\): any finite subfamily bounded by max \(n\), misses large points.

**9.07** 9.G1.

**9.08** \((0,1)\) open subset of compact \([0,1]\), not compact (Ex. 9.04 pattern).

**9.09** Finite subcover from balls \(B(0,n)\) all \(n\): largest radius bounds set. Converse fails \((0,1)\) open bounded.

**9.10** Quantifier: \(\forall\) covers \(\exists\) finite subcover. One cover insufficient.

**9.11** \((0,1)\) bounded not compact; closed also needed.

**9.12** Homeomorphism preserves compactness both ways (continuous images): would imply \((0,1)\) compact, contradiction.

**9.13** Image of compact \([0,1]\) under continuous \(f\) compact in \(\mathbb{R}\); compact subsets of \(\mathbb{R}\) bounded (9.09) — hence \(f\) bounded. Attainment is EVT Vol. 11.

**9.14** Restrict cover to each piece, finite subcovers union finite.

**9.15** §9.1 sketch reproduced: cover \(\mathcal U\) of closed \(K\subseteq X\) compact; \(\mathcal U\cup\{X\setminus K\}\) covers \(X\); finite subcover; discard \(X\setminus K\) if present (it covers no points of \(K\)).

**9.16** \([0,1]^2\) closed+bounded in \(\mathbb{R}^2\) \(\Rightarrow\) compact by HB \(\mathbb{R}^2\) (**stated**).

**9.17** Coordinate subsequences: BW in each coordinate + diagonal extraction (two-step subsequence) converges in square; limit in square since closed. This proves sequential compactness for this case; general metric equivalence **stated** §9.2.

**9.18** Image \(f(K)\) compact in \(\mathbb{R}\) (Hausdorff) \(\Rightarrow\) closed (Ch. 11 theorem, flagged) \(+\) bounded \(\Rightarrow\) sup of image belongs to image (closed set containing... sup is limit of image points, closed \(\Rightarrow\) in image — sequential argument in \(\mathbb{R}\)). Attainment **proved modulo flagged Ch. 11 fact**.

**9.19** Tube lemma (**stated sketch**): if \(N\) open in \(X\times Y\), \(X\) compact, \(X\times\{y_0\}\subseteq N\), then \(\exists\) neighbourhood \(V\) of \(y_0\) with \(X\times V\subseteq N\). Proof omitted (flagged); finite-product compactness general case uses it.

**9.20** One-point compactification (**stated**): \(\mathbb{R}\cup\{\infty\}\) with neighbourhoods of \(\infty\) = complements of compact sets is compact Hausdorff \(\cong S^1\) via explicit angle map (**stated homeomorphism**, construction 1-point flavour named).
