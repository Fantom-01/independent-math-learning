# 9. Uniform Continuity, IVT, and EVT

**Starting point:** Continuity (Ch. 8), compactness (Ch. 7).

**Destination:** Distinguish pointwise from uniform continuity, prove continuous-on-compact is uniform, and prove IVT/EVT from completeness.

## Readiness check

- **9.R1:** Write uniform continuity on \(S\) with quantifiers; compare with pointwise.
- **9.R2:** Is \(f(x)=1/x\) uniformly continuous on \((0,1)\)? On \([1,2]\)?
- **9.R3:** State EVT and IVT with hypotheses.

## 9.1 Uniform continuity

\(f\) on \(S\) is **uniformly continuous** if \(\forall\varepsilon>0\,\exists\delta>0\,\forall x,y\in S:\ |x-y|<\delta\Rightarrow|f(x)-f(y)|<\varepsilon\). One \(\delta\) for all locations. Uniform \(\Rightarrow\) pointwise (fix \(x_0=y\)); converse false in general.

:::figure uniform-continuity
\(1/x\) on \((0,1]\): near \(0\) the graph steepens so no single \(\delta\) works for \(\varepsilon=1\) — points can be \(\delta\)-close yet values far apart. On \([1,2]\) the same \(f\) is uniformly continuous (slope bounded).
:::

**Heine–Cantor (proved sketch).** Continuous on compact \([a,b]\) \(\Rightarrow\) uniformly continuous. *Sketch:* if not, some \(\varepsilon_0\) and pairs \(|x_n-y_n|<1/n\) with \(|f(x_n)-f(y_n)|\ge\varepsilon_0\); BW subsequences \(x_{n_k},y_{n_k}\to x^\ast\) (same limit since \(|x_n-y_n|\to0\)); continuity at \(x^\ast\) contradicts \(\varepsilon_0\)-separation. Main steps given; full subsequence bookkeeping flagged as routine.

## 9.2 IVT and EVT (proved from completeness)

**IVT.** \(f\) continuous on \([a,b]\), \(f(a)<0<f(b)\) (signs ordered; general intermediate value by same argument) \(\Rightarrow\exists c:\ f(c)=0\). *Proof:* let \(c=\sup\{x\in[a,b]:f<0\text{ on }[a,x]\text{-side}\}\) — precisely \(S=\{x:f(x)<0\}\), \(c=\sup S\cap[a,b]\) argument: show \(f(c)=0\) by squeezing from both sides using continuity (sequences from below in \(S\), from above not in \(S\)). Details: if \(f(c)<0\), continuity keeps \(f<0\) slightly right of \(c\), contradicting sup; if \(f(c)>0\), continuity keeps \(f>0\) slightly left, contradicting approximation from below. **Proved.**

**EVT.** Continuous \(f\) on \([a,b]\) attains max and min. *Proof:* \(f\) bounded (else sequence \(|f(x_n)|\to\infty\), BW subsequence \(\to x^\ast\), continuity contradicts blow-up); let \(M=\sup\) of range; sequence \(f(x_n)\to M\), BW subsequence \(x_{n_k}\to x^\ast\), continuity gives \(f(x^\ast)=M\). **Proved.**

:::figure extreme-value
Continuous on \([0,\pi]\): \(f(x)=\sin x+0.4x\) attains its maximum at an interior/interior-limit point guaranteed by EVT — computed graph, theorem guarantees existence, graph only illustrates.
:::

### Boundary cases and a second worked example

**Second worked example (uniform continuity via Lipschitz).** \(f(x)=e^x\) on \([0,1]\) is uniformly continuous by Heine–Cantor (continuous on compact). Direct Lipschitz route: \(|e^x-e^y|=e^y|e^{x-y}-1|\le e\cdot|e^{|x-y|}-1|\)-type estimates are messier — compactness theorem is the professional tool when it applies. On \(\mathbb{R}\), \(e^x\) is not uniformly continuous: pairs \(x=n,\ y=n+\delta/2\) with fixed \(\delta\) give gap \(e^n(e^{\delta/2}-1)\to\infty\) (**stated** estimates; formal negation as Ex. 9.18 pattern).

