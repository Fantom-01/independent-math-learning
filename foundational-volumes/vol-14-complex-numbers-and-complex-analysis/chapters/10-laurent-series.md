# 10. Laurent Expansions

**Starting point:** Taylor series (Ch. 9), contour integrals (Ch. 7).

**Destination:** Expand analytic functions in annuli with positive and negative powers, read coefficients from contour integrals, and differentiate termwise inside the annulus.

## Readiness check

- **10.R1:** Laurent form: \(\sum_{n=-\infty}^{\infty}c_n(z-a)^n\).
- **10.R2:** Principal part = negative powers.
- **10.R3:** \(1/z+\sum_{n\ge0}z^n\) annulus?

## 10.1 Laurent theorem (statement + coefficient formula proved sketch)

If \(f\) analytic in annulus \(r_1<|z-a|<r_2\), then unique Laurent expansion

\[
f(z)=\sum_{n=-\infty}^{\infty}c_n(z-a)^n,\qquad
c_n=\frac1{2\pi i}\oint_{|\zeta-a|=\rho}\frac{f(\zeta)}{(\zeta-a)^{n+1}}d\zeta
\]
(any \(\rho\) in annulus). *Proof status:* **stated** (standard proof: Cauchy formula on annulus boundary pieces + geometric expansions — **sketched idea**: split \(f\) via Cauchy integral over outer minus inner circle, expand \(1/(\zeta-z)\) in two regimes \(|\zeta-a|>|z-a|\) and \(<\) giving positive/negative parts; estimates flagged). Uniqueness from coefficient formula (**proved** given formula).

:::figure laurent-annulus
Annulus \(0.7<|z|<1.7\) (radii from a schematic example): Laurent converges between inner/outer boundary circles; principal part (red inner) governs \(z\to0\) side. Radii illustrative of an example, theorem for any annulus of analyticity.
:::

### Worked example: \(f(z)=1/(z(z-1))\) for \(0<|z|<1\) (proved expansion)

Partial fractions \(f(z)=-1/z+1/(z-1)\) (check: numerator \(-(z-1)+z=1\)) with \(1/(z-1)=-1/(1-z)=-\sum_{n\ge0}z^n\) for \(|z|<1\) (geometric licence Ch. 9): \(f(z)=-z^{-1}-\sum_{n\ge0}z^n\) in punctured disc \(0<|z|<1\). Principal part \(-z^{-1}\): residue at \(0\) is \(-1\) (Ch. 11 preview; directly \(\lim_{z\to0}zf(z)=1/(z-1)|_0=-1\)). For \(|z|>1\) expansion differs (\(1/(z-1)=\sum z^{-n-1}\) geometric in \(1/z\)): annulus matters (**proved** both expansions by geometric licence in respective domains).

## 10.2 Termwise operations in annulus

Inside open annulus: termwise differentiation/integration (**stated** via uniform convergence on compact subannuli — Vol. 11 Ch. 16 licence pattern; estimates sketched). Laurent expansion depends on annulus (different expansions same \(f\) in different annuli — worked example **proves**).

### Boundary cases and a second worked example

**Second worked example (expanding \(1/(z-1)\) in \(|z|>1\) by substitution).** \(1/(z-1)=\frac{1/z}{1-1/z}=\sum_{n\ge0}z^{-n-1}\) for \(|1/z|<1\iff|z|>1\) (geometric licence in variable \(1/z\)). Principal part (relative to \(0\), annulus \(|z|>1\)) is empty in negative powers of \(z\)... careful: expansion \(\sum_{n\ge1}z^{-n}\) has only negative powers — relative to centre \(0\) it is *all* principal part, yet \(f\) is analytic at \(\infty\) side. Lesson: principal part is annulus-relative (inner boundary), not intrinsic to \(f\) alone. For annulus \(0<|z|<1\) expansion was \(-\sum_{n\ge0}z^n\) (all Taylor part) — same \(f\), opposite-looking expansions (**both proved** by geometric licences in respective domains).

