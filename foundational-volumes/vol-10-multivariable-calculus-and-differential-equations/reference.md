# Quick Reference · Glossary and Symbols

## Vectors and geometry

\[
\|\mathbf{u}\|=\sqrt{\textstyle\sum u_i^2},\qquad
\mathbf{u}\cdot\mathbf{v}=\|\mathbf{u}\|\|\mathbf{v}\|\cos\theta,\qquad
\|\mathbf{u}\times\mathbf{v}\|=\|\mathbf{u}\|\|\mathbf{v}\|\sin\theta\ (\mathbb{R}^3).
\]

Line: \(\mathbf{a}+t\mathbf{d}\). Plane: \(\mathbf{n}\cdot(\mathbf{x}-\mathbf{a})=0\); distance \(|\mathbf{n}\cdot(\mathbf{p}-\mathbf{a})|/\|\mathbf{n}\|\). Sphere: \(\|\mathbf{x}-\mathbf{c}\|=r\) (check \(r^2>0\) after completing squares).

## Curves and surfaces

\(\mathbf{r}'(t)\) velocity (tangent), speed \(\|\mathbf{r}'\|\), arc length \(\int\|\mathbf{r}'\|dt\) (regular, traced once). Level set \(F=c\); \(\nabla F\) normal where \(\nabla F\ne\mathbf0\). Quadrics by signs/intercepts/traces: ellipsoid, 1-/2-sheeted hyperboloids, elliptic/hyperbolic paraboloids, cone.

## Differentiation

Partials \(f_x,f_y\); differentiability \(\Rightarrow\) continuity; continuous partials \(\Rightarrow\) differentiable (labelled). Tangent plane \(z=f+f_x(x-a)+f_y(y-b)\). Clairaut \(f_{xy}=f_{yx}\) if mixed partials continuous (labelled counterexample at nonsmooth points).

\[
D_{\mathbf{u}}f=\nabla f\cdot\mathbf{u}\ (\|\mathbf{u}\|=1),\qquad
\frac{dz}{dt}=f_x\frac{dx}{dt}+f_y\frac{dy}{dt},\qquad
\frac{dy}{dx}=-\frac{F_x}{F_y}\ (F_y\ne0).
\]

Gradient: steepest ascent, level normal (where nonzero).

## Optimisation

Interior extremum \(\Rightarrow\nabla f=\mathbf0\). Hessian \(D=f_{xx}f_{yy}-f_{xy}^2\): \(D>0,f_{xx}>0\) min; \(D>0,f_{xx}<0\) max; \(D<0\) saddle; \(D=0\) inconclusive (labelled, \(C^2\)). Closed bounded: check boundary. Lagrange: \(\nabla f=\lambda\nabla g,\ g=c\) where \(\nabla g\ne\mathbf0\) (qualify + compare candidates).

## Multiple integrals

\(\iint_R f\,dA\) iterated (Fubini, continuous); \(\iiint f\,dV\) likewise. Average \(=\iint f/\text{Area}\); mass with density, centroids with \(x,y\) weights. Change of variables: \(|\det J|\) factor. Polar \(dA=r\,drd\theta\); cylindrical \(r\,drd\theta dz\); spherical \(dV=\rho^2\sin\phi\,d\rho d\phi d\theta\) (\(\phi\) from \(+z\)).

## Fields and integral theorems

Work \(\int_C\mathbf{F}\cdot d\mathbf{r}=\int_a^b\mathbf{F}(\mathbf{r})\cdot\mathbf{r}'dt\); scalar \(\int_C f\,ds=\int f\|\mathbf{r}'\|dt\). Conservative \(\mathbf{F}=\nabla f\): work \(=f(B)-f(A)\) (proved). Curl test \(P_y=Q_x\Rightarrow\) conservative only on simply connected domains (labelled; hole counterexample).

\[
\text{Green: }\oint_C P\,dx+Q\,dy=\iint_D(Q_x-P_y)\,dA.
\]

\[
\nabla\cdot\mathbf{F}=P_x+Q_y+R_z,\qquad
\nabla\times\mathbf{F}=(Q_z-R_y,\;R_x-P_z,\;P_y-Q_x).
\]

Flux \(\iint_S\mathbf{F}\cdot\mathbf{n}\,dS\); graph \(\mathbf{n}dS=(-g_x,-g_y,1)dxdy\). Divergence theorem (\(C^1\), outward, closed): flux \(=\iiint_W\nabla\cdot\mathbf{F}dV\) (labelled; singularities void it). Stokes (right-hand rule): \(\oint_C\mathbf{F}\cdot d\mathbf{r}=\iint_S(\nabla\times\mathbf{F})\cdot\mathbf{n}dS\) (labelled). \(\mathbf{n}dS=\mathbf{r}_u\times\mathbf{r}_v\,dudv\).

## Ordinary differential equations

Separable \(y'=g(t)h(y)\): divide (record \(h=0\) equilibria separately). Linear \(y'+p(t)y=q(t)\): \(\mu=e^{\int p}\), \((\mu y)'=\mu q\). Uniqueness needs \(F,F_y\) continuous (labelled; \(y'=3y^{2/3}\) exhibit).

