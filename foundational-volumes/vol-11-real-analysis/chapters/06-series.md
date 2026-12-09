# 6. Series: Convergence and Tests

**Starting point:** Sequences, squeeze, Cauchy criterion (Chs. 4–5).

**Destination:** Test series for convergence/divergence with proofs where feasible, distinguish absolute from conditional convergence, and avoid the \(a_n\to0\) trap.

## Readiness check

- **6.R1:** Define convergence of \(\sum a_n\) via partial sums.
- **6.R2:** Does \(a_n=1/n\) satisfy \(a_n\to0\)? Does \(\sum 1/n\) converge? (State facts; proof in §6.1/6.2.)
- **6.R3:** What is \(\sum_{k=0}^{\infty}r^k\) for \(|r|<1\)?

## 6.1 Partial sums, geometric and harmonic series

\(\sum_{n\ge1}a_n\) converges to \(S\) iff partial sums \(S_N=\sum_{n\le N}a_n\to S\). Necessary condition: \(a_n\to0\) (since \(a_n=S_n-S_{n-1}\)); **not sufficient**.

**Geometric (proved):** \(\sum r^n\) converges iff \(|r|<1\), sum \(1/(1-r)\) (starting \(n=0\)). Proof via finite geometric formula and \(r^n\to0\).

**Harmonic diverges (proved):** block argument Ex. 5.17: \(H_{2m}-H_m\ge1/2\); partial sums not Cauchy.

:::figure geometric-partial-sums
Partial sums of \(\sum2^{-n}\) increase to \(2\): each step adds half the remaining gap. Convergence is a statement about \(S_N\) as a sequence (Ch. 4).
:::

## 6.2 Tests (proof status explicit)

- **Comparison (proved):** \(0\le a_n\le b_n\), \(\sum b_n\) conv \(\Rightarrow\sum a_n\) conv. Limit comparison variant **stated** with \(a_n/b_n\to c\in(0,\infty)\).
- **Ratio (proved sketch):** \(|a_{n+1}/a_n|\to\rho<1\Rightarrow\) conv; \(\rho>1\Rightarrow\) div; \(\rho=1\) inconclusive. Proof via eventual geometric domination.
- **Root (stated without proof):** \(\limsup|a_n|^{1/n}<1\Rightarrow\) conv, \(>1\Rightarrow\) div. Stronger than ratio; proof omitted (flagged).
- **Alternating (proved):** \(a_n\downarrow0\) with alternating signs \(\Rightarrow\) converges; even/odd partial sums squeeze. \(\sum(-1)^{n+1}/n\) converges conditionally to \(\ln2\) (value **stated**; convergence proved).
- **Integral test (stated without proof):** \(f\) continuous, positive, decreasing on \([1,\infty)\): \(\sum f(n)\) and \(\int_1^\infty f\) converge/diverge together. Used only with hypotheses checked.
- **\(p\)-series (from integral test, labelled):** \(\sum n^{-p}\) converges iff \(p>1\).

:::figure alternating-series
Even partial sums decrease, odd increase, gap \(1/n\to0\): both squeeze to \(\ln2\approx0.693\) (value stated, bracketing proved).
:::

**Absolute vs conditional.** \(\sum|a_n|\) convergent \(\Rightarrow\sum a_n\) convergent (**proved** via Cauchy comparison). Converse false: alternating harmonic. Common mistake: rearranging conditionally convergent series — **rearrangement may change the sum** (Riemann rearrangement theorem, **stated without proof**); absolute convergence permits rearrangement.

### Boundary cases and a second worked example

