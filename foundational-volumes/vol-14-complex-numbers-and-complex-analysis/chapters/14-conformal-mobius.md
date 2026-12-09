# 14. Conformal Maps and Möbius Transformations

**Starting point:** Analyticity/CR (Ch. 6), transformations (Ch. 3), Riemann sphere preview (Ch. 16 statement here for maps).

**Destination:** Define conformality, compute Möbius maps, classify by fixed points **stated**, and extend to Riemann sphere with \(\infty\) conventions.

## Readiness check

- **14.R1:** \(f'(a)\ne0\) angle preservation idea: multiplication by \(f'(a)\) rotates infinitesimal vectors.
- **14.R2:** Möbius \(w=(az+b)/(cz+d)\), \(ad-bc\ne0\): inverse?
- **14.R3:** \(w=1/z\) on Riemann sphere: \(0\leftrightarrow\infty\).

## 14.1 Conformality (definition + CR link stated)

\(f\) **conformal at \(a\)** if analytic near \(a\) and \(f'(a)\ne0\): angle magnitude between curves preserved (oriented angles preserved by multiplication by complex \(f'(a)\) — **stated** geometric theorem; infinitesimal multiplication **proved** from derivative definition \(f(a+h)-f(a)=f'(a)h+o(h)\): tangent vectors multiply by \(f'(a)\) up to \(o\) — **sketched** limit argument). \(f(z)=z^2\) conformal except \(0\) (angles double at critical point — Fig. Ch. 6 computed grids).

:::figure mobius-circles
Möbius maps circles/lines to circles/lines (on sphere). Right image schematic placement for Cayley-type example — theorem exact, placement illustrative (caption flags).
:::

## 14.2 Möbius transformations (proved algebra + stated classification)

