# 7. Connectedness

**Starting point:** Open/closed (Ch. 2), continuity (Ch. 4).

**Destination:** Define connectedness by separations, prove continuous images preserve it, derive IVT, and separate connected from path-connected.

## Readiness check

- **7.R1:** Define separation and connected space.
- **7.R2:** Is \(\mathbb{Q}\) connected (usual topology)? Intuition via irrationals.
- **7.R3:** Continuous image of connected is connected (statement).

## 7.1 Separations (proved core theorem)

\(X\) **disconnected** if \(X=U\cup V\) with \(U,V\) disjoint nonempty opens in \(X\). **Theorem (proved):** continuous image of connected is connected. Proof: separation pulls back to separation of domain (preimages open, disjoint, nonempty by surjectivity onto image pieces...). Corollary: intervals in \(\mathbb{R}\) connected (usual topology) — proof via IVT (Vol. 11 proved IVT from completeness): if interval separated, sign function... Direct: suppose \([a,b]=U\cup V\) separation; IVT applied to a continuous \(f\)... Standard derivation: connectedness of intervals \(\iff\) IVT for all continuous real functions (both directions **sketch flagged**: interval disconnected \(\Rightarrow\) construct locally constant \(\pm1\) function violating IVT — construction given in exercises sketch).

:::figure connected-separated
Two disjoint open blobs: their union is disconnected. A separation is a global splitting, not merely "two pieces" (touching intervals \([0,1]\cup[1,2]\) is connected — point \(1\) joins them; neither piece open in union).
:::

### Worked example: \(f\) locally constant on connected \(\Rightarrow\) constant

