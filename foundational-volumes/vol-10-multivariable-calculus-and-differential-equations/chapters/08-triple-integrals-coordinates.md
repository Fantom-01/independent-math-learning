# 8. Triple Integrals and Change of Coordinates

**Starting point:** Double integrals from Chapter 7.

**Destination:** Evaluate triple integrals by iteration, and change variables to polar, cylindrical, and spherical coordinates with the correct Jacobian factor, including the singular-point warnings.

## Readiness check

- **8.R1:** Evaluate \(\int_0^1 x^2\,dx\).
- **8.R2:** Area of a disk of radius \(r\) (recall), and area in polar form \(\int_0^{2\pi}\!\!\int_0^r \rho\,d\rho d\theta\) evaluated.
- **8.R3:** Volume of a unit cube by a triple integral (integrand \(1\)).

## 8.1 Triple integrals by iteration

For continuous \(f\) on a box, \(\iiint f\,dV\) iterates in any order (Fubini, labelled as in Chapter 7). Over a general solid, inner limits come from the solid's cross-sections. The discipline is identical to Chapter 7 with one more layer: sketch, choose the innermost variable along the direction where bounds are simplest, and keep each layer's dependence straight.

### Worked example: a tetrahedral volume

Volume of \(\{(x,y,z):x,y,z\ge0,\ x+y+z\le1\}\) with integrand \(1\). Integrate \(z\) first: inner length \(1-x-y\); then \(y\) from \(0\) to \(1-x\): \(\int_0^{1-x}(1-x-y)dy=(1-x)^2/2\); then \(x\): \(\int_0^1(1-x)^2/2\,dx=1/6\). Cross-check: base triangle area \(1/2\), height \(1\), pyramid volume \(\tfrac13\cdot\tfrac12\cdot1=1/6\). Two methods agree.

## 8.2 Polar coordinates and the Jacobian

Polar: \(x=r\cos\theta,\ y=r\sin\theta\). Area element: \(dA=r\,dr\,d\theta\). The factor \(r\) is the Jacobian \(|\det \partial(x,y)/\partial(r,\theta)|=r\) (*computed here*: \(\det\begin{pmatrix}\cos\theta&-r\sin\theta\\ \sin\theta&r\cos\theta\end{pmatrix}=r\cos^2\theta+r\sin^2\theta=r\)). At \(r=0\) the map is singular (all \(\theta\) map to the origin); the integral is improper-but-convergent there, handled as a limit \(r\to0^+\) (*stated; standard change-of-variables theorem hypotheses excluded measure-zero singular sets*). Forgetting \(r\) is the canonical error: \(\int_0^{2\pi}\!\!\int_0^R r^2\,dr\,d\theta\) instead of \(\int\!\!\int r\cdot r\) misweights the rim.

