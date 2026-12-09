# 7. Contour Integrals

**Starting point:** Analyticity basics (Ch. 6); parametrised curves (Vol. 10 flavour: piecewise \(C^1\)).

**Destination:** Define \(\int_\gamma f\,dz\) by parametrisation, compute standard contours, and use reparametrisation/orientation rules correctly.

## Readiness check

- **7.R1:** \(\gamma(t)=e^{it},\ 0\le t\le2\pi\): \(\gamma'(t)\)?
- **7.R2:** \(\int_\gamma dz\) for closed contour? (Endpoints difference.)
- **7.R3:** Reversing orientation changes sign: why?

## 7.1 Definition and computations (proved by parametrisation)

For piecewise \(C^1\) \(\gamma:[a,b]\to\mathbb{C}\), \(f\) continuous on trace:

\[
\int_\gamma f(z)\,dz=\int_a^b f(\gamma(t))\gamma'(t)\,dt
\]
(real integral of complex function = componentwise, Vol. 11). Parametrisation independence (**stated/sketched**: monotone reparametrisation substitution — proof via real substitution flagged). Reversal: \(\int_{\gamma^{\text{rev}}}=-\int_\gamma\) (**proved** substitution \(t\mapsto a+b-t\)).

**Length estimate (proved):** \(\bigl|\int_\gamma f\,dz\bigr|\le\max_\gamma|f|\cdot L(\gamma)\), \(L=\int|\gamma'|\) (triangle inequality for integrals).

:::figure contour-circle
Circle \(|z|=1.3\) CCW from \(1.3\): \(\gamma(t)=1.3e^{it}\). Orientation arrow shows positive (CCW) direction; clockwise would negate integrals.
:::

:::figure contour-rectangle
Rectangle contour CCW (bottom edge left→right, right edge up, top right→left, left edge down) — piecewise \(C^1\) closed contour; corners fine (finite corners allowed).
:::

### Worked example: \(\oint_{|z|=R}dz/z=2\pi i\) (proved)

\(\gamma=Re^{it}\): \(dz/z=\gamma'/\gamma\,dt=i\,dt\); integral \(\int_0^{2\pi}i\,dt=2\pi i\), any \(R>0\). Similarly \(\oint z^n dz=0\) for integer \(n\ne-1\) on centred circles (\( \int R^{n+1}ie^{i(n+1)t}dt=0\) oscillation — computation shown in exercises). \(\oint dz=0\) closed.

## 7.2 Contour independence flavour

Homotopic contours in domain of analyticity give same integral (**stated** via Cauchy Ch. 8). Segment integrals: \(\int_{[a,b]}f(z)dz\) along straight segment parametrised \(z=a+t(b-a)\).

### Boundary cases and a second worked example

**Second worked example (segment integral two ways).** \(\int_\gamma e^z dz\) along segment \(0\to1\) (real): parametrise \(z=t\): \(\int_0^1 e^t dt=e-1\). Along segment \(0\to i\) then… compare path \(0\to1\to1+i\) (upper route): \(\int_{[0,1]}e^zdz+\int_{[1,1+i]}e^zdz=(e-1)+e( e^{i}-1)\)-type second segment \(z=1+it\): \(\int_0^1 e^{1+it}i\,dt=e(e^{i}-1)\). Total \(\ne\) direct segment \(0\to1+i\) value \(e^{1+i}-1\)? Sum: \((e-1)+e(e^i-1)=e^{1+i}-1\) ✓ equal — antiderivative \(e^z\) path independence in this case (Cauchy Ch. 8 explains generally for analytic integrands; here direct computation **proved**).

**Boundary cases.** (i) Contour through a pole of \(f\): integral undefined (parametrised integrand blows up; improper/indented versions Ch. 12 separate). (ii) Reversal sign (7.04): clockwise \(\oint dz/z=-2\pi i\). (iii) Double lap doubles integral (parametrise \(0\le t\le4\pi\)). (iv) \(ML\) bound equality needs \(f(\gamma(t))\gamma'(t)\) constant argument (straight segment, aligned integrand) — bound usually strict, still useful for vanishing arcs (Ch. 12 **proved** rational case).

### Guided practice

- **7.G1:** \(\int_\gamma z\,dz\) along unit circle CCW: \(\int_0^{2\pi}e^{it}ie^{it}dt=\int ie^{2it}=0\). 
- **7.G2:** Segment \([0,1+i]\): \(\int z\,dz\) with \(z=t(1+i)\): \(\int_0^1 t(1+i)(1+i)dt=(1+i)^2/2=i\). Check antiderivative \(z^2/2\) endpoints: \((1+i)^2/2-0=i\) ✓ (FTC flavour Ch. 8).

## Chapter summary

Contour integral reduces to real parametrised integral. Orientation sign, parametrisation independence (flagged substitution proof), and \(ML\) bound are the working tools. Centred circle: only \(z^{-1}\) survives.

## Independent exercises

### A. Fluency

- **7.01:** \(\oint_{|z|=2}dz/z=2\pi i\) (any \(R\)).
- **7.02:** \(\oint_{|z|=1}z^2dz=0\).
- **7.03:** \(\int_{[0,2]}z\,dz=2\) (real segment antiderivative \(z^2/2\)).
- **7.04:** Clockwise unit circle \(\oint dz/z=-2\pi i\).
- **7.05:** \(\gamma(t)=t+it\) segment \(0\to1+i\), \(\int dz=(1+i)\).
- **7.06:** \(|\int_\gamma 1\,dz|\le L(\gamma)\) equality when straight... bound restated.

### B. Understanding

- **7.07:** Prove reversal sign (substitution).
- **7.08:** Prove \(ML\) bound idea (triangle inequality integral form — **stated** real version applied components... give sketch).
- **7.09:** Why corners allowed: piecewise \(C^1\) finite pieces, integrals add.

### C. Error analysis

- **7.10:** Student: \(\oint z^{-1}dz=0\) "no antiderivative globally." Correct: \(2\pi i\) — branch of log obstruction (Ch. 4 monodromy flavour). Antiderivative \(\log\) multivalued.
- **7.11:** Student drops \(\gamma'(t)\) factor. Correct parametrisation formula with worked circle: without factor you'd get \(\int dt\) wrong dimensionally.

### D. Applications

- **7.12:** \(\oint_{|z-2|=1}\frac{dz}{z-2}=2\pi i\) (shifted circle parametrisation \(2+e^{it}\)).
- **7.13:** \(\int_\gamma e^z dz\) segment \(0\to i\pi\): antiderivative \(e^z\): \(e^{i\pi}-1=-2\) (state antiderivative FTC Ch. 8 licence — formula checked by endpoint).
- **7.14:** Length unit circle \(L=2\pi\) (\(\int|ie^{it}|=2\pi\)).

### E. Transfer and review

- **7.15:** \(\oint z^n dz=0\ (n\ne-1)\) centred circles computation (\(\int_0^{2\pi}ie^{i(n+1)t}dt=0\) for \(n+1\ne0\)).
- **7.16:** Additivity: \(\int_{\gamma_1+\gamma_2}=\int_{\gamma_1}+\int_{\gamma_2}\) (concatenation definition).
- **7.17:** Parametrisation independence (**stated** monotone reparametrisation; proof substitution flagged).
- **7.18:** \(\int_\gamma f'(z)dz=f(\text{end})-f(\text{start})\) along \(C^1\) paths when \(f\) analytic (**stated** FTC for contours; proved Ch. 8 via Cauchy/antiderivative on convex domains sketch).

### F. Optional challenge

- **7.19:** Winding number (**defined**): \(n(\gamma,a)=\frac1{2\pi i}\oint_\gamma dz/(z-a)\in\mathbb{Z}\) for \(a\notin\) trace (**stated** integer — continuity argument omitted, flagged; computed circle \(=1\), reversed \(=-1\), two laps \(=2\) as exercises).
- **7.20:** Indented contour preview: small semicircle detours (Ch. 12) — orientation/bypass sign discipline named: indentations contribute half-residues in limits (**stated** flavour, proved Ch. 12 cases).

<!-- SOLUTIONS -->

**7.R1** \(ie^{it}\).

**7.R2** \(0\) (endpoints equal, \(\int\gamma'=0\)).

**7.R3** Substitution \(t\mapsto a+b-t\) flips \(dt\) sign (§7.1).

**7.G1** \(0\) computed.

**7.G2** \(i\) both ways (antiderivative licence checked Ch. 8).

**7.01** \(2\pi i\) worked example any \(R\).

**7.02** §7.1 pattern \(n=2\): integral \(\int ie^{3it}dt=0\) over period.

**7.03** \([z^2/2]_0^2=2\).

**7.04** Reversal of CCW: \(-2\pi i\).

**7.05** \(\int_0^1(1+i)dt=1+i\) (= endpoint difference for \(dz\)).

**7.06** \(M=1\), \(L\) length bound.

**7.07** Substitution proof sketch §7.1.

**7.08** \(|\int f\gamma'|\le\int|f||\gamma'|\le M\int|\gamma'|\) (real triangle inequality for integrals **stated** Vol. 11 pattern).

**7.09** Finite sum of integrals over pieces; corners measure-zero in \(t\).

**7.10** Correct \(2\pi i\); log branch obstruction explanation (Ch. 4).

**7.11** Formula includes \(\gamma'\) (§7.1); circle counterexample numbers.

**7.12** \(\gamma=2+e^{it}\), \(\gamma'/\gamma-2=i\): \(2\pi i\).

**7.13** \(-2\) via endpoint antiderivative (licence: \(e^z\) analytic everywhere, segment in domain — Ch. 8 convex antiderivative **sketched** there; endpoint computation here).

**7.14** \(2\pi\).

**7.15** Computation as stated.

**7.16** Definition concatenation sum.

**7.17** **Stated** reparametrisation independence.

**7.18** Contour FTC **stated** (proved Ch. 8 convex case sketch).

**7.19** Winding defined; integer claim **stated** (proof via lift argument principle Ch. 15 Vol. 13 flavour — flagged).

**7.20** Indentation named preview.
