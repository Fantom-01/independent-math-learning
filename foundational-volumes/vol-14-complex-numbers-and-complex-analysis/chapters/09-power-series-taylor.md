# 9. Power Series and Taylor Expansions

**Starting point:** Cauchy integral formula (Ch. 8), real power series (Vol. 11 Ch. 16).

**Destination:** Expand analytic functions in Taylor series, compute radii, and use termwise differentiation inside the disc.

## Readiness check

- **9.R1:** Taylor coefficients from integral formula: \(a_n=f^{(n)}(a)/n!\).
- **9.R2:** Radius of \(\sum z^n/n!\); \(\sum z^n\)?
- **9.R3:** Geometric series \(\sum z^n=1/(1-z)\) domain?

## 9.1 Taylor theorem for analytic functions (proved from Cauchy formula)

If \(f\) analytic on open \(\Omega\), \(a\in\Omega\), Taylor series \(\sum \frac{f^{(n)}(a)}{n!}(z-a)^n\) converges to \(f(z)\) for \(|z-a|<R\) where \(R\) = distance from \(a\) to boundary of domain of analyticity (largest disc in \(\Omega\)). *Proof (sketched estimates):* Cauchy formula on circle radius \(R'<R\); expand \(1/(z-\zeta)=\sum(\zeta-a)^n/(z-a)^{n+1}\) uniformly on \(|\zeta-a|\le r<R'\) (geometric uniform convergence); integrate termwise (uniform convergence Vol. 11 rules) to get coefficients \(f^{(n)}(a)/n!\). Estimates flagged sketched; convergence inside disc **proved modulo those estimates**.

:::figure exp-grid-taylor
Exponential series/grid flavour: \(\exp\) entire, Taylor at \(0\) radius \(\infty\) (grid period \(2\pi i\) visible). Radius governed by nearest singularity in general (next).
:::

### Worked example: \(1/(1-z)\) at \(0\)

Series \(\sum z^n\) for \(|z|<1\), radius \(1\) = distance to pole at \(1\) (**proved** ratio/geometric). At \(|z|\ge1\) diverges (terms \(\not\to0\) for \(|z|\ge1\)... \(|z|>1\) terms unbounded, \(=1\) terms \(1\)). Boundary singularity exactly at radius: general principle **stated**: radius = distance to nearest singularity of *extension* (radius of convergence of Taylor series of analytic \(f\) equals disc of analyticity — **stated** precise form; examples proved).

## 9.2 Termwise operations (proved inside disc)

Inside \(|z-a|<R\): termwise differentiation/integration valid (**proved** via uniform convergence on compact subdiscs radius \(r<R\) — Vol. 11 Ch. 16 **stated** real rules complexified; key estimates sketched). Identity theorem preview: analytic functions agreeing on disc coefficients equal (\(a_n=f^{(n)}(a)/n!\) uniqueness **proved**).

### Boundary cases and a second worked example

**Second worked example (Taylor of \(\log\) by integration, with domain).** For \(|z|<1\): \(\frac1{1+z}=\sum(-1)^nz^n\) (geometric in \(-z\), licence Ch. 9 radius). Integrate termwise \(0\to z\) (inside disc, §9.2 licence): \(\log(1+z)=\sum_{n\ge0}(-1)^n z^{n+1}/(n+1)=\sum_{k\ge1}(-1)^{k+1}z^k/k\). At \(z=1\) boundary: alternating harmonic converges to \(\ln2\) (**stated** Abel boundary value; termwise licence at boundary not granted by §9.2 — flagged). At \(z=-1\): series \(-\sum1/k\) diverges, matching singularity of \(\log(1+z)\) at \(-1\) (branch point).

**Boundary cases.** (i) Radius \(1\) for \(\sum z^n/n\): boundary \(z=1\) diverges, \(z=-1\) converges — point-by-point. (ii) \(\tan z\) radius \(\pi/2\) at \(0\) (nearest poles \(\pm\pi/2\), **stated** principle Ex. 9.14). (iii) Entire functions radius \(\infty\) at every centre. (iv) Taylor at \(a\) vs at \(0\): centre shift changes coefficients (derivatives at \(a\)), radius changes with distance to singularity from new centre.

### Guided practice

- **9.G1:** Taylor of \(\sin z\) at \(0\): series from Ch. 5 matches \(f^{(n)}(0)/n!\).
- **9.G2:** Radius for \(\log(1+z)\) principal series \(\sum(-1)^{n+1}z^n/n\) at \(0\): \(R=1\) (ratio; singularity at \(-1\) boundary — boundary convergence separate Ch. 11 Vol. 11 pattern).

## Chapter summary

Analytic \(\Rightarrow\) Taylor on largest disc (proof sketched from Cauchy formula). Radius = distance to singularity (**stated** precise, examples proved). Termwise calculus valid strictly inside disc.

## Independent exercises

### A. Fluency

- **9.01:** \(e^z\) Taylor at \(0\) radius/value.
- **9.02:** \(1/(2-z)\) Taylor at \(0\): series \(\sum z^n/2^{n+1}\), radius \(2\).
- **9.03:** \(\cos z\) series radius.
- **9.04:** Differentiate \(\sum z^n\) termwise (\(|z|<1\)): \(\sum nz^{n-1}=1/(1-z)^2\).
- **9.05:** Radius \(\sum n!z^n\)? (\(0\) ratio \(\to\infty\).)
- **9.06:** \(f^{(n)}(0)\) for \(1/(1-z)\): \(n!\).