\(w=(az+b)/(cz+d)\), \(ad-bc\ne0\), on \(\mathbb{C}\) minus pole \(-d/c\) (value \(\infty\) on sphere). **Proved:** composition/inverse are Möbius (matrix multiplication \(\begin{pmatrix}a&b\\c&d\end{pmatrix}\) projectively — algebra shown); three point values determine map (**proved** cross-ratio: \(\frac{(w-w_1)(w_2-w_3)}{(w-w_3)(w_2-w_1)}\)... cross-ratio preserved (**proved** computation sketch: Möbius preserves cross-ratios by algebra); uniqueness by three points (cross-ratio determines fourth). **Circles theorem (stated with proof idea):** lines = circles through \(\infty\) on sphere; Möbius = compositions of translations, \(az\), inversion (decomposition **proved** algebra) each swap circles/lines cases (**stated** inversion case Ch. 3 Ex. 3.14 numeric + general proof sketched: equation substitution circles — **sketched**). Classification by fixed points (elliptic/hyperbolic/loxodromic/parabolic on sphere) **stated without proof** (dynamics beyond scope, Riemann mapping theorem **named**: simply connected proper subdomain \(\cong\) disk biholomorphic — **named only**).

### Worked example: Cayley map \(w=\frac{z-i}{z+i}\)

Upper half-plane \(\operatorname{Im}z>0\) \(\to\) unit disk \(|w|<1\) (**proved** modulus: \(|z-i|<|z+i|\iff\operatorname{Im}z>0\) by coordinates \(x^2+(y-1)^2<x^2+(y+1)^2\iff y>0\)). Real axis \(\to\) unit circle minus \(1\). Pole at \(-i\) (below), zero at \(i\). **Proved** elementary.

:::figure riemann-sphere
Riemann sphere schematic: plane \(+\) north pole \(\infty\); stereographic rays omitted (drawing limit flagged in caption), identification exact. Möbius maps extend continuously to sphere with \(w(\text{pole})=\infty\).
:::

### Boundary cases and a second worked example

**Second worked example (three-point determination, worked).** Find Möbius \(w\) with \(0\mapsto1,\ 1\mapsto\infty,\ \infty\mapsto0\). Pole at \(z=1\): form \(w=k/(z-1)\) (zero at \(\infty\) requires numerator degree \(<\) denominator: \(w\to0\) as \(z\to\infty\) ✓ any \(k\)). \(w(0)=k/(-1)=-k=1\Rightarrow k=-1\): \(w=-1/(z-1)=1/(1-z)\). Check \(w(\infty)=0\) limit ✓. Uniqueness is cross-ratio theorem (§14.2 **proved sketch**); construction here shows existence for this triple directly.

**Boundary cases.** (i) \(ad-bc=0\): degenerate constant (Ex. 14.11). (ii) Pole point maps to \(\infty\) on sphere; Möbius as sphere map bijective (**stated** extension). (iii) \(f'(a)=0\) critical points lose conformality (\(z^2\) at \(0\), angles double Fig. Ch. 6). (iv) Cayley boundary: real axis \(\to\) unit circle minus \(1\) (point \(1\) corresponds to \(\infty\) on sphere/domain boundary — **proved** modulus computation plus limit).

### Guided practice

- **14.G1:** Inverse of \(w=(z-1)/(z+1)\): solve \(w(z+1)=z-1\Rightarrow z=(1+w)/(1-w)\) same form (involution flavour).
- **14.G2:** \(w=1/z\) fixed points sphere: \(z=\pm1\) (and \(0\leftrightarrow\infty\) swapped) — sphere fixed points \(\pm1\) only (**proved** algebra \(z^2=1\)).

## Chapter summary

Conformal = analytic + \(f'\ne0\) (**stated** angle theorem, infinitesimal proof sketched). Möbius: algebra/composition/cross-ratio proved; circles-to-circles sketched/stated inversion step; classification + Riemann mapping **stated/named**. Cayley disk/half-plane proved elementarily.

## Independent exercises

### A. Fluency

- **14.01:** \(f(z)=e^z\) conformal everywhere (\(f'=e^z\ne0\)) — exp grid Fig. Ch. 4 angles preserved.
- **14.02:** \(z^2\) at \(0\) not conformal (\(f'=0\)); elsewhere conformal.
- **14.03:** Translation/rotation/scaling \(az+b,\ a\ne0\) conformal (similarities Ch. 3).
- **14.04:** \(w=1/z\) conformal on \(\mathbb{C}\setminus0\) (\(f'=-1/z^2\ne0\)).
- **14.05:** Cayley inverse direction: disk \(\to\) half-plane (solve \(z=i(1+w)/(1-w)\)-type formula — derive).
- **14.06:** Möbius determined by \(0\mapsto\infty,\ 1\mapsto0,\ \infty\mapsto1\): solve trial \(w=k(z-1)/z\); \(z=\infty\Rightarrow w=k=1\): \(w=(z-1)/z\).

### B. Understanding

- **14.07:** Cross-ratio invariance computation sketch (Möbius difference quotients telescope factors \((ad-bc)\)).
- **14.08:** Why third point determines: cross-ratio equation linear fractional...
- **14.09:** Circles on sphere include lines: \(\infty\) uniformises proof.

### C. Error analysis

- **14.10:** Student: \(z^2\) conformal at \(0\) (angles doubled \(\ne\) preserved). Correct \(f'(0)=0\) excluded.
- **14.11:** Student: Möbius with \(ad-bc=0\) still bijection sphere. Correct degenerate constant (numerator proportional denominator) — excluded.

### D. Applications

- **14.12:** \(w=\frac{z-1}{z+1}\): right half-plane \(\operatorname{Re}z>0\to\) unit disk (modulus proof parallel Cayley).
- **14.13:** Inversion \(0\leftrightarrow\infty\) on sphere: neighbourhoods of \(\infty\) = exteriors of large disks (**stated** sphere topology Vol. 13 compactification flavour).
- **14.14:** \(f(z)=\sin z\) conformal where \(\cos z\ne0\) (i.e. \(z\ne\pi/2+k\pi\)) — derivative criterion applied.

### E. Transfer and review

- **14.15:** Composition matrix rule projective scaling (matrices proportional same map — **proved** algebra).
- **14.16:** Fixed points quadratic \(cz^2+(d-a)z-b=0\) (**proved** algebra); classification by roots **stated**.
- **14.17:** Automorphisms disk flavour: Möbius preserving disk (Blaschke factors \(\frac{z-a}{1-\bar az}\) **named/stated** form; verification modulus on \(|z|=1\) left as computation in solution sketch).
- **14.18:** \(J\)-map \(z\mapsto1/z\) sphere involution no... fixed \(\pm1\) (14.G2 restate classification elliptic flavour **stated**).

### F. Optional challenge

- **14.19:** Riemann mapping (**named theorem**): proper simply connected subdomain of \(\mathbb{C}\ne\mathbb{C}\) biholomorphic to disk — statement only.
- **14.20:** Uniformisation flavour (**named**): every simply connected Riemann surface \(\cong\) sphere/plane/disk — named landmark only.

<!-- SOLUTIONS -->

**14.R1** Multiplication by \(f'(a)\ne0\) rotates by \(\arg f'(a)\), scales \(|f'(a)|\) (Ch. 2 polar).

**14.R2** Inverse Möbius matrix \(\begin{pmatrix}d&-b\\-c&a\end{pmatrix}\) (verify composition algebra).

**14.R3** Sphere extension swaps.

**14.G1** Inverse computed same form; involution check composition identity.

**14.G2** \(z=1/z\Rightarrow z^2=1\): \(\pm1\).

**14.01** Angle preservation via \(e^z\) grid (Ch. 4): vertical/horizontal grid orthogonality preserved (rays/circles orthogonal — **stated** conformal theorem instance).

**14.02** \(f'=2z\): zero only \(0\).

**14.03** Similarities preserve oriented angles (rotation+uniform scale Ch. 3 polar multiplication).

**14.04** \(f'\ne0\) on domain \(\mathbb{C}\setminus0\).

**14.05** Solve Cayley: \(w(z+i)=z-i\Rightarrow z(w-1)=-i(w+1)\Rightarrow z=i(w+1)/(1-w)\); \(|w|<1\Rightarrow\operatorname{Im}z>0\) reverse modulus computation (**proved**).

**14.06** \((z-1)/z\) as stated (check \(0\mapsto\infty\) pole, \(1\mapsto0\), \(\infty\mapsto1\) limit).

**14.07** Difference: \(w_j-w_k=\frac{(ad-bc)(z_j-z_k)}{(cz_j+d)(cz_k+d)}\); cross-ratio products telescope denominator factors cancel (**sketched algebra given**) \(\Rightarrow\) invariant.

**14.08** Cross-ratio of image points must equal source cross-ratio (14.07); solving for \(w\) linear-fractional given three values (**sketch**).

**14.09** Lines through \(\infty\) on sphere become circles through \(\infty\) point — uniform statement (**stated**).

**14.10** Correction \(f'(0)=0\) angle doubling not preservation.

**14.11** \(ad-bc=0\Rightarrow w\) constant ratio (rows proportional) on domain, not bijective.

**14.12** \(|z-1|<|z+1|\iff\operatorname{Re}z>0\) coordinates \( (x-1)^2<(x+1)^2\iff x>0\) ✓ **proved**.

**14.13** Sphere topology at \(\infty\) **stated** (Vol. 13 one-point compactification flavour Ch. 9 Ex. 9.20).

**14.14** \(f'=\cos z\ne0\) off zeros Ch. 5 Ex. 5.03.

**14.15** Matrix product corresponds composition; scalar multiples cancel in fraction (**proved** algebra).

**14.16** Fixed-point equation derivation; types **stated**.

**14.17** Blaschke factor form **stated/named**; \(|z|=1\): \(|z-a|=|1-\bar az|\) via \(\bar z=1/z\) computation **sketch** (algebra: \(|1-\bar az|^2=(1-\bar az)(1-a\bar z)\)... flagged routine).

**14.18** Elliptic flavour **stated** classification.

**14.19** Riemann mapping **named statement**.

**14.20** Uniformisation **named**.
