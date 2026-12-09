# 4. Continuity and Homeomorphism

**Starting point:** Bases (Ch. 3); \(\varepsilon\)-\(\delta\) continuity (Vol. 11).

**Destination:** Characterise continuity by preimages, prove composition/product rules topologically, and distinguish continuous bijections from homeomorphisms sharply.

## Readiness check

- **4.R1:** \(f:X\to Y\) continuous (topological def.) in one sentence.
- **4.R2:** Continuous image of open need not be open — example idea \((\sin\) on \(\mathbb{R})\)?
- **4.R3:** Homeomorphism definition.

## 4.1 Preimage characterisation (proved equivalence with metric definition)

\(f\) is **continuous** if \(f^{-1}(V)\) open for every open \(V\subseteq Y\). **Proved:** in metric spaces this equals \(\varepsilon\)-\(\delta\) (Vol. 11): preimage of ball \(B(f(x_0),\varepsilon)\) is neighbourhood \(\Rightarrow\delta\) exists; conversely \(\delta\) gives ball inside preimage. Equivalently, preimages of closeds are closed (complements), and \(f(\bar A)\subseteq\overline{f(A)}\) (**proved** via closed preimages).

**Basis criterion (proved):** suffices to check preimages of basis elements are open.

### Worked example: projections and inclusions

Projection \(\pi_1:\mathbb{R}^2\to\mathbb{R}\), \(\pi_1^{-1}(a,b)=(a,b)\times\mathbb{R}\) open \(\Rightarrow\) continuous. Inclusion \(i:Y\hookrightarrow X\) (subspace) continuous; inclusion \(\mathbb{R}_{\text{discrete}}\to\mathbb{R}_{\text{usual}}\) identity continuous? Preimage of usual open under identity is itself, usual-open hence discrete-open (all sets open): continuous. Reverse identity \(\mathbb{R}_{\text{usual}}\to\mathbb{R}_{\text{discrete}}\): preimage of \(\{0\}\) is \(\{0\}\) not usual-open: discontinuous. Direction of topology refinement matters.

## 4.2 Composition, products (proved)

Compositions continuous: \((g\circ f)^{-1}(V)=f^{-1}(g^{-1}(V))\). \(f:X\to Y\times Z\) continuous iff components continuous (preimage of box \(U\times V\) is intersection). \(f\times g\) continuous for product topologies.

:::figure function-space
Curves as points of function space (Ch. 12 preview): continuity of evaluation maps and sup-norm topology make "nearby functions" precise. Schematic curves \(\sin x\), \(\sin x+0.15\sin3x\), \(e^{-x}\) drawn from formulas.
:::

## 4.3 Homeomorphisms and warnings

**Homeomorphism:** \(f\) bijective, \(f\) and \(f^{-1}\) continuous. Invariants: openness, closedness, connectedness, compactness (Chs. 7, 9). **Continuous bijection need not be homeomorphism.** Clean examples: (i) identity from discrete to usual topology (§4.1): continuous bijection, inverse discontinuous; (ii) wrap map \(f:[0,2\pi)\to S^1\), \(f(t)=e^{it}\) (exponential **stated**, Vol. 14): bijective and continuous, inverse discontinuous at \((1,0)\) (angles approaching \(2\pi\) from below approach \(0\) in the domain). Bijection plus continuity of *both* directions is required.

**Invariance warnings (stated without proof):** \(\mathbb{R}^n\not\cong\mathbb{R}^m\) for \(n\ne m\) (invariance of domain flavour — **stated**); \([0,1]\not\cong(0,1)\) by compactness (proved Ch. 9 once compactness defined: compactness is topological invariant).

### Boundary cases and a second worked example

**Second worked example (basis criterion saves work).** \(f:\mathbb{R}\to\mathbb{R}\), \(f(x)=x^3\). Basis criterion (Ch. 4 §4.1): suffices \(f^{-1}(a,b)\) open for all intervals. \(f^{-1}(a,b)=(\sqrt[3]{a},\sqrt[3]{b})\) (cube root strictly increasing — **stated** real fact) which is open. Hence continuous. Inverse continuous by same argument with \(\sqrt[3]{\ }\) preimages \((a^3,b^3)\). Homeomorphism proved with two basis checks instead of \(\varepsilon\)-\(\delta\) estimates.

