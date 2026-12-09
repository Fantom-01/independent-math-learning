# 5. Trigonometric, Hyperbolic Functions, and Powers

**Starting point:** Exponential and principal log (Ch. 4).

**Destination:** Extend \(\sin,\cos,\sinh,\cosh\) to \(\mathbb{C}\) by series/formulas, define \(z^\alpha\) on a branch, and state domains precisely.

## Readiness check

- **5.R1:** Define \(\cos z\) via \((e^{iz}+e^{-iz})/2\) guess.
- **5.R2:** \(\sin(iy)\) in terms of \(\sinh y\)? (Guess \(i\sinh y\).)
- **5.R3:** Principal \(i^i=\exp(i\operatorname{Log}i)\): value modulus?

## 5.1 Sine and cosine (proved identities)

\[
\cos z=\frac{e^{iz}+e^{-iz}}2,\qquad \sin z=\frac{e^{iz}-e^{-iz}}{2i},
\]
equivalently power series \(\cos z=\sum(-1)^k z^{2k}/(2k)!\), \(\sin z=\sum(-1)^k z^{2k+1}/(2k+1)!\) (radius \(\infty\)). **Proved from exp series:** \(\cos(x+iy)=\cos x\cosh y-i\sin x\sinh y\) (expand \(e^{i(x+iy)}=e^{-y}e^{ix}\) etc. — computation shown). Identities \(\cos^2+\sin^2=1\), addition formulas hold for all \(z\) (**proved** by exp algebra as real case). Zeros: \(\sin z=0\iff z=k\pi\) (\(k\in\mathbb{Z}\)) — **proved**: \(\sin(x+iy)=\sin x\cosh y+i\cos x\sinh y=0\Rightarrow\) both parts \(0\); \(\sinh y=0\) or \(\cos x=0\) cases force \(y=0,\sin x=0\) (case analysis: if \(y\ne0\) then \(\cosh y>0\Rightarrow\sin x=0\) and \(\cos x=0\) from imag part divided by \(\sinh y\ne0\) — impossible simultaneously). Period \(2\pi\).

### Worked example: \(\cos(i)\)

\(\cos(i)=\cosh1\approx1.543\) real (formula with \(x=0,y=1\): \(\cos0\cosh1-i\sin0\sinh1\)). \(\sin(i)=i\sinh1\approx1.175i\). Unbounded on imaginary axis — real boundedness intuition fails (**proved** formulas).

## 5.2 Hyperbolic and powers

\(\sinh z=(e^z-e^{-z})/2,\ \cosh z=(e^z+e^{-z})/2\); \(\sinh(iz)=i\sin z\) etc. (**proved** exp algebra). Principal power on slit plane: \(z^\alpha=\exp(\alpha\operatorname{Log}z)\) (\(z\notin(-\infty,0]\)); integer powers agree everywhere (\(z\in\mathbb{C}\), with \(0^n\) conventions \(n>0\)). \(z^{1/n}\) principal branch (one root, slit domain) **stated** consistent with Ch. 2 roots (other roots other branches).

### Boundary cases and a second worked example

**Second worked example (solving \(\sin z=0\) by cases, complete).** \(\sin(x+iy)=\sin x\cosh y+i\cos x\sinh y=0\) requires \(\sin x\cosh y=0\) and \(\cos x\sinh y=0\). Since \(\cosh y\ge1>0\), first gives \(\sin x=0\), so \(\cos x=\pm1\ne0\); second then needs \(\sinh y=0\Rightarrow y=0\). Hence \(z=x=k\pi\) real exactly. **Proved.** Parallel: \(\cos z=0\Rightarrow y=0,\ x=\pi/2+k\pi\) (Ex. 5.03). Contrast real-only intuition: complex zeros are still real here, but values blow up off-axis (\(\sin iy=i\sinh y\)).

