# Complex Numbers and Complex Analysis

**Volume 14 · Mathematics for Independent Learners**

## How to use this book

Complex analysis is the most rigid beautiful theory in undergraduate mathematics: a function differentiable once (in the complex sense) is automatically infinitely differentiable, determined by values on any small arc, and computable by residues. This book earns those theorems honestly. Every statement carries its domain, branch, orientation, and convergence hypotheses — in complex analysis, omitting them is how false proofs are born. Contour integrals are always positively oriented unless explicitly stated otherwise; logarithms always declare a branch cut; Laurent expansions always name their annulus.

The route mirrors the logic of the subject. Chapters 1–5 build arithmetic and the transcendental functions with branches. Chapters 6–8 define analyticity, prove Cauchy–Riemann, contour-integral basics, Cauchy's theorem and integral formula. Chapters 9–12 treat power/Taylor/Laurent series, singularities, residues, and real-integral evaluation. Chapters 13–16 prove maximum modulus and Liouville applications, conformal/Möbius maps, argument principle and Rouché, analytic continuation and the Riemann sphere.

### Prerequisites

Use algebra and trigonometry (Volumes 2–3), real analysis limits/series/integrals (Volumes 7, 11), and topology of \(\mathbb{R}\)/continuity ideas (Volume 13 helps for Riemann sphere and covering flavour in Ch. 15). Complex numbers are assumed only as pairs \((x,y)\); everything else is built.

### The route through the book

- **Chapters 1–5:** arithmetic, modulus/conjugate/polar form, roots of unity; plane transformations; \(\exp\), \(\log\) with branch cuts, powers, \(\sin/\cos/\sinh/\cosh\) extensions.
- **Chapters 6–8:** limits/continuity in \(\mathbb{C}\), analyticity, Cauchy–Riemann equations (proved equivalence under stated regularity); contour integrals (parametrised, orientation); Cauchy theorem/integral formula (proof status: Goursat flavour **stated**, circle case proved via power series).
- **Chapters 9–12:** power/Taylor series and radii; Laurent expansions in annuli; isolated singularities classified; residues and residue theorem (**stated** general form, circle/annulus cases proved via Laurent); real integrals by residues/keyhole/indented contours with hypotheses.
- **Chapters 13–16:** maximum modulus, Liouville, fundamental theorem of algebra (proved from Liouville); conformal maps, Möbius classification on the sphere; argument principle (**stated** precise form) and Rouché (**proved from argument principle statement** — flagged dependency); analytic continuation uniqueness (**proved** via identity theorem **stated** form), Riemann sphere, synthesis.

### How to study

For every function ask four questions: *Where is it defined? Which branch? Along which contour, which orientation? Converging where?* Most complex-analysis errors are hypothesis omissions: applying Cauchy to \(\log\) across its cut, omitting a pole inside a contour, differentiating a Laurent series outside its annulus, or using a residue at infinity without the \(1/z^2\) decay check. Worked examples show the checks.

### Questions, solutions, and navigation

Every indexed question has a solution after all chapters and the reference. Click a question label to visit its solution; click the solution label to return. For example, **8.R1** is a readiness check, **8.G1** guided practice, and **8.12** Independent Exercise 12 of Chapter 8. Contents contain actual PDF page numbers; bookmarks navigate further.

### Conventions and proof-status labels

- Contours are piecewise \(C^1\) and **positively oriented** (counterclockwise around enclosed region) unless stated. \(\oint\) denotes positively oriented closed contour.
- \(\operatorname{Log}\) (capital) = principal logarithm, cut on \((-\infty,0]\), \(-\pi<\operatorname{Im}<\pi\); \(\log\) lowercase without branch declaration is forbidden in this book's proofs — every logarithm names its branch. \(z^\alpha=\exp(\alpha\operatorname{Log}z)\) principal power unless stated.
- **Proved** vs **stated without proof** labelled every time. Goursat's proof of Cauchy, general residue theorem for arbitrary contours, argument principle, and classification aspects of Möbius maps are **stated** with hypotheses; circle/power-series cases are proved.
- Diagrams computed from named functions; "schematic" flagged (Möbius image placement, sphere projection rays).

### What this volume does—and does not—promise

A first course: arithmetic through residues, conformal maps, Rouché, continuation, Riemann sphere, with applications to real integrals and polynomial root location. It does not prove Goursat in full, develop conformal mapping existence (Riemann mapping theorem **named**), harmonic functions theory beyond CR links, or several complex variables.


---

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



---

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



---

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



---

# 4. Complex Exponential, Logarithm, and Branches

**Starting point:** Power series (Vol. 11 Ch. 16), polar form (Ch. 2).

**Destination:** Define \(\exp\) by series, prove exponential laws and periodicity, construct principal \(\operatorname{Log}\) on a cut plane, and never use a logarithm without its branch.

## Readiness check

- **4.R1:** \(\exp(iy)=\cos y+i\sin y\) guess from series \(e^z=\sum z^n/n!\).
- **4.R2:** Radius of \(\sum z^n/n!\)?
- **4.R3:** \(e^{2\pi i}=1\) from trig.

## 4.1 Exponential (proved properties)

Define \(e^z=\sum_{n\ge0}z^n/n!\), radius \(\infty\) (ratio test Vol. 11 Ch. 16 pattern — **proved** by comparison \(|z|^{n+1}/(n+1)!/|z|^n/n!\to0\)). Laws (**proved** via series/Cauchy product for absolutely convergent series — absolute convergence justifies rearrangement): \(e^{z+w}=e^ze^w\); \(e^z=0\) never (if \(e^z=0\) then \(1=e^0=e^ze^{-z}=0\) contradiction); period \(2\pi i\): \(e^{z+2\pi i}=e^z\) (trig); \(e^{x+iy}=e^x(\cos y+i\sin y)\) with \(e^x\) real exponential (**proved** separating real/imag series = cosine/sine series Vol. 7).

:::figure exp-grid
Domain grid (vertical lines \(\operatorname{Re}z=a\), horizontal \(\operatorname{Im}z=b\)) maps under \(\exp\) to circles \(|w|=e^a\) and rays \(\arg w=b\) (computed angles/radii sampled). Vertical period \(2\pi i\) collapses horizontal strips to punctured plane.
:::

## 4.2 Logarithm and branches (principal proved)

On slit plane \(\mathbb{C}\setminus(-\infty,0]\), define principal argument \(\operatorname{Arg}z\in(-\pi,\pi)\) (point \(z\ne\) cut, angle from positive real axis in open half... precisely \((-\pi,\pi)\) excluding negative axis endpoints) and

\[
\operatorname{Log}z=\ln|z|+i\operatorname{Arg}z.
\]
**Proved:** \(\exp(\operatorname{Log}z)=z\) on slit plane (\(\ln r\) inverse of \(e^x\) real). \(\operatorname{Log}(zw)=\operatorname{Log}z+\operatorname{Log}w\) **only up to \(2\pi i k\)** in general; equality if \(\operatorname{Arg}z+\operatorname{Arg}w\in(-\pi,\pi)\) (arg addition with wrap correction — **proved** case check). No continuous logarithm exists on all \(\mathbb{C}\setminus\{0\}\) (**stated**: loop \(\gamma_1\) would lift to path in strip with endpoints differing \(2\pi i\) — covering argument Ch. 15 Vol. 13 flavour, here **stated**).

:::figure branch-cut
Principal branch cut along negative real axis (dashed red, excluded); angle arc \(-\pi<\operatorname{Arg}<\pi\) drawn except at cut. The point \(0\) excluded (log of \(0\) undefined).
:::

:::figure log-strip
Image strip \(-\pi<\operatorname{Im}w<\pi\) under principal \(\operatorname{Log}\) (boundaries dashed = excluded limits \(\pm\pi\)). Width \(2\pi\) matches exponential period.
:::

### Worked example: principal values

\(\operatorname{Log}(-1)\) is not defined on the slit plane: \(-1\) lies on the cut \((-\infty,0]\), and \(\operatorname{Arg}\in(-\pi,\pi)\) there. The value \(i\pi\) is the boundary limit from above, flagged as such; exercises use interior points or state the side of approach. \(\operatorname{Log}(i)=i\pi/2\). \(\operatorname{Log}(1+i)=\tfrac12\ln2+i\pi/4\).

### Boundary cases and a second worked example

**Second worked example (solving \(e^z=-2\) completely).** Modulus: \(e^x=2\Rightarrow x=\ln2\). Angle: \(\cos y=-1,\sin y=0\) (dividing \(e^z\) by \(e^x>0\)): \(y=\pi+2\pi k\). Solutions \(z=\ln2+i\pi(2k+1)\), \(k\in\mathbb{Z}\) — infinitely many, spaced \(2\pi i\). Principal (smallest \(|y|\)) is \(\ln2+i\pi\) approached from above at angle \(\pi\) (boundary of principal Arg range, flag Ch. 4 convention). This is the template for solving \(e^z=w\) for all \(w\ne0\) (surjectivity Ex. 4.20 **proved**).

**Boundary cases.** (i) \(e^z=0\): no solutions (modulus \(e^x>0\)). (ii) \(\operatorname{Log}\) on slit plane excludes \(0\) and negative axis: \(\operatorname{Log}(-1)\) is boundary value \(i\pi\) (limit from above), not an interior point value with this book's open-slit convention — exercises state approach side. (iii) \(\operatorname{Log}(zw)-\operatorname{Log}z-\operatorname{Log}w\in\{0,\pm2\pi i\}\) (correction term, Ex. 4.09 example computes \(-2\pi i\) case). (iv) Other branches \(\operatorname{Log}+2\pi ik\) are different functions agreeing at no... they differ by constant \(2\pi ik\) everywhere on slit plane (Ex. 4.18).

### Guided practice

- **4.G1:** Compute \(e^{1+i\pi/2}=e\cdot i\) (since \(\cos\pi/2=0,\sin=1\)).
- **4.G2:** Show \(\operatorname{Log}(e^{2})=2\) (real \(e^2>0\), Arg \(0\), \(\ln e^2=2\)) and \(\operatorname{Log}(e^{2\pi i})=0\ne2\pi i\) (principal branch wraps) — branch discipline example.

