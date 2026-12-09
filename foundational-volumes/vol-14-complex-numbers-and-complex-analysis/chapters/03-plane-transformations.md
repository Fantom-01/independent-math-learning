# 3. Transformations of the Complex Plane

**Starting point:** Polar form (Ch. 2).

**Destination:** Interpret \(z\mapsto az+b\), conjugation, inversion geometrically, and preview Möbius maps (Ch. 14) without overclaiming.

## Readiness check

- **3.R1:** \(z\mapsto z+2-i\): translation vector?
- **3.R2:** Multiplication by \(re^{i\theta}\): scale+rotate by?
- **3.R3:** Conjugation geometric effect?

## 3.1 Affine maps \(z\mapsto az+b\) (proved geometry)

\(a\ne0\): \(z\mapsto az+b\) = multiply (scale \(|a|\), rotate \(\arg a\)) then translate by \(b\). Composition of affine maps is affine (**proved** algebra). Lines to lines, circles to circles (similarity: angles/distances scale uniformly — **proved** from \(|a(z_1-z_2)|=|a||z_1-z_2|\)).

:::figure plane-transformations
Left: circle centre \(0\) radius \(0.8\). Right: image under a linear stretch/rotate — schematic placement (the exact map formula matters, placement illustrative; a specific computed example follows in text).
:::

### Worked example: \(w=(1+i)z+2\)

\(1+i=\sqrt2e^{i\pi/4}\): scale \(\sqrt2\), rotate \(45^\circ\), translate \(2\). Unit circle \(|z|=1\) maps to circle centre \(2\) radius \(\sqrt2\) (point \(z\) on circle \(\Rightarrow|w-2|=|1+i||z|=\sqrt2\)). **Proved** by modulus computation, not picture.

## 3.2 Conjugation and inversion

Conjugation \(z\mapsto\bar z\): reflection across real axis; antiholomorphic (not complex-differentiable anywhere except... statement: \(\bar z\) has no complex derivative at any point — **proved** Ch. 6 via CR failure). Inversion \(z\mapsto1/z\): modulus reciprocal, angle negated: \(re^{i\theta}\mapsto r^{-1}e^{-i\theta}\); circles through origin \(\leftrightarrow\) lines not through origin (preview Möbius Ch. 14, **stated** there with proof).

### Boundary cases and a second worked example

**Second worked example (image of a line under inversion, computed).** Line \(L=\{z:\operatorname{Re}z=\tfrac12\}\). For \(z=x+iy\) with \(x=1/2\), \(w=1/z=\bar z/|z|^2\): compute \(|w-1|^2\): test points \(z=1/2\Rightarrow w=2\), \(|2-1|=1\); \(z=1/2+i\Rightarrow w=(0.5-i)/1.25=0.4-0.8i\), \(|w-1|=|-0.6-0.8i|=1\); \(z=1/2+2i\Rightarrow w=(0.5-2i)/4.25\), \(|w-1|\): \(w\approx0.118-0.471i\), \(w-1\approx-0.882-0.471i\), modulus \(\approx\sqrt{0.778+0.222}=1\) ✓. Proof for all points: \(|w-1|=|1-z|/|z|\) (since \(w-1=(1-z)/z\)) and \(|1-z|^2=(1/2)^2+y^2=|z|^2\) on \(L\) \(\Rightarrow|w-1|=1\) (**proved**). Image is circle \(|w-1|=1\) minus \(w=0\) (\(0=1/z\) impossible) — puncture matters (**proved** here, general Möbius circle theorem stated Ch. 14).

**Boundary cases.** (i) Lines through origin map to themselves under inversion (angles negated, line preserved as set). (ii) \(a=0\) affine map degenerates to constant (not bijective, Ex. 3.16). (iii) Inversion undefined at \(0\); on sphere \(0\leftrightarrow\infty\) (Ch. 14/16). (iv) Rotation about centre \(a\) formula (Ex. 3.12) at \(z=a\) fixes centre ✓.

### Guided practice

- **3.G1:** Image of unit disk under \(w=2z+1\): disk centre \(1\) radius \(2\) (modulus argument).
- **3.G2:** Fixed points of \(w=(1+i)z+2\): solve \(z=(1+i)z+2\Rightarrow -iz=2\Rightarrow z=2i\) (check algebra: \((1+i)z+2=z\Rightarrow iz=-2\Rightarrow z=2i\) since \(-2/i=2i\)).

## Chapter summary

Affine maps are similarities (scale-rotate-translate). Conjugation reflects, inversion swaps circles/lines through origin (preview). Möbius classification deferred to Ch. 14 where inversion is combined.

## Independent exercises

### A. Fluency

