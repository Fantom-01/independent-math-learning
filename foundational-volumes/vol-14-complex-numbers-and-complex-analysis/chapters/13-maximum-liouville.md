# 13. Maximum Modulus, Liouville, and Fundamental Theorem of Algebra

**Starting point:** Cauchy estimates (Ch. 8).

**Destination:** Prove maximum modulus and Liouville, derive FTA, and state minimum modulus/reflection cautions with hypotheses.

## Readiness check

- **13.R1:** Cauchy estimate \(|f^{(n)}(a)|\le n!M/R^n\) source?
- **13.R2:** Entire bounded \(f\): derivatives at \(0\) for large \(R\)?
- **13.R3:** Polynomial root existence from Liouville idea in one line?

## 13.1 Maximum modulus (proved)

**Theorem.** If \(f\) analytic on connected open \(\Omega\) and \(|f|\) attains maximum at interior point \(a\), then \(f\) constant. *Proof (from integral formula):* if \(f(a)=M\) max, Taylor coefficients \(|a_n|\le M/R^n\) (Cauchy estimates §8.2 on discs) for all \(R\) up to boundary... Standard proof: mean value \(f(a)=\frac1{2\pi}\int_0^{2\pi}f(a+re^{it})dt\) (integral formula corollary — **proved** by formula with \(1/(z-a)\)... circularity guard: mean value follows from Cauchy formula by parametrising circle: \(f(a)=\frac1{2\pi i}\oint f(z)/(z-a)dz\), \(z=a+re^{it}\) gives mean. **Proved.**) If \(|f|\le M\) nearby and average \(=M\) (modulus max, rotate phase so \(f(a)=M\) real positive WLOG multiply by unimodular constant): real parts \(\le M\) averaging \(M\) \(\Rightarrow\) \(\operatorname{Re}f\equiv M\) on circles \(\Rightarrow\) \(f\equiv M\) (CR/identity — **sketched** from power series: coefficients vanish... use Cauchy estimates: \(f^{(n)}(a)\)... accept sketch flagged with main averaging step proved).

*Corollary (sketched):* nonconstant analytic \(f\) is open map flavour (**stated** open mapping theorem — named, not proved).

:::figure zeros-inside-preview
Maximum modulus picture not drawn (analytic modulus interior maxima are flat constants — a graph would mislead). Figure instead previews argument principle counting (Ch. 15): zeros/poles inside contour. Diagram labelled as for Ch. 15.
:::

### Worked example: \(f(z)=e^z\) no max modulus on \(\mathbb{C}\)

Entire nonconstant: \(|e^z|=e^x\to\infty\) as \(x\to\infty\): no interior maximum — consistent (maximum theorem needs attained interior max).

## 13.2 Liouville and FTA (proved)

**Liouville (proved):** entire bounded \(|f|\le M\) \(\Rightarrow\) \(f^{(n)}(0)=0\) for \(n\ge1\) by estimates \(|f^{(n)}(0)|\le n!M/R^n\to0\) (\(R\to\infty\)) \(\Rightarrow\) Taylor at \(0\) constant \(\Rightarrow f\) constant everywhere (Taylor radius \(\infty\) Ch. 9). Generalised: polynomial growth \(|f(z)|\le C|z|^n\) \(\Rightarrow\) polynomial degree \(\le n\) (**proved** same estimates for derivatives \(>n\)).

**FTA (proved from Liouville):** nonconstant polynomial \(p\) has root: else \(1/p\) entire; \(|p(z)|\to\infty\) as \(|z|\to\infty\) (leading term dominates — real estimate **proved** by factor \(|z|^d|a_d+\text{small}|\)) \(\Rightarrow1/p\) bounded entire \(\Rightarrow\) constant \(\Rightarrow p\) constant contradiction. **Proved** modulo leading-term estimate sketched.

### Boundary cases and a second worked example