**Boundary cases.** (i) Continuous bijection \([0,1)\to S^1\) wrap fails inverse continuity at \((1,0)\) only — one point destroys homeomorphism. (ii) Identity discrete\(\to\)usual continuous, usual\(\to\)discrete discontinuous: refinement direction matters (finer domain topology helps continuity). (iii) Constant maps always continuous, never injective unless domain singleton. (iv) \(f(\bar A)\subseteq\overline{f(A)}\) can be strict: \(f(x)=1/(1+x^2)\), \(A=(0,\infty)\): \(f(\bar A)=f([0,\infty))=(0,1]\), while \(\overline{f(A)}=[0,1]\). The point \(0\) is a limit of values \(f(x)\) as \(x\to\infty\) in the closure but is not \(f(\) of any point of \(\bar A\) (since \(f>0\) everywhere). **Proved** by direct computation.

### Guided practice

- **4.G1:** Prove preimage-of-closed criterion from preimage-of-open (complements).
- **4.G2:** Show \(f(x)=x^3\) is a homeomorphism \(\mathbb{R}\to\mathbb{R}\) (continuous inverse \(\sqrt[3]{\ }\), both continuous by Vol. 11 standard limits **stated**).

## Chapter summary

Continuity = open preimages. Metric \(\varepsilon\)-\(\delta\) is the special case. Homeomorphism = isomorphism of topologies; one-sided continuity of a bijection is a classic trap (discrete/usual identity, wrapped interval).

## Independent exercises

### A. Fluency

- **4.01:** Identity \( \mathrm{id}:X_{\text{disc}}\to X_{\text{usual}}\) (\(X=\mathbb{R}\)): continuous? Reverse?
- **4.02:** Constant maps continuous in any topologies? Preimage check.
- **4.03:** \(f:\mathbb{R}\to\mathbb{R}\), \(f(x)=x^2\): continuous (polynomial, Vol. 11) — state topological verification sketch via basis intervals.
- **4.04:** Inclusion \(i:[0,1]\hookrightarrow\mathbb{R}\): continuous? Open map? (Image of open in \([0,1]\) need not be open in \(\mathbb{R}\): \((0,1]\)... \((a,b)\cap[0,1]=[0,b)\) not open in \(\mathbb{R}\).)
- **4.05:** \(f(\bar A)\subseteq\overline{f(A)}\) for continuous \(f\): restate.
- **4.06:** Projection \(\pi_2:\mathbb{R}^2\to\mathbb{R}\) continuous.

### B. Understanding

- **4.07:** Prove composition continuity topologically.
- **4.08:** Basis criterion proof (suffices basis preimages).
- **4.09:** Why continuous bijection \(\ne\) homeomorphism: two examples (§4.3) with inverse discontinuity exhibited.

### C. Error analysis

- **4.10:** Student claims: "continuous \(\Rightarrow\) image of open is open." Refute it (consider a constant map), and state the correct preservation statement (preimages of opens).
- **4.11:** Student proves \(f\) homeomorphism by bijectivity + continuity of \(f\) only. Missing: continuity of \(f^{-1}\).

### D. Applications

- **4.12:** \(f(x)=1/x\) on \(\mathbb{R}\setminus\{0\}\): homeomorphism onto itself (own inverse, continuous) — verify domains.
- **4.13:** \(\tan:(-\pi/2,\pi/2)\to\mathbb{R}\) homeomorphism (**stated** standard: continuous both ways with \(\arctan\)). Conclude \(\mathbb{R}\cong\) bounded interval topologically.
- **4.14:** Product continuity: \(F(t)=(t,t^2)\) into \(\mathbb{R}^2\) continuous iff components... state via §4.2.

### E. Transfer and review

- **4.15:** Prove metric equivalence \(\varepsilon\)-\(\delta\iff\) preimage-open (both directions sketch §4.1 reproduced).
- **4.16:** Prove: \(f\) continuous iff preimages of closed sets are closed (4.G1), and state the closure form: continuity implies \(f(\bar A)\subseteq\overline{f(A)}\) for all \(A\) (one direction proved; converse **stated**).
- **4.17:** \(f:[0,1]\to\mathbb{R}\) continuous \(\Rightarrow\) bounded (EVT preview from Vol. 11; topological proof Ch. 9).
- **4.18:** Sequential continuity in metric spaces equals continuity (**stated** for metrics; proof uses first-countability — flag).

### F. Optional challenge

- **4.19:** \([0,1]\not\cong[0,1)\): compactness invariant argument deferred to Ch. 9 — state the invariant claim now (**stated preview**): homeomorphisms preserve compactness (proved Ch. 9).
- **4.20:** Invariance of domain (**stated without proof**): injective continuous \(\mathbb{R}^n\to\mathbb{R}^n\) open map; corollary \(\mathbb{R}^n\not\cong\mathbb{R}^m\) (\(n\ne m\)). State precisely; do not use as proved tool elsewhere.

<!-- SOLUTIONS -->

**4.R1** Preimages of opens are open.

**4.R2** Constant map sends open interval to singleton, not open. (Also \(\sin\) image issues.) Correct focus: preimages.

**4.R3** Bijective with both directions continuous.

**4.G1** \(f^{-1}(X\setminus V)=X\setminus f^{-1}(V)\); closed \(F=V^c\): \(f^{-1}(F)=(f^{-1}V)^c\) closed iff \(f^{-1}V\) open.

**4.G2** \(x^3\) continuous (polynomial), bijective, inverse cube root continuous on \(\mathbb{R}\) (Vol. 11 standard: \(t\mapsto t^{1/3}\) continuous **stated**). Homeomorphism.

**4.01** Discrete\(\to\)usual identity: continuous (preimages usual-open \(\subseteq\) all sets). Reverse: preimage \(\{0\}\) not usual-open: discontinuous. Not homeomorphism.

**4.02** \(f^{-1}(V)\) is \(X\) if const value in \(V\), else \(\varnothing\): both open. Always continuous.

**4.03** Preimage of interval \((a,b)\) under \(x^2\) is union of intervals (solve inequalities) — open; basis criterion extends. Or cite Vol. 11 continuity + §4.1 equivalence. **Proved via equivalence** is the honest route here.

**4.04** Inclusion continuous (subspace preimages). Not open map: \([0,b)=[0,1]\cap[0,b)\) open in \([0,1]\) maps to \([0,b)\) not open in \(\mathbb{R}\).

**4.05** If \(x\in\bar A\), every neighbourhood meets \(A\); continuity (closed preimage form) gives \(f(x)\in\overline{f(A)}\). (Proof Ch. 9-style; statement reproduced.)

**4.06** \(\pi_2^{-1}(a,b)=\mathbb{R}\times(a,b)\) open.

**4.07** \((g\circ f)^{-1}(V)=f^{-1}(g^{-1}(V))\): open composed.

**4.08** Any open \(V=\bigcup B_i\) (basis); \(f^{-1}(V)=\bigcup f^{-1}(B_i)\) open if each piece open.

**4.09** Discrete/usual identity ( §4.1) and wrap \([0,2\pi)\to S^1\) (**stated** continuity of exponential wrap from Vol. 14 preview — inverse discontinuous at \((1,0)\) because points approaching from below in angle approach \(0\) preimage vs \(2\pi^-\): sequential form in metric spaces). Both continuous bijections, neither homeomorphism.

**4.10** Constant map refutation as stated; correct preservation is preimages.

**4.11** Need \(f^{-1}\) continuous separately; counterexamples 4.09 show insufficiency.

**4.12** \(f^{-1}=f\), continuous on \(\mathbb{R}\setminus\{0\}\) (Vol. 11), respects domain: homeomorphism of the punctured line to itself.

**4.13** **Stated** standard homeomorphism; topological conclusion \(\mathbb{R}\cong(-\pi/2,\pi/2)\) used in Ch. 1 completeness warning.

**4.14** Components \(t,\ t^2\) continuous \(\Rightarrow F\) continuous into product (§4.2 criterion).

**4.15** §4.1 both directions with balls.

**4.16** Forward proved via closed preimages; converse (\(f(\bar A)\subseteq\overline{f(A)}\ \forall A\Rightarrow\) continuous) **stated** (standard; complements argument omitted — flagged).

**4.17** Continuous on compact \([0,1]\) bounded by EVT (Vol. 11 proved). Topological compactness proof Ch. 9.

**4.18** Metric sequential \(\iff\) continuous (**stated** for metric spaces, first-countability key; general topological spaces sequential continuity weaker — warning).

**4.19** Compactness topological invariant (**preview stated**, proved Ch. 9): \([0,1]\) compact, \([0,1)\) not (open cover by \([0,1-1/n)\)...), hence not homeomorphic. Full proof Ch. 9.

**4.20** Invariance of domain (**stated without proof**): if \(U\subseteq\mathbb{R}^n\) open and \(f:U\to\mathbb{R}^n\) injective continuous, then \(f(U)\) open. Corollary \(\mathbb{R}^n\not\cong\mathbb{R}^m\) for \(n\ne m\) (**stated corollary**, uses homology in standard proofs — flagged deep).
