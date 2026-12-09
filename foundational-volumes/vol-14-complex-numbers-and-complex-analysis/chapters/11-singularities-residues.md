# 11. Singularities and Residues

**Starting point:** Laurent expansions (Ch. 10).

**Destination:** Classify isolated singularities by principal part, define residue, and compute contour integrals via residues on circles/annuli with winding discipline.

## Readiness check

- **11.R1:** Removable singularity: principal part empty means?
- **11.R2:** Pole order \(m\): principal part lowest power?
- **11.R3:** \(\operatorname{Res}(1/z,0)=1\) by \(\oint dz/z\)?

## 11.1 Classification (proved from Laurent)

Isolated singularity at \(a\) (\(f\) analytic in punctured neighbourhood):
- **Removable:** principal part identically \(0\) \(\iff\) \(f\) bounded near \(a\) (**proved** Laurent: positive series bounded near centre \(|z-a|<1\) terms... boundedness of Taylor part on disc from convergence — **sketch**; converse principal nonzero \(\Rightarrow\) term blows up). \(f\) extends analytically across \(a\) (**proved** Ch. 9/Taylor after redefinition).
- **Pole order \(m\ge1\):** principal part finite, lowest term \(c_{-m}\ne0\) \(\iff\) \((z-a)^mf(z)\) extends/removable nonzero limit... characterisations **proved** termwise: multiply Laurent by \((z-a)^m\).
- **Essential:** principal part infinite (e.g. \(e^{1/z}\), \(\sin(1/z)\)). Casorati–Weierstrass (**stated**: image of any punctured neighbourhood dense in \(\mathbb{C}\)) and Picard (**named stronger**) — **stated without proof**.

:::figure essential-singularity
Real shadow \(\sin(1/x)\): oscillation essential at \(0\). Complex \(e^{1/z}\) Laurent has infinitely many negative powers (10.G1) — essential by definition here; density claims **stated**.

:::

### Worked example: classify \(f(z)=\frac{\sin z}{z}\) at \(0\), \(e^{1/z}\) at \(0\), \(\frac1{z^2}\) at \(0\)

\(\sin z/z=1-z^2/6+\cdots\): removable (define \(1\)). \(e^{1/z}=\sum1/(k!z^k)\): infinite principal \(\Rightarrow\) essential. \(1/z^2\): pole order \(2\).

## 11.2 Residues and residue theorem (circle case proved; general stated)

\(\operatorname{Res}(f,a)=c_{-1}\) Laurent coefficient. **Circle theorem (proved):** for positively oriented circle in annulus domain,

\[
\oint f(z)dz=2\pi i\sum\text{(residues enclosed once — computed termwise)}
\]
*Proof for circles:* Laurent termwise integration (§10.2 licence inside annulus, uniform on contour circle strictly inside annulus): \(\oint (z-a)^n dz=2\pi i\) if \(n=-1\), \(0\) else (Ch. 7 computations) \(\Rightarrow\) sum \(=2\pi i c_{-1}\) per singularity enclosed — **proved for annular/circle contours**. **General residue theorem (stated without proof):** \(\oint_\gamma f=2\pi i\sum_a n(\gamma,a)\operatorname{Res}(f,a)\), \(n\) winding (Vol. 13 Ch. 7 Ex. 7.19 **defined**, integer **stated**). This book uses general form **as stated theorem** with hypotheses ( \(f\) analytic on/inside except isolated singularities, contour avoids singularities) — flagged every application beyond circles.

:::figure residue-winding
Contour winding once around pole at \(0\): \(\oint f=2\pi i\operatorname{Res}(f,0)\) for circle (proved); general winding multiplies (stated theorem).
:::

**Computation rules (proved from Laurent definition):** pole order \(1\): \(\operatorname{Res}=\lim_{z\to a}(z-a)f(z)\). Order \(m\): \(\operatorname{Res}=\frac1{(m-1)!}\lim_{z\to a}\frac{d^{m-1}}{dz^{m-1}}[(z-a)^mf(z)]\) (**proved** by Laurent coefficient matching — differentiation of Laurent series licence §10.2 sketched). At infinity: \(\operatorname{Res}(f,\infty)=-\frac1{2\pi i}\oint_{|z|=R}\)(large) \(f\)... definition \(\operatorname{Res}_\infty=-\text{(coeff of }1/z\text{ in Laurent at }\infty)\) (**stated** convention; sum all residues incl \(\infty=0\) **stated** — used only with decay checks Ch. 12).