Second order \(y''+ay'+by=0\): \(m^2+am+b=0\) — distinct real \(C_1e^{m_1t}+C_2e^{m_2t}\); repeated \((C_1+C_2t)e^{mt}\); complex \(\alpha\pm i\beta\): \(e^{\alpha t}(C_1\cos\beta t+C_2\sin\beta t)\). Forcing: undetermined coefficients, resonance \(\Rightarrow t\)-factor.

Systems \(\mathbf{x}'=\mathbf{f}(\mathbf{x})\): equilibria, phase portraits cannot cross (uniqueness). Linear \(\mathbf{x}'=A\mathbf{x}\): eigen-solutions \(e^{\lambda t}\mathbf{v}\). Classification by \(\tau=\operatorname{tr}A,\Delta=\det A\): \(\Delta<0\) saddle; \(\Delta>0,\tau^2>4\Delta\) node; \(\tau^2<4\Delta\) spiral/centre (\(\tau=0\) centre). Linearisation predicts hyperbolic equilibria (Hartman–Grobman, labelled); centres are non-hyperbolic warnings.

Numerics: Euler global \(O(h)\), stability \(|1+h\lambda|\le1\) (decay); RK4 global \(O(h^4)\) (labelled), stability \(z\gtrsim-2.78\). Step-halving estimates error; never proof.

## Glossary

- **Gradient:** vector of partials; steepest ascent + level normal.
- **Conservative:** a gradient field (on the domain stated).
- **Divergence / curl:** outflow density / circulation density.
- **Simply connected:** no holes (curl test converse needs it).
- **Equilibrium:** constant solution / \(\mathbf{f}=\mathbf0\) point.
- **Resonance:** forcing at natural frequency \(\Rightarrow\) secular (linear-\(t\)) growth.
- **Stiff:** fast decaying modes forcing tiny explicit steps for stability, not accuracy.

## Proof-status labels used

- **Proved or sketched:** dot/cross identities, directional derivative via chain rule, tangent-plane first-order contact, conservative endpoint formula, graph-flux cancellation, integrating-factor derivation, repeated-root verification.
- **Used without full proof:** differentiability from continuous partials, Clairaut, arc-length reparametrisation invariance, Fubini/change of variables, Hessian test, Lagrange condition, implicit function existence, Green/Stokes/divergence theorems, existence–uniqueness (Picard), linear solution-space dimension, trace–determinant classification, Hartman–Grobman, Euler/RK4 orders and stability ranges.
- **Numerical check:** direction fields, phase portraits, Euler/RK4 runs, step-halving — evidence for computed cases only.