**Boundary cases.** (i) On \(|z|=1\) neither expansion converges (pole at \(z=1\) on boundary circle). (ii) Termwise differentiation inside annulus only; at boundary circles licences lapse. (iii) \(c_{-1}\) (residue) computed in annulus containing contour: for \(1/(z-1)\) residue at \(0\) is \(0\) (analytic at \(0\)) — Laurent in \(0<|z|<1\) has no \(z^{-1}\) term ✓ consistent.

### Guided practice

- **10.G1:** \(e^{1/z}\) Laurent: \(\sum_{k\ge0}1/(k!z^k)\) for \(z\ne0\) (substitute \(1/z\) in exp series; annulus \(0<|z|<\infty\)).
- **10.G2:** \(1/(z^2+1)\) for \(|z|<1\) Taylor/geometric vs \(|z|>1\) Laurent in \(1/z\): \(\sum(-1)^n z^{-2n-2}\) — give both, domains.

## Chapter summary

Laurent = Taylor positive part + principal negative part in annulus. Coefficients by contour integrals (**stated** theorem, sketch idea). Same function, different annuli, different expansions (proved example).

## Independent exercises

### A. Fluency

- **10.01:** Expand \(1/(z-2)\) for \(|z|<2\) and \(|z|>2\) (geometric in \(z/2\) vs \(2/z\) forms).
- **10.02:** \(\sin(1/z)\) Laurent principal infinite? (\(\sum(-1)^k/( (2k+1)!z^{2k+1})\) substitute.)
- **10.03:** \(e^z/z^2\) Laurent at \(0\): \(z^{-2}+z^{-1}+1/2+\cdots\).
- **10.04:** Coefficient \(c_{-1}\) of \(1/(z(z-1))\) in \(0<|z|<1\): \(-1\) (worked example).
- **10.05:** \(1/(1-z)\) Laurent for \(|z|>1\): \(-\sum_{n\ge1}z^{-n}\).
- **10.06:** Differentiate Laurent of \(1/z\) (\(0<|z|<\infty\)): \(-1/z^2\) termwise ✓.

### B. Understanding

- **10.07:** Proof idea split outer/inner Cauchy (§10.1) — where two regimes come from.
- **10.08:** Uniqueness: coefficient formula fixes all \(c_n\).
- **10.09:** Why Taylor is Laurent with zero principal part (disc domain \(r_1=0\) forces... analytic at centre).

### C. Error analysis

- **10.10:** Student expands \(1/(1-z)\) as \(\sum z^n\) for \(|z|>1\). Correct: diverges; use \(-\sum z^{-n}\).
- **10.11:** Student: Laurent expansion unique globally. Correct: annulus-dependent (worked example).

### D. Applications

- **10.12:** \(f(z)=\frac{e^z}{z}\) punctured plane Laurent = \(e^z\) series \(/z\): residue preview \(1\).
- **10.13:** \(\frac1{z^2(z-1)}\) in \(0<|z|<1\): partial fractions/geometric expansion (give principal part).
- **10.14:** \(\cot z\) Laurent near \(0\): \(1/z-z/3-\cdots\) (**stated** Bernoulli flavour preview; \(\cot z=\cos/\sin\) principal part \(1/z\) from \(\sin z\sim z\) licence — leading terms only claimed proved via series division sketch flagged).

### E. Transfer and review

- **10.15:** Termwise integration in annulus example: integrate \(1/z\) Laurent (\(c_{-1}\) term integrates to log — termwise integration **fails** for \(z^{-1}\) as single-valued antiderivative... correct statement: all terms except \(n=-1\) integrate in annulus; \(n=-1\) obstruction = residue/log branch! State precisely.)
- **10.16:** Coefficient integral independence of \(\rho\) in annulus (Cauchy deformation **stated** Ch. 8 Ex. 8.16 applied to integrand analytic in annulus minus... deformation between circles in annulus where integrand analytic — **stated** licence).
- **10.17:** \(f\) analytic in annulus, Laurent principal part finite \(\iff\) pole at inner boundary point... preview Ch. 11 isolated case \(r_1=0\).
- **10.18:** \(e^{1/z}\) inside \(|z|<1\) vs outside: same series (annulus \(z\ne0\) all magnitudes) — why no split (entire in \(1/z\)).

