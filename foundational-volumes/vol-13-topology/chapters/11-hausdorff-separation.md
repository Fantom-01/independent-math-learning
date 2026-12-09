# 11. Hausdorff and Separation Axioms

**Starting point:** Compactness (Ch. 9), subspace/product (Ch. 5).

**Destination:** Define \(T_0,T_1,T_2\) (Hausdorff), prove compact subsets of Hausdorff spaces are closed, uniqueness of limits, and recognise standard non-Hausdorff warnings.

## Readiness check

- **11.R1:** Hausdorff (\(T_2\)) definition.
- **11.R2:** Metric spaces Hausdorff? (Balls of radius \(d(x,y)/3\).)
- **11.R3:** \(T_1\) vs \(T_2\) in one line each.

## 11.1 Separation axioms

\(T_0\): distinct points have a neighbourhood of one not containing other. \(T_1\): each point has neighbourhood excluding any given other point (equivalently singletons closed — **proved** below). \(T_2\)/Hausdorff: distinct points have *disjoint* neighbourhoods. \(T_2\Rightarrow T_1\Rightarrow T_0\) (proved by definitions). Metric \(\Rightarrow T_2\) (disjoint small balls). Regular/normal (**defined only**): further separation of points/closed sets by neighbourhoods — named, theory beyond scope except definition.

:::figure hausdorff-separation
Distinct points \(x,y\) with disjoint neighbourhoods \(U,V\): Hausdorff separates points simultaneously. Computed circles radius \(55\) centred \(200\) apart (disjoint since \(200>110\)).
:::

### Worked example: \(T_1\iff\) singletons closed

(\(\Rightarrow\)) For each \(y\ne x\) choose open \(U_y\ni x,\ y\notin U_y\); \(\bigcap_y U_y\)... complement of \(\{x\}\) is union of neighbourhoods of \(y\ne x\) excluding \(x\): open. (\(\Leftarrow\)) \(X\setminus\{y\}\) open neighbourhood of \(x\) excludes \(y\). **Proved.**

## 11.2 Consequences (proved)

- **Uniqueness of sequential limits** in Hausdorff spaces (disjoint neighbourhoods eventually-force both... proof: sequence converging to \(x\) and \(y\) has tail in both disjoint neighbourhoods, empty intersection contradiction — tail points exist).
- **Compact subsets of Hausdorff are closed (proved):** \(K\) compact, \(p\notin K\); for each \(k\in K\) disjoint \(U_k\ni p,V_k\ni k\); finitely many \(V_{k_i}\) cover \(K\); \(U=\bigcap U_{k_i}\) is neighbourhood of \(p\) missing \(K\); complement of \(K\) open.
- **Continuous maps to Hausdorff:** equalizer \(\{x:f(x)=g(x)\}\) closed (diagonal closed, Ch. 5 Ex. 5.05) — union of above.

:::figure line-with-two-origins
Line with two origins (schematic fork): points \(a,b\) over same location cannot be separated — every neighbourhoods of \(a,b\) share punctured-line points. Not Hausdorff; limits not unique. Drawing schematic; separation failure is the exact claim.
:::

### Boundary cases and a second worked example

**Second worked example (compact \(\Rightarrow\) closed, mechanism).** \(K=[0,1]\subseteq\mathbb{R}\), \(p=2\notin K\). For each \(k\in K\), disjoint intervals \(U_k\ni2\), \(V_k\ni k\) (e.g. \(U_k=(1.5,2.5)\) works for all \(k\) simultaneously here — metric shortcut). In general topology no uniform \(U_k\) exists; compactness extracts finitely many \(V_{k_i}\) covering \(K\), and \(U=\bigcap_{i\le n}U_{k_i}\) is the neighbourhood of \(p\) missing \(K\) (§11.2 **proved**). The finite intersection is open (T3) — compactness is used exactly once, to make it finite.

**Boundary cases.** (i) Cofinite: \(T_1\) not \(T_2\) (11.G1). (ii) Sierpiński: \(T_0\) not \(T_1\) (Ex. 11.03). (iii) Indiscrete \(>1\) point: not \(T_0\). (iv) Sequences converge to every point in cofinite topology if injective (Ex. 11.13 **proved**) — Hausdorff uniqueness is sharp.

### Guided practice

- **11.G1:** Cofinite topology infinite \(X\) is \(T_1\) not Hausdorff: singletons closed; any two nonempty opens intersect (complements finite, union... intersection complement finite union... nonempty if \(X\) infinite). Prove.
- **11.G2:** Indiscrete \(|X|>1\) is not \(T_0\).

## Chapter summary

