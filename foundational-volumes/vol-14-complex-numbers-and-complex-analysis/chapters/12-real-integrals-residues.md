# 12. Evaluation of Real Integrals by Residues

**Starting point:** Residue theorem (Ch. 11, general form **stated**, circle case proved).

**Destination:** Evaluate standard real integrals by contour closure, keyhole, and indentation — with decay/branch hypotheses checked every time.

## Readiness check

- **12.R1:** Jordan arc estimate: large semicircle \(|ze^{...}|\) decay needed for closing contours.
- **12.R2:** \(\int_{-\infty}^{\infty}dx/(x^2+1)=\pi\) via residues preview (poles \(\pm i\)).
- **12.R3:** Keyhole contour for \(\int_0^\infty x^{a}/(1+x)\) flavour: branch of \(x^a\)?

## 12.1 Closing contours (Jordan lemma, stated with use conditions)

**Jordan's lemma (stated without proof).** If \(g(z)\to0\) uniformly as \(|z|\to\infty\) in upper half-plane and \(e^{imz}\) (\(m>0\)) factor, arc integral over large semicircle \(\to0\). **Rational closing (proved estimate here):** if \(f=P/Q\) rational with \(\deg Q\ge\deg P+2\), large arc \(\to0\) by ML bound \(O(R\cdot R^{\deg P-\deg Q})\to0\) (**proved** estimate). Semicircle contour positively oriented: real segment \([-R,R]\) left→right, arc \(R\to -R\) through upper half-plane back.

:::figure closing-contour
Rectangle/semicircle closing pattern (rectangle shown): real integral on base, vanishing sides/arc, residues inside give value. Orientation CCW throughout; arc contribution limit \(0\) checked per integral.
:::

### Worked example: \(\int_{-\infty}^{\infty}\frac{dx}{x^2+1}=\pi\) (proved by closing)

\(f=1/(z^2+1)\), poles \(\pm i\), upper half-plane residue at \(i\): \(1/(2i)=-i/2\). Large semicircle \(R>1\): arc \(\le\pi R/(R^2-1)\to0\) (ML: \(|f|\le1/(R^2-1)\) on arc, length \(\pi R\) — **proved**). Residue theorem (**stated general** Ch. 11) \(\Rightarrow\) integral \(=2\pi i(-i/2)=\pi\). Licence flagged: general residue theorem **stated**; arc estimate proved.

## 12.2 Keyhole and indented contours

**Keyhole:** for \(\int_0^\infty x^{a-1}/(\ldots)\) with \(0<a<1\) flavour: branch \(\exp(a\operatorname{Log}z)\) slit along positive real axis (keyhole around cut), big/small circles vanish under stated decay (\(0<a<1\) ensures...), two sides of cut differ factor \(e^{2\pi ia}\) giving \((1-e^{2\pi ia})\int_0^\infty=\text{residues}\) — algebra **given**, contour vanishing estimates **stated** with decay hypotheses (flagged). Result \(\int_0^\infty\frac{x^{a-1}}{1+x}dx=\pi/\sin(\pi a)\) for \(0<a<1\) (**derived modulo stated estimates**).

**Indentation:** pole on real contour \(\Rightarrow\) small semicircle bypass: contribution tends to a half-residue \(\mp i\pi\times\)Res with sign by direction (\(-i\pi\)Res for the clockwise above-pole bypass used below) under stated limits (**stated lemma**; principal value \(\operatorname{PV}\int\) = symmetric limit **defined** Vol. 11 Ex. 14.20). Convention in this book: indent *above* the pole (small semicircle in the upper half-plane, traversed clockwise from angle \(\pi\) to \(0\)), whose contribution tends to \(-i\pi\,\mathrm{Res}\). Hence, when the large arc vanishes, \(\operatorname{PV}\int_{-\infty}^{\infty}f = 2\pi i\sum_{Im>0}\mathrm{Res} + i\pi\sum_{Im=0}\mathrm{Res}\) (upper-indentation convention, **stated**). Indenting below instead flips the sign of the half-residue term.

### Boundary cases and a second worked example