## Chapter summary

\(\exp\) entire (series everywhere), periodic \(2\pi i\), never zero. \(\operatorname{Log}\) exists only on cut planes; principal branch proved with \(\exp\circ\operatorname{Log}=\mathrm{id}\); log laws hold modulo \(2\pi i\) / under Arg-sum hypotheses. Every logarithm in this book names its branch.

## Independent exercises

### A. Fluency

- **4.01:** \(e^{\pi i}\): value (Euler \(=-1\)).
- **4.02:** \(|e^{2+3i}|=e^2\).
- **4.03:** Solve \(e^z=1\): all \(z=2\pi ik\) (use modulus/angle argument: \(e^x=1\Rightarrow x=0\); \(\cos y=1,\sin y=0\) \(\Rightarrow y=2\pi k\) — **proved** here from polar form).
- **4.04:** \(\operatorname{Log}(3+4i)=\ln5+i\arctan(4/3)\) principal.
- **4.05:** \(e^{i\pi/2}+e^{-i\pi/2}=0\)? (\(\cos\) sum.)
- **4.06:** Principal \(\sqrt{z}\) preview: \(\exp(\tfrac12\operatorname{Log}z)\) on slit plane — two values \(\pm\) relation (sign ambiguity outside slit).

### B. Understanding

- **4.07:** Prove \(e^{z+w}=e^ze^w\) idea (Cauchy product absolute convergence — **sketched** rearrangement justified; full series bookkeeping flagged).
- **4.08:** Why no global continuous log on \(\mathbb{C}\setminus0\) (loop lifting **stated** argument).
- **4.09:** \(\operatorname{Log}(zw)\) correction term possibilities \(0,\pm2\pi i\) depending Arg sum range. Give an example needing a \(-2\pi i\) correction: \(z=w=e^{3\pi i/4}\): product \(e^{3\pi i/2}=e^{-i\pi/2}\) principal Arg \(-\pi/2\), sum of Args \(3\pi/2\), correction \(-2\pi i\).

### C. Error analysis

- **4.10:** Student: \(\operatorname{Log}(z^2)=2\operatorname{Log}z\) always. Counterexample \(z=-1\) boundary... use \(z=e^{3\pi i/4}\): LHS product principal \(-i\pi/2\) (from 4.09), RHS \(3\pi i/2\). Correct with correction term.
- **4.11:** Student: \(e^z=0\) has solution large negative real. Refute modulus \(e^x>0\).

### D. Applications

- **4.12:** Solve \(e^z=i\): \(z=i\pi/2+2\pi ik\) (modulus \(1\Rightarrow x=0\); angle \(\pi/2\bmod2\pi\)).
- **4.13:** Principal \((-8)^{1/3}\) via \(\exp(\tfrac13\operatorname{Log}(-8))\) boundary care: Log \((-8)\) limit from above \(\ln8+i\pi\Rightarrow2e^{i\pi/3}=1+i\sqrt3\) (one of three cube roots Ch. 2; principal-by-approach flagged).
- **4.14:** \(\ln|e^z|=\operatorname{Re}z\) (modulus \(e^x\)).

### E. Transfer and review

- **4.15:** \(e^z\ne0\) proof via \(e^{-z}\) inverse.
- **4.16:** Period exactly \(2\pi i\) minimal: \(e^z=e^w\Rightarrow z-w\in2\pi i\mathbb{Z}\) (modulus+angle argument as 4.03 generalised).
- **4.17:** \(\operatorname{Log}\) derivative \(1/z\) on slit plane (**proved** Ch. 6 via inverse-function/CR once analyticity available — forward flag; here statement only).
- **4.18:** Other branches: \(\log_k z=\operatorname{Log}z+2\pi ik\) on slit plane agree/disagree... distinct functions same exp-inverse property.

### F. Optional challenge

- **4.19:** Monodromy flavour (**named**): analytically continuing log around circle adds \(2\pi i\) per loop — intuition for branches of \(z^\alpha\) (Ch. 5). Named only.
- **4.20:** \(\exp\) surjective \(\mathbb{C}\to\mathbb{C}\setminus0\) (polar: given \(re^{i\theta}\), \(z=\ln r+i\theta\) maps) — **proved** here; every nonzero value has infinitely many preimages spaced \(2\pi i\).



---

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



---

# 6. Limits, Continuity, Analyticity, Cauchy–Riemann

**Starting point:** \(\mathbb{C}\) as plane (Chs. 1–5); real partial derivatives (Vol. 7).

**Destination:** Define complex limit/derivative, prove Cauchy–Riemann equivalence under stated regularity, and separate differentiability at a point from analyticity.

## Readiness check