Generally, \(\iint_D f(x,y)\,dA=\iint_{D'} f(x(u,v),y(u,v))\,|\det J|\,du\,dv\) under the change-of-variables hypotheses (\(C^1\) map, injective except on null sets; *stated without proof here*).

:::figure polar-jacobian
A polar rectangle \(r\le\rho\le r+dr,\ \theta\le\phi\le\theta+d\theta\) has true area \(\approx r\,d r\,d\theta\) (it is a sector of an annulus: \(\tfrac12((r+dr)^2-r^2)d\theta\approx r\,dr\,d\theta\)). The factor \(r\) grows with radius: outer cells are bigger, which is exactly the Jacobian. At \(r=2\) the pictured annular cell has about twice the area of the cell at \(r=1\) with the same \(dr,d\theta\) (exact for infinitesimal \(dr\)).
:::

:::figure spherical-cell
Shaded patch of a spherical coordinate cell at \(\rho=2\), centred at \(\phi=60^\circ\) (from the \(+z\) axis), \(\theta=35^\circ\): its volume is \(\approx\rho^2\sin\phi\,\Delta\rho\,\Delta\phi\,\Delta\theta\). The \(\sin\phi\) factor is the radius \(\rho\sin\phi\) of the horizontal (latitude) circle at that latitude — polar \(r\) in cylindrical dress. Cells near the poles (\(\phi\approx0\)) are pinched by \(\sin\phi\approx0\).
:::

### Worked example: disk area and a moment

Disk radius \(2\): area \(=\int_0^{2\pi}\!\!\int_0^2 r\,dr\,d\theta=2\pi\cdot2=4\pi\). Moment \(\iint_D x^2 dA\) over the unit disk: \(x=r\cos\theta\), so inner \(\int_0^1 r^3dr=1/4\), angular \(\int_0^{2\pi}\cos^2\theta d\theta=\pi\); total \(\pi/4\). By symmetry \(\iint y^2\) is the same, and their sum \(\iint(x^2+y^2)=\iint r^2\cdot r=\int_0^{2\pi}\!\!\int_0^1 r^3drd\theta=\pi/2\), consistent with \(\pi/4+\pi/4\).

## 8.3 Cylindrical and spherical coordinates

Cylindrical: \((r,\theta,z)\), \(dV=r\,dr\,d\theta\,dz\). Spherical: \(\rho\ge0\) distance from origin, \(\phi\in[0,\pi]\) angle from positive \(z\)-axis, \(\theta\) azimuth: \(x=\rho\sin\phi\cos\theta,\ y=\rho\sin\phi\sin\theta,\ z=\rho\cos\phi\), and \(dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta\) (Jacobian \(\rho^2\sin\phi\); *computed/stated*: the \(\sin\phi\) is the polar factor at radius \(\rho\sin\phi\) in the horizontal plane, times the \(\rho\) from the meridian — the computation is left as the standard determinant; singular at \(\rho=0\) and \(\sin\phi=0\), measure-zero). Sphere volume check: \(\int_0^{2\pi}\!d\theta\int_0^\pi\sin\phi\,d\phi\int_0^R\rho^2d\rho=(2\pi)(2)(R^3/3)=4\pi R^3/3\).

Common mistakes: (i) omitting \(r\) / \(\rho^2\sin\phi\); (ii) \(\phi\) measured from the \(x\)-axis (conventions vary — this book fixes \(\phi\) from \(+z\); always state yours); (iii) integrating \(\theta\) over \([0,2\pi]\) twice for symmetric solids (harmless but wasteful) or, worse, over a range that double-covers part of the solid (fatal).

### Guided practice

- **8.G1:** Volume of a sphere radius \(R\) in spherical coordinates (set up and value).
- **8.G2:** \(\iint_D 1\,dA\) for the half-disk \(x^2+y^2\le4,\ y\ge0\) in polar form.

## Chapter summary

Triple integrals iterate like double ones; changing coordinates multiplies by the absolute Jacobian. Polar \(r\), cylindrical \(r\), spherical \(\rho^2\sin\phi\) are the working factors, each singular on a measure-zero set (origin/axis) where integrals are limits. State the \(\phi\) convention; never treat \(dr\,d\theta\) as area.

## Independent exercises

### A. Fluency

- **8.01:** \(\int_0^{2\pi}\!\!\int_0^3 r\,dr\,d\theta\) (disk area radius \(3\)).
- **8.02:** Jacobian determinant \(\partial(x,y)/\partial(r,\theta)\) value.
- **8.03:** \(\iiint_{[0,1]^3}1\,dV\).
- **8.04:** Spherical volume element factor.
- **8.05:** \(\int_0^\pi\sin\phi\,d\phi\).
- **8.06:** Cylindrical coordinates of \((1,1,5)\): \((r,\theta,z)\).

### B. Understanding

- **8.07:** Why does \(dA=r\,dr\,d\theta\) rather than \(dr\,d\theta\)? One-sentence geometric reason.
- **8.08:** What is singular about polar coordinates at \(r=0\), and why do integrals survive?
- **8.09:** Why must change-of-variables use \(|\det J|\) (absolute value)?

### C. Checks and counterexamples

- **8.10:** Claim: " \(\iint_{\text{unit disk}}1\,dA=\int_0^{2\pi}\!\!\int_0^1dr\,d\theta=2\pi\)." Error?
- **8.11:** Claim: "Spherical \(\phi\) ranges over \([0,2\pi]\)." Error?

### D. Applications

- **8.12:** Mass of a solid cylinder radius \(2\), height \(3\), density \(1\): cylindrical triple integral value.
- **8.13:** Volume under \(z=4-x^2-y^2\) over the disk \(x^2+y^2\le4\): set up in polar with the \(r\) factor and evaluate \(\int_0^{2\pi}\!d\theta\int_0^2(4-r^2)r\,dr\).
- **8.14:** Hemisphere \(z\ge0\): spherical \(\phi\) range and volume radius \(R\).

### E. Transfer and review

- **8.15:** \(\iint_D (x^2+y^2)\,dA\) over unit disk in polar (answer \(\pi/2\)).
- **8.16:** \(\iiint\) of \(1\) over ball radius \(1\) via spherical (value).
- **8.17:** Convert \(\iint_D x\,dA\) (unit disk, first quadrant \(x,y\ge0\)) to polar iterated integral and value.
- **8.18:** Jacobian of cylindrical \((r,\theta,z)\mapsto(x,y,z)\): absolute determinant.
- **8.19:** \(\int_0^{2\pi}\!\!\int_0^1 r^3\,dr\,d\theta\) and what double integral it represents.

### F. Optional challenge

- **8.20:** Let \(D\) be the disk and \(f\) radial (\(f(x,y)=g(r)\)). Show \(\iint_D f\,dA=2\pi\int_0^R g(r)r\,dr\) and evaluate for \(g(r)=e^{-r^2}\) on \(\mathbb{R}^2\) (improper) to get \(\pi\). (Use \(\int_0^\infty e^{-r^2}r\,dr=1/2\).)

<!-- SOLUTIONS -->

**8.R1** \(\boxed{1/3}\).

**8.R2** Disk area formula \(\pi r^2\); polar: \(\int_0^{2\pi}\!\!\int_0^r\rho\,d\rho d\theta=2\pi\cdot r^2/2=\boxed{\pi r^2}\).

**8.R3** \(\boxed1\).

**8.G1** \(\int_0^{2\pi}\!d\theta\int_0^\pi\sin\phi\,d\phi\int_0^R\rho^2d\rho=(2\pi)(2)(R^3/3)=\boxed{4\pi R^3/3}\).

**8.G2** \(\int_0^\pi\!\!\int_0^2 r\,dr\,d\theta=\pi\cdot2=\boxed{2\pi}\) (area of half-disk radius \(2\)).

**8.01** \(2\pi\cdot\tfrac92=\boxed{9\pi}\).

**8.02** \(\boxed{r}\) (determinant \(r\cos^2\theta+r\sin^2\theta\)).

**8.03** \(\boxed1\).

**8.04** \(\boxed{\rho^2\sin\phi}\).

**8.05** \(\boxed2\).

**8.06** \(r=\sqrt2,\ \theta=\pi/4,\ z=5\): \(\boxed{(\sqrt2,\pi/4,5)}\).

**8.07** A polar cell at radius \(r\) has arc width \(r\,d\theta\) (circumferential length), so its area is \(r\,dr\,d\theta\), not \(dr\,d\theta\).

**8.08** At \(r=0\) every \(\theta\) maps to the origin and the Jacobian vanishes; the map is not injective there. The singular set has area zero, so the change-of-variables integral is unaffected (limit \(r\to0^+\)).

**8.09** Orientation-reversing maps have negative determinant but areas/volumes are positive; without \(|\cdot|\) the formula would give signed (possibly negative) "areas".

**8.10** Missing Jacobian \(r\): \(\int_0^{2\pi}\!\!\int_0^1 r\,dr\,d\theta=\pi\), the true unit-disk area. The student's \(2\pi\) double-counts outer rings.

**8.11** In this convention \(\phi\in[0,\pi]\) (from \(+z\)); \([0,2\pi]\) is the azimuth \(\theta\) range. Mixing them double-covers the ball.

**8.12** \(\int_0^{2\pi}\!d\theta\int_0^2 r\,dr\int_0^3dz=(2\pi)(2)(3)=\boxed{12\pi}\) (volume \(\pi r^2h=12\pi\), density \(1\)).

**8.13** \(2\pi\int_0^2(4r-r^3)dr=2\pi\bigl[2r^2-r^4/4\bigr]_0^2=2\pi(8-4)=\boxed{8\pi}\).

**8.14** Upper hemisphere: \(\phi\in[0,\pi/2]\) (from \(+z\) down to equator), \(\theta\in[0,2\pi]\), \(\rho\in[0,R]\); volume \(=\tfrac12\cdot\tfrac43\pi R^3=\boxed{2\pi R^3/3}\).

**8.15** \(\int_0^{2\pi}\!\!\int_0^1 r^2\cdot r\,dr\,d\theta=2\pi\cdot\tfrac14=\boxed{\pi/2}\).

**8.16** \(\boxed{4\pi/3}\).

**8.17** Polar: \(\int_0^{\pi/2}\!\!\int_0^1 (r\cos\theta)\,r\,dr\,d\theta=\int_0^{\pi/2}\cos\theta\,d\theta\int_0^1r^2dr=(1)(1/3)=\boxed{1/3}\).

**8.18** \(\boxed{r}\) (the \(z\)-derivative contributes \(1\); \(xy\)-block determinant \(r\)).

**8.19** \(2\pi\cdot\tfrac14=\boxed{\pi/2}\); this is \(\iint_{\text{unit disk}}(x^2+y^2)\,dA\) (integrand \(r^2\) times Jacobian \(r\)).

**8.20** \(\iint_D g(r)dA=\int_0^{2\pi}\!d\theta\int_0^R g(r)r\,dr=2\pi\int_0^R g(r)r\,dr\). For \(g=e^{-r^2}\), \(R\to\infty\): \(2\pi\cdot\tfrac12=\boxed\pi\). (Substitution \(u=r^2\) gives \(\int_0^\infty e^{-r^2}r\,dr=\tfrac12\int_0^\infty e^{-u}du=\tfrac12\).)
