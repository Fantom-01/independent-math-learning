# 11. Divergence, Curl, Flux, and the Divergence Theorem

**Starting point:** Vector fields, gradients, and Green's theorem from Chapters 9–10.

**Destination:** Compute divergence and curl, interpret them as flux density and circulation density, evaluate flux through surfaces, and apply the divergence theorem with its hypotheses and orientation conventions.

## Readiness check

- **11.R1:** Compute \(\nabla\cdot(x,y)\) and \(Q_x-P_y\) for \(\mathbf{F}=(x,y)\).
- **11.R2:** Flux of constant \(\mathbf{F}=(1,0)\) out of the unit square's right edge (normal \((1,0)\), length \(1\)).
- **11.R3:** State Green's flux form from Chapter 10.

## 11.1 Divergence and curl

For \(\mathbf{F}=(P,Q,R)\) with continuous partials,

\[
\nabla\cdot\mathbf{F}=P_x+Q_y+R_z,\qquad
\nabla\times\mathbf{F}=\bigl(Q_z-R_y,\;R_x-P_z,\;P_y-Q_x\bigr).
\]

Divergence at a point is (proved in §11.3 via the divergence theorem on small balls, *status: proved modulo that theorem's labelled hypotheses*) the net outflow per unit volume in the limit of shrinking volumes; curl's components are circulation densities around coordinate loops (the \(z\)-component is exactly Green's integrand \(Q_x-P_y\)). \(\nabla\cdot(\nabla f)=\nabla^2f\) (Laplacian) and \(\nabla\times(\nabla f)=\mathbf{0}\) (needs \(C^2\) \(f\), Clairaut components) for gradient fields.

### Worked example: source and swirl

\(\mathbf{F}=(x,y,z)\): \(\nabla\cdot\mathbf{F}=3\) (uniform source everywhere), \(\nabla\times\mathbf{F}=\mathbf0\) (irrotational; indeed \(\mathbf{F}=\nabla(\tfrac{x^2+y^2+z^2}2)\)). \(\mathbf{F}=(-y,x,0)\): \(\nabla\cdot=0\), \(\nabla\times=(0,0,2)\). The two fields are orthogonal archetypes: pure outflow vs pure swirl.

## 11.2 Flux through a surface

For an oriented surface \(S\) with unit normal \(\mathbf{n}\) (chosen continuously), flux is

\[
\iint_S \mathbf{F}\cdot\mathbf{n}\,dS.
\]

If \(S\) is a graph \(z=g(x,y)\) with upward normal, \(\mathbf{n}\,dS=(-g_x,-g_y,1)\,dx\,dy\), so \(\iint_S\mathbf{F}\cdot\mathbf{n}\,dS=\iint_D(-Pg_x-Qg_y+R)\,dx\,dy\) over the projection \(D\) (*derived* from \(\mathbf{n}=(-g_x,-g_y,1)/\sqrt{1+g_x^2+g_y^2}\) and \(dS=\sqrt{1+g_x^2+g_y^2}\,dx\,dy\); the square roots cancel — proof shown). Choosing the downward normal negates flux. For a parametrised surface \(\mathbf{r}(u,v)\), \(\mathbf{n}\,dS=\pm\,\mathbf{r}_u\times\mathbf{r}_v\,du\,dv\) (sign by orientation vs the cross product direction; Chapter 12).

:::figure flux-surface
Flux of \(\mathbf{F}=(0,0,1)\) (constant upward) through the graph \(z=x^2+y^2\) over the unit disk, upward normal: integrand \(-Pg_x-Qg_y+R=1\), flux \(=\pi\) (the projected area). The curved surface area is larger than \(\pi\), but the tilted normal reduces \(\mathbf{F}\cdot\mathbf{n}\) by exactly the area-stretch factor — the cancellation in §11.2. With downward orientation the flux is \(-\pi\): sign is a choice the problem must fix.
:::

### Worked example: flux through a hemisphere

Take constant \(\mathbf{F}=(0,0,1)\) through the upper unit hemisphere, outward normal. By the graph formula over the unit disk (with \(g=\sqrt{1-x^2-y^2}\), valid except at the equator rim, a measure-zero set): flux \(=\iint_D 1\,dx\,dy=\pi\). Check against the full sphere: the divergence theorem (§11.3) gives total outward flux \(0\) for this constant (hence divergence-free) field on the whole ball. The lower hemisphere contributes \(-\pi\) (its outward normal has negative \(z\)-component), so upper \((\pi)\) plus lower \((-\pi)\) equals \(0\), as required. Chapter 12 re-derives the same \(\pi\) by parametrisation.

## 11.3 The divergence theorem

**Theorem.** *Let \(W\) be a bounded solid with piecewise-smooth boundary \(S\) oriented by outward normal \(\mathbf{n}\), and \(\mathbf{F}\) \(C^1\) on an open set containing \(W\). Then*

\[
\iint_S\mathbf{F}\cdot\mathbf{n}\,dS=\iiint_W \nabla\cdot\mathbf{F}\,dV.
\]

(*Proof status: stated without proof here. Proof idea: reduce to boxes/graphs and apply FTC in each coordinate (the 3D analogue of Green's proof sketch); full proof in references.*) Applications: volume via \(\mathbf{F}=\mathbf{r}/3\) ( \(\nabla\cdot\mathbf{r}=3\)): \(V=\tfrac13\iint_S\mathbf{r}\cdot\mathbf{n}\,dS\). No-source fields (\(\nabla\cdot\mathbf{F}=0\)) have zero net flux through any closed surface in their \(C^1\) domain — but flux through an *open* surface need not vanish (hemisphere above).

:::figure divergence-ball
Radial field \(\mathbf{F}=(x,y,z)\) through the ball of radius \(R\): on the boundary \(\mathbf{F}\cdot\mathbf{n}=R\) everywhere (arrows drawn outward), area \(4\pi R^2\), total flux \(4\pi R^3=\iiint3\,dV\) (§11.3). Uniform divergence \(3\) is the limit of flux/volume for small balls around any interior point.
:::

### Worked example: outflow from a ball

\(\mathbf{F}=(x,y,z)\) out of the ball radius \(R\): \(\nabla\cdot=3\), volume \(\tfrac43\pi R^3\), flux \(=4\pi R^3\). Direct: on the sphere \(\mathbf{F}\cdot\mathbf{n}=R\) (since \(\mathbf{n}=\mathbf{r}/R\)), area \(4\pi R^2\), product \(4\pi R^3\). Agreement confirms both computations.

Common mistakes: (i) forgetting outward orientation (sign); (ii) applying across a singularity inside \(W\) (e.g. \(\mathbf{F}=\mathbf{r}/r^3\) at origin: \(\nabla\cdot=0\) away from \(0\), yet flux through a surrounding sphere is \(4\pi\) — the theorem's \(C^1\)-on-\(W\) hypothesis fails, and the "0" conclusion is false); (iii) confusing flux with circulation.

### Guided practice

- **11.G1:** \(\nabla\cdot\mathbf{F}\) and \(\nabla\times\mathbf{F}\) for \(\mathbf{F}=(2x,-y,z^2)\).
- **11.G2:** Flux of \(\mathbf{F}=(x,y,z)\) out of the unit ball (use §11.3 formula).

## Chapter summary

Divergence measures outflow density, curl circulation density. Flux integrates \(\mathbf{F}\cdot\mathbf{n}\) over oriented surfaces; the graph formula cancels the surface-area factor. The divergence theorem ( \(C^1\), outward, closed) equates net flux with volume-integrated divergence; singularities inside void the conclusion, as the point-source example shows.

## Independent exercises

### A. Fluency

- **11.01:** \(\nabla\cdot\mathbf{F}\) for \(\mathbf{F}=(x^2,y^2,z^2)\).
- **11.02:** \(\nabla\times\mathbf{F}\) for \(\mathbf{F}=(y,-x,0)\).
- **11.03:** \(\nabla\times\nabla f\) components for \(f=x^2y\) (expect zero vector).
- **11.04:** Flux of \((0,0,1)\) through unit disk in plane \(z=0\), upward normal.
- **11.05:** \(\nabla^2(x^2+y^2+z^2)\).
- **11.06:** Sign flip: flux of \((0,0,1)\) through hemisphere with inward normal.

### B. Understanding

- **11.07:** Why can an open surface have nonzero flux for a divergence-free field?
- **11.08:** State the divergence theorem's hypotheses and which one \(\mathbf{r}/r^3\) violates on a ball centred at \(0\).
- **11.09:** Interpret \(\nabla\cdot\mathbf{F}=0\) physically for an incompressible flow (Chapter 16 will model one).

### C. Checks and counterexamples

- **11.10:** Claim: " \(\nabla\cdot\mathbf{F}=0\) everywhere defined implies flux through every closed surface is \(0\)." Counterexample?
- **11.11:** Claim: "Curl zero implies \(\mathbf{F}\) is conservative on any domain." Missing hypothesis?

### D. Applications

- **11.12:** Heat flux \(\mathbf{q}=-k\nabla T\), \(T=x^2+y^2\). Divergence at \((1,0)\) up to constant \(k\): compute \(\nabla\cdot\mathbf{q}/(-k)=\nabla^2T\).
- **11.13:** Volume of unit ball via \(\mathbf{F}=\mathbf{r}\) and the divergence theorem: flux \(=3V\) gives \(V=4\pi/3\) — show the steps.
- **11.14:** Outward flux of \(\mathbf{F}=(3x,0,0)\) through the unit cube \([0,1]^3\): compute face by face and check against \(\iiint\nabla\cdot\mathbf{F}\,dV\).

### E. Transfer and review

- **11.15:** \(\mathbf{F}=(yz,zx,xy)\): divergence.
- **11.16:** Flux of \(\mathbf{F}=(1,2,3)\) through unit sphere outward (constant field: use divergence \(0\)).
- **11.17:** Curl of \(\mathbf{F}=(0,0,x^2+y^2)\): give all components and identify which coordinate loop orientation has nonzero circulation density.
- **11.18:** Show \(\nabla\cdot(\nabla\times\mathbf{F})=0\) for \(\mathbf{F}=(x^2y,yz,zx)\) by computing curl then divergence (expect cancellation).
- **11.19:** Graph flux: \(\mathbf{F}=(0,0,2)\) through the surface \(z=1-x^2\), \(-1\le x\le1\), \(0\le y\le1\), upward normal. Use the graph formula (projection area \(2\)) and explain why the answer is not \(2\times(\text{true curved area})\).

### F. Optional challenge

- **11.20:** Point source \(\mathbf{F}=\mathbf{r}/r^3\) on \(\mathbb{R}^3\setminus\{\mathbf0\}\): \(\nabla\cdot\mathbf{F}=0\) (compute), flux through unit sphere \(=4\pi\) (compute via \(\mathbf{F}\cdot\mathbf{n}=1\)). Reconcile with the divergence theorem by naming the violated hypothesis and the correct "delta" interpretation in words.

<!-- SOLUTIONS -->

**11.R1** \(\nabla\cdot=2\); curl scalar \(Q_x-P_y=0\).

**11.R2** \(1\cdot1=\boxed1\).

**11.R3** Flux form: \(\oint_C\mathbf{F}\cdot\mathbf{n}\,ds=\iint_D\nabla\cdot\mathbf{F}\,dA\) (outward \(\mathbf{n}\), positive orientation).

**11.G1** \(\nabla\cdot=2-1+2z=1+2z\). Curl components: \(Q_z-R_y=0-0=0\); \(R_x-P_z=0-0=0\); \(P_y-Q_x=0-0=0\). Curl \(=\boxed{\mathbf0}\). (Consistent: the field is \(\nabla(x^2-\tfrac{y^2}2+\tfrac{z^3}3)\).)

**11.G2** \(\nabla\cdot=3\); \(V=4\pi/3\); flux \(\boxed{4\pi}\).

**11.01** \(2x+2y+2z\).

**11.02** \(\nabla\times\mathbf{F}=(0-0,\;0-0,\;-1-1)=\boxed{(0,0,-2)}\).

**11.03** \(\nabla f=(2xy,x^2,0)\); curl \(= (0-0,\;0-0,\;2x-2x)=\boxed{\mathbf0}\) (Clairaut: \(f_{xy}=2x\) both ways).

**11.04** Disk radius \(1\) has area \(\pi\) and \(\mathbf{F}\cdot\mathbf{n}=1\) throughout: flux \(=\boxed{\pi}\).

**11.05** \(2+2+2=\boxed6\).

**11.06** \(-\pi\) (inward reverses the §11.2 hemisphere value).

**11.07** The theorem equates flux over a *closed* boundary with a volume integral; an open patch's flux relates to the closed-surface flux minus the complementary patch, which need not vanish individually.

**11.08** \(W\) bounded with piecewise-smooth boundary, outward normal, \(\mathbf{F}\) \(C^1\) on an neighbourhood of \(W\). \(\mathbf{r}/r^3\) is not defined (hence not \(C^1\)) at \(0\in W\).

**11.09** No net sources/sinks: inflow to any small volume equals outflow; density is carried, not created (incompressible idealisation).

**11.10** \(\mathbf{F}=\mathbf{r}/r^3\) on a domain excluding \(\mathbf0\): \(\nabla\cdot\mathbf{F}=0\) where defined, but flux through the unit sphere (a closed surface in the domain) is \(4\pi\ne0\). The claim needs \(\mathbf{F}\) \(C^1\) on the *solid* bounded by the surface, not merely on the surface's neighbourhood minus a point inside.

**11.11** Missing: simply connected (or a potential assumed). In 3D, curl-free on a solid-torus-type domain can still have nonzero circulation around the hole loop; simply connected rules this out. (2D version: §10.2.)

**11.12** \(\nabla T=(2x,2y,0)\); \(\nabla^2T=2+2=4\) everywhere. So \(\nabla\cdot\mathbf{q}=-k\nabla^2T=\boxed{-4k}\) at every point, including \((1,0)\): negative divergence means net heat inflow per unit volume (heat accumulates where \(T\) is convex-up, here everywhere) — a sign reading, not an error.

**11.13** \(\nabla\cdot\mathbf{r}=3\); flux \(=\iint\mathbf{r}\cdot\mathbf{n}=R\cdot4\pi R^2\) with \(R=1\): \(4\pi\); theorem: \(4\pi=3V\Rightarrow V=\boxed{4\pi/3}\).

**11.14** \(\nabla\cdot\mathbf{F}=3\); flux \(=3\cdot1=\boxed3\). Edge check: right face \(x=1\): \(\mathbf{F}\cdot\mathbf{n}=3\), area \(1\): \(3\); left face \(x=0\): \(\mathbf{F}=\mathbf0\); others perpendicular: total \(3\).

**11.15** \(P_x=0,\ Q_y=0,\ R_z=0\): \(\boxed0\).

**11.16** Constant field, \(\nabla\cdot=0\) on the ball (\(C^1\) there): flux \(\boxed0\). (Direct: \(\oint\mathbf{c}\cdot\mathbf{n}=\mathbf{c}\cdot\oint\mathbf{n}=0\) by symmetry.)

**11.17** With \(P=Q=0\): components \((Q_z-R_y,\;R_x-P_z,\;P_y-Q_x)=(0-2y,\;2x-0,\;0-0)=\boxed{(-2y,2x,0)}\). The \(z\)-component is \(0\) (no circulation density for loops in horizontal planes); the nonzero \(x\)- and \(y\)-components give circulation densities for loops in vertical planes.

**11.18** Curl: \(Q_z-R_y=y-0=y\); \(R_x-P_z=z-0=z\); \(P_y-Q_x=x^2-0=x^2\). Curl \(=(y,z,x^2)\); divergence \(=0+0+0=\boxed0\), as \(\nabla\cdot(\nabla\times\mathbf{F})=0\) requires for \(C^2\) fields.

**11.19** Projection \(D=[-1,1]\times[0,1]\), area \(2\); \(g_x=-2x,\ g_y=0\); integrand \(-Pg_x-Qg_y+R=2\); flux \(=\boxed4\). (Units: field \(\times\) projected area; the graph's true area exceeds \(2\) but \(\mathbf{F}\cdot\mathbf{n}\) compensates.)

**11.20** \(\nabla\cdot(\mathbf{r}/r^3)=3/r^3-3r^2/r^5=0\) for \(r>0\) (compute: \(\partial_x(x/r^3)=1/r^3-3x^2/r^5\), cyclic sum \(3/r^3-3r^2/r^5=0\)). On unit sphere \(\mathbf{F}\cdot\mathbf{n}=1\cdot1=1\) ( \(\mathbf{F}=\mathbf{n}\) there), flux \(=4\pi\). Reconciliation: the ball contains \(0\) where \(\mathbf{F}\) is singular/not \(C^1\), violating the hypothesis; the correct statement is \(\nabla\cdot\mathbf{F}=4\pi\delta_0\) distributionally (point source of strength \(4\pi\) at the origin). The theorem was never applicable across the singularity.