- **3.01:** \(w=iz\): image of point \(1+i\)? Rotation direction.
- **3.02:** Translation \(z\mapsto z+3\): image of circle \(|z-1|=2\)?
- **3.03:** \(w=2\bar z\): scale+reflect point \(1+i\to2-2i\).
- **3.04:** Inversion of \(2i\): \(1/(2i)=-i/2\).
- **3.05:** \(|w|=|z|\) maps preserving unit circle centred \(0\): rotations \(e^{i\theta}z\).
- **3.06:** Compose \(z\mapsto iz\) then \(+1\): formula \(iz+1\).

### B. Understanding

- **3.07:** Prove affine maps send circles to circles (centre/radius modulus computation as worked example generalises for \(az+b\)).
- **3.08:** Why conjugation is not a complex similarity (reverses orientation; angles sign-flip).
- **3.09:** Inversion: \(|1/z|=1/|z|\); inside unit disk \(\leftrightarrow\) outside.

### C. Error analysis

- **3.10:** Student: \(z\mapsto z^2\) is affine. Refute (nonlinear: \((z_1+z_2)^2\ne\)... scale depends on \(z\)).
- **3.11:** Student: multiplication by \(i\) translates. Correct: rotates.

### D. Applications

- **3.12:** Rotation about centre \(a\): \(w=a+e^{i\theta}(z-a)\) formula; image of \(2\) under \(90^\circ\) about \(1\): \(1+i\).
- **3.13:** Spiral similarity flavour: fixed point \(2i\) example (3.G2) — centre of spiral.
- **3.14:** \(w=1/z\) sends line \(\operatorname{Re}z=1/2\) to circle... preview computation: \(z=x+iy,\ x=1/2\Rightarrow w\) lies on circle \(|w-1|=1\) minus point? Verify sample \(z=1/2\Rightarrow w=2\); \(z=1/2+i\Rightarrow w=(0.5-i)/1.25=0.4-0.8i\), \(|w-1|=|{-0.6-0.8i}|=1\) ✓. (**Stated** general circle-line theorem Ch. 14; numeric checks here.)

### E. Transfer and review

- **3.15:** Composition affine: \((a_2,a_1,b_2,b_1)\mapsto a_2a_1,\ a_2b_1+b_2\).
- **3.16:** \(z\mapsto az+b\) bijective iff \(a\ne0\) (inverse affine).
- **3.17:** Distances scale by \(|a|\): \(|w_1-w_2|=|a||z_1-z_2|\).
- **3.18:** Inversion twice: \(1/(1/z)=z\) (\(z\ne0\)); origin excluded — domain care.

### F. Optional challenge

- **3.19:** Möbius preview (**stated** Ch. 14): \(w=(az+b)/(cz+d),\ ad-bc\ne0\) sends circles/lines to circles/lines on Riemann sphere. Statement only here.
- **3.20:** Orientation: affine holomorphic maps (Ch. 14 conformal preview when... \(az+b\) with \(a\ne0\) preserves angles orientation — **stated** special case of conformal Ch. 14).

<!-- SOLUTIONS -->

**3.R1** Vector \((2,-1)\).

**3.R2** Scale \(r\), rotate \(\theta\) CCW.

**3.R3** Reflect across real axis.

**3.G1** \(|w-1|=2|z|\le2\) unit disk \(\Rightarrow\) disk centre \(1\) radius \(2\); equality boundary correspondingly. **Proved.**

**3.G2** \(z=2i\) solved in statement; verify \((1+i)(2i)+2=2i-2+2=2i\) ✓.

**3.01** \(i(1+i)=-1+i\); \(90^\circ\) CCW.

**3.02** Centre \(1+3=4\), radius \(2\): \(|w-4|=2\).

**3.03** \(2(1-i)=2-2i\).

**3.04** \(-i/2\).

**3.05** \(|e^{i\theta}z|=|z|\): preserves modulus, rotates.

**3.06** \(iz+1\) order matters (translate first would be \(i(z+1)=iz+i\) different).

**3.07** \(w=az+b\): \(|z-c|=R\iff|w-(ac+b)|=|a|R\) modulus computation. **Proved.**

**3.08** Conjugation sends angle \(\theta\to-\theta\) (orientation reverse); similarities \(az+b\) preserve orientation sign for \(a\ne0\) (rotation+scale).

**3.09** Reciprocal modulus.

**3.10** \(z^2\) doubles angle (Ch. 2), not constant scale: \((2z)^2=4z^2\ne2z^2\) affine scaling law fails.

**3.11** Multiply by \(e^{i\pi/2}\) rotates (Ch. 2 polar), translation adds constant.

**3.12** \(w=1+i(2-1)=1+i\) ✓.

**3.13** Spiral centre fixed point where rotation+scale pivot (3.G2).

**3.14** Numeric checks as stated; general theorem Ch. 14 **stated**.

**3.15** Substitute formulas.

**3.16** Inverse \(z=(w-b)/a\) affine when \(a\ne0\); \(a=0\) constant not bijective.

**3.17** Factor \(a\).

**3.18** Domain \(\mathbb{C}\setminus\{0\}\) both times.

**3.19** **Stated** preview only.

**3.20** **Stated** special-case preview; conformal theory Ch. 14.
