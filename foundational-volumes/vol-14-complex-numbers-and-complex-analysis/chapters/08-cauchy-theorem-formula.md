# 8. Cauchy's Theorem and Integral Formula

**Starting point:** Contour integrals (Ch. 7), power series (Vol. 11 Ch. 16 rules **stated** there).

**Destination:** State and use Cauchy's theorem with exact domains, derive integral formula and derivative estimates, with Goursat's general proof honestly **stated**.

## Readiness check

- **8.R1:** Cauchy theorem statement (analytic on simply... domain hypotheses).
- **8.R2:** \(\oint_{|z|=1}1/(z-2)dz\) (pole outside)?
- **8.R3:** Cauchy formula for \(f(a)\)?

## 8.1 Cauchy's theorem (status precise)

**Theorem (Cauchy, general form — stated without proof).** Let \(f\) be analytic on an open set \(\Omega\) containing a closed contour \(\gamma\) and its interior (rectangles/circles version: \(f\) analytic on open set containing rectangle and interior). Then \(\oint_\gamma f(z)dz=0\) (positively oriented).

**Goursat's theorem is the proof that continuity of \(f'\) is not needed** — proof omitted here (**stated**). What this book proves: **circle/star-shaped case via power series**: if \(f\) analytic on disk, expand \(f=\sum a_nz^n\) (Taylor Ch. 9 forward — **circularity guard**: Chapter 9 derives Taylor from integral formula below for circles; the logical order here is: Cauchy for circles proved by termwise integration of *assumed* convergent power series on slightly smaller circles, then integral formula, then Taylor. The assumed expansion's existence is the analytic hypothesis (differentiable \(\Rightarrow\) expandable is part of conclusion — Goursat/Cauchy integral formula proves it). Honest resolution: this chapter **states** Cauchy (Goursat) as black box, derives integral formula, then Ch. 9 derives expansions. The circle computation \(\oint z^n\) is proved (Ch. 7) and used in formula proof via \(1/(z-a)\) trick below (standard, given).

:::figure cauchy-circle
Outer contour with \(f\) analytic on/inside (hypothesis essential): integral formula recovers interior values from boundary integral. Inner circle is just another contour; formula uses outer.
:::

## 8.2 Integral formula and consequences (proved from Cauchy)

For \(f\) analytic on interior+boundary of circle contour:

\[
f(a)=\frac1{2\pi i}\oint_\gamma\frac{f(z)}{z-a}dz,\qquad
f^{(n)}(a)=\frac{n!}{2\pi i}\oint_\gamma\frac{f(z)}{(z-a)^{n+1}}dz.
\]
*Proof sketch (given):* write \(f(z)=f(a)+\frac{f(z)-f(a)}{z-a}(z-a)\); second factor extends analytically across \(a\) (difference quotient removable — **proved** limit \(f'(a)\)), Cauchy kills its contour integral; first term gives \(f(a)\cdot2\pi i\). Derivatives by expanding \(1/(z-a)\) geometric series on smaller circle uniformly (**sketched** estimates flagged; formula stated with proof idea).

**Cauchy estimates (proved from formula):** \(|f^{(n)}(a)|\le n!M/R^n\) on circle radius \(R\) (ML bound Ch. 7). Expanding \(1/(z-a)\) for \(|z-a|<R\) yields Taylor coefficients.

### Worked example: \(\oint_{|z|=2}\frac{e^z}{z-1}dz\)

\(f=e^z\) analytic everywhere, \(a=1\) inside \(|z|=2\): integral \(=2\pi i e^1=2\pi i e\). Pole location (inside) + analyticity elsewhere load-bearing.

### Boundary cases and a second worked example

**Second worked example (formula gives derivative).** \(f(z)=e^z\), \(a=0\), circle \(|z|=1\): \(f'(0)=\frac1{2\pi i}\oint e^z/z^2dz\). Residue preview: \(e^z/z^2=z^{-2}+z^{-1}+\cdots\) coefficient of \(z^{-1}\) is \(1\), integral \(2\pi i\), so \(f'(0)=1\) ✓ matches series derivative. This is Cauchy estimates/derivative formula (§8.2 **proved sketch**) computing a known value as consistency check — not a new proof of \(e' = e\) (series Ch. 4 route is independent).

**Boundary cases.** (i) \(a\) on contour: formula invalid (integrand singular on path). (ii) \(f\) analytic inside but singular on boundary point of contour: Cauchy theorem hypotheses fail (need analyticity on open containing closed disc). (iii) Pole inside: integral formula picks residue corrections (Ch. 11): e.g. \(\oint_{|z|=2}\frac{e^z}{z-1}dz=2\pi i e\) worked example — \(f=e^z\) analytic, kernel pole at \(a=1\) is the point. (iv) Estimates need sup \(M\) on the *circle* in formula (not disc sup): \(|f^{(n)}(a)|\le n!M_R/R^n\) with \(M_R=\max_{|z-a|=R}|f|\) — sharper hypotheses than disc sup.

### Guided practice

- **8.G1:** \(\oint_{|z|=1}\frac{dz}{z-2}=0\): integrand analytic on/inside disk (pole at \(2\) outside) \(\Rightarrow\) Cauchy \(0\). Contrast \(1/(z-\tfrac12)\): \(2\pi i\).
- **8.G2:** \(f(z)=z^2\) on \(|z|=R\): \(f'(0)\) via formula \(\frac1{2\pi i}\oint z^2/z^2 dz=\frac1{2\pi i}\oint dz=0\) ✓.

## Chapter summary

Cauchy (Goursat **stated**) \(\Rightarrow\) integral formula (proved sketch) \(\Rightarrow\) derivatives, estimates, Taylor (Ch. 9). Domain/interior analyticity is non-negotiable; poles inside change everything (residues Ch. 12 quantify).

## Independent exercises

### A. Fluency

- **8.01:** \(\oint_{|z|=3}\frac{dz}{z}=2\pi i\) (Cauchy formula \(f\equiv1\)).
- **8.02:** \(\oint_{|z|=1}\frac{e^z}{z}dz=2\pi i\) (\(a=0\)).
- **8.03:** \(\oint_{|z|=2}\frac{dz}{z^2+1}\): poles \(\pm i\) inside: residue preview — value via partial fractions \(\frac12[\frac1{z-i}-\frac1{z+i}]\): each \(2\pi i\cdot\frac12\): sum \(2\pi i\cdot\frac12(1-1)=0\)? Compute: \(\oint\frac{dz}{z-i}=2\pi i\), \(\oint\frac{dz}{z+i}=2\pi i\); halves with signs: \(\frac12(2\pi i)-\frac12(2\pi i)=0\). Residue theorem Ch. 12 will systematise; answer \(0\) by formula **stated** here via partial fractions decomposition each analytic except poles — careful: formula per term applies (split integrand). ✓
- **8.04:** \(f^{(n)}(0)\) for \(e^z\) via formula: \(1\) all \(n\) (coefficient): \(\frac{n!}{2\pi i}\oint e^z/z^{n+1}=n!\cdot(1/n!)\).
- **8.05:** \(|f^{(n)}(a)|\) estimate with \(M,R\) stated.
- **8.06:** Rectangle contour Cauchy hypothesis check: \(f=1/z\) on unit square contour around origin: NOT zero (\(2\pi i\) by deformation **stated** Ch. 7 winding) because \(f\) not analytic inside (pole \(0\)). Hypothesis failure example.

### B. Understanding

- **8.07:** Reproduce integral formula proof sketch (difference quotient removable).
- **8.08:** Why Goursat general Cauchy is **stated**: proof (nested rectangle bisection) omitted; circle case logic order explained §8.1 (no circularity in this book's order).
- **8.09:** Estimates \(\Rightarrow\) Liouville preview (Ch. 13): entire bounded \(\Rightarrow\) derivatives \(0\) for large \(R\).

### C. Error analysis

- **8.10:** Student applies Cauchy to \(1/z\) around origin claiming \(0\). Correct: not analytic inside; value \(2\pi i\).
- **8.11:** Student applies integral formula with \(a\) on contour. Correct: \(a\) strictly inside, \(f\) analytic on neighbourhood of closed disk.

### D. Applications

- **8.12:** \(\oint_{|z|=1}\frac{\sin z}{z}dz=2\pi i\sin0=0\).
- **8.13:** \(f(z)=1/(1-z)\) on \(|z|=1/2\): \(f(0)=1=\frac1{2\pi i}\oint\) check via known integral \(\oint dz/(z(1-z))\)... formula guarantees; numeric contour integral via series Ch. 9.
- **8.14:** Derivative estimate: \(e^z\) on \(|z|\le1\), \(|f'(0)|\le M/R= e/1\): true \(1\le e\) ✓ (bound valid non-sharp).

### E. Transfer and review

- **8.15:** Morera converse (**stated**): continuous \(f\) with zero contour integrals over rectangles \(\Rightarrow\) analytic. State only; proof omitted (antiderivative construction).
- **8.16:** Deformation invariance (**stated** corollary Cauchy): homotopic contours in analytic domain same integral.
- **8.17:** Primitive on convex domains (**sketched**): \(F(z)=\int_{[a,z]}f\) has \(F'=f\) (Cauchy + FTC Ch. 7) — steps flagged.
- **8.18:** \(\oint\) over contour not containing \(a\) of \(f(z)/(z-a)\) with \(f\) analytic inside contour but \(a\) outside: \(0\) (integrand analytic on/inside since \(a\) outside... if \(a\) outside closed contour region) — state hypothesis precisely.

### F. Optional challenge

- **8.19:** Goursat bisection idea (**sketched idea only**): nested rectangles quartering, ML estimates vanish — outline 3 steps, flag full proof omitted.
- **8.20:** Cauchy formula for derivatives on rectangles (**stated** same proof with rectangle contours; circles used in this book for estimates).

<!-- SOLUTIONS -->

**8.R1** §8.1 statement.

**8.R2** \(0\) (8.G1).

**8.R3** Formula §8.2.

**8.G1** \(0\) vs \(2\pi i\) contrast.

**8.G2** \(0\) ✓.

**8.01** \(2\pi i\).

**8.02** \(2\pi i e^0=2\pi i\).

**8.03** \(0\): partial fractions \(\frac1{z^2+1}=\frac12(\frac1{z-i}-\frac1{z+i})\); linearity of the contour integral (Ch. 7) lets us apply the integral formula to each term separately (poles \(\pm i\)\ inside \(|z|=2\)), giving \(\tfrac12(2\pi i)-\tfrac12(2\pi i)=0\).

**8.04** \(1\) each \(n\) (Taylor coefficient preview Ch. 9).

**8.05** \(n!M/R^n\).

**8.06** Hypothesis failure; value \(2\pi i\) winding **stated** Ch. 7.

**8.07** §8.2 sketch reproduced (removable difference quotient analyticity: define \(g(a)=f'(a)\), \(g(z)=(f(z)-f(a))/(z-a)\); \(g\) analytic near \(a\) by... **sketch flag**: analyticity of \(g\) at \(a\) uses power series/definition limit — standard textbook step; here flagged sketched).

**8.08** Order explanation §8.1 (Cauchy **stated** \(\to\) formula \(\to\) Taylor Ch. 9; no circle-expansion assumption needed).

**8.09** Estimates preview Ch. 13.

**8.10** Correction 8.06.

**8.11** Strict interior + neighbourhood analyticity required (formula proof uses small circle around \(a\) inside domain).

**8.12** \(2\pi i\sin 0=0\).

**8.13** Formula applied directly (analytic on larger disk \(|z|<1\) contains contour \(|z|=1/2\) and \(a=0\)).

**8.14** Bound check.

**8.15** Morera **stated without proof** (continuous + rectangle integrals zero \(\Rightarrow\) analytic).

**8.16** Deformation **stated** corollary of Cauchy (homotopy region integral vanishes by Cauchy on thin region — **sketch idea flagged**).

**8.17** Primitive sketch: \(F(z)=\int_{[a,z]}\) segment in convex domain; \(F'(z)=f(z)\) by contour FTC difference (closed triangle integral zero Cauchy) — **sketched** steps flagged.

**8.18** \(0\) under stated hypotheses: \(f(z)/(z-a)\) analytic on open containing contour+interior if \(f\) analytic there and \(a\) outside closure of interior.

**8.19** Goursat outline: suppose rectangle integral \(\ne0\); bisect keeping quarter with ratio \(\ge1/4\) of integral; length \(\to0\); ML bound with \(f'\) existence (not continuity) gives contradiction \(o(\text{length}^2)\)... **idea sketched**, estimates omitted flagged.

**8.20** Rectangle derivative formula **stated** (same proof).