\(T_2\Rightarrow T_1\Rightarrow T_0\). Hausdorff gives uniqueness of limits and compact\(\Rightarrow\)closed. Cofinite is \(T_1\) non-Hausdorff; line with two origins is the standard \(T_1\)-non-\(T_2\) doubling warning (**stated construction**, failure proved from neighbourhood description).

## Independent exercises

### A. Fluency

- **11.01:** Discrete space \(T_2\)? (Singletons disjoint neighbourhoods.)
- **11.02:** Particular point topology (Ch. 2 Ex. 2.13) \(T_0\)? (Points \(\ne p\): neighbourhoods all contain \(p\)... \(x\ne p\): open \(\{p,x\}\) contains \(x\) not... check separation one-way. State result with argument.)
- **11.03:** Sierpiński \(T_0\) not \(T_1\): \(\{1\}\) open, \(\{0\}\) not closed... verify singletons: \(\{0\}\) closed (complement \(\{1\}\) open), \(\{1\}\) not closed (complement \(\{0\}\) not open). Hence not \(T_1\).
- **11.04:** Metric space \(T_2\): balls radius \(d(x,y)/3\) disjoint (triangle).
- **11.05:** Subspace of Hausdorff is Hausdorff (trace disjoint neighbourhoods).
- **11.06:** Product of Hausdorff is Hausdorff (boxes).

### B. Understanding

- **11.07:** Prove compact \(K\) in Hausdorff \(X\) is closed (§11.2 reproduce).
- **11.08:** Prove limits unique in Hausdorff (sequences).
- **11.09:** Why cofinite infinite is \(T_1\) not \(T_2\) (11.G1 reproduce).

### C. Error analysis

- **11.10:** Student: "\(T_1\Rightarrow T_2\)." Refute cofinite.
- **11.11:** Student claims: "compact \(\Rightarrow\) closed always." Refute with a compact non-closed subset of a non-Hausdorff space (consider Sierpiński space, §2.1).

### D. Applications

- **11.12:** Equalizer closed: \(f,g:X\to\mathbb{R}\) continuous \(\Rightarrow\{f=g\}\) closed (Hausdorff diagonal argument or \(\varepsilon\) sign sets — give topological proof via \(h=f-g\) closed zero preimage).
- **11.13:** Convergent sequence in Hausdorff has at most one limit — apply (11.08) to metric vs cofinite (in cofinite infinite, sequence of distinct points converges to *every* point — **verify**: neighbourhoods cofinite contain all but finitely many terms... sequence injective \(\to\) every \(x\)? Given cofinite neighbourhood \(U\) of \(x\), terms outside \(U\) finite many indices... injective sequence hits complement finitely... tail in \(U\) after max index: converges to all points. Remarkable warning — prove.)
- **11.14:** \([0,1]\) in \(\mathbb{R}\) closed compact both; compactness+ Hausdorff consistency.

### E. Transfer and review

- **11.15:** \(T_2\Rightarrow T_1\Rightarrow T_0\) chain proved (definitions).
- **11.16:** Homeomorphisms preserve \(T_0/T_1/T_2\) (neighbourhoods transport).
- **11.17:** Continuous bijection from compact to Hausdorff is homeomorphism (**proved**: closed subsets compact \(\Rightarrow\) images closed \(\Rightarrow\) inverse continuous via closed preimages... reproduce: \(f\) closed map since closed \(C\subseteq\) compact domain compact image \(\Rightarrow\) closed in Hausdorff codomain; closed map + bijection \(\Rightarrow\) inverse continuous.)
- **11.18:** Regular (**defined**): point and closed set disjoint have disjoint neighbourhoods. Metric spaces regular (**stated** consequence of balls — proof sketch via distances to closed set, flagged).

### F. Optional challenge

- **11.19:** Normal (**defined**): disjoint closed sets separated. Metric spaces normal (**stated** Urysohn flavour — distance functions \(d(x,A)/(d(x,A)+d(x,B))\) continuous separate; formula proves metric normal here: **proved for metric** by formula check, exercises in Vol. 14 flavour... present formula argument as proved metric case).
- **11.20:** \(T_2\) not preserved by quotients (line with two origins **stated construction** Ch. 6): quotient of Hausdorff \(\mathbb{R}\)-doubling... state construction: take \(\mathbb{R}\sqcup\mathbb{R}\) identify \(x\sim x\) for \(x\ne0\), two zeros remain: neighbourhoods of either zero contain punctured interval pieces from both copies — cannot separate. **Stated construction with separation argument sketched.**

<!-- SOLUTIONS -->

**11.R1** Disjoint neighbourhoods.

**11.R2** Yes: balls radius \(d/3\).

**11.R3** \(T_1\): each point has neighbourhood missing given other; \(T_2\): simultaneous disjoint neighbourhoods.

