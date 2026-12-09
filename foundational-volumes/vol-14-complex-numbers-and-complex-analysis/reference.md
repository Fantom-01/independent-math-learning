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