### F. Optional challenge

- **10.19:** Mittag-Leffler (**named**): prescribe principal parts at poles to build meromorphic functions — named existence theorem, no proof.
- **10.20:** Weierstrass products flavour (**named**): entire functions from zero sets (Hadamard factorisation **named**) — named only.

<!-- SOLUTIONS -->

**10.R1** §10.1.

**10.R2** Negative powers \(n<0\).

**10.R3** \(0<|z|<1\) (principal \(1/z\), Taylor rest converges \(|z|<1\)).

**10.G1** Substitution licence: exp series at \(1/z\) converges all \(z\ne0\) (radius \(\infty\) in variable \(1/z\)).

**10.G2** \(|z|<1\): \(\sum(-1)^nz^{2n}\); \(|z|>1\): \(z^{-2}\sum(-1)^nz^{-2n}=\sum(-1)^nz^{-2n-2}\) (geometric in \(1/z^2\)).

**10.01** \(|z|<2\): \(-\frac12\sum(z/2)^n\); \(|z|>2\): \(\frac1z\sum(2/z)^n=\sum2^nz^{-n-1}\).

**10.02** Substitute sine series: principal infinite both... series in \(1/z\) odd powers.

**10.03** \(z^{-2}e^z=z^{-2}+z^{-1}+1/2+z/6+\cdots\).

**10.04** \(-1\) (partial fractions \(-1/z+1/(z-1)\), \(1/(z-1)=-\sum z^n\)).

**10.05** \(1/(1-z)=-\frac{1/z}{1-1/z}=-\sum_{n\ge1}z^{-n}\) (\(|1/z|<1\)).

**10.06** Termwise licence §10.2 inside annulus (\(z\ne0\)).

**10.07** §10.1 sketch.

**10.08** Formula determines coefficients.

**10.09** Analytic at centre \(\Rightarrow\) no negative part needed; Laurent reduces Taylor (uniqueness in disc annulus \(0<|z|<R\) plus continuity at centre — **stated** consistency).

**10.10** Divergence correction; \(|z|>1\) expansion 10.05.

**10.11** Annulus dependence worked example.

**10.12** \(e^z/z=\sum z^{n-1}/n!\): \(z^{-1}+1+z/2+\cdots\), \(c_{-1}=1\).

**10.13** Partial fractions: \(\frac1{z^2(z-1)}=-\frac1{z^2}-\frac1z+\frac1{z-1}\) (verify algebra: common denom... coefficients: \(A/z^2+B/z+C/(z-1)\): \(1=A(z-1)+Bz(z-1)+Cz^2\); \(z=0:A=-1\); coeff \(z^2\): \(B+C=0\); \(z=1:C=1\Rightarrow B=-1\) ✓). \(|z|<1\): \(1/(z-1)=-\sum z^n\) \(\Rightarrow f=-z^{-2}-z^{-1}-\sum_{n\ge0}z^n\).

**10.14** Leading principal \(1/z\) only claimed (series division of \(\cos\) series by \(\sin\) series \(z-z^3/6+\cdots\) **sketch flagged** for further coefficients **stated named** Bernoulli numbers flavour).

**10.15** Precise: termwise antiderivative \(\sum_{n\ne-1}c_nz^{n+1}/(n+1)\) in annulus (**stated** termwise licence); \(c_{-1}z^{-1}\) integrates to \(c_{-1}\log z\) multivalued/branch (Ch. 4) — obstruction is exactly residue (Ch. 12).

**10.16** Deformation **stated** Ch. 8 (8.16) — integrand analytic in annulus (away from centre point hole... contour deformation between circles staying in annulus: region between circles integrand analytic \(\Rightarrow\) integrals equal by Cauchy on region boundary **stated** licence).

**10.17** Preview Ch. 11 (isolated singularity classification).

**10.18** Exp in \(1/z\) converges for all finite \(1/z\) \(\iff z\ne0\): one annulus.

**10.19** Mittag-Leffler **named statement**: given discrete poles + principal parts, meromorphic function realising them exists. No proof.

**10.20** Named only.
