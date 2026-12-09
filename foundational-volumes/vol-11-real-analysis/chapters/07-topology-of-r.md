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

<!-- SOLUTIONS -->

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