**Second worked example (closing downward for \(e^{-iz}\)).** \(\int_{-\infty}^{\infty}\frac{\cos x}{x^2+1}dx\) done with upper closure (12.G2). For \(\int\frac{e^{-ix}}{x^2+1}\)... real cos integral via lower closure: \(e^{-iz}\) decays in lower half-plane (\(|e^{-iz}|=e^{\operatorname{Im}z}\to0\) as \(\operatorname{Im}z\to-\infty\): Jordan \(m=-1\) lower, **stated** §12 Ex. 12.08). Lower contour clockwise-positive? Careful: closing below traversed clockwise gives minus sign: residue at \(-i\): \(e^{-i(-i)}/(-2i)=e^{-1}/(-2i)\); contour (real left→right, arc right→left through lower) is clockwise: integral \(=-(2\pi i)\cdot\)Res \(=-2\pi i\cdot e^{-1}/(-2i)=\pi/e\) ✓ same answer, sign bookkeeping **shown** — orientation errors are caught by re-deriving signs, as here.

**Boundary cases.** (i) \(\deg\) difference \(<2\): arc may not vanish (Ex. 12.02). (ii) Keyhole \(a\to0^+\): integral \(\int dx/(1+x)\) diverges at \(\infty\) (log) — \(a>0\) essential; \(a\to1^-\): divergence at \(0\) for \(x^{a-1}\) integrable borderline. (iii) Indentation sign convention (Ex. 12.17 flagged trap): always state bypass direction. (iv) \(\sin x/x\) Fresnel-flavour improper convergence needs Dirichlet (**stated** Vol. 11 pattern), contour gives PV value \(\pi\) (12.06).

### Guided practice

- **12.G1:** \(\int_{-\infty}^{\infty}\frac{dx}{x^2+4}=\pi/2\): pole \(2i\) residue \(1/(4i)\): \(2\pi i/(4i)=\pi/2\) ✓ (arc decay as worked example pattern).
- **12.G2:** \(\int_{-\infty}^{\infty}\frac{\cos x}{x^2+1}dx=\pi/e\): close upper with \(e^{iz}/(z^2+1)\), Jordan **stated** ( \(m=1>0\)), residue at \(i\): \(e^{i\cdot i}/(2i)=e^{-1}/(2i)\); \(2\pi i\times= \pi/e\); real part = cos integral (sin part odd \(\Rightarrow0\) — argument given).

## Chapter summary

Close contours when decay allows (ML/Jordan stated), keyhole for branch powers \(0<a<1\) (estimates stated), indent for on-contour poles (half-residues stated). Every evaluation lists: poles enclosed, branch, decay check, orientation.

## Independent exercises

### A. Fluency

- **12.01:** \(\int_{-\infty}^{\infty}dx/(x^2+9)=\pi/3\) (pole \(3i\) residue \(1/(6i)\)).
- **12.02:** \(\int_{-\infty}^{\infty}\frac{x\,dx}{x^2+1}\) diverges (odd \(\log\) growth) — closing fails decay \(\deg\) diff \(1\): correct diagnosis via antiderivatives \(\tfrac12\ln(x^2+1)\) symmetric limit \(0\) is PV only, improper diverges (Vol. 11 Ex. 14.20 pattern).
- **12.03:** \(\int_{-\infty}^{\infty}e^{-x^2}\)... Gaussian via residues? No (entire, no decay closing standard) — state not by residues (named other methods).
- **12.04:** \(\int_0^\infty\frac{dx}{1+x^2}=\pi/2\) half of worked example (even integrand).
- **12.05:** Keyhole result at \(a=1/2\): \(\int_0^\infty\frac{dx}{\sqrt{x}(1+x)}=\pi\) (\(\pi/\sin(\pi/2)\)).
- **12.06:** \(\int_{-\infty}^{\infty}\frac{\sin x}{x}dx=\pi\): close \(e^{iz}/z\) in the upper half-plane, indenting above the pole at \(0\) (§12.2 convention). The PV formula gives \(\operatorname{PV}\int e^{ix}/x\,dx = i\pi\cdot\mathrm{Res}(e^{iz}/z,0)=i\pi\) (no poles with \(Im>0\); correction term \(+i\pi\) for the on-contour pole). Real part is \(\operatorname{PV}\int\cos x/x\,dx=0\) (odd integrand); imaginary part is \(\int\sin x/x\,dx=\pi\). (Licences: Jordan **stated**, indentation **stated**.)

### B. Understanding

- **12.07:** Why \(\deg\) difference \(\ge2\) needed for rational arcs (ML estimate).
- **12.08:** Jordan conditions: \(m>0\) closes upper; \(m<0\) lower half-plane (state).
- **12.09:** Keyhole factor \(1-e^{2\pi ia}\): branch values above/below cut differ — explain with \(\operatorname{Log}\) slit positive axis convention alternate cut (state convention: cut along positive real axis for keyhole, Arg in \((0,2\pi)\) flavour — **stated convention for this section**).