- **6.R1:** Complex limit \(f(z)\to L\) as \(z\to a\): \(\varepsilon\)-\(\delta\) with \(|z-a|,|f(z)-L|\).
- **6.R2:** Derivative \(f'(a)=\lim_{h\to0}[f(a+h)-f(a)]/h\), \(h\in\mathbb{C}\).
- **6.R3:** \(f(z)=\bar z\) differentiable anywhere? (Guess via \(h\) real vs imag quotients.)

## 6.1 Limits and complex differentiability

Topology/metric \(|z-a|\) from Ch. 1 Vol. 13 pattern: \(f\) continuous at \(a\) iff \(\varepsilon\)-\(\delta\); sequences \(z_n\to a\iff f(z_n)\to f(a)\) in metric \(\mathbb{C}\) (**stated** metric sequential criterion Vol. 13). \(f\) **(complex) differentiable at \(a\)** if limit of difference quotient exists (all complex \(h\to0\) directions). **Analytic (holomorphic) on open \(\Omega\)** if differentiable at every point of \(\Omega\). Theorem (deep, Ch. 8): differentiable on open \(\Rightarrow\) analytic power-series behaviour — differentiability at isolated points weaker (example \(z^2\sin(1/z)\)-flavour complex analogue **named**: differentiable at \(0\) defined... \(f(z)=z^2\sin(1/z),f(0)=0\) differentiable at \(0\) with derivative \(0\) by \(|f/h|\le|h|\), not analytic at \(0\) (essential singularity Ch. 11 preview) — **stated example**, computations elementary here).

### Worked example: \(\bar z\) nowhere differentiable (proved)

Quotient along real \(h=t\): \([\overline{a+t}-\bar a]/t=1\). Along imaginary \(h=it\): \([\overline{a+it}-\bar a]/(it)=(-it)/(it)=-1\). Limits differ \(\Rightarrow\) no derivative at any \(a\). **Proved** two-direction test — basic necessary-condition tool.

## 6.2 Cauchy–Riemann equations (proved equivalence, hypotheses explicit)

Write \(f=u+iv\), \(u,v\) real functions of \((x,y)\). **Theorem.** If \(u,v\) have continuous partial derivatives in a neighbourhood ( \(C^1\) hypothesis), then \(f\) complex-differentiable \(\iff\) CR hold throughout:

\[
u_x=v_y,\qquad u_y=-v_x.
\]
*Proof sketch (\(\Rightarrow\)):* restrict \(h\) real/imaginary gives \(f'(a)=u_x+iv_x=u_y?\) computations: real direction quotient \(\to u_x+iv_x\); imaginary \(h=it\): quotient \(\to (u_y+iv_y)/i=v_y-iu_y\) (since \(\Delta f\approx t(u_y+iv_y)\) divided by \(it\)); equality of the two direction limits is exactly CR. (\(\Leftarrow\)) \(C^1\) + CR \(\Rightarrow\) increment \(f(a+h)-f(a)=f'(a)h+o(|h|)\) via real differentiability \(o(|h|)\) estimates (Vol. 7/11 multivariable flavour — **sketched**, \(o\) bookkeeping flagged; \(C^1\) essential for this direction's proof here). Without \(C^1\), CR + differentiability of \(u,v\) at point \(\Rightarrow\) \(f\) differentiable at point (Looman–Menchoff flavour **stated without proof** — flagged, not used).

:::figure conformal-z2
\(f(z)=z^2\): square grid (left) maps to parabolic curves (right, computed \((a^2-b^2,2ab)\)). Angles preserved where \(f'=2z\ne0\) (conformal preview Ch. 14): grid orthogonality survives in picture — CR equivalent to angle preservation regularity **stated** Ch. 14.

:::

## 6.3 Standard analytic functions

Polynomials, \(e^z,\sin,\cos\) entire (**proved** series differentiation termwise inside radius — Vol. 11 Ch. 16 stated termwise rules applied, flagged dependency). \(\operatorname{Log}z\) analytic on slit plane with derivative \(1/z\) (**proved** CR: \(u=\ln r,v=\theta\) partials \(u_x=x/r^2,v_y=x/r^2\) etc. — computation sketch flagged). \(1/z\) analytic on \(\mathbb{C}\setminus0\).

### Boundary cases and a second worked example

**Second worked example (CR failure located precisely).** \(f(z)=z\bar z=|z|^2\): \(u=x^2+y^2\), \(v=0\). CR: \(u_x=2x\stackrel{?}{=}v_y=0\) and \(u_y=2y\stackrel{?}{=}-v_x=0\): both hold only at \((0,0)\). Direct quotient at \(0\): \(|h|^2/h=\bar h\to0\), so \(f'(0)=0\) exists (6.G2). At \(a\ne0\): real-direction quotient \(\to2a_x\)-type vs imaginary-direction \(\to\) different values (CR failure predicts). Moral: CR at a point (here true only at \(0\)) matches differentiability at that point in this example, but the **proved** theorem requires \(C^1\) in a neighbourhood — pointwise CR without regularity is **not** sufficient in general (Looman–Menchoff **stated** needs \(u,v\) differentiable at point).

**Boundary cases.** (i) \(f\) constant: \(u_x=u_y=v_x=v_y=0\), CR holds, \(f'=0\) conformal fails (Ch. 14). (ii) \(f(z)=z\): \(u=x,v=y\), CR \(1=1,\ 0=0\) ✓. (iii) \(f(z)=\bar z\): \(u=x,v=-y\): \(u_x=1\ne-1=v_y\) everywhere (worked example). (iv) Differentiable at \(0\) only (\(|z|^2\), \(z^2\sin(1/z)\) flavour) \(\ne\) analytic at \(0\) (needs neighbourhood) — Ch. 8 upgrades neighbourhood differentiability to power series.

### Guided practice

- **6.G1:** CR test for \(f(z)=z^2\): \(u=x^2-y^2,\ v=2xy\); \(u_x=2x=v_y\), \(u_y=-2y=-v_x\) ✓ everywhere.
- **6.G2:** \(f(z)=|z|^2=x^2+y^2\) (real-valued): \(v\equiv0\); CR requires \(u_x=0,u_y=0\) everywhere — false except \(0\): differentiable only at \(0\) with \(f'(0)=0\) (direct quotient \(|h|^2/h=\bar h\to0\)). Point-differentiable ≠ analytic illustration.

## Chapter summary

Complex derivative demands all directions. CR (with \(C^1\)) characterises differentiability. \(\bar z\) fails everywhere (proved). Analyticity on open sets is far stronger (Ch. 8 power series) — isolated-point differentiability does not give analyticity.

## Independent exercises

### A. Fluency

- **6.01:** Derivative of \(z^3\) at \(a\) from definition: \(3a^2\) (factor \(h\), limit).
- **6.02:** \(f(z)=e^z\) derivative \(e^a\) (**stated** series termwise; or limit \([e^h-1]/h\to1\) standard — flag).
- **6.03:** \(f(z)=1/z\) at \(z=2\): derivative \(-1/4\) via quotient algebra.
- **6.04:** Continuity of \(z^2\) at \(1+i\) sequential.
- **6.05:** \(f(z)=\operatorname{Re}z\): differentiable anywhere? CR: \(u=x,v=0\): \(u_x=1\ne0=v_y\) nowhere. (Also two-direction quotients \(1\) vs \(0\).)
- **6.06:** \(f(z)=z\bar z\) derivative at \(0\) only (6.G2 restate for \(|z|^2\)).

### B. Understanding

- **6.07:** Prove \((\Rightarrow)\) CR direction via real/imaginary \(h\) (§6.2).
- **6.08:** Why \(C^1\) in \((\Leftarrow)\) proof here ( \(o(|h|)\) real differentiability estimates) and what stronger theorem is **stated** (Looman–Menchoff).
- **6.09:** Differentiable at point vs analytic on neighbourhood: \(z^2\sin(1/z)\) example status (**stated** essential singularity Ch. 11).

### C. Error analysis

- **6.10:** Student tests only real \(h\) directions for differentiability. Refute \(\bar z\) (real quotient \(1\), imag \(-1\)).
- **6.11:** Student: CR at a point alone \(\Rightarrow\) differentiable there without any regularity. Correct: need \(C^1\) neighbourhood (proved version) or differentiability of \(u,v\) at point (**stated** stronger theorem).

### D. Applications

- **6.12:** CR for \(e^z\): \(u=e^x\cos y,v=e^x\sin y\); \(u_x=e^x\cos y=v_y\); \(u_y=-e^x\sin y=-v_x\) ✓.
- **6.13:** Harmonic conjugates flavour: \(u=x^2-y^2\) conjugate \(v=2xy+C\) (CR determines \(v\) up to constant on convex domains — **stated**; formula here direct).
- **6.14:** \(f(z)=\sin z\) analytic everywhere (series/power **stated** termwise Vol. 11 rules).

### E. Transfer and review

- **6.15:** Algebra rules: \((f+g)',(fg)',(f/g)'\) complex analogues of real rules (quotient-limit algebra Vol. 11 Ch. 4 — **stated** same proofs with complex limits).
- **6.16:** Chain rule complex (**stated**; \(o(h)\) care Vol. 11 Ch. 10 carries over).
- **6.17:** \(|\,f'\,|\) and angle (conformal preview): multiplication by \(f'(a)\) rotates/scales infinitesimally (Ch. 14 **stated** interpretation).
- **6.18:** \(f\) analytic \(\Rightarrow\) \(u,v\) harmonic (\(\Delta u=\Delta v=0\)): \(C^1\)+CR twice-differentiable case — need \(f\) twice differentiable (**stated** Ch. 8 smoothness gives it; here **stated** implication under \(C^2\) hypothesis).

### F. Optional challenge

- **6.19:** Liouville for \(|z|^2\)-type: real-valued analytic \(\Rightarrow\) constant (CR: \(v\equiv0\Rightarrow u_x=u_y=0\)). Prove under \(C^1\) hypothesis.
- **6.20:** Show \(f(z)=\operatorname{Im}z\) is differentiable nowhere (compute its difference quotients along \(h=t\) real and \(h=it\) imaginary at a general point \(a\); also verify via CR).



---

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



---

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



---

# 9. Power Series and Taylor Expansions

**Starting point:** Cauchy integral formula (Ch. 8), real power series (Vol. 11 Ch. 16).

**Destination:** Expand analytic functions in Taylor series, compute radii, and use termwise differentiation inside the disc.

## Readiness check

- **9.R1:** Taylor coefficients from integral formula: \(a_n=f^{(n)}(a)/n!\).
- **9.R2:** Radius of \(\sum z^n/n!\); \(\sum z^n\)?
- **9.R3:** Geometric series \(\sum z^n=1/(1-z)\) domain?

## 9.1 Taylor theorem for analytic functions (proved from Cauchy formula)

If \(f\) analytic on open \(\Omega\), \(a\in\Omega\), Taylor series \(\sum \frac{f^{(n)}(a)}{n!}(z-a)^n\) converges to \(f(z)\) for \(|z-a|<R\) where \(R\) = distance from \(a\) to boundary of domain of analyticity (largest disc in \(\Omega\)). *Proof (sketched estimates):* Cauchy formula on circle radius \(R'<R\); expand \(1/(z-\zeta)=\sum(\zeta-a)^n/(z-a)^{n+1}\) uniformly on \(|\zeta-a|\le r<R'\) (geometric uniform convergence); integrate termwise (uniform convergence Vol. 11 rules) to get coefficients \(f^{(n)}(a)/n!\). Estimates flagged sketched; convergence inside disc **proved modulo those estimates**.

:::figure exp-grid-taylor
Exponential series/grid flavour: \(\exp\) entire, Taylor at \(0\) radius \(\infty\) (grid period \(2\pi i\) visible). Radius governed by nearest singularity in general (next).
:::

### Worked example: \(1/(1-z)\) at \(0\)

Series \(\sum z^n\) for \(|z|<1\), radius \(1\) = distance to pole at \(1\) (**proved** ratio/geometric). At \(|z|\ge1\) diverges (terms \(\not\to0\) for \(|z|\ge1\)... \(|z|>1\) terms unbounded, \(=1\) terms \(1\)). Boundary singularity exactly at radius: general principle **stated**: radius = distance to nearest singularity of *extension* (radius of convergence of Taylor series of analytic \(f\) equals disc of analyticity — **stated** precise form; examples proved).

## 9.2 Termwise operations (proved inside disc)

Inside \(|z-a|<R\): termwise differentiation/integration valid (**proved** via uniform convergence on compact subdiscs radius \(r<R\) — Vol. 11 Ch. 16 **stated** real rules complexified; key estimates sketched). Identity theorem preview: analytic functions agreeing on disc coefficients equal (\(a_n=f^{(n)}(a)/n!\) uniqueness **proved**).

### Boundary cases and a second worked example

**Second worked example (Taylor of \(\log\) by integration, with domain).** For \(|z|<1\): \(\frac1{1+z}=\sum(-1)^nz^n\) (geometric in \(-z\), licence Ch. 9 radius). Integrate termwise \(0\to z\) (inside disc, §9.2 licence): \(\log(1+z)=\sum_{n\ge0}(-1)^n z^{n+1}/(n+1)=\sum_{k\ge1}(-1)^{k+1}z^k/k\). At \(z=1\) boundary: alternating harmonic converges to \(\ln2\) (**stated** Abel boundary value; termwise licence at boundary not granted by §9.2 — flagged). At \(z=-1\): series \(-\sum1/k\) diverges, matching singularity of \(\log(1+z)\) at \(-1\) (branch point).

**Boundary cases.** (i) Radius \(1\) for \(\sum z^n/n\): boundary \(z=1\) diverges, \(z=-1\) converges — point-by-point. (ii) \(\tan z\) radius \(\pi/2\) at \(0\) (nearest poles \(\pm\pi/2\), **stated** principle Ex. 9.14). (iii) Entire functions radius \(\infty\) at every centre. (iv) Taylor at \(a\) vs at \(0\): centre shift changes coefficients (derivatives at \(a\)), radius changes with distance to singularity from new centre.

### Guided practice

- **9.G1:** Taylor of \(\sin z\) at \(0\): series from Ch. 5 matches \(f^{(n)}(0)/n!\).
- **9.G2:** Radius for \(\log(1+z)\) principal series \(\sum(-1)^{n+1}z^n/n\) at \(0\): \(R=1\) (ratio; singularity at \(-1\) boundary — boundary convergence separate Ch. 11 Vol. 11 pattern).

## Chapter summary

Analytic \(\Rightarrow\) Taylor on largest disc (proof sketched from Cauchy formula). Radius = distance to singularity (**stated** precise, examples proved). Termwise calculus valid strictly inside disc.

## Independent exercises

### A. Fluency

- **9.01:** \(e^z\) Taylor at \(0\) radius/value.
- **9.02:** \(1/(2-z)\) Taylor at \(0\): series \(\sum z^n/2^{n+1}\), radius \(2\).
- **9.03:** \(\cos z\) series radius.
- **9.04:** Differentiate \(\sum z^n\) termwise (\(|z|<1\)): \(\sum nz^{n-1}=1/(1-z)^2\).
- **9.05:** Radius \(\sum n!z^n\)? (\(0\) ratio \(\to\infty\).)
- **9.06:** \(f^{(n)}(0)\) for \(1/(1-z)\): \(n!\).

### B. Understanding

- **9.07:** Proof sketch steps §9.1 (geometric expansion + termwise integration).
- **9.08:** Why radius cannot exceed distance to singularity (series would bound/ extend analytic).
- **9.09:** Boundary behaviour separate: \(\sum z^n/n\) at \(z=1\) diverges, \(z=-1\) converges (Vol. 11 Ch. 16 pattern transferred).

### C. Error analysis

- **9.10:** Student differentiates Taylor series at boundary point \(z=1\) for \(\sum z^n\). Correct interior only licence.
- **9.11:** Student: radius \(=\infty\) because coefficients \(a_n\to0\). Correct Cauchy–Hadamard focus \(|a_n|^{1/n}\) (Vol. 11 Ex. 16.18 pattern **stated**).

### D. Applications

- **9.12:** \(\sin z\) odd series coefficients from derivatives at \(0\).
- **9.13:** \(\frac{z}{e^z-1}\) series near \(0\)? Removable singularity — series \(\sum B_nz^n/n!\) Bernoulli flavour **named** (coefficients named, computation beyond).
- **9.14:** \(\tan z\) radius at \(0\): nearest poles \(\pm\pi/2\) \(\Rightarrow R=\pi/2\) (**stated** nearest-singularity principle applied; poles of \(\tan=\sin/\cos\) from Ch. 5 zeros).

### E. Transfer and review

- **9.15:** Uniqueness coefficients (**proved** \(a_n=f^{(n)}(a)/n!\)).
- **9.16:** \(\log(1+z)\) via integrating geometric termwise (\(|z|<1\)): \(-\log(1-z)\) series sign care — derive \(\log(1+z)=\sum(-1)^{n+1}z^n/n\).
- **9.17:** Radius Cauchy–Hadamard complex (**stated** Vol. 11 form): \(1/R=\limsup|a_n|^{1/n}\).
- **9.18:** Analytic continuation preview: Taylor discs overlapping glue (Ch. 16) — discs chain along paths.

### F. Optional challenge

- **9.19:** Natural boundary (**named**): series \(\sum z^{2^n}\) radius \(1\) but boundary everywhere singular (Hadamard gap **named**) — statement only.
- **9.20:** Identity theorem (**stated** precise Ch. 16): zeros with limit point in domain \(\Rightarrow f\equiv0\). Preview statement here, proof Ch. 16 sketch via Taylor coefficients.



---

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



---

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



---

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



---

# 13. Maximum Modulus, Liouville, and Fundamental Theorem of Algebra

**Starting point:** Cauchy estimates (Ch. 8).

**Destination:** Prove maximum modulus and Liouville, derive FTA, and state minimum modulus/reflection cautions with hypotheses.

## Readiness check

- **13.R1:** Cauchy estimate \(|f^{(n)}(a)|\le n!M/R^n\) source?
- **13.R2:** Entire bounded \(f\): derivatives at \(0\) for large \(R\)?
- **13.R3:** Polynomial root existence from Liouville idea in one line?

## 13.1 Maximum modulus (proved)

**Theorem.** If \(f\) analytic on connected open \(\Omega\) and \(|f|\) attains maximum at interior point \(a\), then \(f\) constant. *Proof (from integral formula):* if \(f(a)=M\) max, Taylor coefficients \(|a_n|\le M/R^n\) (Cauchy estimates §8.2 on discs) for all \(R\) up to boundary... Standard proof: mean value \(f(a)=\frac1{2\pi}\int_0^{2\pi}f(a+re^{it})dt\) (integral formula corollary — **proved** by formula with \(1/(z-a)\)... circularity guard: mean value follows from Cauchy formula by parametrising circle: \(f(a)=\frac1{2\pi i}\oint f(z)/(z-a)dz\), \(z=a+re^{it}\) gives mean. **Proved.**) If \(|f|\le M\) nearby and average \(=M\) (modulus max, rotate phase so \(f(a)=M\) real positive WLOG multiply by unimodular constant): real parts \(\le M\) averaging \(M\) \(\Rightarrow\) \(\operatorname{Re}f\equiv M\) on circles \(\Rightarrow\) \(f\equiv M\) (CR/identity — **sketched** from power series: coefficients vanish... use Cauchy estimates: \(f^{(n)}(a)\)... accept sketch flagged with main averaging step proved).

*Corollary (sketched):* nonconstant analytic \(f\) is open map flavour (**stated** open mapping theorem — named, not proved).

:::figure zeros-inside-preview
Maximum modulus picture not drawn (analytic modulus interior maxima are flat constants — a graph would mislead). Figure instead previews argument principle counting (Ch. 15): zeros/poles inside contour. Diagram labelled as for Ch. 15.
:::

### Worked example: \(f(z)=e^z\) no max modulus on \(\mathbb{C}\)

Entire nonconstant: \(|e^z|=e^x\to\infty\) as \(x\to\infty\): no interior maximum — consistent (maximum theorem needs attained interior max).

## 13.2 Liouville and FTA (proved)

**Liouville (proved):** entire bounded \(|f|\le M\) \(\Rightarrow\) \(f^{(n)}(0)=0\) for \(n\ge1\) by estimates \(|f^{(n)}(0)|\le n!M/R^n\to0\) (\(R\to\infty\)) \(\Rightarrow\) Taylor at \(0\) constant \(\Rightarrow f\) constant everywhere (Taylor radius \(\infty\) Ch. 9). Generalised: polynomial growth \(|f(z)|\le C|z|^n\) \(\Rightarrow\) polynomial degree \(\le n\) (**proved** same estimates for derivatives \(>n\)).

**FTA (proved from Liouville):** nonconstant polynomial \(p\) has root: else \(1/p\) entire; \(|p(z)|\to\infty\) as \(|z|\to\infty\) (leading term dominates — real estimate **proved** by factor \(|z|^d|a_d+\text{small}|\)) \(\Rightarrow1/p\) bounded entire \(\Rightarrow\) constant \(\Rightarrow p\) constant contradiction. **Proved** modulo leading-term estimate sketched.

### Boundary cases and a second worked example

**Second worked example (generalised Liouville in action).** \(f(z)=\sin z/z\) (\(f(0)=1\) removable): entire (removable extension Ch. 11 **proved**), bounded? \(|\sin(x+iy)|\le\cosh y\)-type growth unbounded as \(|y|\to\infty\) (Ch. 5 formula \(|\sin(iy)|=\sinh|y|\)), so Liouville does NOT apply — correctly, \(f\) nonconstant. Contrast \(f(z)=e^{-z^2}\): entire, bounded on real axis, unbounded along imaginary axis (\(e^{y^2}\)): nonconstant, no contradiction. Liouville needs boundedness on all of \(\mathbb{C}\) (every direction), checked via \(|f|\) estimates on circles \(R\to\infty\) in proof.

**Boundary cases.** (i) Bounded on disc \(\ne\) bounded entire. (ii) Polynomial growth \(|f|\le C|z|^n\) for large \(|z|\) only (plus continuity on compact disc gives global bound adjust) \(\Rightarrow\) polynomial (Ex. 13.15 **proved** estimates). (iii) Maximum modulus on bounded domain attained at boundary for nonconstant (Ex. 13.12 **stated** corollary). (iv) \(f\equiv0\) constant case in maximum theorem trivially included.

### Guided practice

- **13.G1:** \(f\) entire, \(|f(z)|\le1+|z|^2\): \(f\) polynomial degree \(\le2\) (estimates \(n\ge3\) vanish).
- **13.G2:** Minimum modulus caution: \(f(z)=e^z\) on \(\mathbb{C}\): \(|f|>0\) inf \(0\) not attained — minimum principle fails without no-zeros hypothesis (**stated**: if \(f\ne0\) analytic, \(1/f\) analytic \(\Rightarrow\) max applied to \(1/f\) gives min attained interior \(\Rightarrow\) constant — **proved** this conditional version).

## Chapter summary

Maximum modulus (proved via mean value/integral formula, sketch in coefficient step), Liouville + growth versions (proved estimates), FTA (proved). Minimum modulus needs nonvanishing hypothesis (proved conditional version).

## Independent exercises

### A. Fluency

- **13.01:** \(f(z)=z^2+1\) on closed disk \(|z|\le1\): max modulus on boundary (maximum principle corollary: nonconstant \(\Rightarrow\) max on boundary for bounded domains — **stated corollary** from interior theorem).
- **13.02:** Entire \(f\) with \(f^{(1)}(0)\) estimate: \(|f'(0)|\le M/R\to0\) bounded case.
- **13.03:** \(\sin z\) unbounded on \(\mathbb{C}\) (imag axis \(\sinh\)) not Liouville-applicable.
- **13.04:** Polynomial degree growth: \(|p(z)|\le C|z|^d\) tautology; converse direction 13.G1.
- **13.05:** \(1/p\) entire iff \(p\) never \(0\) (quotient analytic Ch. 6 rules).
- **13.06:** \(f(z)=e^{z^2}\) growth superpolynomial one direction: no polynomial bound globally (real \(x\to\infty\)).

### B. Understanding

- **13.07:** Mean value proof from Cauchy formula (§13.1 parametrisation).
- **13.08:** Why connectedness in maximum theorem (identity/Taylor coefficients propagation — **sketch**).
- **13.09:** FTA estimate: leading term dominates for large \(|z|\) (factor \(z^d\)).

### C. Error analysis

- **13.10:** Student: bounded analytic on \(\mathbb{C}\) (e.g. \(\sin z\) "bounded like real") \(\Rightarrow\) constant. Correct: \(\sin(iy)\) unbounded; Liouville hypotheses fail.
- **13.11:** Student: minimum modulus attained for any analytic \(f\). Refute \(e^z\) (13.G2).

### D. Applications

- **13.12:** \(f\) analytic on disk, continuous on closed, nonconstant: max on boundary (**stated corollary**; proof: interior max \(\Rightarrow\) constant in larger... boundary of domain subtlety flagged — **stated** form).
- **13.13:** Schwarz lemma flavour (**stated**): \(f\) analytic disk, \(f(0)=0,|f|\le1\Rightarrow|f(z)|\le|z|\). State only (proof via max modulus on \(f(z)/z\) — **sketched** admissible? Present as stated-with-proof-sketch: \(g(z)=f(z)/z\) removable... maximum on circles \(R\to1\) gives \(|g|\le1\) on smaller... flagged sketch).
- **13.14:** Casorati vs Liouville: essential singularity unbounded in every neighbourhood (**stated** Picard flavour Ch. 11) consistent with Liouville (global boundedness differs).

### E. Transfer and review

- **13.15:** Generalised Liouville proof (\(n\ge\) growth degree) from estimates.
- **13.16:** \(f\) entire and periodic bounded strip... instead: \(e^z\) not polynomial-bounded above (13.06 argument growth \(e^{x^2}\)).
- **13.17:** Minimum modulus conditional proof via \(1/f\) (13.G2 restate formal).
- **13.18:** Reflection (**named**): Schwarz reflection for real-symmetric analytic functions — named only.

### F. Optional challenge

- **13.19:** Open mapping (**stated**): nonconstant analytic maps open sets to open sets — statement only (proof via minimum modulus + argument principle Ch. 15 flavour).
- **13.20:** Picard little theorem (**named**): entire nonconstant omits at most one value — named landmark, proof far beyond (Liouville is elementary shadow).



---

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



---

# 15. Argument Principle and Rouché's Theorem

**Starting point:** Residues (Ch. 11), winding (Vol. 13 Chs. 7/15 flavour), contours (Ch. 7).

**Destination:** Count zeros minus poles by winding of \(f\circ\gamma\), prove Rouché from the stated principle, and locate polynomial roots rigorously.

## Readiness check

- **15.R1:** Argument principle statement (\(N-P\) formula).
- **15.R2:** \(f(z)=z\) on \(|z|=1\): \(f'/f=1/z\) integral?
- **15.R3:** Rouché hypothesis \(|g|<|f|\) on contour \(|f+g|\) zeros?

## 15.1 Argument principle (stated precise form)

**Theorem (argument principle — stated without proof).** Let \(f\) analytic on open containing positively oriented closed contour \(\gamma\) except poles inside, \(f\ne0\) on \(\gamma\). Then

\[
\frac1{2\pi i}\oint_\gamma\frac{f'(z)}{f(z)}dz=N-P,
\]
\(N\) zeros inside counted multiplicity, \(P\) poles inside counted order; equivalently winding \(n(f\circ\gamma,0)=N-P\). Proof omitted (**stated**; idea: factor \(f(z)=(z-a)^m g(z)\) locally, \(f'/f=m/(z-a)+g'/g\), residues add — **sketched reduction** in exercises; global factorisation across domain needs partial fractions of poles/zeros beyond scope).

:::figure argument-principle
Contour with marked zero (red) and pole (green) inside: winding of image curve around \(0\) counts difference per stated theorem. Multiplicities: double zero counts twice (stated).
:::

### Worked example: \(f(z)=z^2-1\) on \(|z|=2\)

Zeros \(\pm1\) inside (\(N=2\)), no poles (\(P=0\)): \(\oint f'/f=2\pi i\cdot2=4\pi i\). Direct residue check: \(f'/f=2z/(z^2-1)=\frac1{z-1}+\frac1{z+1}\) residues \(1+1=2\) ✓ (residue theorem **stated** Ch. 11 consistency).

## 15.2 Rouché (proved from argument principle)

**Theorem.** On contour \(\gamma\), if \(|g(z)|<|f(z)|\) everywhere on \(\gamma\) (\(f,g\) analytic inside/on except poles... standard form: \(f,g\) analytic on/inside, strict inequality on \(\gamma\)), then \(f\) and \(f+g\) have same number of zeros inside counting multiplicity.

*Proof (from stated argument principle):* \(h_t=f+tg\), \(0\le t\le1\): never \(0\) on \(\gamma\) (\(|h_t|\ge|f|-t|g|>0\)); zero count \(N(t)=\frac1{2\pi i}\oint h_t'/h_t\) continuous integer \(\Rightarrow\) constant (**proved** modulo stated principle + integral continuity in \(t\) — continuity of integral under uniform convergence **sketched** Vol. 11 rules). Hence \(N(0)=N(1)\). **Dependency flagged: proved from stated argument principle.**

### Worked example: \(p(z)=z^3+10z\) roots inside the unit circle (proved via Rouché)

On \(|z|=1\) split \(p=f+g\) with \(f(z)=10z\), \(g(z)=z^3\). Then \(|g(z)|=1<10=|f(z)|\) everywhere on \(|z|=1\). By Rouché, \(p\) and \(f\) have the same number of zeros inside \(|z|=1\) counting multiplicity. \(f\) has exactly one (simple zero at \(0\)). Hence \(p\) has exactly one zero inside the unit disc (counted with multiplicity; indeed \(p(z)=z(z^2+10)\) has zeros \(0,\pm i\sqrt{10}\), only \(0\) inside). **Proved** from the stated argument principle, as flagged in §15.2. (Choosing a valid dominant split and verifying the strict inequality at *every* contour point is the skill being trained; tempting splits like \(f=2z\) for \(z^4+2z+1\) on \(|z|=1\) fail strictness at \(z=1\).)

### Boundary cases and a second worked example

**Second worked example (Rouché annulus count).** \(p(z)=z^4-5z^2+4=(z^2-1)(z^2-4)\) (Ex. 15.12 restated as worked example with checks): on \(|z|=3/2\), dominant term \(-5z^2\): \(|{-5z^2}|=11.25\), \(|z^4+4|\le(3/2)^4+4=9.0625<11.25\) ✓ strict everywhere by reverse triangle (actually need \(\max_{|z|=3/2}|z^4+4|\le|z|^4+4\) by triangle — bound valid). Rouché: \(p\) has same zeros inside \(|z|=3/2\) as \(-5z^2\): \(2\) counting multiplicity (double zero at \(0\) of dominant). Exact roots \(\pm1\) inside ✓, \(\pm2\) outside ✓ consistent. On \(|z|=1/2\): dominant constant \(4\): \(|z^4-5z^2|\le1/16+5/4=1.3125<4\) ✓: \(0\) zeros inside \(1/2\) (exact roots \(\pm1,\pm2\) outside ✓).

**Boundary cases.** (i) Zero on contour: argument principle hypothesis \(f\ne0\) on \(\gamma\) fails — counts undefined. (ii) Rouché strictness: equality at one contour point breaks homotopy \(h_t\ne0\) argument (Ex. 15.09). (iii) Multiplicity: dominant \(5z^2\) double zero counts \(2\) (Ex. 15.10 correction). (iv) Poles: meromorphic Rouché **stated** extension only (§15 Ex. 15.16).

### Guided practice

- **15.G1:** \(f(z)=z^3-2z+10\) on \(|z|=2\): dominant constant \(10\) vs \(|z^3-2z|\le8+4=12\not<10\) fails — enlarge/use \(|z|=3\): \(|10|<27-6\) reverse: split \(f_0=z^3\) (\(27\)) vs \(|{-2z+10}|\le6+10=16<27\) ✓: \(3\) zeros inside \(|z|=3\). (Worked with \(|z|=3\).)
- **15.G2:** Every degree \(d\) polynomial has \(d\) roots in \(\mathbb{C}\) counting multiplicity via Rouché on large circle: \(f=a_dz^d\), \(|g|<|f|\) for large \(R\) (leading dominance estimate Ch. 13 Ex. 13.09 pattern) \(\Rightarrow\) \(N=d\). Alternative FTA proof (cf. Liouville Ch. 13 proved) — consistency of two proofs noted.

## Chapter summary

Argument principle **stated** (\(N-P\) winding/residue). Rouché **proved from it** (homotopy integer constancy). Root-location dominance arguments are rigorous with explicit contour inequalities.

## Independent exercises

### A. Fluency

- **15.01:** \(f(z)=z\) on \(|z|=1\): \(N-P=1\) (integral \(2\pi i\)).
- **15.02:** \(f(z)=1/z\) meromorphic: \(f'/f=-1/z\): integral \(-2\pi i\): \(N-P=-1\) (\(P=1\)) ✓ stated principle.
- **15.03:** Zeros of \(z^2+1\) inside \(|z|=2\): \(2\) (argument principle application **stated**).
- **15.04:** Rouché split \(z^4+5z^2+1\) on \(|z|=1\): dominant constant \(1\)? \(|5z^2+z^4|\le6\) no. Dominant \(5z^2\) on \(|z|=1\): \(|z^4+1|\le2<5\) ✓: \(2\) zeros inside (counted mult., both at... \(5z^2\) double zero \(0\) transfers).
- **15.05:** \(e^z\) no zeros: argument principle \(N=0\) any contour (consistent).
- **15.06:** \(f(z)=z-3\) on \(|z|=2\): \(N=0\) (zero outside) integral \(0\) via \(f'/f=1/(z-3)\) residue pole outside — Cauchy Ch. 8.

### B. Understanding

- **15.07:** Factorisation sketch for argument principle (local \((z-a)^m\) residue contribution \(m\)).
- **15.08:** Rouché proof steps (§15.2) — continuity+integer.
- **15.09:** Strict inequality essential: \(|g|\le|f|\) allows contour zero at equality point (\(f+g\) zero on \(\gamma\) breaks count).

### C. Error analysis

- **15.10:** Student counts distinct zeros ignoring multiplicity. Correct: argument principle counts multiplicity (factor \((z-a)^m\)).
- **15.11:** Student applies Rouché with \(|g|<|f|\) only at sample points. Correct: every point of contour, explicit max estimate needed.

### D. Applications

- **15.12:** \(p(z)=z^4-5z^2+4\): roots \(\pm1,\pm2\) exact factorisation \((z^2-1)(z^2-4)\); Rouché annulus counts: \(|z|=1/2\): dominant \(4\)? \(|z^4-5z^2|\le1/16+5/4<4\) \(\Rightarrow0\) inside \(1/2\) ✓; \(|z|=3/2\): dominant \(-5z^2\)? \(|z^4+4|\le5.06+4=9.06\), \(|{-5z^2}|=11.25\) ✓ \(\Rightarrow2\) inside \(3/2\); total \(4\) on large circle \(\Rightarrow\) remaining \(2\) in annulus — consistent exact roots (**stated licence** Rouché proved-from-stated chain).
- **15.13:** \(z^5+z+1\) on \(|z|=1\): split \(f=z+1\) fails at \(-1\) on contour — state failure honestly; use \(|z|=1.2\) with \(f=z^5\) dominant: \(|z|=1.2\): \(|z+1|\le2.2<1.2^5\approx2.49\) ✓ \(\Rightarrow5\) zeros inside \(1.2\) (true all roots bounded by \(1+1\) Cauchy bound flavour **stated**).
- **15.14:** Hurwitz flavour (**named**): uniform limits of analytic zero-free functions... named only.

### E. Transfer and review

- **15.15:** Winding definition \(n(f\circ\gamma,0)=\frac1{2\pi i}\oint (f\circ\gamma)'/(f\circ\gamma)\)... composition derivative chain rule **stated** Ch. 6 — equivalence to \(N-P\) is argument principle.
- **15.16:** Rouché with poles (meromorphic form, **stated** extension): if \(f,g\) are meromorphic with the same poles inside (counted with order) and \(|g|<|f|\) on \(\gamma\), then \(f\) and \(f+g\) have the same \(N-P\). (This chapter proves only the analytic case; the meromorphic statement is **stated**, flagged.)
- **15.17:** \(f'/f\) residues at zero order \(m\): \(m\); at pole order \(m\): \(-m\) (Laurent log-derivative computation **sketched**: \(f=(z-a)^mg\), \(f'/f=m/(z-a)+g'/g\) analytic second term).
- **15.18:** \(p(z)=z^3-1\) on \(|z|=2\): \(3\) roots inside via 15.G2 pattern (\(|z^3|=8>|{-1}|\) dominant).

### F. Optional challenge

- **15.19:** Eneström–Kakeya flavour (**named**): polynomial roots annulus from coefficient ratios (min/max \(|a_k/a_{k+1}|\)) — named theorem statement only.
- **15.20:** Fundamental theorem via Rouché (15.G2) vs Liouville (Ch. 13): compare dependencies (argument principle **stated** vs Liouville proved) — honest bookkeeping exercise.



---

# 16. Analytic Continuation, Riemann Sphere, Synthesis

**Starting point:** Taylor/Laurent (Chs. 9–10), Möbius/sphere (Ch. 14), residues (Ch. 11).

**Destination:** Continue functions along paths via Taylor discs, prove uniqueness via identity theorem (**stated** form with sketched proof), work on Riemann sphere, and synthesise the volume's proof dependencies.

## Readiness check

- **16.R1:** \(\log(1+z)\) series continuation beyond disc \(|z|<1\) via \(\log\) branches meaning?
- **16.R2:** Identity theorem statement.
- **16.R3:** \(1/z\) on sphere: pole at \(0\), zero at \(\infty\)?

## 16.1 Analytic continuation (disc chains, proved uniqueness modulo stated identity)

Given \(f\) analytic near \(a\) with Taylor disc, germs at overlapping discs matching on overlaps chain along polygonal paths. **Monodromy examples:** \(\log\) continuing around \(0\) adds \(2\pi i\) per loop (branches Ch. 4); \(z^{1/2}\) around \(0\) flips sign (two loops return). Continuation along different paths may disagree (multivalued functions: Riemann surfaces **named** as bookkeeping device).

**Identity theorem (stated precisely; proof sketched).** If \(f,g\) analytic on connected open \(\Omega\) and \(f=g\) on a set with limit point in \(\Omega\) (e.g. convergent sequence of distinct points), then \(f\equiv g\) on \(\Omega\). *Sketch:* set where all derivatives agree... Taylor coefficients at limit point vanish by continuity of derivatives (sequence of zeros \(\Rightarrow\) derivatives zero at limit via repeated differentiation/Rolle flavour — **sketched**, full proof omitted flagged), then connectedness propagates disc-by-disc (**sketched** open/closed argument). Uniqueness of continuation: two continuations along same path agreeing initially agree everywhere by identity theorem on tube domain — **stated corollary** dependency flagged.

## 16.2 Riemann sphere and meromorphic on sphere

Sphere \(\hat{\mathbb{C}}=\mathbb{C}\cup\{\infty\}\) via stereography (Vol. 13 Ch. 9 Ex. 9.20 compactification; Fig. Ch. 14). Rational functions extend meromorphic on sphere (pole at \(\infty\) if \(\deg\) numerator \(\ge\) denominator... order at \(\infty\) via \(w=1/z\) substitution (**proved** coordinate computation)). Residue at \(\infty\) convention Ch. 11 (**stated** sum-zero rule). \(\exp\) has essential singularity at \(\infty\) (Laurent in \(1/z\) infinite principal \(e^{1/w}\) at \(w=0\) — **proved** substitution Ch. 10 pattern).

:::figure sphere-chart
Riemann sphere with north pole \(\infty\) (schematic projection, identification exact as captioned Ch. 14). Functions analytic at \(\infty\) = analytic in \(1/z\) coordinate at \(0\).
:::

### Worked example: \(f(z)=z/(z^2+1)\) at \(\infty\)

\(g(w)=f(1/w)=\frac{1/w}{1/w^2+1}=\frac{w}{1+w^2}\): \(g(0)=0\) removable/zero at \(\infty\) order \(1\) (**proved** substitution). Finite residues: at \(\pm i\): \(\lim (z\mp i)f\): at \(i\): \(i/(2i)=1/2\); at \(-i\): \(-i/(-2i)=1/2\); Res\(_\infty\) via \(w\): \(g(w)/w^2\)... sum-zero **stated** rule: Res\(_\infty=-(1/2+1/2)=-1\) check via definition coeff: \(f(1/w)(-1/w^2)= -\frac{1}{w(1+w^2)}=-\sum(-1)^kw^{2k-1}\): coeff \(w^{-1}\) is \(-1\) \(\Rightarrow\) Res\(_\infty=-1\) by Ch. 11 convention definition — consistent (**stated rule**, computation here).

### Boundary cases and a second worked example

**Second worked example (continuation of \(\sum z^n\) disc chain).** \(f(z)=1/(1-z)\) Taylor discs: centre \(0\) radius \(1\); centre \(1/2\) radius \(1/2\)... chain along upper semicircle to centre \(2\) (disc radius \(1\), distance to pole \(1\)) reaching values at \(z=2\): \(1/(1-2)=-1\) via Taylor at \(2\): \(-\sum(z-2)^n\) evaluated \(z=2\) gives \(-1\) ✓ continuation agrees with rational formula (uniqueness via identity theorem **stated**: both analytic on \(\mathbb{C}\setminus\{1\}\) connected agreeing near \(0\) \(\Rightarrow\) agree on overlaps along path — **stated corollary** §16.1). Lower semicircle chain gives same values (rational single-valued; contrast log monodromy).

**Boundary cases.** (i) Continuation across pole disc fails (radius shrinks to \(0\) approaching pole from disc centres — chain cannot cross). (ii) Identity theorem disconnected counterexample (Ex. 16.07). (iii) Essential singularity at \(\infty\) for \(e^z\): no continuation issue in plane, sphere chart essential (Ex. 16.04 **proved** substitution). (iv) Monodromy: log \(+2\pi i\) per loop vs rational \(0\) — path dependence is function-dependent (named monodromy theorem Ex. 16.08 for simply connected domains **stated**).

### Guided practice

- **16.G1:** Identity theorem application: \(e^z\) series vs \(\cos/\sin\) combos agreeing on real points (set with limit point) \(\Rightarrow\) analytic identity on \(\mathbb{C}\) (Euler formula extension — values on \(\mathbb{R}\) matched by real exp trig series **stated** Vol. 7; conclusion via **stated** identity theorem).
- **16.G2:** \(\sqrt{z}\) continuation sign flip around circle \(|z|=1\) once: argument increases \(2\pi\), half-angle \(+\pi\) \(\Rightarrow\) negative (**proved** polar/branch computation along path).

## Chapter summary

Continuation = overlapping Taylor discs; uniqueness by identity theorem (**stated**, sketched proof). Sphere adjoins \(\infty\) with \(1/z\) chart; rational functions meromorphic on sphere (proved substitution). Monodromy (log, roots) shows path dependence — Riemann surfaces named as resolution bookkeeping.

## Independent exercises

### A. Fluency

- **16.01:** \(1/(1-z)\) continuation along real axis past \(z=1\)? (Pole blocks: discs cannot cross pole; continuation around via complex path to \(z>1\) values via formula \(1/(1-z)\) rational — disc chain around pole in plane works, series at \(2\) Taylor \(\sum(z-2)^n/(-1)^{n+1}\)... state disc centre \(2\) radius \(1\).)
- **16.02:** \(\log\) continuation around unit circle once: \(+2\pi i\).
- **16.03:** \(z^{-1}\) at \(\infty\) on sphere: zero order \(1\) (\(g(w)=w\)).
- **16.04:** \(e^z\) at \(\infty\): essential (substitution).
- **16.05:** Constant function continuations trivial uniqueness.
- **16.06:** \(f\) analytic sphere \(\Rightarrow\) rational (**stated** Liouville corollary: entire + pole at \(\infty\) only... precise: analytic on sphere \(\Rightarrow\) constant (compact \(\Rightarrow\) max modulus); meromorphic on sphere \(\Rightarrow\) rational — **stated** form with Liouville dependency flagged).

### B. Understanding

- **16.07:** Identity theorem hypotheses: connected domain essential (disjoint discs counterexample flavour: \(0\) on one disc, \(1\) on other analytic disconnected domain).
- **16.08:** Continuation along path vs arbitrary: monodromy theorem (**named**: simply connected domain \(\Rightarrow\) path-independent — **stated named**, proof beyond).
- **16.09:** Sphere chart overlap \(z\leftrightarrow1/z\) transition (**proved** Möbius Ch. 14).

### C. Error analysis

- **16.10:** Student: analytic on disconnected open, agreement on one component \(\Rightarrow\) agreement everywhere. Correct: connectedness needed identity theorem.
- **16.11:** Student: continuation unique even across pole. Correct: poles/essential block or branch ambiguity; identity theorem domain must be common connected domain of both continuations.

### D. Applications

- **16.12:** \(\Gamma\)-flavour named: functional equation continuation — named only (Gamma from Ch. 5 Ex. 5.19 named).
- **16.13:** \(\zeta\) flavour named: Riemann zeta continuation to \(\Re s>1\)... named landmark only.
- **16.14:** Schwarz reflection (**named** Ch. 13): real-symmetric continuation across real segment — named.

### E. Transfer and review

- **16.15:** Taylor disc chain for \(\log(1+z)\) from \(0\) to \(2\) going above \(-1\) pole of derivative... discs centred along upper semicircle radius \(<\text{distance to }-1\) — construction sketch (**stated** disc chaining; branch value upper side).
- **16.16:** Rational on sphere classification (**stated** 16.06): poles finite + \(\infty\).
- **16.17:** \(f(z)=1/(z^2+1)\) Res\(_\infty\): Laurent \(z^{-2}-z^{-4}+\cdots\) no \(z^{-1}\) in \(1/z\) expansion... coeff check Res\(_\infty=0\) consistent sum-zero (finite \(\mp i/2\)).
- **16.18:** Synthesis dependency list (reproduce reference proof-status with chapter pointers).

### F. Optional challenge

- **16.19:** Riemann surfaces (**named**): branched coverings resolving multivaluedness (log surface infinite helicoid flavour) — named only.
- **16.20:** Picard theorems as **named landmarks** (little Picard: a nonconstant entire function omits at most one complex value; great Picard: in every punctured neighbourhood of an essential singularity the function takes every complex value infinitely often, with at most one exception). State precisely; no proof given.



---

# Quick Reference · Glossary and Symbols

## Core formulas (branches/hypotheses in chapters)

\(z=x+iy=r e^{i\theta}\), \(\bar z=x-iy\), \(|z|=r\). \(\exp z=e^x(\cos y+i\sin y)\), period \(2\pi i\). Principal \(\operatorname{Log}z=\ln r+i\operatorname{Arg}z\), \(-\pi<\operatorname{Arg}\le\pi\) cut convention stated per chapter (open strip variant noted). \(z^\alpha=e^{\alpha\operatorname{Log}z}\).

Contour: \(\int_\gamma f(z)dz=\int_a^b f(\gamma(t))\gamma'(t)dt\). Circle \(|z-a|=R\) CCW: \(\oint dz/(z-a)=2\pi i\).

Cauchy integral formula (analytic on/inside): \(f^{(n)}(a)=\frac{n!}{2\pi i}\oint f(z)/(z-a)^{n+1}dz\).

Residue theorem (stated general): \(\oint_\gamma f=2\pi i\sum\) winding\(\times\)Res. Taylor radius; Laurent in annulus \(r_1<|z-a|<r_2\): coefficients \(c_n=\frac1{2\pi i}\oint f(z)/(z-a)^{n+1}dz\).

## Theorems: proof status

- **Proved here:** exp/log (principal, on cut plane) properties from real series; CR equivalence (with \(C^1\)/partial-continuity hypotheses stated); contour parametrisation computations; Cauchy theorem for star-shaped/circle-bounded by power series + Goursat **stated** extension flagged; Cauchy integral formula from Laurent/coefficient case; Taylor radius basics; singularity classification via Laurent; residue = Laurent \(c_{-1}\) (definition) and circle computations; maximum modulus (from integral formula); Liouville; FTA from Liouville; Möbius circle-to-circle (algebra); Rouché **from stated argument principle**.
- **Stated without proof:** Goursat's theorem (general Cauchy); general residue theorem (arbitrary contours — proved for circles/annular pieces); argument principle; identity theorem in full generality used for continuation (sketched via power series); Riemann mapping theorem (**named only**); Casorati–Weierstrass / Picard (**named only**).

## Glossary

- **Analytic/holomorphic at \(a\):** complex-differentiable in a neighbourhood (stronger than differentiable at a point alone in general — equivalence needs CR regularity care, Ch. 6).
- **Branch cut/branch:** cut domain + choice of argument/log making it single-valued analytic.
- **Removable pole essential:** isolated singularity types by Laurent principal part (empty / finite / infinite).
- **Residue:** Laurent \(z^{-1}\) coefficient; contour integral \(2\pi i\times\)Res per winding.
- **Conformal:** angle-preserving (holomorphic with \(f'\ne0\)).
- **Analytic continuation:** extension along paths/matching on overlaps; uniqueness by identity theorem.

## Symbols

\(i^2=-1\); \(\mathbb{C}\); \(\bar z\); \(|z|\); \(\operatorname{Arg},\operatorname{Log}\); \(\oint_\gamma\); \(\operatorname{Res}(f,a)\); \(winding(\gamma,a)\); \(\infty\) on Riemann sphere.

## Proof-status labels used

- **Proved / sketched / stated without proof** as in Vol. 11. Orientation CCW default; clockwise contours flip sign explicitly.


---

# Worked Solutions


---

## Chapter 1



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


---

## Chapter 2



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


---

## Chapter 3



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


---

## Chapter 4



**4.R1** Series separate real \(e^x\cos y\), imag \(e^x\sin y\).

**4.R2** \(\infty\).

**4.R3** \(\cos2\pi+i\sin2\pi=1\).

**4.G1** \(ei\).

**4.G2** As stated: \(\operatorname{Log}(1)=0\) principal wraps \(2\pi i\to0\).

**4.01** \(-1\).

**4.02** \(e^2\) (modulus \(e^x\)).

**4.03** Proof in statement.

**4.04** \(\ln5+i\arctan(4/3)\), \(\arctan(4/3)\approx0.9273\).

**4.05** \(0\) (\(\cos\pi/2-\cos\pi/2\) imag cancels, real \(0\)) — compute: \(i+(-i)=0\).

**4.06** Principal sqrt on slit plane analytic (Ch. 6 forward); other branch negative.

**4.07** Cauchy product sketch flagged.

**4.08** **Stated** monodromy/covering argument.

**4.09** Example as stated, correction \(-2\pi i\).

**4.10** Counterexample as stated.

**4.11** \(|e^z|=e^x>0\) never \(0\).

**4.12** Solutions as stated.

**4.13** Principal-by-approach \(1+i\sqrt3\); other roots multiply by \(e^{\pm2\pi i/3}\).

**4.14** \(\ln e^x=x\).

**4.15** \(e^ze^{-z}=e^0=1\).

**4.16** \(e^{z-w}=1\Rightarrow\) by 4.03 difference in \(2\pi i\mathbb{Z}\).

**4.17** Forward statement only (proved Ch. 6).

**4.18** Branches differ constants \(2\pi ik\); all inverses on slit plane modulo period.

**4.19** Named monodromy.

**4.20** Surjectivity proof as stated.


---

## Chapter 5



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


---

## Chapter 6



**6.R1** §6.1.

**6.R2** §6.1.

**6.R3** Nowhere (worked example).

**6.G1** CR verified.

**6.G2** Only at \(0\), derivative \(0\).

**6.01** \([(a+h)^3-a^3]/h=3a^2+3ah+h^2\to3a^2\).

**6.02** \([e^{a+h}-e^a]/h=e^a[e^h-1]/h\); limit \([e^h-1]/h\to1\) from series \(1+h+\cdots\) (**sketched/stated** termwise dependency flagged).

**6.03** \([1/(2+h)-1/2]/h=-1/[2(2+h)]\to-1/4\).

**6.04** \(|z_n^2-(1+i)^2|=|z_n-(1+i)||z_n+(1+i)|\to0\) (bounded second factor eventually).

**6.05** Nowhere (CR/quotients as stated).

**6.06** 6.G2.

**6.07** §6.2 computations: real \(h\): \(u_x+iv_x\); imag \(h=it\): quotient \(\to v_y-iu_y\); equality equivalent CR (real/imag parts).

**6.08** \(C^1\) gives uniform \(o(|h|)\) for \(u,v\) jointly (**sketched**); Looman–Menchoff **stated without proof**.

**6.09** \(z^2\sin(1/z)\) differentiable at \(0\) (quotient \(\le|h|\)) but no neighbourhood power series (essential singularity Ch. 11 **stated** classification) — point vs neighbourhood distinction.

**6.10** \(\bar z\) refutation.

**6.11** Correct hypotheses as stated.

**6.12** CR verified computations.

**6.13** \(v_y=u_x=2x\Rightarrow v=2xy+g(y)\); \(v_x=2y=-u_y=2y\) gives \(g'=0\) on interval \(\Rightarrow C\). (**Proved** on rectangle/convex domain; general domain **stated**.)

**6.14** Series entire (Ch. 5 radius \(\infty\) + Vol. 11 termwise differentiation **stated** rules) \(\Rightarrow\) analytic.

**6.15** Limit algebra with complex sequences (metric sequential criterion **stated** Vol. 13).

**6.16** Chain rule **stated** (\(o(h)\) proof pattern Vol. 11).

**6.17** Infinitesimal multiplication interpretation **stated** Ch. 14 preview.

**6.18** Harmonic conclusion **stated** under \(C^2\)/analytic smoothness (Ch. 8).

**6.19** \(v\equiv0\): CR \(u_x=v_y=0,\ u_y=-v_x=0\) \(\Rightarrow u\) constant on connected open (real MVT Vol. 11 pattern) \(\Rightarrow f\) constant. **Proved under \(C^1\).**

**6.20** Nowhere as computed.


---

## Chapter 7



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


---

## Chapter 8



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


---

## Chapter 9



**9.R1** §9.1.

**9.R2** \(\infty\); \(1\).

**9.R3** \(|z|<1\).

**9.G1** Odd terms match sine series Ch. 5 (derivatives cycle \(\sin,\cos,-\sin,-\cos\)).

**9.G2** \(R=1\) ratio limit \(1\); boundary \(z=-1\) series \(\sum(-1)^{...}\) harmonic-type diverges at \(\log0\) singularity side — boundary analysis separate (**stated**).

**9.01** \(\sum z^n/n!\), at \(0\) coeff \(1/n!\Rightarrow\) series itself; radius \(\infty\).

**9.02** \(\frac12\sum(z/2)^n=\sum z^n/2^{n+1}\); ratio \(1/2\): \(R=2\) pole at \(2\) ✓.

**9.03** \(\infty\) (entire Ch. 5).

**9.04** Termwise inside disc licence §9.2 (**proved** subdisc uniformity sketched).

**9.05** \(0\): ratio \((n+1)|z|\to\infty\) any \(z\ne0\).

**9.06** \(f^{(n)}(0)=n!\) from series \(\sum z^n\) differentiating / formula.

**9.07** §9.1 steps.

**9.08** Series sum analytic on its disc; if disc included singularity point interior, sum would extend \(f\) analytically across (contradiction with definition of singularity — **sketch**; precise **stated** principle).

**9.09** Boundary examples as stated (diverge/conditionally converge, interior licence only).

**9.10** Boundary differentiation unjustified; interior disc only.

**9.11** Hadamard correction **stated**.

**9.12** Even derivatives \(0\), odd \(\pm1\): series Ch. 5.

**9.13** Bernoulli flavour **named**; removable at \(0\) (limit \(1\)) series exists by Ch. 11 preview (proved Ch. 11 removable extension).

**9.14** \(R=\pi/2\) via **stated** nearest singularity + Ch. 5 pole locations \(\cos z=0\).

**9.15** Coefficients formula.

**9.16** Integrate \(\sum(-w)^{n}\)... \(\frac1{1+z}=\sum(-1)^nz^n\) (\(|z|<1\)); integrate termwise \(0\to z\): \(\log(1+z)\) principal consistent on disc (subset slit plane) — **proved** via licence + value \(0\) at \(0\).

**9.17** Hadamard **stated**.

**9.18** Disc-chain preview Ch. 16.

**9.19** Hadamard gap **named statement** (radius \(1\) coefficients sparse; natural boundary claim **stated**).

**9.20** Identity theorem **stated** preview (proved sketch Ch. 16).


---

## Chapter 10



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


---

## Chapter 11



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


---

## Chapter 12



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


---

## Chapter 13



**13.R1** Cauchy integral formula + ML bound (Ch. 8).

**13.R2** \(0\) for \(n\ge1\) (\(R\to\infty\)).

**13.R3** \(1/p\) bounded entire \(\Rightarrow\) constant contradiction.

**13.G1** Estimates \(n\ge3\): \(|f^{(n)}(0)|\le n!(1+R^2)/R^n\to0\) (bound on \(|z|=R\): \(1+R^2\)) \(\Rightarrow\) polynomial degree \(\le2\) (**proved**).

**13.G2** Conditional minimum principle as stated.

**13.01** Boundary maximum **stated corollary** (interior theorem applied on slightly larger domain flavour — flag: precise bounded-domain form **stated**).

**13.02** \(M/R\to0\).

**13.03** \(|\sin iy|=\sinh y\to\infty\).

**13.04** Forward trivial; converse 13.G1.

**13.05** Quotient rule analytic where denominator \(\ne0\) (Ch. 6 stated rules).

**13.06** Real \(x\): \(e^{x^2}/x^n\to\infty\) all \(n\) (exponential beats polynomial **stated** Vol. 11 standard limits).

**13.07** Parametrisation computation §13.1.

**13.08** Taylor coefficients at max point vanish \(\Rightarrow\) series constant near point \(\Rightarrow\) identity theorem propagates (**stated** Ch. 16 form; sketch flagged).

**13.09** Factor estimate: \(|p(z)|\ge|z|^d(|a_d|-\sum_{k<d}|a_k||z|^{k-d})\to\infty\) (**proved** algebra of limits).

**13.10** Correction Ch. 5 unbounded \(\sin iy\).

**13.11** \(e^z\) inf \(0\) unattained.

**13.12** **Stated** boundary corollary (flagged domain subtlety: apply interior theorem to domain enlarged slightly where possible...).

**13.13** Schwarz **stated** (proof sketch via \(g(z)/z\) maximum modulus flagged sketch-level, removable singularity Ch. 11).

**13.14** Local unboundedness essential vs global bounded entire: different quantifiers, no contradiction.

**13.15** Estimates with \(M_R\le C(1+R^n)\): \(|f^{(k)}(0)|\le k!C(1+R^n)/R^k\to0\) for \(k>n\).

**13.16** Growth argument 13.06.

**13.17** \(1/f\) analytic (nonvanishing), \(\min|f|\) attained interior \(\Rightarrow|1/f|\) max interior \(\Rightarrow1/f\) constant \(\Rightarrow f\) constant. **Proved conditional.**

**13.18** Reflection named only.

**13.19** Open mapping **stated**.

**13.20** Picard little **named**.


---

## Chapter 14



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


---

## Chapter 15



**15.R1** §15.1.

**15.R2** \(2\pi i\) (\(N=1\)).

**15.R3** Same count inside (**proved from stated** principle).

**15.G1** \(3\) zeros inside \(|z|=3\) as worked.

**15.G2** \(d\) roots large circle (leading dominance).

**15.01** \(1\).

**15.02** \(-1\).

**15.03** \(2\) **stated** principle application (zeros \(\pm i\) inside \(|z|=2\) direct).

**15.04** \(2\) inside.

**15.05** \(0\) consistent (exp never \(0\) Ch. 4 proved).

**15.06** \(0\) Cauchy (Ch. 8 formula \(a=3\) outside contour \(\Rightarrow\) integral of analytic-inside integrand \(1/(z-3)\) zero by Cauchy theorem **stated** Goursat Ch. 8 licence).

**15.07** Local factorisation residue sketch §15.1 (global proof **stated**).

**15.08** §15.2 steps.

**15.09** Equality permits \(f+g=0\) on \(\gamma\): e.g. \(f(z)=z\), \(g(z)=-z\) on \(|z|=1\) has \(|g|=|f|\) everywhere and \(f+g\equiv0\) on \(\gamma\), breaking the \(h_t\ne0\) homotopy — strictness is load-bearing. (Non-strict Rouché conclusions can fail exactly at such contour zeros.)

**15.10** Multiplicity correction.

**15.11** Uniform contour estimate required (triangle inequalities on whole circle as examples).

**15.12** Counts \(0,2,\) annulus \(2\) consistent factorisation.

**15.13** \(5\) inside \(1.2\) as worked (root bound \(|z|\le1+\max|a_k/a_d|\) **stated** Cauchy bound flavour).

**15.14** Hurwitz **named only**.

**15.15** Winding equivalence = argument principle **stated**.

**15.16** Analytic Rouché proved-from-stated; meromorphic extension **stated** (same proof with \(P\) fixed if poles shared — flagged).

**15.17** Log-derivative residues \(m,-m\) local computation (**sketched** \(g'/g\) analytic: \(g(a)\ne0\)).

**15.18** \(3\) via dominance.

**15.19** Eneström–Kakeya **named statement**: roots in annulus \(\min|a_k/a_{k+1}|\le|z|\le\max|a_k/a_{k+1}|\) (positive coefficients form **stated**). Named only.

**15.20** Dependency comparison: Rouché route depends on **stated** argument principle; Liouville route (Ch. 13) uses proved Cauchy estimates + leading-term estimate — FTA fully proved there; here alternative conditional proof. Bookkeeping as stated.


---

## Chapter 16



**16.R1** Branch/path matters; continuation around branch point changes value (monodromy).

**16.R2** §16.1 statement.

**16.R3** Pole order \(1\) at \(0\); zero at \(\infty\) (\(g(w)=w\)).

**16.G1** Identity on \(\mathbb{R}\) (limit point set) \(\Rightarrow\) on \(\mathbb{C}\) by **stated** identity theorem.

**16.G2** Sign flip computation as stated (continuous argument along path).

**16.01** Disc at \(2\) radius \(1\) (distance to pole \(1\)) expansion of rational formula (**proved** by Taylor at \(2\) of \(1/(1-z)\), pole distance Ch. 9 **stated** radius principle).

**16.02** \(+2\pi i\) (argument increases \(2\pi\) once around).

**16.03** \(g(w)=w\) zero order \(1\) at \(w=0\).

**16.04** \(e^{1/w}\) essential at \(w=0\) (Ch. 10 Laurent infinite).

**16.05** Constant germs match trivially everywhere.

**16.06** Sphere statements **stated** (Liouville/max dependencies flagged): analytic on sphere constant; meromorphic \(\Rightarrow\) rational **stated**.

**16.07** Disconnected counterexample: domain two discs, \(f\equiv0\) disc1, \(f\equiv1\) disc2 analytic on union, agrees with \(0\) on disc1 (limit points) not everywhere.

**16.08** Monodromy theorem **named statement**: continuation in simply connected domain path-independent (proof omitted).

**16.09** Transition \(1/z\) Möbius (Ch. 14 proved algebra).

**16.10** Connectedness correction.

**16.11** Common connected domain + agreement set with limit point required; poles break domain.

**16.12** Gamma named only.

**16.13** Zeta named only.

**16.14** Reflection named only.

**16.15** Disc chain sketch as stated (upper branch values; lower path gives values differing \(2\pi i\) — monodromy).

**16.16** Rational classification **stated** 16.06.

**16.17** Res\(_\infty=0\) check (**stated** sum-zero consistency with Ch. 11 convention computation).

**16.18** Synthesis: Ch1-3 arithmetic/polar/transformations proved (trig addition **stated** inputs); Ch4 exp/log principal proved (log no-global **stated**); Ch5 trig/powers proved formulas; Ch6 CR proved under \(C^1\) (Looman **stated**); Ch7 contours proved computations (reparametrisation **stated**); Ch8 Cauchy Goursat **stated**, formula/estimates sketched-proved from it; Ch9 Taylor sketched from formula, radius principle **stated**; Ch10 Laurent **stated** (sketch idea); Ch11 residues circle proved, general **stated**, Casorati **stated**; Ch12 real integrals modulo **stated** Jordan/keyhole/indentation estimates; Ch13 max/Liouville/FTA proved (mean-value coefficient step sketched, open mapping **stated**); Ch14 conformal angle **stated**, Möbius algebra proved/circles sketched, classification/Riemann **stated/named**; Ch15 argument principle **stated**, Rouché proved-from-stated; Ch16 continuation uniqueness via identity **stated**, sphere rational **stated**.

**16.19** Riemann surfaces named only.

**16.20** Picard named landmarks as stated (little/great forms distinguished).
