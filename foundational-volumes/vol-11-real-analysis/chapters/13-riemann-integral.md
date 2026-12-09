# 13. The Riemann Integral: Darboux Sums

**Starting point:** Suprema (Ch. 3), continuity (Ch. 8).

**Destination:** Define upper/lower integrals via partitions, prove integrability criterion, and compute integrals of standard functions.

## Readiness check

- **13.R1:** For partition \(P\) of \([a,b]\), define \(M_i,m_i\) and \(U(f,P),L(f,P)\).
- **13.R2:** Why \(L(f,P)\le U(f,P)\) always (bounded \(f\))?
- **13.R3:** What refinement does to \(U,L\)? (Monotonicity direction.)

## 13.1 Darboux construction

Fix bounded \(f\) on \([a,b]\). Partition \(P:a=x_0<\cdots<x_n=b\). \(M_i=\sup f|_{[x_{i-1},x_i]}\), \(m_i=\inf\). \(U(f,P)=\sum M_i\Delta x_i\), \(L(f,P)=\sum m_i\Delta x_i\). Refinement increases \(L\), decreases \(U\) (**proved** by splitting one interval). \(\underline\int=\sup_P L\), \(\overline\int=\inf_P U\). \(f\) **Riemann integrable** if equal; common value \(\int_a^b f\).

**Integrability criterion (proved).** \(f\) integrable iff \(\forall\varepsilon>0\,\exists P:\ U(f,P)-L(f,P)<\varepsilon\). Proof: (\(\Rightarrow\)) choose \(P_1,P_2\) nearly attaining sup/inf, common refinement; (\(\Leftarrow\)) sandwiched integrals differ \(<\varepsilon\) for all \(\varepsilon\), hence equal.

### Worked example: lower sum for \(f(x)=x\) on \([0,1]\), \(n\) equal parts

\(L=\sum_{i=1}^n\frac{i-1}{n}\cdot\frac1n=\frac{n-1}{2n}\to\frac12\); \(U=\frac{n+1}{2n}\to\frac12\); gap \(1/n\to0\); integrable with integral \(1/2\) by criterion. (Matches Vol. 7 antiderivative answer — now justified as limit of sums.)

:::figure riemann-rectangles
Lower rectangles for \(f(x)=x+0.5\) on \([0,3]\) with 6 panels: rectangles sit under the graph (increasing \(f\)). Upper rectangles would sit above. Gap shrinks under refinement for reasonable \(f\).
:::

## 13.2 Sufficient conditions (proved/sketched)

Continuous on \([a,b]\) \(\Rightarrow\) integrable (**proved sketch**: uniform continuity (Ch. 9) gives oscillation \(< \varepsilon/(b-a)\) on fine partitions). Bounded with finitely many discontinuities \(\Rightarrow\) integrable (isolate bad intervals with small total length; bound oscillation crudely elsewhere — sketch flagged). Linearity, monotonicity of integral, additivity over subintervals: standard, proved from sums (flagged routine).

:::figure integrable-jump
Step function with jumps at \(x=1,2\) only: integrable despite discontinuity. Finitely many bad points can be fenced into intervals of arbitrarily small total length.
:::

### Boundary cases and a second worked example

