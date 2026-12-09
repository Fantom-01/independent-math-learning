# 10. Conservative Fields, Potentials, and Green's Theorem

**Starting point:** Line integrals from Chapter 9; gradients from Chapter 5.

**Destination:** Recognise conservative fields, construct potentials, use the curl test on simply connected domains with its hypotheses stated, and apply Green's theorem in circulation and flux forms with correct orientation.

## Readiness check

- **10.R1:** Compute \(\nabla f\) for \(f=x^2y\).
- **10.R2:** Evaluate \(\int_0^1 2t\,dt\).
- **10.R3:** State the fundamental theorem of calculus in one variable.

## 10.1 Conservative fields and potentials

\(\mathbf{F}\) is **conservative** on a domain \(D\) if \(\mathbf{F}=\nabla f\) for some potential \(f\) on \(D\). Then for any piecewise-smooth path \(C\) from \(A\) to \(B\) in \(D\),

\[
\int_C\mathbf{F}\cdot d\mathbf{r}=f(B)-f(A)
\]

(*proved* here: \(\frac{d}{dt}f(\mathbf{r}(t))=\nabla f(\mathbf{r}(t))\cdot\mathbf{r}'(t)\) by the chain rule (Chapter 5), then FTC). Corollary: circulation around any closed path in \(D\) is \(0\), and work is path-independent. In the plane, \(\mathbf{F}=(P,Q)\) conservative implies \(P_y=Q_x\) (compute \(f_{xy}=f_{yx}\) via Clairaut, Chapter 4 — needs \(C^2\) potential). The converse needs \(D\) **simply connected** (no holes): on a punctured domain \(P_y=Q_x\) can hold while circulation around the hole is nonzero (see §10.2).

Construction: integrate \(P\) in \(x\), differentiate, match \(Q\), integrate the remainder in \(y\).

### Worked example: a potential

\(\mathbf{F}=(2xy+1,\ x^2-2y)\). Note \(P_y=2x=Q_x\). Integrate \(P\) in \(x\): \(x^2y+x+g(y)\). Differentiate in \(y\): \(x^2+g'(y)\); match \(Q\): \(g'(y)=-2y\), \(g=-y^2\) (+const). Potential \(f=x^2y+x-y^2\). Check: \(\nabla f=(2xy+1,\ x^2-2y)=\mathbf{F}\). Work from \((0,0)\) to \((1,1)\) along any path in \(\mathbb{R}^2\): \(f(1,1)-f(0,0)=1+1-1=1\).

## 10.2 The hole counterexample (hypotheses are load-bearing)

\(\mathbf{F}=(-y,x)/(x^2+y^2)\) on \(\mathbb{R}^2\setminus\{\mathbf{0}\}\). Compute \(P_y=Q_x=(y^2-x^2)/(x^2+y^2)^2\)-type equality (direct differentiation; they agree). Yet circulation around the unit circle: on \(\mathbf{r}(t)=(\cos t,\sin t)\), \(\mathbf{F}=(-\sin t,\cos t)=\mathbf{r}'(t)\), integral \(=2\pi\ne0\). So no potential exists on the punctured plane (a potential would force zero circulation). Locally (on any slit domain missing a ray from the origin) a potential \(f=\theta\) (angle) exists — the obstruction is global topology, precisely "simply connected" in the converse theorem. (*Theorem statement: on an open simply connected \(D\), \(C^1\) \(\mathbf{F}\) with \(P_y=Q_x\) throughout is conservative — stated without proof here; proof by path-integrating \(f\) and verifying \(\nabla f=\mathbf{F}\) using Green's theorem below; see references.*)

:::figure green-theorem
Green's theorem for the unit disk: \(D\) on the left as the positively oriented boundary \(C\) (counterclockwise: interior on the left) is traversed. The theorem equates \(\oint_C P\,dx+Q\,dy\) with \(\iint_D(Q_x-P_y)dA\). Reversing \(C\) negates the left side (and, in the theorem's bookkeeping, is a different boundary orientation — the double integral does not change, so the sign hypothesis matters).
:::

:::figure circulation-hole
The punctured-plane field \(\mathbf{F}=(-y,x)/(x^2+y^2)\) on the unit circle: at every point of the circle \(\mathbf{F}\) equals the unit tangent \((-\sin t,\cos t)\), so the circulation is \(\int_0^{2\pi}1\,dt=2\pi\) despite \(P_y=Q_x\) (computed in §10.2). The missing origin — the hole — is exactly where an angle potential \(\theta\) cannot be defined consistently.
:::

## 10.3 Green's theorem

**Theorem (Green).** *Let \(D\) be a bounded plane region with piecewise-smooth positively oriented boundary \(C\) (counterclockwise: \(D\) remains on the left), and \(P,Q\) with continuous partials on an open set containing \(D\). Then*

\[
\oint_C P\,dx+Q\,dy=\iint_D\Bigl(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\Bigr)dA.
\]

(*Proof status: stated without proof here. Proof idea for a \(y\)-simple region: \(\iint_D P_y\) iterates (Fubini) to boundary terms cancelling except the left/right edges; add the \(x\)-simple version. Full proof in references.*) Flux form: \(\oint_C\mathbf{F}\cdot\mathbf{n}\,ds=\iint_D(\nabla\cdot\mathbf{F})\,dA\) with outward normal \(\mathbf{n}\), obtained by applying circulation form to \((-Q,P)\) (*derived here*: \(\mathbf{n}\,ds=(dy,-dx)\) for positive orientation, so flux \(=\oint -Q\,dx+P\,dy\) and Green gives the divergence).

### Worked example: circulation by Green

\(\mathbf{F}=(-y,x)\) around the unit disk positively: \(Q_x-P_y=1-(-1)=2\); \(\iint_D2\,dA=2\pi\). Matches §9.2's \(2\pi\). Also \(\nabla\cdot\mathbf{F}=0\): flux out of the disk is \(0\) — the field swirls without net outflow, consistent with the picture.

Common mistakes: (i) applying the curl test on a domain with a hole; (ii) orientation sign (clockwise gives minus); (iii) \(P_y=Q_x\) check with a sign/partial slip — recompute both partials explicitly; (iv) using Green when \(P,Q\) are not \(C^1\) on \(D\) (singularity inside: split the domain or use a hole-deleted region).

### Guided practice

- **10.G1:** Is \(\mathbf{F}=(2x+y,\ x-3y)\) conservative on \(\mathbb{R}^2\)? If so find \(f\).
- **10.G2:** \(\oint_C\mathbf{F}\cdot d\mathbf{r}\) for \(\mathbf{F}=(x,y)\) around the unit circle (Green or parametrisation).

## Chapter summary

Conservative fields are gradients; their work depends only on endpoints (proved by chain rule + FTC). The curl-vanishing test characterises them on simply connected domains only — holes allow nonzero circulation with \(P_y=Q_x\). Green's theorem converts circulation to an area integral of curl and flux to an area integral of divergence, under \(C^1\) and positive-orientation hypotheses.

## Independent exercises

### A. Fluency

- **10.01:** Potential for \(\mathbf{F}=(2x,2y)\).
- **10.02:** \(P_y,Q_x\) for \(\mathbf{F}=(y^3,x^3)\); conservative on \(\mathbb{R}^2\)?
- **10.03:** Work of \(\nabla(x^2+y^2)\) from \((1,0)\) to \((0,1)\).
- **10.04:** \(\nabla\cdot\mathbf{F}\) for \(\mathbf{F}=(-y,x)\).
- **10.05:** Curl scalar \(Q_x-P_y\) for \(\mathbf{F}=(x,y)\).
- **10.06:** Circulation of \(\mathbf{F}=(0,x)\) around unit circle by Green (\(Q_x=1\)).

### B. Understanding

- **10.07:** Why does a potential force zero circulation around every loop?
- **10.08:** State the exact role of "simply connected" in the converse curl test, with §10.2.
- **10.09:** Why does reversing boundary orientation change Green's left side sign?

### C. Checks and counterexamples

- **10.10:** Claim: "\(P_y=Q_x\) on \(\mathbb{R}^2\setminus\{\mathbf0\}\) implies conservative." Refute.
- **10.11:** Claim: "Green's theorem needs no orientation convention." Refute by sign example.

### D. Applications

- **10.12:** Work of \(\mathbf{F}=(2xy, x^2)\) from \((0,0)\) to \((1,2)\) (potential \(x^2y\)).
- **10.13:** Flux of \(\mathbf{F}=(x,y)\) out of unit disk (Green flux / divergence): value.
- **10.14:** Area by Green: \(\oint_C x\,dy\) around unit circle \(= \pi\)? Compute via \(Q_x=1,P=0\): double integral \(=\pi\). State the area formula it instantiates.

### E. Transfer and review

- **10.15:** Find \(f\) for \(\mathbf{F}=(3x^2y,\ x^3)\) on \(\mathbb{R}^2\).
- **10.16:** Curl of \(\mathbf{F}=(y^2,x^2)\): \(Q_x-P_y\) and circulation over unit disk.
- **10.17:** Potential difference vs path: \(\mathbf{F}=(2x+y,x)\) from \((0,0)\) to \((1,1)\) (potential \(x^2+xy\)).
- **10.18:** Green's theorem check: \(\mathbf{F}=(-y,x)\), square \([0,1]^2\) positively: double integral \(2\); state boundary integral value (no parametrisation needed).
- **10.19:** Flux of \(\mathbf{F}=(x,0)\) out of the unit square \([0,1]^2\) (outward normals, edge by edge), and compare with \(\iint \nabla\cdot\mathbf{F}\,dA\) (Green flux form).

### F. Optional challenge

- **10.20:** Using Green, compute area of a region from \(\text{Area}=\tfrac12\oint_C(x\,dy-y\,dx)\) for the ellipse \((\cos t,2\sin t)\): parametrise and verify \(2\pi\).

<!-- SOLUTIONS -->

**10.R1** \(\boxed{(2xy,x^2)}\).

**10.R2** \(\boxed1\) ( \([t^2]_0^1\) ).

**10.R3** \(\int_a^b g'(t)dt=\boxed{g(b)-g(a)}\) for continuous \(g'\).

**10.G1** \(P_y=1=Q_x\): conservative on \(\mathbb{R}^2\) (simply connected, \(C^1\)). \(f=x^2+xy-\tfrac32y^2\) (+const): check \(f_x=2x+y\), \(f_y=x-3y\).

**10.G2** Curl \(Q_x-P_y=1-1=0\); circulation \(\boxed0\) (field is \(\nabla(\tfrac{x^2+y^2}2)\), conservative).

**10.01** \(f=\boxed{x^2+y^2}\) (+const).

**10.02** \(P_y=3y^2,\ Q_x=3x^2\); not equal in general: not conservative on \(\mathbb{R}^2\).

**10.03** \(f(0,1)-f(1,0)=1-1=\boxed0\).

**10.04** \(\nabla\cdot\mathbf{F}=0+0=\boxed0\).

**10.05** \(P=x,\ Q=y\): \(Q_x-P_y=0-0=\boxed0\).

**10.06** \(\iint_D 1\,dA=\boxed\pi\) (unit disk area).

**10.07** \(\oint\nabla f\cdot d\mathbf{r}=f(A)-f(A)=0\) by the endpoint formula with \(B=A\).

**10.08** Simple-connectedness rules out holes around which curl-free fields can still circulate (§10.2: circulation \(2\pi\) around the puncture). Without it, \(P_y=Q_x\) gives only a *local* potential.

**10.09** Positive orientation keeps \(D\) on the left; reversing traversal negates every \(d\mathbf{r}\) segment integral, while \(\iint_D\) (a set integral) is unchanged — so dropping the convention would make the equality sign-ambiguous/false for one choice.

**10.10** \(\mathbf{F}=(-y,x)/(x^2+y^2)\) has \(P_y=Q_x\) on the punctured plane but circulation \(2\pi\ne0\) around the unit circle, so no potential exists there.

**10.11** Clockwise traversal of the unit circle for \(\mathbf{F}=(-y,x)\) gives \(-2\pi\), while \(\iint_D2=\ 2\pi\). Without fixing orientation the "theorem" is false for one direction.

**10.12** \(f(1,2)-f(0,0)=2-0=\boxed2\).

**10.13** \(\nabla\cdot\mathbf{F}=2\); flux \(=\iint_D2=\boxed{2\pi}\).

**10.14** \(Q=x,P=0\): \(Q_x-P_y=1\); \(\iint_D1=\text{Area}=\boxed\pi\) (unit disk). Formula: Area \(=\oint_C x\,dy\) (also \(-\oint y\,dx\), or half the sum form of 10.20) for positive orientation.

**10.15** Integrate \(P\): \(x^3y+g(y)\); \(f_y=x^3+g'(y)=Q=x^3\Rightarrow g'=0\). \(\boxed{f=x^3y}\) (+const).

**10.16** \(Q_x-P_y=2x-2y\); over unit disk \(\iint(2x-2y)dA=0\) by odd symmetry: circulation \(\boxed0\).

**10.17** \(f=x^2+xy\); \(f(1,1)-f(0,0)=2-0=\boxed2\).

**10.18** Boundary positively oriented integral \(=\iint_{[0,1]^2}(1-(-1))dA=\boxed2\).

**10.19** Outward flux: right edge \(x=1\): \(\int_0^1 1\,dy=1\); left \(x=0\): normal \((-1,0)\), \(\mathbf{F}\cdot\mathbf{n}=0\); top/bottom: \(\mathbf{F}=(x,0)\) dotted with \((0,\pm1)=0\). Total \(\boxed1=\iint\nabla\cdot\mathbf{F}=\iint1\).

**10.20** \(x=\cos t,\ y=2\sin t\): \(x\,dy-y\,dx=(\cos t)(2\cos t)- (2\sin t)(-\sin t)=2dt\); Area \(=\tfrac12\int_0^{2\pi}2\,dt=\boxed{2\pi}\). (Ellipse semi-axes \(1,2\): area \(\pi ab=2\pi\), consistent.)