### Boundary cases and a second worked example

**Second worked example (residue via limit vs Laurent, double pole).** \(f(z)=\frac{e^z}{z^3}\) at \(0\): Laurent \(z^{-3}+z^{-2}+\tfrac12z^{-1}+\cdots\) (divide \(e^z\) series by \(z^3\)): Res \(=1/2\). Formula check: order \(m=3\), \(\mathrm{Res}=\frac1{2!}\lim\frac{d^2}{dz^2}[(z^3)f(z)]|_0=\frac12\frac{d^2}{dz^2}e^z|_0=\frac12\) ✓. Both routes **proved** (Laurent coefficient definition Ch. 10; derivative formula §11.2 sketched derivation). Small circle \(\oint f=2\pi i\cdot\tfrac12=\pi i\) by circle termwise (**proved** §11.2).

**Boundary cases.** (i) Pole on contour: integral undefined (Ex. 11.03). (ii) Essential singularity residue still \(c_{-1}\) (Ex. 11.19 \(e^{1/z}\) Res \(1\)). (iii) Removable singularity residue \(0\) (principal empty). (iv) Winding \(n=2\): integral \(4\pi i\)Res (**stated** general theorem; direct double-lap parametrisation **proved** that case Ch. 7 pattern).

### Guided practice

- **11.G1:** \(\operatorname{Res}\!\left(\frac{e^z}{z^2},0\right)\): Laurent \(z^{-2}+z^{-1}+\cdots\) \(\Rightarrow1\). Formula check: \(\lim\frac{d}{dz}e^z|_0=1\) ✓.
- **11.G2:** \(\oint_{|z|=2}\frac{dz}{z(z-1)}\): poles \(0,1\) residues \(1/(0-1)=-1\) at \(0\)? Compute: at \(0\): \(\lim z f=1/( -1)=-1\); at \(1\): \(\lim(z-1)f=1/1=1\); sum \(0\) \(\Rightarrow\) integral \(0\) by **stated general** (or Laurent annulus \(1<|z|<2\)... contour \(|z|=2\) termwise in annulus \(|z|>1\): expansion \(1/z\cdot\frac1{z-1}=\sum_{n\ge1}z^{-n-1}\)... coefficient \(z^{-1}\): \(0\) — **proved** this case by annulus Laurent + circle termwise).

## Chapter summary

Singularity = principal part type (empty/finite/infinite). Residue \(=c_{-1}\). Circle integrals proved \(=2\pi i c_{-1}\) aggregated; general winding form **stated**. Pole residue formulas proved from Laurent.

## Independent exercises

### A. Fluency

- **11.01:** Classify \(1/z,\ 1/z^3,\ \sin z/z,\ e^{1/z}\) at \(0\).
- **11.02:** \(\operatorname{Res}(1/(z^2+1),i)\): \(1/(2i z)|_{z=i}\)... formula \(\lim(z-i)/(z^2+1)=1/(z+i)|_i=1/(2i)=-i/2\).
- **11.03:** \(\oint_{|z|=1}dz/(z^2+1)\): poles \(\pm i\) on contour! Integral improper/undefined as contour integral (singularities on path) — correct response: hypothesis fails (contour must avoid poles). Value via larger contour \(|z|=2\): residues sum \(-i/2+i/2=0\).
- **11.04:** Pole order of \(\tan z\) at \(\pi/2\): \(1\) (\(\cos\) simple zero reciprocal).
- **11.05:** \(\operatorname{Res}(\cot z,0)=1\) (Laurent leading \(1/z\) Ch. 10 Ex. 10.14).
- **11.06:** Essential example \(\sin(1/z)\) Laurent infinite principal (substitute series).

### B. Understanding

- **11.07:** Prove circle residue computation termwise (§11.2) — where uniform convergence on contour used.
- **11.08:** Removable \(\iff\) bounded near (sketch §11.1) — both directions ideas.
- **11.09:** Winding: contour twice around pole doubles integral (**stated** general theorem; circle twice parametrisation direct: \(\gamma\) double lap integral \(2\times\)).

### C. Error analysis