**Boundary cases.** (i) EVT fails if interval open \((0,1)\) (no max for \(x\)) or unbounded \([0,\infty)\) (no max for \(x\)) — separate hypotheses, separate counterexamples. (ii) IVT needs continuity on the *closed* interval: \(f(x)=\sin(1/x)\) on \((0,1]\) takes values skipping by oscillation near \(0\) with no endpoint to anchor signs. (iii) Uniform continuity on bounded sets can fail at missing endpoint (\(1/x\) near \(0\)) or at infinity (\(x^2\)). (iv) \(\sqrt{x}\) on \([0,1]\) is uniformly continuous despite infinite slope at \(0\) (Ex. 9.17 \(\delta=\varepsilon^2\)) — vertical tangent does not obstruct uniformity.

### Guided practice

- **9.G1:** Prove \(f(x)=x^2\) uniformly continuous on \([0,1]\) directly: \(|x^2-y^2|=|x-y||x+y|\le2|x-y|\); choose \(\delta=\varepsilon/2\).
- **9.G2:** Show \(1/x\) is not uniformly continuous on \((0,1)\) (take \(\varepsilon=1\) and suitable pairs \(x_n,y_n\) with \(|x_n-y_n|\to0\) but \(|1/x_n-1/y_n|=1\)).

## Chapter summary

Uniform continuity removes \(x_0\)-dependence of \(\delta\); compactness supplies it (Heine–Cantor). IVT and EVT are completeness theorems: suprema of sign sets and of ranges, with sequences/BW doing the attainment. Hypotheses (closed *and* bounded interval, continuity on the whole interval) are load-bearing.

## Independent exercises

### A. Fluency

- **9.01:** Prove \(f(x)=3x\) uniformly continuous on \(\mathbb{R}\).
- **9.02:** Is \(f(x)=x^2\) uniformly continuous on \(\mathbb{R}\)? On \([0,1]\)? Justify each.
- **9.03:** State IVT for general value \(w\) between \(f(a),f(b)\).
- **9.04:** Give \(f\) continuous on \((0,1)\) with no maximum.
- **9.05:** \(f(x)=e^x\) on \([0,1]\): why uniformly continuous? Name theorem.
- **9.06:** Show \(f(x)=\sin x\) uniformly continuous on \(\mathbb{R}\) (mean value bound \(|\sin x-\sin y|\le|x-y|\) — MVT is Ch. 11; here cite Lipschitz fact **stated**: \(|\sin|\le1\) derivative bound assumed from Vol. 7, flagged).

### B. Understanding

- **9.07:** Reproduce Heine–Cantor sketch identifying where compactness (BW) is used.
- **9.08:** Why does EVT fail on \((0,1)\) and on \([0,\infty)\)? One example each.
- **9.09:** IVT needs continuity on the *closed* interval including endpoints. Counterexample if endpoint behaviour wild: \(f\) on \((0,1]\)... give \(f(x)=1/x\) on \((0,1]\), values skip \(0\) though "crosses"? Discuss.

### C. Error analysis

- **9.10:** Student: "continuous \(\Rightarrow\) uniformly continuous on any domain." Refute with \(1/x\) on \((0,1)\).
- **9.11:** Student applies EVT on \((0,1)\) to \(f(x)=x\). Correct: sup \(1\) not attained.

### D. Applications

- **9.12:** IVT: \(f(x)=x^3+x-1\) has a root in \((0,1)\) (signs \(f(0)=-1,f(1)=1\), polynomial continuous).
- **9.13:** Show \(f(x)=1/x\) uniformly continuous on \([1,2]\) directly (Lipschitz: \(|1/x-1/y|=|x-y|/(xy)\le|x-y|\)).
- **9.14:** EVT application: distance from point to closed bounded set attained — state without full proof (sketch via continuous distance function + EVT).

