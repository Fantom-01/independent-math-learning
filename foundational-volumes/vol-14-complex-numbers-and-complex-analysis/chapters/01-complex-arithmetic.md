# 1. Complex Arithmetic and Geometry

**Starting point:** Real algebra (Volume 2); pairs of reals.

**Destination:** Add, multiply, divide complex numbers fluently, interpret them geometrically, and solve quadratics over \(\mathbb{C}\).

## Readiness check

- **1.R1:** Compute \((2+3i)+(1-4i)\) and \((2+3i)(1-4i)\) using \(i^2=-1\).
- **1.R2:** What is \(1/i\)?
- **1.R3:** Solve \(x^2+1=0\) over \(\mathbb{R}\) — impossible why; over \(\mathbb{C}\)?

## 1.1 Definition and operations

\(\mathbb{C}=\{x+iy:x,y\in\mathbb{R},\ i^2=-1\}\). Addition componentwise; multiplication \((a+bi)(c+di)=(ac-bd)+(ad+bc)i\). Conjugate \(\bar z=x-iy\); modulus \(|z|=\sqrt{x^2+y^2}=\sqrt{z\bar z}\). Division: \(z/w=z\bar w/|w|^2\) (\(w\ne0\)). \(\mathbb{C}\) is a field (**stated** verification routine; distributivity etc. bookkeeping omitted, flagged as algebra check in exercises).

### Worked example: \((3-2i)/(1+i)\)

Multiply numerator and denominator by conjugate \(1-i\): \(\frac{(3-2i)(1-i)}{(1+i)(1-i)}=\frac{3-3i-2i+2i^2}{2}=\frac{1-5i}{2}=\tfrac12-\tfrac52i\). Check: \((\tfrac12-\tfrac52i)(1+i)=\tfrac12+\tfrac12i-\tfrac52i-\tfrac52i^2=\tfrac12-2i+\tfrac52=3-2i\) ✓.

:::figure complex-plane-points
Points \(2+i\), \(1-2i\), \(-2+1.5i\) joined to origin: complex numbers as plane points/vectors. Computed coordinates; addition is parallelogram diagonal (exercise).
:::

## 1.2 Geometry: addition, rotation, modulus

Addition = vector addition (parallelogram). Multiplication by \(i\) rotates \(90^\circ\) CCW: \(i(x+iy)=-y+ix\). Modulus = distance from origin; \(|zw|=|z||w|\) (**proved**: \(|zw|^2=zw\overline{zw}=|z|^2|w|^2\)). Argument defined next chapter via polar form; here quadrant care flagged forward.

**Quadratics over \(\mathbb{C}\) (proved by formula):** \(az^2+bz+c=0,\ a\ne0\) has solutions \(z=\frac{-b\pm\sqrt{b^2-4ac}}{2a}\) where \(\sqrt{\ }\) for complex discriminant uses a chosen square root (exists: polar form Ch. 2 **stated preview**; existence proved Ch. 2). Every nonconstant polynomial has a root will follow from Liouville much later (Ch. 13) — not assumed.

### Boundary cases and a second worked example

**Second worked example (division with modulus check).** Compute \(\frac{5+i}{2-i}\) by conjugate: \(\frac{(5+i)(2+i)}{5}=\frac{10+5i+2i+i^2}{5}=\frac{9+7i}{5}\). Verify by multiplying back: \(\frac{9+7i}{5}(2-i)=\frac{18-9i+14i-7i^2}{5}=\frac{25+5i}{5}=5+i\) ✓. Modulus sanity: \(|5+i|=\sqrt{26}\), \(|(9+7i)/5|=\sqrt{130}/5=\sqrt{26}/5\) and \(|(9+7i)/5|\cdot|2-i|=\frac{\sqrt{26}}{5}\sqrt5=\sqrt{26}\) ✓ (multiplicativity Ex. 1.07 as a check, not a proof substitute).

**Boundary cases.** (i) Division by \(0\) undefined: formula \(z\bar w/|w|^2\) needs \(w\ne0\) (denominator \(|w|^2>0\)). (ii) \(z=0\): \(\bar z=0\), \(|z|=0\), \(z^{-1}\) nonexistent — field inverse only for nonzero. (iii) \(|z|\) for purely imaginary \(z=iy\) is \(|y|\) (real absolute value): \(|iy|^2=(iy)(-iy)=y^2\). (iv) Equality \(|z+w|=|z|+|w|\) holds iff \(z,w\) are nonnegative real multiples of each other (same argument, including zero cases) — **stated** equality condition; exercised only as motivation here.

### Guided practice

- **1.G1:** Compute \((1+i)^2,\ (1+i)^3\) stepwise, moduli check \(|1+i|^n=(\sqrt2)^n\).
- **1.G2:** Geometric: plot \(z=2+i\) and \(iz\); verify rotation.

## Chapter summary

\(\mathbb{C}\) as pairs with \(i^2=-1\) multiplication; conjugate division trick; modulus multiplicative; geometry of vectors/rotation. Square roots exist (proved next chapter) completing quadratics.

## Independent exercises

### A. Fluency