**Boundary cases.** (i) \(z^\alpha\) at \(z=0\): principal power \(\exp(\alpha\operatorname{Log}0)\) undefined (\(\operatorname{Log}0\) DNE); integer powers \(0^n=0\ (n>0)\) by algebra, \(0^0\) convention-dependent (excluded here). (ii) \(\cosh z=0\) at \(z=i\pi/2+k\pi i\) (Ex. 5.06 **proved** via \(e^{2z}=-1\)). (iii) \(\tan z\) poles exactly there (quotient \(\sinh/\cosh\) flavour Ch. 5). (iv) Principal \(z^{1/2}\) on slit plane vs two global square roots on \(\mathbb{C}\setminus\{0\}\): no continuous global branch (**stated** monodromy Ch. 4 Ex. 4.19 flavour).

### Guided practice

- **5.G1:** \(\sin(\pi/2+iy)\) formula: \(\sin(\pi/2)\cosh y=\cosh y\) real (compute via \(\sin(x+iy)=\sin x\cosh y+i\cos x\sinh y\) with \(\cos\pi/2=0\)).
- **5.G2:** Principal \(i^i\): \(\operatorname{Log}i=i\pi/2\), \(i\cdot i\pi/2=-\pi/2\), \(\exp(-\pi/2)=e^{-\pi/2}\approx0.208\) real positive. Other branches multiply \(\exp(-2\pi k)\) factors (branches \(\log_k\)) — state.

## Chapter summary

Trig/hyperbolic extend entire via exp; formulas \(\cos(x+iy)\) etc. proved; zeros of \(\sin\) exactly \(k\pi\). Powers need branch: principal \(z^\alpha\) on slit plane; integer powers global.

## Independent exercises

### A. Fluency

- **5.01:** \(\cos(2\pi i)=\cosh2\pi\) value approx (formula).
- **5.02:** \(\sinh(i\pi/2)=i\sin(\pi/2)=i\).
- **5.03:** Solve \(\cos z=0\): \(z=\pi/2+k\pi\) (from \(\cos z=-i\sin(z-\pi/2)\)... derive via exp or \(\cos(x+iy)=0\) case analysis parallel sin zeros — give argument).
- **5.04:** Principal \((-1)^{1/2}\) approach-from-above value: \(i\) (boundary flagged Ch. 4 convention).
- **5.05:** \(2^{1+i}\) principal: \(2\cdot2^{i}\)? Compute \(\exp((1+i)\ln2)=2e^{i\ln2}=2(\cos\ln2+i\sin\ln2)\).
- **5.06:** \(\tanh z=\sinh/\cosh\) poles where \(\cosh z=0\): \(z=i\pi/2+k\pi i\) (**stated** solve via exp \(e^{2z}=-1\)).

### B. Understanding

- **5.07:** Prove \(\cos(x+iy)\) formula (exp expansion steps).
- **5.08:** Why \(\sin\) zeros proof needs case analysis (both parts zero).
- **5.09:** Principal \(z^\alpha\) derivative \(\alpha z^{\alpha-1}\) on slit plane — forward Ch. 6 (statement only here).

### C. Error analysis

- **5.10:** Student: \(|\sin z|\le1\) on \(\mathbb{C}\). Refute \(\sin(iy)=i\sinh y\) unbounded as \(y\to\infty\).
- **5.11:** Student: \((-1)^{1/2}\) principal defined at cut point without side specification. Correct boundary convention (Ch. 4).

### D. Applications

- **5.12:** \(\cosh(x+iy)=\cosh x\cos y+i\sinh x\sin y\) derive (state derivation exp algebra).
- **5.13:** \(e^{z}\) growth on real vs imaginary: \(|e^{iy}|=1\), \(|e^y|=e^y\) contrast (modulus formula).
- **5.14:** Principal \(z^{3/2}\) at \(z=1\): \(1\); at \(z=i\): \(\exp(\tfrac32\cdot i\pi/2)=e^{3\pi i/4}\).

### E. Transfer and review