**Second worked example (condensed diagnosis).** \(\sum\frac1{n\ln n}\) (\(n\ge2\)): integral test (labelled, Ch. 6) with \(\int dx/(x\ln x)=\ln\ln x\to\infty\) diverges. Compare \(\sum\frac1{n(\ln n)^2}\): integral \(\int dx/(x(\ln n)^2)=-1/\ln x\) converges at \(\infty\) \(\Rightarrow\) series converges. Same \(1/n\) skeleton, logarithmic power decides — integral test hypotheses (positive decreasing continuous) hold for both on \([2,\infty)\) (monotonicity of \(1/(x(\ln x)^p)\) check by derivative sign **sketched**).

**Boundary cases.** (i) \(a_n\to0\) with \(a_n\ge0\) monotone decreasing: still may diverge (harmonic). (ii) Ratio \(\rho=1\) with \(a_n=1/(n(\ln n)^2)\) converges while harmonic diverges — ratio test silent both. (iii) Geometric \(r=1\): \(\sum1\) diverges; \(r=-1\): partial sums oscillate, diverge. (iv) Absolute convergence fails for alternating harmonic yet series converges — rearrangement warning (Riemann, **stated** Ex. 6.20) applies exactly here.

### Guided practice

- **6.G1:** Test \(\sum1/(n^2+1)\) by comparison with \(\sum1/n^2\) (convergent by \(p=2\), integral test labelled).
- **6.G2:** Test \(\sum(-1)^n/(n+1)\) for convergence and absolute convergence.

## Chapter summary

Series convergence = partial-sum convergence. Geometric and \(p\)-series are benchmarks; comparison/ratio/alternating are proved (ratio sketched); root and integral tests are stated without proof with hypotheses. Absolute convergence is strictly stronger than convergence.

## Independent exercises

### A. Fluency

- **6.01:** Sum \(\sum_{k=0}^\infty (1/3)^k\).
- **6.02:** Does \(\sum (2/3)^n\) converge? \(\sum (3/2)^n\)?
- **6.03:** Test \(\sum 2^{-n}/n\) by comparison.
- **6.04:** Test \(\sum (-1)^n/n^2\): convergence and absolute?
- **6.05:** Ratio test on \(\sum n!/10^n\): verdict?
- **6.06:** Does \(\sum 1/(2n)\) converge? Justify without computing.

### B. Understanding

- **6.07:** Prove \(a_n\to0\) is necessary but not sufficient (harmonic).
- **6.08:** Why is ratio test inconclusive at \(\rho=1\)? Two examples, one convergent, one divergent.
- **6.09:** Explain conditional convergence and why rearrangement is dangerous.

### C. Error analysis

- **6.10:** Student: "\(a_n\to0\Rightarrow\sum a_n\) conv." Refute.
- **6.11:** Student applies ratio test with \(\rho=1\) on harmonic series and declares convergence. Correct it.

### D. Applications

- **6.12:** Show \(\sum_{n\ge1}1/(n(n+1))=1\) by telescoping partial sums \(1-1/(N+1)\).
- **6.13:** Test \(\sum \ln(n)/n^2\) via limit comparison with \(n^{-3/2}\) (state limit used).
- **6.14:** Estimate tail: for \(\sum2^{-n}\), bound \(|\sum_{n>N}2^{-n}|\).

### E. Transfer and review

- **6.15:** Prove absolute \(\Rightarrow\) conditional convergence via Cauchy criterion.
- **6.16:** Ratio test: \(\sum 3^n/n!\) verdict?
- **6.17:** Integral test hypotheses for \(\sum1/n^p\): verify monotonicity/positivity, conclude \(p\)-series claim.
- **6.18:** Show \(\sum(-1)^{n+1}/n\) converges (alternating) but \(\sum1/n\) diverges — same terms, signs matter.

### F. Optional challenge

- **6.19:** Root test (stated) on \(\sum (n/(n+1))^n /2^n\): compute \(\lim\) and verdict. (Hint: \(|a_n|^{1/n}\to1/2\).)
- **6.20:** \((\star)\) Rearrangement: give the standard warning example in words — conditionally convergent series can be rearranged to any prescribed sum (Riemann, **stated without proof**); state what absolute convergence protects.