**11.G1** Singletons closed in cofinite (\(T_1\) by §11.1 criterion). Two nonempty opens \(U,V\): complements finite \(\Rightarrow X\setminus(U\cap V)\) finite; if intersection empty then \(X\) finite union of two finites, contradiction infinite. Not Hausdorff.

**11.G2** Distinct points: only neighbourhood \(X\) contains both; no neighbourhood of one excludes other.

**11.01** Yes: \(\{x\},\{y\}\) disjoint opens.

**11.02** Particular point topology (\(p\) distinguished; nonempty opens are exactly sets containing \(p\)). \(T_0\): for distinct \(x,y\ne p\), the open \(\{p,x\}\) contains \(x\) but not \(y\); for the pair \((p,x)\), the open \(\{p\}\) contains \(p\) but not \(x\). Hence \(T_0\). Not \(T_1\): \(\{p\}\) is not closed, since its complement \(X\setminus\{p\}\) is nonempty and does not contain \(p\), so is not open. (For \(x\ne p\), \(\{x\}\) *is* closed: its complement contains \(p\), hence is open.) Result: \(T_0\) but not \(T_1\).

**11.03** As stated: \(\{0\}\) closed because complement \(\{1\}\) open; \(\{1\}\) complement \(\{0\}\) not open: not all singletons closed, not \(T_1\) by criterion. \(T_0\): open \(\{1\}\) contains \(1\) not \(0\). Sierpiński \(T_0\setminus T_1\).

**11.04** \(B(x,d/3),B(y,d/3)\) disjoint: common point \(z\) gives \(d(x,y)\le d(x,z)+d(z,y)<2d/3\), contradiction.

**11.05** Intersect disjoint ambient neighbourhoods with subspace.

**11.06** Boxes \(U_1\times V_1, U_2\times V_2\) shrink factors separately via Hausdorff in each coordinate: choose \(U_i\) disjoint around differing first coordinates or second... if points differ in a coordinate separate there, other factor \(X\). Disjoint boxes.

**11.07** §11.2.

**11.08** Tail in disjoint neighbourhoods of distinct limits impossible (tail nonempty).

**11.09** 11.G1.

**11.10** Cofinite refutation.

**11.11** Sierpiński \(\{1\}\): finite hence compact; not closed. Compact\(\Rightarrow\)closed needs Hausdorff.

**11.12** \(h=f-g\) continuous into \(\mathbb{R}\); \(\{0\}\) closed; preimage closed (Ch. 4 criterion).

**11.13** Cofinite convergence to all points: injective sequence \((x_n)\): neighbourhood \(U\) cofinite complement \(F\) finite; indices with \(x_n\in F\) finite (injectivity: each value once, finitely many values); beyond max such index all terms in \(U\). Hence converges to every \(x\). Non-uniqueness without Hausdorff exhibited.

**11.14** Direct HB/T2 facts consistent.

**11.15** \(T_2\): disjoint \(U\ni x,V\ni y\): \(U\) neighbourhood of \(x\) missing \(y\): \(T_1\). \(T_1\Rightarrow T_0\): neighbourhood of \(x\) missing \(y\) separates pair one-way.

**11.16** Transport neighbourhoods via homeomorphism both ways.

**11.17** Closed \(C\subseteq X\) compact domain \(\Rightarrow C\) compact (9.15) \(\Rightarrow f(C)\) compact in Hausdorff \(Y\) \(\Rightarrow\) closed (§11.2). Bijective closed map: \((f^{-1})^{-1}(C)=f(C)\) closed for all closed \(C\) \(\Rightarrow f^{-1}\) continuous (closed-preimage criterion Ch. 4). **Proved here.**

**11.18** Regular defined; metric regular **sketch**: \(p\notin F\) closed: \(r=d(p,F)>0\) (positive since complement open ball... infimum of distances \(>0\) because ball around \(p\) lies in open complement) — disjoint balls separate. Flagged infimum detail.

**11.19** Normal defined; metric normal **proved** by Urysohn distance formula: \(u(x)=d(x,A)/(d(x,A)+d(x,B))\) continuous (distances to sets continuous **stated standard** — \(|d(x,A)-d(y,A)|\le d(x,y)\) Lipschitz, proof one line), \(u=0\) on \(A\), \(1\) on \(B\); preimages of disjoint intervals separate. Denominator \(>0\) by disjoint closed. **Metric case proved modulo stated Lipschitz-of-distance fact.**

**11.20** Line with two origins (**stated construction**, §11.2 figure): neighbourhood of either origin contains \((-\delta,0)\cup(0,\delta)\)-identified punctured pieces from both copies, intersects every neighbourhood of other origin. Separation argument from construction description — flagged **stated example**.