- **5.15:** Addition formula \(\sin(z+w)\) from exp definitions (**proved** algebra — sketch steps).
- **5.16:** \(\cos^2z+\sin^2z=1\) exp proof.
- **5.17:** \(\sinh z\) zeros \(ik\pi\) similarly (exp \(e^{2z}=1\)).
- **5.18:** Branches of \(z^{1/2}\): \(\exp(\tfrac12(\operatorname{Log}z+2\pi ik))\) \(k=0,1\) give two roots on slit plane overlapping domains...

### F. Optional challenge

- **5.19:** \(\Gamma\) flavour named only: Gamma function extension (**named**, no definitions proved). State why \(\Gamma\) beyond scope.
- **5.20:** \(z^z\) principal on slit plane: \(\exp(z\operatorname{Log}z)\); compute at \(z=1+i\) numeric form (modulus/angle via \(\exp\) formula in solution sketch).

<!-- SOLUTIONS -->

**5.R1** §5.1 definition.

**5.R2** \(i\sinh y\).

**5.R3** \(e^{-\pi/2}\) real (5.G2).

**5.G1** \(\cosh y\) as stated.

**5.G2** \(e^{-\pi/2}\approx0.2079\).

**5.01** \(\cosh(2\pi)\approx267.7\) huge growth visible.

**5.02** \(i\).

**5.03** \(\cos(x+iy)=\cos x\cosh y-i\sin x\sinh y=0\): if \(y\ne0\): \(\cos x=0\) and \(\sin x=0\) impossible; so \(y=0,\cos x=0\Rightarrow x=\pi/2+k\pi\). **Proved.**

**5.04** Limit from above \(i\); boundary convention flagged.

**5.05** As stated; numeric angle \(\ln2\approx0.693\) rad.

**5.06** \(\cosh z=0\iff e^{2z}=-1\iff2z=i\pi(2k+1)\) \(\Rightarrow z=i\pi(2k+1)/2\), **proved** by exp equation (4.03 pattern).

**5.07** \(e^{iz}=e^{-y}(\cos x+i\sin x)\), \(e^{-iz}=e^{y}(\cos x-i\sin x)\); average: \(\cos x\frac{e^y+e^{-y}}2-i\sin x\frac{e^y-e^{-y}}2\). ✓

**5.08** §5.1 case analysis.

**5.09** Statement forward Ch. 6.

**5.10** Unbounded \(\sinh\).

**5.11** Side-of-approach/boundary convention required.

**5.12** Analogous exp expansion: \(\cosh(x+iy)=\cosh x\cos y+i\sinh x\sin y\) (derive averaging \(e^{\pm(x+iy)}\)).

**5.13** \(|e^{iy}|=e^0=1\); \(|e^y|=e^y\).

**5.14** Values as stated (\(e^{3\pi i/4}=-\frac{\sqrt2}{2}+i\frac{\sqrt2}{2}\)).

**5.15** Exp algebra \((e^{i(z+w)}...)\) standard — **sketch**: expand definitions and collect; flagged routine algebra.

**5.16** \(\cos^2+\sin^2=\frac14[(e^{iz}+e^{-iz})^2-(e^{iz}-e^{-iz})^2]=1\) (since \((2i)^2=-4\) signs care — compute in solution: \(\sin^2=((e^{iz}-e^{-iz})/2i)^2=-(e^{iz}-e^{-iz})^2/4\); sum \(=1\).) ✓

**5.17** \(e^{2z}=1\Rightarrow2z=2\pi ik\).

**5.18** Two branches opposite signs square roots; slit plane each gives one root per \(z\) (sign flips with \(k\) parity).

**5.19** Gamma named only.

**5.20** \(z\operatorname{Log}z=(1+i)(\tfrac12\ln2+i\pi/4)\); \(\exp\) thereof — numeric form left as \(\exp(a+ib)=e^a(\cos b+i\sin b)\) with \(a,b\) computed: \(a=\tfrac12\ln2-\pi/4\approx-0.439\), \(b=\tfrac12\ln2+\pi/4\approx1.132\); value \(\approx e^{-0.439}(\cos1.132+i\sin1.132)\approx0.645(0.424+0.906i)\approx0.274+0.584i\). (Approx arithmetic flagged.)
