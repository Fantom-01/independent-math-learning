# 12. Function Spaces Briefly

**Starting point:** Products (Ch. 5), uniform convergence (Vol. 11 Ch. 15).

**Destination:** Put metrics/topologies on sets of functions, connect uniform convergence to topology, and state Arzelà–Ascoli honestly.

## Readiness check

- **12.R1:** Sup metric on bounded functions: formula.
- **12.R2:** Convergence in sup metric = uniform convergence? (Vol. 11.)
- **12.R3:** Pointwise topology basis flavour (finite point constraints).

## 12.1 Sup metric and uniform topology

\(C([0,1])\) bounded functions \(\mathbb{R}^{[0,1]}_{\text{bdd}}\) with \(d_\infty(f,g)=\sup_x|f(x)-g(x)|\) (finite by boundedness assumption): metric space; balls = uniform neighbourhoods. **Proved (Vol. 11 Ch. 15 sup criterion):** \(f_n\to f\) in \(d_\infty\) \(\iff\) uniformly. Continuous functions closed in sup metric within all bounded functions? Uniform limit of continuous is continuous (Vol. 11 proved) \(\Rightarrow C([0,1])\) closed subspace (**proved**).

:::figure curves-function-space
Functions \(\sin x\), \(\sin x+0.15\sin3x\), \(e^{-x}\) on \([0,3]\) as points of a function space: sup distance measures worst pointwise gap. Curves computed from formulas.
:::

## 12.2 Pointwise topology and compactness warnings

**Pointwise topology** on \(\mathbb{R}^X\): subbasis sets constraining finitely many coordinates (product topology, Ch. 5). Convergence = pointwise. \([0,1]^{[0,1]}\) with product topology compact (**stated** Tychonoff for this product, Ch. 9 Ex. 9.20 — flagged). Arzelà–Ascoli (**stated** Ch. 10): uniformly convergent subsequences need equicontinuity; \(x^n\) obstructs.

**Evaluation continuity:** in sup topology, \(\mathrm{ev}_x(f)=f(x)\) continuous (since \(|\mathrm{ev}_x(f)-\mathrm{ev}_x(g)|\le d_\infty\) — **proved**). In pointwise topology also continuous (subbasis). Joint continuity \(\mathrm{ev}(f,x)=f(x)\) on \(C\times X\) in sup topology (**stated** standard; proof via \(3\varepsilon\) — sketch in exercises).

### Boundary cases and a second worked example

**Second worked example (evaluation joint continuity, direct).** \((f,x)\mapsto f(x)\) on \(C([0,1])_{\sup}\times[0,1]\): \(|f(x)-f_0(x_0)|\le|f(x)-f_0(x)|+|f_0(x)-f_0(x_0)|\le d_\infty(f,f_0)+|f_0(x)-f_0(x_0)|\). Given \(\varepsilon\), take \(d_\infty<\varepsilon/2\) and \(|x-x_0|\) small for \(f_0\) within \(\varepsilon/2\) (continuity of the fixed \(f_0\)): total \(<\varepsilon\). **Proved** (Ex. 12.14 restated as worked example). Without sup topology (pointwise), joint continuity fails in general (**stated** flavour — pointwise topology controls finitely many points only).

**Boundary cases.** (i) \(d_\infty\) needs bounded functions (Ex. 12.11). (ii) \(C([0,1])\) sup-closed in bounded functions (uniform limits continuous). (iii) \(x^n\) obstructs compactness of \(C([0,1])\) (12.G2). (iv) Polynomials dense sup-norm (**stated** Weierstrass Ex. 12.06).

### Guided practice

- **12.G1:** \(d_\infty\) triangle inequality from sup properties (sup of sums \(\le\) sum sups).
- **12.G2:** Show \(f_n(x)=x^n\) has no uniformly convergent subsequence in \(C([0,1])\) (uniform limit continuous, pointwise limit discontinuous — Vol. 11 argument; subsequence pointwise limits coincide off \(x=1\)).

## Chapter summary

Function spaces inherit metric (sup/uniform) or product (pointwise) topologies. Uniform convergence is topological convergence in sup metric. Compactness of function families needs Arzelà–Ascoli equicontinuity (**stated**).

## Independent exercises

### A. Fluency

- **12.01:** \(d_\infty(\sin,\ \sin+0.15\sin3x)\) bound: \(\le0.15\).
- **12.02:** Bounded functions on \([0,1]\) complete in sup metric? (**Stated**: uniform limit of bounded functions bounded; Cauchy uniform \(\Rightarrow\) pointwise limit uniform (**sketch** Vol. 11).)
- **12.03:** Evaluation \(\mathrm{ev}_{1/2}\) continuous in sup metric.
- **12.04:** Pointwise convergence \(x^n\to1_{\{1\}}\) in product topology sense — discontinuous limit allowed.
- **12.05:** \(C([0,1])\) subspace of bounded functions: closed (§12.1).
- **12.06:** Polynomials dense in \(C([0,1])\) sup metric? Weierstrass (**stated without proof** Vol. 11 flag carried).

### B. Understanding

- **12.07:** Prove sup-metric convergence \(\iff\) uniform (Vol. 11 sup criterion restated).
- **12.08:** Why pointwise topology too weak for differentiation/integration continuity — examples \(x^n\) integrals... \(\int f_n\to\int f\) pointwise fails without domination (**stated** dominated convergence flavour beyond Riemann scope — flag Vol. 14/measure).
- **12.09:** Equicontinuity prevents \(x^n\) pathology near \(1\) in Arzelà–Ascoli (Ch. 10 stated).

### C. Error analysis

