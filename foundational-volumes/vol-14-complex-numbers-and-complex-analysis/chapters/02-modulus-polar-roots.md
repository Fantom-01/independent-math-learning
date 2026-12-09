# 2. Modulus, Polar Form, and Roots of Unity

**Starting point:** Complex arithmetic (Ch. 1).

**Destination:** Write \(z=re^{i\theta}\), multiply/divide in polar form, extract all \(n\)th roots, and place roots of unity geometrically.

## Readiness check

- **2.R1:** \(|3+4i|\) and its angle in \([0,2\pi)\) approx?
- **2.R2:** \((2e^{i\pi/3})(3e^{i\pi/6})\) in polar?
- **2.R3:** Solve \(z^3=1\) guessing cube roots geometrically.

## 2.1 Polar form and De Moivre (proved)

\(z=r(\cos\theta+i\sin\theta)=re^{i\theta}\), \(r=|z|\ge0\), \(\theta=\arg z\) modulo \(2\pi\). Multiplication adds angles (**proved** by \(\cos/\sin\) addition formulas from Vol. 7, **stated** here): \(r_1e^{i\theta_1}r_2e^{i\theta_2}=r_1r_2e^{i(\theta_1+\theta_2)}\). De Moivre: \((re^{i\theta})^n=r^n e^{in\theta}\) (induction from multiplication). Division subtracts angles.

:::figure polar-form
\(z=2+1.2i\) with modulus ray, real/imag projections \(x=r\cos\theta,\ y=r\sin\theta\), angle arc \(\theta=\arctan(1.2/2)\). Computed coordinates.
:::

**\(n\)th roots (proved).** \(z^n=w=re^{i\phi}\): \(r=w^{1/n}\) (real positive), angles \(\theta_k=(\phi+2\pi k)/n,\ k=0,\dots,n-1\). Exactly \(n\) distinct roots, vertices of regular \(n\)-gon. Square root existence (Ch. 1 preview) is \(n=2\) case.

:::figure roots-of-unity
Sixth roots of unity on unit circle at angles \(k\pi/3\), computed \((\cos k\pi/3,\sin k\pi/3)\). Regular hexagon vertices; \(1\) highlighted.
:::

### Worked example: cube roots of \(-8\)

\(-8=8e^{i\pi}\): roots \(2e^{i\pi/3}=1+i\sqrt3\), \(2e^{i\pi}= -2\), \(2e^{i5\pi/3}=1-i\sqrt3\). Check first: \((1+i\sqrt3)^3\) modulus \(8\), angle \(3\cdot\pi/3=\pi\) ✓.

### Boundary cases and a second worked example

**Second worked example (roots via one root times unity roots).** Solve \(z^4=-16\) by factoring polar: modulus \(2\), angles \((\pi+2\pi k)/4=\pi/4,3\pi/4,5\pi/4,7\pi/4\). Cartesian: \(2e^{i\pi/4}=\sqrt2+i\sqrt2\), \(2e^{3i\pi/4}=-\sqrt2+i\sqrt2\), and negatives. Check one: \((\sqrt2+i\sqrt2)^2=2i\sqrt2\)-type: \((a+ia)^2=2ia^2=2i\cdot2=4i\) with \(a=\sqrt2\), then \((4i)^2=-16\) ✓. The "one root \(\times\) roots of unity" description (Ex. 2.20) generates all four by multiplying modulus-\(1\) fourth roots \(e^{ik\pi/2}\).

**Boundary cases.** (i) \(z=0\) has no polar angle: \(r=0\), \(\theta\) arbitrary/undefined — polar form statements assume \(z\ne0\). (ii) Principal argument in \((-\pi,\pi]\) vs \([0,2\pi)\): same point, different representatives; De Moivre unaffected modulo \(2\pi\). (iii) \(|z|^2=z\bar z\) needs conjugate (Ch. 1), not \(z^2\): \(|i|^2=1\ne i^2=-1\). (iv) \(n\)th root of \(0\) is \(0\) only (multiplicity \(n\) as root of \(z^n=0\)).

### Guided practice

- **2.G1:** Polar form of \(-1+i\): \(r=\sqrt2,\ \theta=3\pi/4\).
- **2.G2:** \((1+i)^4\) via polar: \((\sqrt2)^4e^{i\pi}=-4\). Verify directly \((2i)^2=-4\).

## Chapter summary

Polar multiplication = moduli multiply, angles add. \(n\)th roots: \(n\) values equally spaced. Argument is modulo \(2\pi\) — branch choice postponed to Ch. 4, where it becomes load-bearing.

## Independent exercises

### A. Fluency

- **2.01:** Polar \( -3i\): \(r,\theta\in[0,2\pi)\).
- **2.02:** \((5e^{i0.7})(2e^{-i1.1})\) polar product angle (principal mod \(2\pi\) state).
- **2.03:** Square roots of \(i\).
- **2.04:** Cube roots of \(8\).
- **2.05:** \((e^{i\pi/4})^8\).
- **2.06:** \(|{-1+i}|^{10}\) via De Moivre magnitude.

### B. Understanding