- **11.10:** Student: residue at pole order \(m\) is lowest coefficient \(c_{-m}\). Correct: \(c_{-1}\) always.
- **11.11:** Student applies residue theorem with pole *on* contour. Correct: hypothesis fails.

### D. Applications

- **11.12:** Compute \(\oint_{|z-1|=2}\frac{dz}{z^2+1}\) via residues (poles \(\pm i\) both inside since \(|i-1|=|-i-1|=\sqrt2<2\); general residue theorem **stated** §11.2, flagged).
- **11.13:** \(\operatorname{Res}\bigl(\frac{z}{(z-1)^2},1\bigr)\): \((z-1)^2f=z\), derivative \(1\Rightarrow1\).
- **11.14:** \(\sum\) all residues finite for rational \(f\) with decay \(O(1/z^2)\): total \(0\) including \(\infty\) **stated** rule — example \(1/(z^2+1)\) residues sum \(0\) ✓ consistent.

### E. Transfer and review

- **11.15:** \(\oint_{|z|=1}\frac{\sin z}{z^2}dz\): residue at \(0\): Laurent \(\sin z/z^2=1/z-z/6+\cdots\) \(\Rightarrow1\) \(\Rightarrow2\pi i\).
- **11.16:** Double pole formula usage: \(\operatorname{Res}(e^z/z^3,0)\): coeff \(z^2/2!\) in \(e^z\) = \(1/2\).
- **11.17:** \(\infty\) residue: \(f=1/z^2\): Res\(_0=0\), decay gives Res\(_\infty=0\)? Sum-zero **stated**: \(0+0=0\) ✓ compute Laurent at \(\infty\): \(1/z^2\) has no \(1/z\) term \(\Rightarrow\) consistent.
- **11.18:** Casorati (**stated**): essential image dense. Picard (**named stronger**): takes every value infinitely often with at most one exception.

### F. Optional challenge

- **11.19:** Residue at essential singularity via contour integral definition \(c_{-1}\) still works (coefficient formula Ch. 10) — example \(e^{1/z}\): Res \(=1\) (coefficient of \(1/z\) is \(1/1!=1\)). Contour integral \(2\pi i\) on small circle **proved** termwise annulus.
- **11.20:** Argument principle preview (**stated** Ch. 15): \(\frac1{2\pi i}\oint f'/f=N-P\) counting zeros minus poles. Named here, precise Ch. 15.

<!-- SOLUTIONS -->

**11.R1** All \(c_n=0\) for \(n<0\).

**11.R2** Lowest principal power \((z-a)^{-m}\), \(c_{-m}\ne0\).

**11.R3** Yes coefficient \(1\): \(\oint=2\pi i\).

**11.G1** \(1\) both ways.

**11.G2** Integral \(0\) annulus proof as stated (general winding licence not needed).

**11.01** Pole1, pole3, removable, essential.

**11.02** \(-i/2\).

**11.03** Undefined on that contour; larger contour \(0\) as stated.

**11.04** Order \(1\): \(\tan z=\sin/\cos\), \(\cos\) simple zero at \(\pi/2\) (derivative \(-\sin=-1\ne0\)), reciprocal pole order \(1\) (**proved**).

**11.05** \(1\).

**11.06** Infinite principal substitute.

**11.07** §11.2 termwise on circle strictly inside annulus (uniform convergence compact contour licence §10.2 **stated-sketch**).

**11.08** §11.1 sketches (bounded Taylor part on smaller disc; unbounded principal lowest term dominates as \(z\to a\) — **sketch** modulus estimates flagged).

**11.09** Double lap parametrisation \(0\le t\le4\pi\) integral doubles (**proved** direct); general winding **stated**.

**11.10** Correction \(c_{-1}\) definition.

**11.11** Contour must avoid singularities (integral undefined if \(f\) blows up on path in ordinary sense).

**11.12** Sum \(1/(2i)-1/(2i)=0\) (**stated general** flagged; both poles simple inside).

**11.13** \(1\).

**11.14** Sum-zero **stated** rule consistency.

**11.15** \(2\pi i\).

**11.16** \(1/2\).

**11.17** Consistent \(0\).

**11.18** Casorati **stated**, Picard **named**.

**11.19** Res \(1\), integral \(2\pi i\) small circle annulus termwise.

**11.20** Argument principle named preview Ch. 15 **stated**.