**Second worked example (oscillation bound).** \(f(x)=\sin x\) on \([0,2\pi]\): uniform continuity route (§13.2). Direct oscillation estimate: on intervals of length \(\delta\), \(|\sin x-\sin y|\le|x-y|<\delta\) (Lipschitz \(|\sin'|\le1\) **stated** from Vol. 7 derivative bound), so \(U-L\le\sum\delta\cdot\Delta x_i=\delta(2\pi)\); choose mesh \(\delta<\varepsilon/(2\pi)\). Integrable. The same Lipschitz idea proves every Lipschitz function on \([a,b]\) integrable (oscillation \(\le L\Delta x_i\)) — **proved** by this estimate.

**Boundary cases.** (i) Unbounded \(f\): Darboux sums undefined (Ex. 13.05) — improper integrals are a separate limit notion (Ch. 14). (ii) Dirichlet \(1_{\mathbb{Q}}\): \(U-L=b-a\) for every partition (Ex. 13.20). (iii) Finite discontinuities integrable: fence each bad point in interval of total length \(<\varepsilon/(2M)\) with \(M\) oscillation bound. (iv) Integrable \(f\) can have \(f^2\) non-integrable? For Riemann with bounded \(f\), \(f\) integrable \(\Rightarrow f^2\) integrable needs proof via oscillation (\(\mathrm{osc}(f^2)\le2M\,\mathrm{osc}(f)\) on intervals where \(|f|\le M\) — **sketched**; flagged).

### Guided practice

- **13.G1:** Compute \(U-L\) for \(f(x)=1\) (constant) on \([a,b]\), any \(P\).
- **13.G2:** Show \(f(x)=x^2\) integrable on \([0,b]\) via continuity theorem (cite Ch. 9 uniform continuity route).

## Chapter summary

Integrability = upper/lower gap arbitrarily small. Continuity suffices; finite discontinuities allowed. The integral is defined directly, without antiderivatives — FTC (Ch. 14) then connects the two constructions.

## Independent exercises

### A. Fluency

- **13.01:** \(U,L\) for \(f\equiv2\) on \([0,3]\) with any partition.
- **13.02:** Monotonicity: if \(f\le g\) both integrable, \(\int f\le\int g\). (One-line via \(L,U\).)
- **13.03:** \(\int_0^1x\,dx\) via §13.1 sums: value?
- **13.04:** Additivity: statement for \(a<c<b\).
- **13.05:** Is \(f(x)=1/x\) (\(x>0\)), \(f(0)=0\) bounded on \([0,1]\)? Integrable there (Riemann)? Justify boundedness first.
- **13.06:** Refinement: \(P'\supset P\Rightarrow L(f,P')\ge L(f,P)\). Why (one interval split)?

### B. Understanding

- **13.07:** Prove criterion (\(\Leftarrow\)) direction (§13.1).
- **13.08:** Continuous \(\Rightarrow\) integrable: where does uniform continuity enter?
- **13.09:** Bounded is necessary: \(L,U\) undefined (infinite sup) otherwise. Example \(1/x\) at \(0\) on \([0,1]\) unbounded.

### C. Error analysis

- **13.10:** Student: "integrable \(\Rightarrow\) continuous." Refute (step function, jumps at 1,2).
- **13.11:** Student computes \(\int_0^1 1/x\,dx\) by improper formula \(=+\infty\) and calls \(f\) Riemann integrable on \([0,1]\). Correct the category error (unbounded \(\Rightarrow\) not Riemann integrable in Darboux sense; improper integral separate, Ch. 14).

### D. Applications

- **13.12:** \(\int_0^2 (x+1)\,dx=4\) via sums or linearity from \(\int x\) computations (show steps from \(L,U\) for \(x\) on \([0,2]\) scaled).
- **13.13:** Estimate \(\int_0^1 e^x dx\) bounds via \(U-L\) on partition \([0,\tfrac12,1]\) (monotone \(e^x\): \(M_i\) right endpoints, \(m_i\) left).
- **13.14:** Area interpretation: integrable \(f\ge0\) integral \(=\) area (state; rectangles).

### E. Transfer and review

- **13.15:** Prove refinement monotonicity for one split interval.
- **13.16:** Linearity: \(\int (cf)=c\int f\) from \(U,L\) (case \(c\ge0\); \(c<0\) swaps sup/inf — handle).
- **13.17:** \(f\) integrable on \([a,b]\) \(\Rightarrow\) \(|f|\) integrable? And converse? (One true, one false: \(|f|\) integrable always if \(f\) is — via \(|\,|f|\)-oscillation \(\le\) oscillation; converse false \(\sin(1/x)\)-flavour / Dirichlet-type signed example \(\pm1\)... give \(f(x)=1\) rationals, \(-1\) irrationals: \(|f|\equiv1\) integrable, \(f\) not. State argument.)
- **13.18:** Bounded monotone function on \([a,b]\) integrable (uniform partition: \(U-L=\frac{b-a}{n}(f(b)-f(a))\)). Prove formula.

### F. Optional challenge

- **13.19:** Lebesgue criterion (**stated without proof**): bounded \(f\) on \([a,b]\) Riemann integrable iff discontinuous set has measure zero. State what this explains (Thomae integrable, Dirichlet not).
- **13.20:** Dirichlet \(1_{\mathbb{Q}}\) on \([0,1]\): \(U=1,L=0\) for every \(P\); not integrable. Prove every subinterval has sup \(1\), inf \(0\) (density of both sets).

<!-- SOLUTIONS -->

**13.R1** §13.1.

**13.R2** \(m_i\le M_i\) each term, sum preserves inequality.

**13.R3** Refinement: \(L\) up, \(U\) down.

**13.G1** \(M_i=m_i=1\); \(U-L=0\).

**13.G2** \(x^2\) continuous on \([0,b]\); Heine–Cantor uniform \(\Rightarrow\) oscillation small \(\Rightarrow\) gap \(<\varepsilon(b-a)\)-scaled criterion.

**13.01** \(U=L=6\); integral \(6\).

**13.02** \(U(f,P)\le U(g,P)\) etc.; pass to sup/inf.

**13.03** \(1/2\) (§13.1).

**13.04** \(\int_a^b=\int_a^c+\int_c^b\) for integrable \(f\).

**13.05** Unbounded near \(0\) (\(1/x\to\infty\)); Darboux sums undefined/infinite; not Riemann integrable on \([0,1]\) in the proper sense.

**13.06** Splitting \([x_{i-1},x_i]\) at \(t\): suprema on pieces \(\le M_i\); weighted sum \(\le M_i\Delta x_i\) with equality only if...; sum decreases (or stays). Similarly \(L\) increases.

**13.07** If gap \(<\varepsilon\) for each \(\varepsilon\), then \(0\le\overline\int-\underline\int<\varepsilon\) for all \(\varepsilon>0\), hence equality \(0\).

**13.08** Uniform continuity: mesh small \(\Rightarrow\) oscillation on each piece \(<\varepsilon/(b-a)\); total gap \(\le\sum \text{osc}_i\Delta x_i<\varepsilon\).

**13.09** \(M_i=\sup\) must be finite for sums to exist; unbounded \(f\) gives \(+\infty\) on intervals touching singularity. Proper Riemann theory requires boundedness.

**13.10** Step function Ex. (§13 fig.): two jumps, integrable by finite-discontinuity criterion, discontinuous at jumps.

**13.11** Improper integrals are limits over expanding/truncated domains, a different definition. Unbounded \(1/x\) on \([0,1]\) has no Darboux integral; its improper integral diverges to \(+\infty\) anyway.

**13.12** \(\int_0^2x=2\) (scale §13.1: \(U-L=(2)(2)/n\to0\), value \(2\)), \(\int_0^2 1=2\), linearity sum \(4\). Antiderivative check agrees.

**13.13** \(f=e^x\) increasing: \(U=\tfrac12(e^{0.5}+e^1)\), \(L=\tfrac12(1+e^{0.5})\). Numerically \(U\approx(1.6487+2.7183)/2=2.1835\), \(L\approx(1+1.6487)/2=1.3244\); true \(e-1\approx1.7183\) inside — gap \(0.859\) (coarse partition, valid bounds).

**13.14** For \(f\ge0\) integrable, integral is area under graph (rectangles \(\to\) region); signed area otherwise (**stated interpretation**).

**13.15** One split: \([p,q]\) split at \(t\): \(M'\le M,\ M''\le M\); contribution \(M'(t-p)+M''(q-t)\le M(q-p)\). Sum over intervals.

**13.16** \(c\ge0\): \(M_i(cf)=cM_i(f)\); sums scale. \(c<0\): \(\sup(cf)=c\inf f\); \(U(cf)=cL(f)\) etc.; equality of integrals still follows. \(c=0\) trivial.

**13.17** \(f\) integrable \(\Rightarrow|f|\) integrable: oscillation of \(|f|\) on interval \(\le\) oscillation of \(f\) (reverse triangle); criterion transfers. Converse false: \(f=\pm1\) on \(\mathbb{Q}/\mathbb{R}\setminus\mathbb{Q}\), \(|f|\equiv1\) integrable, \(f\) has \(U-L=1\cdot(b-a)\) always, not integrable (cf. 13.20).

**13.18** Increasing \(f\): \(M_i=f(x_i), m_i=f(x_{i-1})\) on uniform mesh \(h=(b-a)/n\): \(U-L=h\sum(f(x_i)-f(x_{i-1}))=h(f(b)-f(a))\to0\). Criterion \(\Rightarrow\) integrable. Decreasing analogous.

**13.19** Lebesgue criterion (**stated without proof**): bounded \(f\) Riemann integrable \(\iff\) set of discontinuities has Lebesgue measure zero. Explains: Thomae (discontinuous only at rationals, measure zero) integrable; Dirichlet (continuous nowhere) not; finite discontinuities integrable.

**13.20** Every interval contains rationals and irrationals (density): \(M_i=1,m_i=0\); \(U= (b-a), L=0\) for all \(P\); gap never \(<\varepsilon\) for \(\varepsilon<b-a\); not integrable.