### E. Transfer and review

- **9.15:** Prove IVT zero case following §9.2 (reproduce sup argument).
- **9.16:** Prove EVT boundedness step: continuous on \([a,b]\) is bounded (BW contradiction sketch).
- **9.17:** Uniform continuity of \(f(x)=\sqrt x\) on \([0,1]\): use \(|\sqrt x-\sqrt y|=|x-y|/(\sqrt x+\sqrt y)\) and prove the bound \(|\sqrt x-\sqrt y|\le\sqrt{|x-y|}\).
- **9.18:** Show \(f(x)=x^2\) on \(\mathbb{R}\) not uniformly continuous: \(\varepsilon=1\), \(x=n,\ y=n+1/(2n)\) for large \(n\)... \(|x-y|\) small, \(|x^2-y^2|\approx1\). Formalise.

### F. Optional challenge

- **9.19:** Darboux property (**stated without proof**): derivatives have IVP even if discontinuous. State hypotheses precisely and give \(f(x)=x^2\sin(1/x)\) flavour example as named, not proved.
- **9.20:** Show \(f(x)=\sin(x^2)\) is continuous but not uniformly continuous on \(\mathbb{R}\). Use pairs \(x_n=\sqrt{2\pi n},\ y_n=\sqrt{2\pi n+\pi/2}\): show \(|x_n-y_n|\to0\) but \(|f(x_n)-f(y_n)|=1\).

<!-- SOLUTIONS -->

**9.R1** \(\forall\varepsilon\,\exists\delta\,\forall x,y\in S:\ |x-y|<\delta\Rightarrow|f(x)-f(y)|<\varepsilon\); pointwise allows \(\delta\) to depend on the point \(x_0\).

**9.R2** No on \((0,1)\); yes on \([1,2]\) (Ex. 9.13).

**9.R3** EVT: continuous on \([a,b]\) attains \(\max,\min\). IVT: intermediate values attained (see §9.2).

**9.G1** \(|x^2-y^2|=|x-y|(x+y)\le2|x-y|\) on \([0,1]\); \(\delta=\varepsilon/2\).

**9.G2** Correct statement: suppose uniform with \(\delta\) for \(\varepsilon=1\). Choose \(n\) large with \(x=1/n,\ y=1/(n+1)\) — \(|x-y|=1/(n(n+1))<\delta\) for large \(n\), but \(|1/x-1/y|=1\not<1\). Contradiction. (The pair stated works for every \(\delta\) eventually.)

**9.01** \(|3x-3y|=3|x-y|<\varepsilon\) if \(\delta=\varepsilon/3\), independent of location.

**9.02** On \(\mathbb{R}\): no (Ex. 9.18). On \([0,1]\): yes (9.G1 or Heine–Cantor).

**9.03** If \(w\) strictly between \(f(a),f(b)\), \(\exists c\in(a,b)\) with \(f(c)=w\). Apply zero case to \(f-w\).

**9.04** \(f(x)=x\) on \((0,1)\): sup \(1\) not attained, no maximum.

**9.05** \([0,1]\) compact, \(e^x\) continuous \(\Rightarrow\) Heine–Cantor.

**9.06** \(|\sin x-\sin y|\le|x-y|\) uses MVT (Ch. 11) or sum-to-product \(|\sin x-\sin y|=2|\cos\frac{x+y}2||\sin\frac{x-y}2|\le2\cdot|x-y|/2\) using \(|\sin t|\le|t|\) (**stated** from Vol. 7). Flagged as stated ingredient; \(\delta=\varepsilon/2\) with that route, \(\delta=\varepsilon\) with Lipschitz.

**9.07** BW subsequence of \(x_n\to x^\ast\in[a,b]\) (compactness: closed+bounded); continuity forces values together, contradicting \(\varepsilon_0\)-separation built from non-uniformity. Without compactness subsequence may escape (\(1/x\) near \(0\)).