### C. Error analysis

- **12.10:** Student closes contour for \(\int x/(x^2+1)\) claiming \(\pi i\) residue sum. Correct: arc does not vanish; improper diverges (12.02).
- **12.11:** Student uses keyhole with \(a=2\) (outside \(0<a<1\)). Correct: decay/factor \(1-e^{2\pi ia}=0\) degeneracy; hypotheses fail.

### D. Applications

- **12.12:** \(\int_{-\infty}^{\infty}\frac{dx}{(x^2+1)^2}= \pi/2\): double pole \(i\) residue: derivative formula: \(f=1/(z+i)^2(z-i)^2\); Res at \(i\) \(=\frac{d}{dz}(z+i)^{-2}|_i=-2(2i)^{-3}=-2/(-8i)=1/(4i)\)? Compute carefully: \((2i)^3=8i^3=-8i\); \(-2/(-8i)=1/(4i)=-i/4\). Times \(2\pi i\): \(\pi/2\) ✓ (modulo stated general residue).
- **12.13:** \(\int_0^\infty\frac{\sin x}{x}dx\) restated (12.06) with PV language.
- **12.14:** \(\int_{-\infty}^{\infty}\frac{\cos2x}{x^2+1}dx=\pi/e^2\): Jordan \(m=2\), residue \(e^{2i\cdot i}/2i=e^{-2}/2i\)\(\Rightarrow\pi/e^2\).

### E. Transfer and review

