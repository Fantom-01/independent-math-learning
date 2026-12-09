# 12. Surface Integrals and Stokes' Theorem

**Starting point:** Flux and divergence from Chapter 11; circulation from Chapter 10.

**Destination:** Compute scalar and vector surface integrals via parametrisation, state and use Stokes' theorem with orientation (right-hand rule) correct, and choose between Green, Stokes, and divergence theorem appropriate to the geometry.

## Readiness check

- **12.R1:** Compute \(\mathbf{r}_u\times\mathbf{r}_v\) direction for \(\mathbf{r}(u,v)=(u,v,0)\) (expect \((0,0,1)\)).
- **12.R2:** State Green's theorem's circulation form (Chapter 10).
- **12.R3:** Flux of \((0,0,1)\) through the unit disk \(z=0\) upward (Chapter 11 answer in words).

## 12.1 Parametrised surfaces and surface integrals

A parametrisation \(\mathbf{r}(u,v)\), \((u,v)\) in a parameter domain \(D\), has tangent vectors \(\mathbf{r}_u,\mathbf{r}_v\). Where they are linearly independent, the (signed) [**vector area element**] is

\[
\mathbf{n}\,dS=\mathbf{r}_u\times\mathbf{r}_v\,du\,dv,
\]

with orientation given by \(\mathbf{r}_u\times\mathbf{r}_v\) (swap \(u,v\) flips it). Scalar surface integral: \(\iint_S f\,dS=\iint_D f(\mathbf{r}(u,v))\,\|\mathbf{r}_u\times\mathbf{r}_v\|\,du\,dv\). Vector flux: \(\iint_S\mathbf{F}\cdot\mathbf{n}\,dS=\iint_D\mathbf{F}(\mathbf{r}(u,v))\cdot(\mathbf{r}_u\times\mathbf{r}_v)\,du\,dv\). Singular points where \(\mathbf{r}_u\times\mathbf{r}_v=\mathbf0\) (poles, vertices) are measure-zero for these integrals (*stated; standard parametrisation hypotheses*).

### Worked example: hemisphere by parametrisation

Upper unit hemisphere: \(\mathbf{r}(\phi,\theta)=(\sin\phi\cos\theta,\sin\phi\sin\theta,\cos\phi)\), \(0\le\phi\le\pi/2\), \(0\le\theta\le2\pi\) (\(\phi\) from \(+z\)). Direct computation gives \(\mathbf{r}_\phi\times\mathbf{r}_\theta=\sin\phi\,(\sin\phi\cos\theta,\sin\phi\sin\theta,\cos\phi)\): the outward unit normal scaled by \(\sin\phi\), so the magnitude is \(\sin\phi\). Flux of \((0,0,1)\): integrand \(\cos\phi\sin\phi\); \(\int_0^{2\pi}d\theta\int_0^{\pi/2}\cos\phi\sin\phi\,d\phi=2\pi\cdot\tfrac12=\pi\). Matches Chapter 11's graph computation. Good: two parametrisations, one flux — orientation was outward both times.

:::figure hemisphere-param
Upper unit hemisphere parametrised by \((\phi,\theta)\): meridians \(\theta=\)const and parallels \(\phi=\)const. The magnitude \(\|\mathbf{r}_\phi\times\mathbf{r}_\theta\|=\sin\phi\) vanishes at the pole \(\phi=0\) (a parametrisation singularity, measure-zero for integrals) and is maximal at the equator. The orientation \(\mathbf{r}_\phi\times\mathbf{r}_\theta\) points outward, giving \(\pi\) for the flux of \((0,0,1)\) in §12.1.
:::

## 12.2 Stokes' theorem

**Theorem (Stokes).** *Let \(S\) be an oriented piecewise-smooth surface with piecewise-smooth boundary \(C\), oriented so that the right-hand rule holds (fingers curl with \(C\), thumb gives the surface normal \(\mathbf{n}\)). Let \(\mathbf{F}\) be \(C^1\) on an open set containing \(S\). Then*

\[
\oint_C\mathbf{F}\cdot d\mathbf{r}=\iint_S(\nabla\times\mathbf{F})\cdot\mathbf{n}\,dS.
\]