**9.08** \((0,1)\): \(f(x)=x\) no max. \([0,\infty)\): \(f(x)=x\) unbounded, no max. Both hypotheses (bounded domain attained sup-compactness) fail differently.

**9.09** \(1/x\) on \((0,1]\) takes values \(\ge1\), never crosses \(0\); IVT on a non-interval-at-\(0\) domain inapplicable: domain must be an interval \([a,b]\) with \(f\) continuous throughout, including the left endpoint limit behaviour. The "crossing" intuition requires the interval to include the crossing region.

**9.10** \(1/x\) continuous on \((0,1)\), not uniformly (§9.1 figure, Ex. 9.G2 proof).

**9.11** EVT requires closed bounded interval; \((0,1)\) not closed. \(\sup=1\) unattained.

**9.12** Polynomial continuous on \([0,1]\); IVT gives root \(c\in(0,1)\) with \(f(c)=0\).

**9.13** \(|1/x-1/y|=|x-y|/(xy)\le|x-y|\) since \(xy\ge1\) on \([1,2]\); \(\delta=\varepsilon\).

**9.14** Distance \(d(x)=\sqrt{(x-x_0)^2+(y-y_0)^2}\) continuous; set closed+bounded \(\Rightarrow\) compact; EVT attains minimum distance. **Sketch** (distance to a point in plane is Vol. 10 territory; flagged).

**9.15** \(S=\{x\in[a,b]:f(x)<0\}\) nonempty (\(a\)), bounded; \(c=\sup S\). Sequences in \(S\to c\) give \(f(c)\le0\) (continuity, limits preserve \(\le\)); sequences outside \(S\) approaching \(c\) from above give \(f(c)\ge0\); hence \(f(c)=0\). (Approximation both sides is the \(\varepsilon\)-characterisation, Ch. 3.)

**9.16** If unbounded, \(x_n\) with \(|f(x_n)|>n\); BW \(x_{n_k}\to x^\ast\); continuity \(\Rightarrow f(x_{n_k})\to f(x^\ast)\) finite, contradicting \(|f|>n_k\to\infty\).

**9.17** For \(x>y\ge0\): \(\sqrt x-\sqrt y=(x-y)/(\sqrt x+\sqrt y)\le(x-y)/\sqrt{x-y}=\sqrt{x-y}\) (since \(\sqrt x+\sqrt y\ge\sqrt{x-y}\)... verify: \((\sqrt x+\sqrt y)^2\ge x-y\) because \(\sqrt x^2=x\ge x-y\)). Hence \(|x-y|<\varepsilon^2\Rightarrow|\sqrt x-\sqrt y|<\varepsilon\): \(\delta=\varepsilon^2\), uniform. Works at \(0\) too.

**9.18** \(\varepsilon=1\). Given \(\delta>0\), choose \(n>1/\delta\) large; \(x=n,\ y=n+\frac1{2n}\): \(|x-y|=1/(2n)<\delta\), \(y^2-x^2=2n\cdot\frac1{2n}+\frac1{4n^2}=1+\frac1{4n^2}>1\). Not uniformly continuous.

**9.19** Darboux (**stated without proof**): if \(f\) differentiable on \([a,b]\) (one-sided at ends), \(f'\) has the intermediate value property. Example flavour: \(f(x)=x^2\sin(1/x)\), \(f(0)=0\), has discontinuous derivative at \(0\) yet Darboux — proof via EVT on auxiliary function, omitted here (flagged).

**9.20** \(f(x_n)=\sin(2\pi n)=0\); \(f(y_n)=\sin(2\pi n+\pi/2)=1\); difference \(1\). \(|y_n-x_n|=\frac{\pi/2}{y_n+x_n}\to0\). For \(\varepsilon=1/2\), every \(\delta\) admits such a pair eventually: not uniformly continuous. Continuous as composition of continuous functions.