**Second worked example (generalised Liouville in action).** \(f(z)=\sin z/z\) (\(f(0)=1\) removable): entire (removable extension Ch. 11 **proved**), bounded? \(|\sin(x+iy)|\le\cosh y\)-type growth unbounded as \(|y|\to\infty\) (Ch. 5 formula \(|\sin(iy)|=\sinh|y|\)), so Liouville does NOT apply — correctly, \(f\) nonconstant. Contrast \(f(z)=e^{-z^2}\): entire, bounded on real axis, unbounded along imaginary axis (\(e^{y^2}\)): nonconstant, no contradiction. Liouville needs boundedness on all of \(\mathbb{C}\) (every direction), checked via \(|f|\) estimates on circles \(R\to\infty\) in proof.

**Boundary cases.** (i) Bounded on disc \(\ne\) bounded entire. (ii) Polynomial growth \(|f|\le C|z|^n\) for large \(|z|\) only (plus continuity on compact disc gives global bound adjust) \(\Rightarrow\) polynomial (Ex. 13.15 **proved** estimates). (iii) Maximum modulus on bounded domain attained at boundary for nonconstant (Ex. 13.12 **stated** corollary). (iv) \(f\equiv0\) constant case in maximum theorem trivially included.

### Guided practice

- **13.G1:** \(f\) entire, \(|f(z)|\le1+|z|^2\): \(f\) polynomial degree \(\le2\) (estimates \(n\ge3\) vanish).
- **13.G2:** Minimum modulus caution: \(f(z)=e^z\) on \(\mathbb{C}\): \(|f|>0\) inf \(0\) not attained — minimum principle fails without no-zeros hypothesis (**stated**: if \(f\ne0\) analytic, \(1/f\) analytic \(\Rightarrow\) max applied to \(1/f\) gives min attained interior \(\Rightarrow\) constant — **proved** this conditional version).

## Chapter summary

Maximum modulus (proved via mean value/integral formula, sketch in coefficient step), Liouville + growth versions (proved estimates), FTA (proved). Minimum modulus needs nonvanishing hypothesis (proved conditional version).

## Independent exercises

### A. Fluency