(*Proof status: stated without proof here. Proof idea: parametrise \(S\), pull back \(\mathbf{F}\cdot d\mathbf{r}\) to the parameter domain, apply Green there — the curl appears as the pullback's \(Q_u-P_v\) (*sketched*; full computation in references*).) For a flat surface \(S\) in the plane \(z=0\) with upward normal, Stokes reduces to Green (circulation form), the connection worth seeing once: \((\nabla\times\mathbf{F})_z=Q_x-P_y\) is Green's integrand.

:::figure stokes-orientation
A positively oriented boundary \(C\) (counterclockwise viewed from the side toward which \(\mathbf{n}\) points) with the right-hand rule: curl fingers along \(C\), thumb along \(\mathbf{n}\). Reversing \(C\) without reversing \(\mathbf{n}\) (or vice versa) negates one side only and breaks the equality — the single most common Stokes sign error.
:::

### Worked example: circulation through a paraboloid cap

\(\mathbf{F}=(-y,x,0)\), \(S\): paraboloid \(z=1-x^2-y^2\), \(z\ge0\), boundary \(C\) the unit circle at \(z=0\) traversed counterclockwise (viewed from above) — compatible with upward/outward normal on the cap underside? The cap's normal with positive \(z\)-component (graph normal \((-g_x,-g_y,1)\), \(g=1-x^2-y^2\)) pairs by Stokes/right-hand rule with \(C\) counterclockwise from above. Compute via Stokes: \(\nabla\times\mathbf{F}=(0,0,2)\); \(\iint_S 2\,(\mathbf{n}_z\,dS)=\iint_D 2\,dx\,dy\) over the unit disk (graph cancellation as in Chapter 11: \(\mathbf{n}_z dS=dxdy\)) \(=2\pi\). Direct parametrisation of \(C\) (Chapter 9) also gives \(2\pi\). Agreement verified.

## 12.3 Choosing the theorem

- Circulation around a planar boundary: Green (Chapter 10) is usually fastest.
- Circulation around a spatial curve bounding an easy surface: Stokes with a convenient cap.
- Flux through a closed surface with easy divergence inside: divergence theorem (Chapter 11).
- Flux through an open surface: parametrise (or close the surface, use divergence theorem, subtract the easy piece).

Common mistakes: (i) orientation mismatch in Stokes; (ii) applying Stokes/divergence across singularities inside \(S/W\) (cf. point source, Chapter 11); (iii) forgetting that any spanning surface works in Stokes — choose the flat or graph-simple one; (iv) \(\|\mathbf{r}_u\times\mathbf{r}_v\|\) omitted in scalar integrals.

### Guided practice

- **12.G1:** Scalar area of the upper unit hemisphere via \(\|\mathbf{r}_\phi\times\mathbf{r}_\theta\|=\sin\phi\).
- **12.G2:** Stokes check in a plane: \(\mathbf{F}=(-y,x,0)\) around the unit circle in the plane \(z=1\) with flat disk cap \(S\): compute \((\nabla\times\mathbf{F})\cdot\mathbf{n}\) and the circulation by direct parametrisation.

## Chapter summary

Surface integrals need \(\mathbf{r}_u\times\mathbf{r}_v\): magnitude for scalar area, signed vector for flux. Stokes ( \(C^1\), right-hand-rule orientation, stated) turns boundary circulation into surface curl-flux; Green is its flat case. Theorem choice is a modelling decision: pick the surface/domain that makes the integrand trivial, and audit orientation and singularity hypotheses every time.

## Independent exercises

### A. Fluency

- **12.01:** Area of unit disk \(z=0\) as surface integral (parametrisation \((u,v,0)\)).
- **12.02:** \(\mathbf{r}_u\times\mathbf{r}_v\) for \(\mathbf{r}(u,v)=(u,v,u+v)\).
- **12.03:** \((\nabla\times\mathbf{F})\cdot\mathbf{k}\) for \(\mathbf{F}=(P,Q,R)\) in components.
- **12.04:** Flux of \((0,0,1)\) through upper unit hemisphere (value).
- **12.05:** Stokes right-hand rule in one sentence.
- **12.06:** Scalar surface integral formula with \(\|\mathbf{r}_u\times\mathbf{r}_v\|\).

### B. Understanding

- **12.07:** Why does any spanning surface give the same Stokes boundary integral?
- **12.08:** What breaks if \(C\) and \(\mathbf{n}\) orientations are mismatched in Stokes?
- **12.09:** When is the divergence theorem preferable to direct parametrised flux?

### C. Checks and counterexamples

- **12.10:** Claim: "Stokes needs \(\mathbf{F}\) \(C^1\) only on \(C\)." Error?
- **12.11:** Claim: "Flux through different caps bounded by same \(C\) (same normal side) can differ for divergence-free \(\mathbf{F}\)." True or false (use divergence theorem on the enclosed volume)?

### D. Applications

- **12.12:** Area of the cylinder side \(x^2+y^2=4\), \(0\le z\le3\): parametrise by \((\theta,z)\) and compute \(\|\mathbf{r}_\theta\times\mathbf{r}_z\|\).
- **12.13:** Circulation of \(\mathbf{F}=(x,y,z)\) around unit circle \(z=0\) by Stokes (\(\nabla\times\mathbf{F}=\mathbf0\)).
- **12.14:** Outward flux of \(\mathbf{F}=(x,y,z)\) through the upper hemisphere of radius \(R\): use the divergence theorem on the half-ball (disk contribution included) and verify directly via \(\mathbf{F}\cdot\mathbf{n}=R\) on the hemisphere.

### E. Transfer and review

- **12.15:** Stokes for flat disk replacing paraboloid cap in §12.2 worked example: same boundary \(C\), value?
- **12.16:** \(\iint_S |\mathbf{r}_u\times\mathbf{r}_v|\) for \(\mathbf{r}(u,v)=(u,v,2u)\) over unit square (integrand \(\sqrt{1+4}=\sqrt5\), area \(\sqrt5\)).
- **12.17:** Orientation: graph \(z=g(x,y)\), upward normal \(\mathbf{n}\,dS=(-g_x,-g_y,1)dxdy\); boundary \(C\) direction seen from above?
- **12.18:** Circulation of \(\mathbf{F}=(0,x,0)\) around unit circle by Green/Stokes (curl \(z\)-component \(1\): value \(\pi\)).
- **12.19:** Close-the-surface trick: flux of \((0,0,1)\) through the upper unit hemisphere using the divergence theorem on the half-ball (\(\nabla\cdot=0\)). Do the sign bookkeeping for the flat disk piece explicitly.

### F. Optional challenge

- **12.20:** Show Stokes with a cone cap vs flat disk cap for \(\mathbf{F}=(-y,x,0)\) and unit circle \(C\) both give \(2\pi\) by computing \((\nabla\times\mathbf{F})\cdot\mathbf{n}\,dS\) is \(2\,dxdy\) (graph) vs flat \(2\,dA\): why does shape not matter here? (Curl is constant vertical; flux of a constant-ish curl field through any cap depends only on boundary — divergence of curl is zero.)

<!-- SOLUTIONS -->

**12.R1** \(\boxed{(0,0,1)}\) direction.

**12.R2** Circulation form: \(\oint_C\mathbf{F}\cdot d\mathbf{r}=\iint_D(Q_x-P_y)dA\) (positive orientation).

**12.R3** \(\boxed\pi\) (area \(\pi\) times unit normal component \(1\)).

**12.G1** \(2\pi\int_0^{\pi/2}\sin\phi\,d\phi=2\pi\cdot1=\boxed{2\pi}\) (hemisphere area \(2\pi R^2\), \(R=1\)).

**12.G2** Flat disk at \(z=1\): \(\iint(\nabla\times\mathbf{F})\cdot\mathbf{k}=\iint2\,dA=2\pi\); direct: \(\mathbf{r}(t)=(\cos t,\sin t,1)\), \(\mathbf{F}\cdot\mathbf{r}'=1\), integral \(2\pi\). Consistent.

**12.01** \(\|\mathbf{r}_u\times\mathbf{r}_v\|=1\); area \(=\boxed\pi\) over unit disk parameter domain.

**12.02** \(\mathbf{r}_u=(1,0,1),\ \mathbf{r}_v=(0,1,1)\); cross \(=\boxed{(-1,-1,1)}\).

**12.03** \(Q_x-P_y\) (the \(z\)-component of curl).

**12.04** \(\boxed\pi\) (§12.1 computation).

**12.05** Curl fingers in the direction of \(C\); thumb points along the surface normal \(\mathbf{n}\) used in Stokes.

**12.06** \(\iint_S f\,dS=\iint_D f(\mathbf{r}(u,v))\|\mathbf{r}_u\times\mathbf{r}_v\|\,du\,dv\).

**12.07** Two caps with the same boundary (and compatible orientation) differ by a closed surface; the difference of curl-fluxes is \(\iiint\nabla\cdot(\nabla\times\mathbf{F})=0\) by divergence theorem (div-curl theorem, needs \(C^2\)). Hence cap-independence under hypotheses.

**12.08** One side changes sign, the other does not; equality fails by a sign (circulation negated). Always fix \(\mathbf{n}\) first, then traverse \(C\) by the right-hand rule.

**12.09** When \(S\) is closed (or closable by an easy piece) and \(\nabla\cdot\mathbf{F}\) is simple (constant/zero): one volume integral replaces a surface parametrisation.

**12.10** \(\mathbf{F}\) must be \(C^1\) on an open set containing the whole surface \(S\) (curl is integrated over \(S\)); smoothness on \(C\) alone does not define the surface integrand.

**12.11** False (under \(C^1\)/closed-volume hypotheses): flux difference through the two caps equals flux through the closed surface bounding the volume between them, which by divergence theorem is \(\iiint\nabla\cdot\mathbf{F}=0\). (Singularity inside the volume would void this — cf. Chapter 11.)

**12.12** \(\mathbf{r}(\theta,z)=(2\cos\theta,2\sin\theta,z)\); \(\mathbf{r}_\theta=(-2\sin\theta,2\cos\theta,0),\ \mathbf{r}_z=(0,0,1)\); cross magnitude \(2\). Area \(=\int_0^{2\pi}\!\!\int_0^3 2\,dz\,d\theta=\boxed{12\pi}\) (circumference \(4\pi\) times height \(3\)).

**12.13** \(\nabla\times(x,y,z)=\mathbf0\); circulation \(\boxed0\). (Field is a gradient.)

**12.14** Half-ball closed flux: \(\iiint\nabla\cdot\mathbf{F}=\iiint3=\boxed{2\pi R^3}\) (\(R=1\): \(2\pi\)). The flat disk part (\(z=0\), outward normal \((0,0,-1)\)) contributes \(\mathbf{F}\cdot\mathbf{n}=-z=0\). Hence hemisphere flux \(=2\pi R^3\), matching direct \(R\times2\pi R^2\).

**12.15** Flat unit disk \(z=0\), upward normal: \(\iint2\,dA=\boxed{2\pi}\). Same boundary circulation, different cap (Stokes cap-independence, §12.07).

**12.16** \(\mathbf{r}_u\times\mathbf{r}_v=(-2,0,1)\)-type magnitude \(\sqrt5\); area \(=\boxed{\sqrt5\cdot1=\sqrt5}\).

**12.17** Counterclockwise viewed from above (positive orientation): traversing so the projected region stays on the left, matching Green's convention for the flat case.

**12.18** \((\nabla\times\mathbf{F})_z=\partial_x(x)-\partial_y(0)=1\); Stokes/Green: \(\iint_{disk}1=\boxed\pi\).

**12.19** Half-ball \(W\) (\(z\ge0\)), boundary \(=\) hemisphere \(H\) (outward) \(+\) disk \(D\) (\(z=0\), outward normal \((0,0,-1)\)). \(\nabla\cdot(0,0,1)=0\), so total closed flux \(0\). Disk flux: \(\mathbf{F}\cdot\mathbf{n}=-1\), area \(\pi\): \(-\pi\). Hence hemisphere outward flux \(=0-(-\pi)=\boxed\pi\).

**12.20** Both caps: \((\nabla\times\mathbf{F})=(0,0,2)\). Flat disk: flux \(=\iint2\,dA=2\pi\). Cone/graph cap: \((\nabla\times\mathbf{F})\cdot\mathbf{n}\,dS=2\,dx\,dy\) by the graph cancellation (Chapter 11), integral over unit disk projection \(=2\pi\). Shape-independence here because \(\nabla\cdot(\nabla\times\mathbf{F})=0\): curl-flux through a cap depends only on \(C\) (divergence theorem applied between caps, as in 12.07).