<!-- SOLUTIONS -->

**6.R1** \(S_N=\sum_{n=1}^N a_n\to S\).

**6.R2** \(1/n\to0\) yes; harmonic diverges (block proof).

**6.R3** \(1/(1-r)\).

**6.G1** \(0<1/(n^2+1)<1/n^2\); \(\sum n^{-2}\) converges (\(p=2>1\), integral test labelled); comparison \(\Rightarrow\) converges.

**6.G2** Alternating with \(1/(n+1)\downarrow0\): converges. Absolute \(\sum1/(n+1)\) diverges (harmonic): conditionally convergent only.

**6.01** \(1/(1-1/3)=3/2\).

**6.02** \((2/3)^n\): conv (geometric \(|r|<1\)). \((3/2)^n\): div (\(a_n\not\to0\)).

**6.03** \(2^{-n}/n\le2^{-n}\); geometric converges; comparison.

**6.04** Absolute \(\sum1/n^2\) converges; hence \(\sum(-1)^n/n^2\) converges absolutely.

**6.05** Ratio \(=(n+1)/10\to\infty>1\): diverges.

**6.06** No: \(\sum1/(2n)=\tfrac12\sum1/n\), harmonic diverges.

**6.07** Necessary: \(a_n=S_n-S_{n-1}\to S-S=0\). Not sufficient: \(1/n\to0\) but harmonic diverges (§6.1).

**6.08** \(\rho=1\) for both \(\sum1/n\) (div) and \(\sum1/n^2\) (conv) — ratio \(n^p/(n+1)^p\to1\). Test gives no verdict.

**6.09** Conditional = converges but \(\sum|a_n|\) diverges. Rearrangement can change sum (Riemann, stated); absolute convergence forbids this pathology.

**6.10** Harmonic series counterexample.

**6.11** Ratio \(=n/(n+1)\to1\): inconclusive. Harmonic diverges by block/integral argument.

**6.12** Partial sum \(\sum_{n=1}^N(1/n-1/(n+1))=1-1/(N+1)\to1\).

**6.13** Compare directly with \(n^{-3/2}\): \(\ln n=\int_1^n dt/t\le\int_1^n dt/\sqrt t=2(\sqrt n-1)<2\sqrt n\) (using \(1/t\le1/\sqrt t\) for \(t\ge1\)), so \(0\le\ln n/n^2<2/n^{3/2}\). Since \(\sum n^{-3/2}\) converges (\(p=3/2>1\)), comparison gives convergence of \(\sum\ln(n)/n^2\).

**6.14** Tail \(=2^{-N}\) (sum from \(N+1\): total \(2\) minus \(2-2^{-N}\)). In general geometric tail formula.

**6.15** Partial sums of \(|a_n|\) Cauchy \(\Rightarrow\) tail blocks of \(a_n\) bounded by blocks of \(|a_n|\) via triangle inequality \(\Rightarrow\) \((S_N)\) Cauchy \(\Rightarrow\) convergent in \(\mathbb{R}\).

**6.16** Ratio \(=3/(n+1)\to0<1\): converges (absolutely).

**6.17** \(f(x)=x^{-p}\) positive decreasing continuous on \([1,\infty)\); integral \(\int_1^\infty x^{-p}\) converges iff \(p>1\) (antiderivative). Integral test (stated) \(\Rightarrow\) \(p\)-series claim.

**6.18** Alternating test applies to \((-1)^{n+1}/n\); absolute harmonic diverges. Signs create cancellation convergence needs.

**6.19** \(|a_n|^{1/n}= \frac{n}{n+1}\cdot\frac12\to1/2<1\); root test (stated) \(\Rightarrow\) converges.

**6.20** Riemann's theorem (stated without proof): a conditionally convergent series can be rearranged to converge to any real number (or diverge). Absolute convergence guarantees all rearrangements share the sum — never rearrange conditionally without this warning.