- **12.15:** Rational closing general: \(\int f=P/Q\) deg diff \(\ge2\) \(=2\pi i\sum_{upper}\mathrm{Res}\) (**stated** via arc proved + residue **stated**).
- **12.16:** \(\int_{-\infty}^{\infty}\frac{dx}{x^4+1}\): poles upper \(e^{i\pi/4},e^{3i\pi/4}\); residues \(1/(4z^3)\) each: sum \(2\pi i[\ldots]=\pi/\sqrt2\) (**stated** computation: \(1/(4e^{3i\pi/4})+1/(4e^{9i\pi/4})\)-type sum evaluated in solution).
- **12.17:** PV \(\int_{-\infty}^{\infty}dx/x=0\) symmetric (**defined**), improper diverges both sides (Vol. 11) — indentation gives \(0\) PV consistently (**stated** formula: no upper poles, on-contour Res \(1\) at \(0\) for \(1/z\): \(-\pi i\)... discrepancy? \(1/z\) PV integral is \(0\) real; formula \(2\pi i\sum_{up}-\pi i\sum_{on}= -\pi i\): imaginary part from upper semicircle... indent direction convention flips: state convention carefully: bypass *above* pole excludes it... Honest note: indentation formulas are sign-convention-sensitive; this exercise flags convention must match bypass direction (above: contour goes over pole, pole excluded, contribution \(+i\pi\)Res... final PV formula in solution with convention fixed). Flagged as convention trap.
- **12.18:** \(\int_0^\infty\frac{\ln x}{1+x^2}dx=0\): odd under \(x\leftrightarrow1/x\) substitution (**proved** real substitution, no residues needed) — named trick; value \(0\) (improper convergence at both ends checked \(|\ln x|/x^2\) decay — **sketch**).

### F. Optional challenge

- **12.19:** \(\int_0^\infty x^{a-1}/(1+x)\,dx\) general \(0<a<1\) derivation outline (keyhole algebra given, estimates **stated**) — reproduce factor step.
- **12.20:** Residue at infinity closing (**stated** Ch. 11): large contour integral \(=\) \(-2\pi i(\text{sum finite residues})\) when decay \(O(1/z^2)\)... state precise **stated** rule and verify \(1/(z^2+1)\) sum zero incl \(\infty\).

<!-- SOLUTIONS -->

**12.R1** ML/Jordan decay (§12.1).

**12.R2** \(\pi\) preview worked example.

**12.R3** Branch \(\exp(a\log)\) slit positive axis convention §12.2.

**12.G1** \(\pi/2\).

**12.G2** \(\pi/e\) (Jordan **stated**, odd-sin argument given).

**12.01** \(2\pi i\cdot1/(6i)=\pi/3\).

**12.02** Diverges proper; PV \(0\) (symmetric log cancel). Closing arc \(\sim\pi R/(R)\) not \(\to0\): licence fails.

**12.03** Not residue-evaluable by closing (entire \(e^{-z^2}\) grows in imaginary directions; Gaussian value \(\sqrt\pi\) **stated** from real methods).

**12.04** \(\pi/2\) even half.

**12.05** \(\pi/\sin(\pi/2)=\pi\) keyhole formula modulo stated estimates.

**12.06** \(\pi\) via stated indentation (PV formula convention as in §12.2; Im extraction).

**12.07** Arc bound \(O(R^{\deg P-\deg Q+1})\to0\) iff diff \(\ge2\).

**12.08** \(e^{imz}\) decays upper for \(m>0\) (\(|e^{imz}|=e^{-m\operatorname{Im}z}\)); lower for \(m<0\).

**12.09** Convention §12.2: cut positive axis, values above cut \(\arg0\), below \(\arg2\pi\): factor \(e^{2\pi ia}\) below vs \(1\) above (orientation bookkeeping stated).

**12.10** Correction 12.02.

**12.11** \(a=2\): integral \(\int x/(1+x)\) diverges at \(\infty\) anyway; keyhole hypotheses (\(0<a<1\) for \(x^{a-1}/(1+x)\) convergence at \(\infty\) needs \(a<1\)...) fail.

**12.12** \(\pi/2\) computation as stated.

**12.13** Restated \(\pi\) (12.06) PV language: \(\int\sin x/x\) converges improper (Dirichlet **stated** Vol. 11 flavour), equals PV.

**12.14** \(\pi/e^2\) Jordan \(m=2\) (stated licence).

**12.15** General rational formula **stated** (arc proved, residues stated general).

**12.16** Residues: at \(z_k^4=-1\), \(\mathrm{Res}=1/(4z_k^3)=-z_k/4\) (since \(z_k^4=-1\Rightarrow1/z_k^3=-z_k\)). Upper roots \(z_1=e^{i\pi/4},z_2=e^{3i\pi/4}\): sum \(=-(z_1+z_2)/4=-(i\sqrt2)/4\) (cos parts cancel \(\frac{\sqrt2}{2}-\frac{\sqrt2}{2}=0\), sin sum \(\sqrt2\)). Integral \(=2\pi i\cdot(-i\sqrt2/4)=\pi\sqrt2/2=\pi/\sqrt2\) ✓ (**stated general residue** licence).

**12.17** Convention (§12.2): indent above the pole (small clockwise semicircle, contribution \(\to-i\pi\,\mathrm{Res}\)), so \(\operatorname{PV}\int = 2\pi i\sum_{up}\mathrm{Res} + i\pi\sum_{on}\mathrm{Res}\) *when the large arc vanishes*. For \(f(z)=1/z\) alone that hypothesis fails: the large upper semicircle contributes \(\int\frac{dz}{z}\to i\pi\) (no decaying exponential factor), the small indent contributes \(-i\pi\), and the enclosed-residue total is \(0\) (pole excluded by the indent), giving \(\operatorname{PV}\int dx/x + i\pi - i\pi = 0\), i.e. PV \(=0\) ✓ consistent with oddness. Lesson: never quote an indentation contribution without checking the large arc.

**12.18** Substitution \(x=1/t\) on \([1,\infty)\) part equals \(-[0,1]\) part; convergence: near \(\infty\) \(|\ln x|/x^2\) integrable (comparison \( \ln x<x^{1/2}\)... **sketch**), near \(0\) \(\ln x\) integrable (Vol. 11 improper). Sum \(0\). **Proved modulo comparison sketch.**

**12.19** Keyhole algebra (cut along positive axis, Arg \(\in(0,2\pi)\)): the two sides give \((1-e^{2\pi ia})I\); big/small circles vanish (**stated estimates**, \(0<a<1\)). The pole is at \(z=-1\) (Arg \(\pi\) on this branch): \(\mathrm{Res}=e^{(a-1)\cdot i\pi}=-e^{i\pi a}\) (since \(z^{a-1}\) at \(z=-1\) is \(e^{(a-1)i\pi}\)). Hence \((1-e^{2\pi ia})I=2\pi i\cdot(-e^{i\pi a})\), and \(-e^{i\pi a}/(1-e^{2\pi ia})=-1/(e^{-i\pi a}-e^{i\pi a})=1/(2i\sin\pi a)\); times \(2\pi i\) gives \(I=\pi/\sin(\pi a)\). (Algebra shown; estimates flagged.)

**12.20** Res\(_\infty\) rule **stated** Ch. 11; verification sum: finite residues \(\mp i/2\) sum \(0\), Res\(_\infty=0\) for \(1/(z^2+1)\) (Laurent at \(\infty\) \(z^{-2}-z^{-4}+\cdots\) no \(z^{-1}\)) consistent.