- **2.07:** Prove De Moivre by induction from angle addition.
- **2.08:** Why exactly \(n\) roots: angles \((\phi+2\pi k)/n\) distinct mod \(2\pi\) for \(k<n\), repeat after.
- **2.09:** Argument multivaluedness: \(\arg(zw)=\arg z+\arg w \bmod 2\pi\) only (**stated warning** for principal Arg Ch. 4).

### C. Error analysis

- **2.10:** Student claims the principal square root satisfies \(\sqrt{z^2}=z\) for all \(z\). Refute with \(z=-1\) (principal \(\sqrt{(-1)^2}=\sqrt1=1\ne-1\)), and state the correct branch-dependent formula.
- **2.11:** Student adds angles without mod \(2\pi\) reduction giving \(\theta=7\pi/4\) vs principal \(- \pi/4\) confusion. Explain equivalence.

### D. Applications

- **2.12:** \((1+i)^{20}\): polar \((\sqrt2)^{20}e^{i5\pi}=1024\cdot(-1)=-1024\).
- **2.13:** Fourth roots of \(-16\) list polar.
- **2.14:** \(z=e^{i\theta}\) on unit circle: \(\bar z=1/z=e^{-i\theta}\).

### E. Transfer and review

- **2.15:** Division in polar: \((6e^{i2})/(3e^{i0.5})=2e^{i1.5}\).
- **2.16:** Sum of roots of unity \(\sum_{k=0}^{n-1}\omega^k=0\) (\(n>1\), \(\omega=e^{2\pi i/n}\)): geometric series \(( \omega^n-1)/( \omega-1)=0\) — prove via factorisation.
- **2.17:** \(|z^n|=|z|^n\) polar corollary.
- **2.18:** Roots of \(z^2-2z+2=0\): \(1\pm i\) polar \(\sqrt2e^{\pm i\pi/4}\).

### F. Optional challenge

- **2.19:** Primitive roots: \(\omega^k\) primitive iff \(\gcd(k,n)=1\) (order \(n\)) — prove cycle length divides \(n\), equality iff coprime (number theory ingredient **stated** from Vol. 4).
- **2.20:** Regular polygon vertices \(a+re^{i(\theta_0+2\pi k/n)}\): centre/rotation description — state all roots of \(w\) as coset \(\{z_0\omega^k\}\).

<!-- SOLUTIONS -->

**2.R1** \(5\); angle \(\arctan(4/3)\approx0.927\) rad.

**2.R2** \(6e^{i\pi/2}=6i\).

**2.R3** \(1,e^{\pm2\pi i/3}\).

**2.G1** \(r=\sqrt{1+1}=\sqrt2\); point quadrant II: \(3\pi/4\).

**2.G2** \(-4\) both ways.

**2.01** \(r=3,\theta=3\pi/2\) (or \(-\pi/2\) mod).

**2.02** \(10e^{-i0.4}\); angle \(-0.4\) (principal \((-\pi,\pi]\) convention preview).

**2.03** \(i=e^{i\pi/2}\): roots \(e^{i\pi/4},e^{i5\pi/4}=\frac{\sqrt2}{2}(1+i),\ \frac{\sqrt2}{2}(-1-i)\).

**2.04** \(2,\ 2e^{\pm2\pi i/3}=-1\pm i\sqrt3\).

**2.05** \(e^{i2\pi}=1\).

**2.06** \((\sqrt2)^{10}=32\).

**2.07** Induction: base angle addition; step multiply angle adds \(\theta\) (**stated** trig addition formulas Vol. 7).

**2.08** Distinct angles in \([0,2\pi)\) for \(k=0,\dots,n-1\); step \(2\pi/n\); \(k=n\) repeats \(k=0\) angle mod \(2\pi\).

**2.09** Equality mod \(2\pi\) safest form; principal values can differ by \(2\pi\) (Ch. 4 warning).

**2.10** Counterexample as stated; branch care.

**2.11** Angles differing \(2\pi\) same point; principal range selects representative.

**2.12** \(-1024\).

**2.13** \(2e^{i\pi(2k+1)/4},\ k=0..3\): angles \(\pi/4,3\pi/4,5\pi/4,7\pi/4\), modulus \(2\).

**2.14** \(\bar z=e^{-i\theta}\) components; reciprocal modulus \(1\) same.

**2.15** \(2e^{1.5i}\).

**2.16** \((\omega-1)\sum\omega^k=\omega^n-1=0\) and \(\omega\ne1\) for \(n>1\) \(\Rightarrow\) sum \(0\).

**2.17** \(r^n\).

**2.18** Discriminant \(4-8=-4\), \(\sqrt{-4}=2i\) choice: \((2\pm2i)/2=1\pm i\); polar modulus \(\sqrt2\), angles \(\pm\pi/4\).

**2.19** Order of \(\omega^k\) is \(n/\gcd(k,n)\) (**stated** number-theory fact Vol. 4 applied) \(\Rightarrow\) primitive iff gcd \(1\).

**2.20** \(\{z_0\omega^k\}\): one root times all unity roots (multiplication by roots preserves \(n\)th power \(w\) since \((\omega^k)^n=1\)); count matches.