- **12.10:** Student: "pointwise bounded sequence has uniformly convergent subsequence." Refute \(x^n\).
- **12.11:** Student assumes \(d_\infty\) finite for unbounded functions. Correct: restrict to bounded or allow extended metric (\(\infty\) values) — theory choice flagged.

### D. Applications

- **12.12:** \(\sin(nx)/n\to0\) uniformly: \(d_\infty\le1/n\) (Vol. 11 Ex. 15.06 as function-space convergence).
- **12.13:** Tent spikes: pointwise \(0\), \(d_\infty=1\): no sup convergence (Vol. 11 Fig.).
- **12.14:** Joint evaluation sketch: \(|f(x)-g(x_0)|\le d_\infty(f,g)+|g(x)-g(x_0)|\): continuity of \(g\) controls second term (**sketch proved here** for sup topology \(\times\) interval).

### E. Transfer and review

- **12.15:** \(d_\infty\) is metric on bounded functions (12.G1 + definiteness: sup \(0\iff\) equal everywhere).
- **12.16:** Continuous maps into function space: \(t\mapsto f_t\) continuity in sup metric = uniform continuity in \((t,x)\) (**stated** equivalence flavour; one direction via joint evaluation).
- **12.17:** Compact-open topology (**named only**): topology on \(C(X,Y)\) for general \(X\) — definition beyond scope (**stated name**, sup metric is its metric-space avatar for compact \(X\) with metric \(Y\)... flag precision).
- **12.18:** \(C([0,1])\) not compact in sup metric (12.G2 sequence no convergent subsequence \(\Rightarrow\) not sequentially compact \(\Rightarrow\) not compact by stated metric equivalence Ch. 10).

### F. Optional challenge

- **12.19:** Arzelà–Ascoli restated (**stated**, Ch. 10): equicontinuous + pointwise bounded \(\Rightarrow\) every sequence has uniformly convergent subsequence (**stated without proof**).
- **12.20:** Banach-space preview (**named**): complete normed spaces, \(C([0,1])\) sup norm complete (**stated** here in metric language 12.02) — functional analysis named, not developed.

<!-- SOLUTIONS -->

**12.R1** \(\sup_x|f(x)-g(x)|\).

**12.R2** Yes (Vol. 11 §15.1).

**12.R3** Finite coordinate constraints (product subbasis).

**12.G1** \(|f(x)-h(x)|\le|f-g|+|g-h|\le d(f,g)+d(g,h)\) pointwise; sup LHS \(\le\) RHS. Definiteness/symmetry routine.

**12.G2** Any subsequence \(x^{n_k}\) pointwise \(\to0\) (\(x<1\)), \(1\) at \(1\); uniform limit must equal pointwise limit (uniform \(\Rightarrow\) pointwise), discontinuous, contradicting continuity of uniform limit of continuous (Vol. 11 15.07). Hence no uniformly convergent subsequence.

**12.01** \(d_\infty\le0.15\sup|\sin3x|\le0.15\).

**12.02** **Stated/sketch**: sup-Cauchy \((f_n)\) pointwise Cauchy \(\to f(x)\); uniformity from Cauchy sup bounds (Vol. 11 uniform Cauchy pattern 15.17); \(f\) bounded by \(|f|\le|f_1|+d_\infty\). Completeness claimed with sketched argument flagged.

**12.03** \(|\mathrm{ev}(f)-\mathrm{ev}(g)|\le d_\infty(f,g)\): Lipschitz \(\Rightarrow\) continuous (metric Ch. 4 equivalence).

**12.04** In product/pointwise topology \(x^n\to\) indicator of \(\{1\}\) pointwise by definition of product convergence (finite coordinates eventually... pointwise each \(x\)).

**12.05** Uniform limits continuous (Vol. 11 proved): sup-limit of continuous sequence has continuous limit function pointwise equal to limit; closedness in metric spaces sequential (**stated** metric closed \(\iff\) sequential, Ch. 10 flavour).

**12.06** Weierstrass approximation (**stated without proof**): polynomials uniformly dense in \(C([0,1])\). Flagged carried statement.

**12.07** Vol. 11 §15.1 sup criterion.

**12.08** Pointwise-without-control integral failure: moving tents (Vol. 11 Ex. 15.10) have integrals \(=1\not\to0\) while tending pointwise to \(0\). Dominated convergence is measure theory (**named**, beyond Riemann scope).

**12.09** Equicontinuity at \(1\) would force uniform closeness near \(1\) uniformly in \(n\); \(x^n\) slopes/value-gaps near \(1\) violate for fixed \(\varepsilon\) (pairs \(x=1-1/n\)...). Qualitative statement; formal AA proof **stated**.

**12.10** \(x^n\) refutation (12.G2).

**12.11** Correction §12.1 bounded restriction (extended metrics exist — flagged choice).

**12.12** \(d_\infty(\sin(nx)/n,0)\le1/n\to0\).

**12.13** \(d_\infty=1\) all \(n\) (peak): no convergence to \(0\).

**12.14** Triangle split as stated; given \((f_0,x_0)\), choose sup-ball radius \(\varepsilon/2\) and \(|x-x_0|\) small for \(f_0\) within \(\varepsilon/2\) by continuity of \(f_0\). **Proved for sup topology.**

**12.15** 12.G1.

**12.16** **Stated flavour** equivalence; joint evaluation (12.14) gives one direction sketch-flagged.

**12.17** Compact-open (**named only**), precision flagged; not used.

**12.18** No convergent subsequence (12.G2) + metric sequential compactness equivalence (**stated** Ch. 10) \(\Rightarrow\) not compact.

**12.19** Arzelà–Ascoli (**stated without proof**, Ch. 10 Ex. 10.19 restated).

**12.20** Banach preview named; completeness in metric language stated 12.02.