### B. Understanding

- **9.07:** Proof sketch steps §9.1 (geometric expansion + termwise integration).
- **9.08:** Why radius cannot exceed distance to singularity (series would bound/ extend analytic).
- **9.09:** Boundary behaviour separate: \(\sum z^n/n\) at \(z=1\) diverges, \(z=-1\) converges (Vol. 11 Ch. 16 pattern transferred).

### C. Error analysis

- **9.10:** Student differentiates Taylor series at boundary point \(z=1\) for \(\sum z^n\). Correct interior only licence.
- **9.11:** Student: radius \(=\infty\) because coefficients \(a_n\to0\). Correct Cauchy–Hadamard focus \(|a_n|^{1/n}\) (Vol. 11 Ex. 16.18 pattern **stated**).

### D. Applications

- **9.12:** \(\sin z\) odd series coefficients from derivatives at \(0\).
- **9.13:** \(\frac{z}{e^z-1}\) series near \(0\)? Removable singularity — series \(\sum B_nz^n/n!\) Bernoulli flavour **named** (coefficients named, computation beyond).
- **9.14:** \(\tan z\) radius at \(0\): nearest poles \(\pm\pi/2\) \(\Rightarrow R=\pi/2\) (**stated** nearest-singularity principle applied; poles of \(\tan=\sin/\cos\) from Ch. 5 zeros).

### E. Transfer and review

- **9.15:** Uniqueness coefficients (**proved** \(a_n=f^{(n)}(a)/n!\)).
- **9.16:** \(\log(1+z)\) via integrating geometric termwise (\(|z|<1\)): \(-\log(1-z)\) series sign care — derive \(\log(1+z)=\sum(-1)^{n+1}z^n/n\).
- **9.17:** Radius Cauchy–Hadamard complex (**stated** Vol. 11 form): \(1/R=\limsup|a_n|^{1/n}\).
- **9.18:** Analytic continuation preview: Taylor discs overlapping glue (Ch. 16) — discs chain along paths.

### F. Optional challenge

- **9.19:** Natural boundary (**named**): series \(\sum z^{2^n}\) radius \(1\) but boundary everywhere singular (Hadamard gap **named**) — statement only.
- **9.20:** Identity theorem (**stated** precise Ch. 16): zeros with limit point in domain \(\Rightarrow f\equiv0\). Preview statement here, proof Ch. 16 sketch via Taylor coefficients.

<!-- SOLUTIONS -->

**9.R1** §9.1.

**9.R2** \(\infty\); \(1\).

**9.R3** \(|z|<1\).

**9.G1** Odd terms match sine series Ch. 5 (derivatives cycle \(\sin,\cos,-\sin,-\cos\)).

**9.G2** \(R=1\) ratio limit \(1\); boundary \(z=-1\) series \(\sum(-1)^{...}\) harmonic-type diverges at \(\log0\) singularity side — boundary analysis separate (**stated**).

**9.01** \(\sum z^n/n!\), at \(0\) coeff \(1/n!\Rightarrow\) series itself; radius \(\infty\).

**9.02** \(\frac12\sum(z/2)^n=\sum z^n/2^{n+1}\); ratio \(1/2\): \(R=2\) pole at \(2\) ✓.

**9.03** \(\infty\) (entire Ch. 5).

**9.04** Termwise inside disc licence §9.2 (**proved** subdisc uniformity sketched).

**9.05** \(0\): ratio \((n+1)|z|\to\infty\) any \(z\ne0\).

**9.06** \(f^{(n)}(0)=n!\) from series \(\sum z^n\) differentiating / formula.

**9.07** §9.1 steps.

**9.08** Series sum analytic on its disc; if disc included singularity point interior, sum would extend \(f\) analytically across (contradiction with definition of singularity — **sketch**; precise **stated** principle).

**9.09** Boundary examples as stated (diverge/conditionally converge, interior licence only).

**9.10** Boundary differentiation unjustified; interior disc only.

**9.11** Hadamard correction **stated**.

**9.12** Even derivatives \(0\), odd \(\pm1\): series Ch. 5.

**9.13** Bernoulli flavour **named**; removable at \(0\) (limit \(1\)) series exists by Ch. 11 preview (proved Ch. 11 removable extension).

**9.14** \(R=\pi/2\) via **stated** nearest singularity + Ch. 5 pole locations \(\cos z=0\).

**9.15** Coefficients formula.

**9.16** Integrate \(\sum(-w)^{n}\)... \(\frac1{1+z}=\sum(-1)^nz^n\) (\(|z|<1\)); integrate termwise \(0\to z\): \(\log(1+z)\) principal consistent on disc (subset slit plane) — **proved** via licence + value \(0\) at \(0\).

**9.17** Hadamard **stated**.

**9.18** Disc-chain preview Ch. 16.

**9.19** Hadamard gap **named statement** (radius \(1\) coefficients sparse; natural boundary claim **stated**).

**9.20** Identity theorem **stated** preview (proved sketch Ch. 16).