- **1.01:** \((4-3i)+(-1+5i)\); \((4-3i)(-1+5i)\).
- **1.02:** \(1/(3+4i)\) simplified.
- **1.03:** \(|{-2+3i}|\); \(\overline{-2+3i}\).
- **1.04:** \(i^{2026}\) (\(2026\bmod4\)).
- **1.05:** Solve \(z^2=-4\) (two roots).
- **1.06:** \((2-i)^2\).

### B. Understanding

- **1.07:** Prove \(|zw|=|z||w|\) via conjugates.
- **1.08:** Why division by conjugate works: \(w\bar w=|w|^2\) real positive.
- **1.09:** Show no \(z\in\mathbb{C}\) needs ordering: \(i^2<0\) in real order intuition fails (Vol. 11 Ex. 2.G2 — recall proof).

### C. Error analysis

- **1.10:** Student: \(\sqrt{-4}=2i\) is *the* square root (unique). Correct: both \(2i,-2i\); square root branch choice matters (Ch. 4).
- **1.11:** Student distributes \((a+bi)(c+di)\) getting \(ac+bd\). Correct expansion.

### D. Applications

- **1.12:** Electrical impedance flavour: \(Z=3+4i\), current division... compute \(1/Z\) simplified (same conjugate skill), state engineering context named.
- **1.13:** Distance between \(1+2i\) and \(4-2i\): \(|3-4i|=5\).
- **1.14:** \((\bar z)^2=\overline{z^2}\) check with \(z=1+i\) numerically.

### E. Transfer and review

- **1.15:** Prove \(\overline{z+w}=\bar z+\bar w,\ \overline{zw}=\bar z\bar w\) by components.
- **1.16:** \(z\bar z=|z|^2\); \(z+\bar z=2\operatorname{Re}z,\ z-\bar z=2i\operatorname{Im}z\).
- **1.17:** \(|z|=0\iff z=0\).
- **1.18:** Solve \(z^2-2iz-3=0\) via quadratic formula with discriminant \((-2i)^2+12=8\), \(\sqrt8=2\sqrt2\) real: roots \(i\pm\sqrt2\).

### F. Optional challenge

- **1.19:** Verify field axioms hardest steps: multiplicative inverse formula \(z^{-1}=\bar z/|z|^2\) (\(z\ne0\)) — verify \(zz^{-1}=1\).
- **1.20:** \(\mathbb{C}\) as \(\mathbb{R}\)-vector space dimension \(2\): basis \(\{1,i\}\), every \(z\) unique \(x+iy\). (Uniqueness from definition.)

<!-- SOLUTIONS -->

**1.R1** \(3-i\); \((2+3i)(1-4i)=2-8i+3i-12i^2=14-5i\).

**1.R2** \(1/i=-i\) (since \(i\cdot(-i)=1\)).

**1.R3** No real \(x\) squares to \(-1\); \(z=\pm i\) over \(\mathbb{C}\).

**1.G1** \((1+i)^2=2i\); \((1+i)^3=2i(1+i)=-2+2i\). Moduli: \(2,2\sqrt2=(\sqrt2)^3\) ✓.

**1.G2** \(z=(2,1)\); \(iz=(-1,2)\): rotated CCW, same length \(\sqrt5\).

**1.01** \(3+2i\); \((4-3i)(-1+5i)=-4+20i+3i-15i^2=11+23i\).

**1.02** \((3-4i)/25\).

**1.03** \(\sqrt{13}\); \(-2-3i\).

**1.04** \(2026=4\cdot506+2\): \(i^2=-1\).

**1.05** \(z=\pm2i\) (check \((2i)^2=-4\)).

**1.06** \(4-4i+i^2=3-4i\).

**1.07** §1.2 conjugate proof.

**1.08** Denominator becomes real \(|w|^2\ne0\) permitting real division.

**1.09** Ordered field would force squares \(\ge0\), \(i^2=-1<0\) contradiction (Vol. 11).

**1.10** Two roots; principal \(\sqrt{-4}=2i\) is branch choice (Ch. 2/4).

**1.11** Correct: \((ac-bd)+(ad+bc)i\); \(i^2=-1\) flips sign of \(bd\) term.

**1.12** \(1/(3+4i)=(3-4i)/25=0.12-0.16i\) (ohms\(^{-1}\) flavour named).

**1.13** Difference \((1+2i)-(4-2i)=-3+4i\), modulus \(5\).

**1.14** \(z^2=2i\); \(\bar z^{2}=(1-i)^2=-2i=\overline{2i}\) ✓.

**1.15** Component algebra both.

**1.16** Direct components.

**1.17** \(x^2+y^2=0\iff x=y=0\) (sum of squares reals).

**1.18** Discriminant \((-2i)^2-4(1)(-3)=-4+12=8\), so \(z=\frac{2i\pm\sqrt8}{2}=i\pm\sqrt2\). Verify \(z=i+\sqrt2\): \(z^2-2iz-3=(i+\sqrt2)^2-2i(i+\sqrt2)-3=(-1+2i\sqrt2+2)+2-2i\sqrt2-3=0\) ✓ (the other root similarly).

**1.19** \(z\bar z/|z|^2=|z|^2/|z|^2=1\).

**1.20** By definition \(z=x+iy\); uniqueness: equate real/imag parts.