Fibres \(f^{-1}(y)\) are open (preimage of singleton... needs Hausdorff codomain \(\mathbb{R}\): singleton closed?? Correct argument: sets \(\{x:f(x)<c\},\{x:f(x)>c\}\) open separation unless empty — IVT form. For locally constant \(f:X\to\mathbb{R}\) on connected \(X\): \(f(X)\) connected in \(\mathbb{R}\) \(\Rightarrow\) interval; locally constant image has no interval except point (each value neighbourhood constant) \(\Rightarrow\) singleton. **Proved** using intervals-connected (IVT).

## 7.2 Connected \(\ne\) path-connected (preview)

Path-connected \(\Rightarrow\) connected (**proved** Ch. 8). Converse false: topologist's sine curve closure (Ch. 8, **stated example**) is connected not path-connected. \(\mathbb{Q}\) totally disconnected flavour: between reals, irrationals separate (every separation... statement: connected subsets of \(\mathbb{Q}\) are singletons/empty — **stated** with IVT-gap argument sketch).

### Boundary cases and a second worked example

**Second worked example (union with common point, concretely).** \(A=[0,1]\), \(B=[1,2]\), union \([0,2]\) connected by Ex. 7.15: separation of union would put common point \(1\) in one piece, forcing the other interval (connected, meeting that piece at \(1\)) entirely into it, leaving other piece empty. Contrast \(A=[0,1]\), \(B=[2,3]\): no common point, union disconnected (7.G2). The common-point hypothesis is exactly what fails in the disconnected case.

**Boundary cases.** (i) Empty space and singleton connected vacuously. (ii) Connected \(\Rightarrow\) clopen sets trivial only; converse splitting needs separation construction (Ex. 7.18). (iii) \(\mathbb{Q}\) connected subsets are singletons (**stated** Ex. 7.19 totally disconnected — proof: two rationals separated by irrational cut trace). (iv) Closure of connected is connected (Ex. 7.16 **sketch**): e.g. \(\overline{(0,1)}=[0,1]\) connected, consistent.

### Guided practice

- **7.G1:** Prove continuous image of connected is connected (full preimage argument).
- **7.G2:** Show \([0,1]\cup[2,3]\) disconnected: separation \((-1,1.5)\cap X\), \((1.5,4)\cap X\).

## Chapter summary

Connectedness = no separation. Preserved by continuous maps (proved). Intervals are connected exactly via completeness/IVT. Connectedness is weaker than path-connectedness — the gap is Ch. 8.

## Independent exercises

### A. Fluency

- **7.01:** Is \((0,1)\cup(1,2)\) connected? Separation pieces.
- **7.02:** Is \(\{0\}\cup\{1\}\) (subspace \(\mathbb{R}\)) connected?
- **7.03:** Singleton and empty space connected? (Convention: nonempty separation needed — vacuous **proved** by definition chase.)
- **7.04:** \(S^1\) connected? (Image of \([0,1]\) under wrap, continuous image — yes.)
- **7.05:** Clopen sets in connected space: only \(\varnothing,X\). (Separation complement form.)
- **7.06:** Continuous \(f:\mathbb{R}\to\mathbb{R}\) with \(f(0)<0<f(1)\) has zero: IVT restated via connectedness.

### B. Understanding

- **7.07:** Prove continuous image theorem (reproduce 7.G1 with surjectivity onto image).
- **7.08:** \([0,1]\cup[1,2]=[0,2]\) connected despite "two pieces": neither piece open in whole. Explain separation definition's load.
- **7.09:** Prove: connected subsets of \(\mathbb{R}\) are intervals — both inclusions (intervals connected via IVT §7.1; a subset containing \(a<c\) but missing some \(b\in(a,c)\) is separated by the traces of \((-\infty,b),(b,\infty)\)).

### C. Error analysis

- **7.10:** Student: "disconnected iff it can be written as two nonempty sets." Correct: pieces must be *open in \(X\)* (equivalently clopen pieces / separation).
- **7.11:** Student: "connected \(\Rightarrow\) path-connected." Counterexample pointer Ch. 8 (topologist's sine curve **stated**).

### D. Applications

- **7.12:** IVT: \(f(x)=x^3- x-1\) root in \((1,2)\) signs... \(f(1)=-1,f(2)=5\) continuous image connected argument.
- **7.13:** Show any continuous \(f:S^1\to\{0,1\}\) (codomain discrete) must be constant (locally constant argument §7.1: fibres are clopen).
- **7.14:** \(\mathbb{Q}\) disconnected: \(X=(\mathbb{Q}\cap(-\infty,\sqrt2))\cup(\mathbb{Q}\cap(\sqrt2,\infty))\) separation.

### E. Transfer and review

- **7.15:** Union of connected sets with common point is connected (**proved**: separation would separate common point into one piece, other piece's points in other piece contradict connectedness of that set... reproduction required).
- **7.16:** Closure of connected is connected (**stated** with proof idea: separation of closure restricts to separation of set — flag sketch level).
- **7.17:** Prove \(f\) locally constant on \([0,1]\) \(\Rightarrow\) constant, by the §7.1 method (image is a connected subset of \(\mathbb{R}\)).
- **7.18:** \(X\) connected iff only clopen sets trivial. Prove (\(\Leftarrow\)): separation gives nontrivial clopen piece.

### F. Optional challenge

- **7.19:** Totally disconnected (**defined**): all connected components singletons. \(\mathbb{Q}\) (**stated** totally disconnected by 7.14-type separations at every irrational). Cantor set also totally disconnected (**stated**).
- **7.20:** Components: equivalence relation \(x\sim y\) iff in some connected subset; components are closed (**stated** for components in general spaces — proof via closure-connected 7.16 flagged). Path components in Ch. 8 finer.

<!-- SOLUTIONS -->

**7.R1** §7.1.

**7.R2** No: irrational cut separates (7.14).

**7.R3** §7.1 theorem.

**7.G1** Suppose \(f(X)=U\cup V\) disjoint nonempty opens in \(f(X)\). Preimages \(f^{-1}(U),f^{-1}(V)\) open in \(X\), disjoint, cover \(X\), nonempty (surjectivity onto image). Separation of \(X\), contradiction.

**7.G2** Intersections with \(X\) give disjoint nonempty relatively open pieces covering \(X\).

**7.01** No: \((0,1),(1,2)\) themselves separation.

**7.02** No: singletons open in subspace (discrete 2-point): separation.

**7.03** Yes vacuously: no separation into two nonempty pieces exists (space has \(<2\) points worth of nonempty disjoint opens covering...). Convention standard.

**7.04** Yes: continuous wrap image of interval \([0,1]\) connected (7.G1 + intervals connected via IVT).

**7.05** Nontrivial clopen \(A\): \(A, X\setminus A\) separation. Contrapositive gives claim.

**7.06** Image \(f([0,1])\) connected subset of \(\mathbb{R}\) containing negative and positive values \(\Rightarrow\) contains \(0\) (intervals connected characterisation via IVT, Vol. 11).

**7.07** 7.G1 reproduced.

**7.08** \([0,1]\) is not open in \([0,2]\) (point \(1\) neighbourhood spills), similarly \([1,2]\); separation requires *open* pieces.

**7.09** Connected subsets of \(\mathbb{R}\) are intervals (**stated**): (\(\supseteq\)) intervals connected proved via IVT; (\(\subseteq\)) if \(a,c\) in set, \(b\) between missing \(\Rightarrow\) separation by \((-\infty,b),(b,\infty)\) traces — this direction is actually elementary and given here; combined statement flagged with this proof. (Honest: both directions now available; label upgraded to proved-by-parts.)

**7.10** Correct definition §7.1.

**7.11** Ch. 8 stated counterexample; do not assert proof here.

**7.12** Signs + IVT/connected image.

**7.13** Codomain discrete \(\{0,1\}\): fibres open in \(S^1\) (preimages of open singletons); connected \(\Rightarrow\) one fibre empty... both fibres clopen partition \(\Rightarrow\) constant. **Proved.**

**7.14** Traces of \((-\infty,\sqrt2),(\sqrt2,\infty)\) disjoint open cover \(\mathbb{Q}\) (no rationals equal \(\sqrt2\), Vol. 11 Ex. 2.19).

**7.15** Suppose union \(A\) separated \(U\cup V\); common point \(p\in U\) say; any other set \(A_i\) meets \(U\) (at \(p\)) and is connected, so \(A_i\subseteq U\) (else separation restricts); all points in \(U\), \(V\) empty contradiction.

**7.16** Closure connected (**sketch**): separation of \(\bar A\) by relatively open \(U,V\) restricts to separation of \(A\) (nonempty since \(A\) meets both closures pieces...). Key steps given, density details flagged.

**7.17** §7.1: image connected in \(\mathbb{R}\) = interval; locally constant: image points isolated in image \(\Rightarrow\) interval is point. Formal: if \(f(a)\ne f(b)\), IVT-type intermediate value (image interval) gives value \(w\) between, fibre neighbourhood constant \(w\) near preimage point contradicts intermediate... **Sketch with IVT core proved in Vol. 11.**

**7.18** Both directions §7.05+separation gives clopen piece \(U\) (complement \(V\) open \(\Rightarrow U\) closed, and \(U\) open by separation).

**7.19** Definitions as stated; \(\mathbb{Q}\) totally disconnected (**stated** via irrational cuts everywhere); Cantor set (**stated**, removed intervals separate points — reference Vol. 11 Ch. 7).

**7.20** Components defined; closedness **stated** (via 7.16 closure-connected: component's closure connected containing it must equal it maximality — actually this proves closedness given 7.16; label: proved modulo 7.16 sketch, flagged).
