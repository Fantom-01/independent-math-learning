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

<!-- SOLUTIONS -->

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