- **13.01:** \(f(z)=z^2+1\) on closed disk \(|z|\le1\): max modulus on boundary (maximum principle corollary: nonconstant \(\Rightarrow\) max on boundary for bounded domains — **stated corollary** from interior theorem).
- **13.02:** Entire \(f\) with \(f^{(1)}(0)\) estimate: \(|f'(0)|\le M/R\to0\) bounded case.
- **13.03:** \(\sin z\) unbounded on \(\mathbb{C}\) (imag axis \(\sinh\)) not Liouville-applicable.
- **13.04:** Polynomial degree growth: \(|p(z)|\le C|z|^d\) tautology; converse direction 13.G1.
- **13.05:** \(1/p\) entire iff \(p\) never \(0\) (quotient analytic Ch. 6 rules).
- **13.06:** \(f(z)=e^{z^2}\) growth superpolynomial one direction: no polynomial bound globally (real \(x\to\infty\)).

### B. Understanding

- **13.07:** Mean value proof from Cauchy formula (§13.1 parametrisation).
- **13.08:** Why connectedness in maximum theorem (identity/Taylor coefficients propagation — **sketch**).
- **13.09:** FTA estimate: leading term dominates for large \(|z|\) (factor \(z^d\)).

### C. Error analysis

- **13.10:** Student: bounded analytic on \(\mathbb{C}\) (e.g. \(\sin z\) "bounded like real") \(\Rightarrow\) constant. Correct: \(\sin(iy)\) unbounded; Liouville hypotheses fail.
- **13.11:** Student: minimum modulus attained for any analytic \(f\). Refute \(e^z\) (13.G2).

### D. Applications

- **13.12:** \(f\) analytic on disk, continuous on closed, nonconstant: max on boundary (**stated corollary**; proof: interior max \(\Rightarrow\) constant in larger... boundary of domain subtlety flagged — **stated** form).
- **13.13:** Schwarz lemma flavour (**stated**): \(f\) analytic disk, \(f(0)=0,|f|\le1\Rightarrow|f(z)|\le|z|\). State only (proof via max modulus on \(f(z)/z\) — **sketched** admissible? Present as stated-with-proof-sketch: \(g(z)=f(z)/z\) removable... maximum on circles \(R\to1\) gives \(|g|\le1\) on smaller... flagged sketch).
- **13.14:** Casorati vs Liouville: essential singularity unbounded in every neighbourhood (**stated** Picard flavour Ch. 11) consistent with Liouville (global boundedness differs).

### E. Transfer and review

- **13.15:** Generalised Liouville proof (\(n\ge\) growth degree) from estimates.
- **13.16:** \(f\) entire and periodic bounded strip... instead: \(e^z\) not polynomial-bounded above (13.06 argument growth \(e^{x^2}\)).
- **13.17:** Minimum modulus conditional proof via \(1/f\) (13.G2 restate formal).
- **13.18:** Reflection (**named**): Schwarz reflection for real-symmetric analytic functions — named only.

### F. Optional challenge

- **13.19:** Open mapping (**stated**): nonconstant analytic maps open sets to open sets — statement only (proof via minimum modulus + argument principle Ch. 15 flavour).
- **13.20:** Picard little theorem (**named**): entire nonconstant omits at most one value — named landmark, proof far beyond (Liouville is elementary shadow).

<!-- SOLUTIONS -->

**13.R1** Cauchy integral formula + ML bound (Ch. 8).

**13.R2** \(0\) for \(n\ge1\) (\(R\to\infty\)).

**13.R3** \(1/p\) bounded entire \(\Rightarrow\) constant contradiction.

**13.G1** Estimates \(n\ge3\): \(|f^{(n)}(0)|\le n!(1+R^2)/R^n\to0\) (bound on \(|z|=R\): \(1+R^2\)) \(\Rightarrow\) polynomial degree \(\le2\) (**proved**).

**13.G2** Conditional minimum principle as stated.

**13.01** Boundary maximum **stated corollary** (interior theorem applied on slightly larger domain flavour — flag: precise bounded-domain form **stated**).

**13.02** \(M/R\to0\).

**13.03** \(|\sin iy|=\sinh y\to\infty\).

**13.04** Forward trivial; converse 13.G1.

**13.05** Quotient rule analytic where denominator \(\ne0\) (Ch. 6 stated rules).

**13.06** Real \(x\): \(e^{x^2}/x^n\to\infty\) all \(n\) (exponential beats polynomial **stated** Vol. 11 standard limits).

**13.07** Parametrisation computation §13.1.

**13.08** Taylor coefficients at max point vanish \(\Rightarrow\) series constant near point \(\Rightarrow\) identity theorem propagates (**stated** Ch. 16 form; sketch flagged).

**13.09** Factor estimate: \(|p(z)|\ge|z|^d(|a_d|-\sum_{k<d}|a_k||z|^{k-d})\to\infty\) (**proved** algebra of limits).

**13.10** Correction Ch. 5 unbounded \(\sin iy\).

**13.11** \(e^z\) inf \(0\) unattained.

**13.12** **Stated** boundary corollary (flagged domain subtlety: apply interior theorem to domain enlarged slightly where possible...).

**13.13** Schwarz **stated** (proof sketch via \(g(z)/z\) maximum modulus flagged sketch-level, removable singularity Ch. 11).

**13.14** Local unboundedness essential vs global bounded entire: different quantifiers, no contradiction.

**13.15** Estimates with \(M_R\le C(1+R^n)\): \(|f^{(k)}(0)|\le k!C(1+R^n)/R^k\to0\) for \(k>n\).

**13.16** Growth argument 13.06.

**13.17** \(1/f\) analytic (nonvanishing), \(\min|f|\) attained interior \(\Rightarrow|1/f|\) max interior \(\Rightarrow1/f\) constant \(\Rightarrow f\) constant. **Proved conditional.**

**13.18** Reflection named only.

**13.19** Open mapping **stated**.

**13.20** Picard little **named**.
