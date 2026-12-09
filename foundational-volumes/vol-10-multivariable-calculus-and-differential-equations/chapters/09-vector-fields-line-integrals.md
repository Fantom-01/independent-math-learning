# 9. Vector Fields and Line Integrals

**Starting point:** Curves and arc length from Chapter 2; gradients from Chapter 5.

**Destination:** Read vector fields, compute work (line integral of a vector field) and mass along a wire (scalar line integral), and keep the two integrals — and orientation — straight.

## Readiness check

- **9.R1:** Evaluate \(\int_0^1 2t\,dt\).
- **9.R2:** Find \(\mathbf{r}'(t)\) for \(\mathbf{r}(t)=(t,t^2)\), and its value at \(t=1\).
- **9.R3:** Compute \(\nabla(x^2+y^2)\) at \((1,0)\).

## 9.1 Vector fields

A **vector field** assigns \(\mathbf{F}(x,y)\) (plane) or \(\mathbf{F}(x,y,z)\) (space) to each point of a domain. Examples: velocity fields, force fields, \(\mathbf{F}=\nabla f\) (gradient fields, Chapter 10). A picture plots sample arrows; a field is not its picture — magnitude scaling in plots is often compressed, so numbers must come from the formula, never read off a diagram by eye.

### Worked example: reading a field

\(\mathbf{F}(x,y)=(-y,x)\) at \((1,0)\) is \((0,1)\) (north); at \((0,1)\) is \((-1,0)\) (west); at \((2,2)\) is \((-2,2)\). Magnitude \(\sqrt{x^2+y^2}\) grows with radius, direction always counterclockwise tangent to circles centred at the origin. This is the rotation field; its circulation around the unit circle is \(2\pi\) (§9.3), an early hint that not all fields are conservative.

:::figure rotation-field
The rotation field \(\mathbf{F}(x,y)=(-y,x)\) sampled on a grid: at \((1,0)\) the arrow is \((0,1)\), at \((0,1)\) it is \((-1,0)\), at \((2,2)\) it is \((-2,2)\) (the worked example's values). Arrow lengths grow with \(\sqrt{x^2+y^2}\); directions are tangent to origin-centred circles. This field's circulation round the unit circle is \(2\pi\) (§9.2), previewing Chapter 10.
:::

## 9.2 Work: the vector line integral

For a smooth oriented curve \(C\): \(\mathbf{r}(t)\), \(a\le t\le b\), and force \(\mathbf{F}\),

\[
W=\int_C\mathbf{F}\cdot d\mathbf{r}=\int_a^b \mathbf{F}(\mathbf{r}(t))\cdot\mathbf{r}'(t)\,dt.
\]

Only the tangential component of \(\mathbf{F}\) does work. Reversing orientation negates \(W\). If \(\mathbf{F}\) is constant, \(W=\mathbf{F}\cdot(\mathbf{r}(b)-\mathbf{r}(a))\) (for any path — a special case of Chapter 10 path independence for constant fields).

:::figure work-line-integral
Force field \(\mathbf{F}=(0,1)\) (constant northward) along the segment from \((0,0)\) to \((1,1)\) parametrised by \(\mathbf{r}(t)=(t,t)\): \(\mathbf{F}\cdot\mathbf{r}'=1\), work \(=1\). Along the two-segment path \((0,0)\to(1,0)\to(1,1)\) the work is also \(1\) (only the vertical leg contributes: \(\int_0^1 1\,dy=1\); the horizontal leg has \(\mathbf{r}'=(1,0)\), dot \(0\)). Constant fields are path-independent — do not generalise this to variable fields (Chapter 10).
:::

### Worked example: work around a quarter circle

\(\mathbf{F}=(-y,x)\), \(C\): \(\mathbf{r}(t)=(\cos t,\sin t)\), \(0\le t\le\pi/2\). \(\mathbf{F}(\mathbf{r}(t))=(-\sin t,\cos t)=\mathbf{r}'(t)\). Integrand \(=1\). \(W=\pi/2\). Over the full unit circle \(W=2\pi\), nonzero with the curve closed: this field is not conservative (Chapter 10 criterion will explain via curl \(\ne0\)).

## 9.3 Scalar line integrals and arc length

\(\int_C f\,ds=\int_a^b f(\mathbf{r}(t))\|\mathbf{r}'(t)\|\,dt\): orientation-independent, \(ds\) arc length. Uses: mass of a wire with linear density \(f\), length itself (\(f\equiv1\)). The two integrals differ by the factor \(\|\mathbf{r}'\|\) vs the dot product; mixing them is a units error \(ds\) (length) against \(d\mathbf{r}\) (vector).

### Worked example: mass of a semicircular wire

Density \(f=3\) (constant) on the unit semicircle \(0\le t\le\pi\): mass \(=3\cdot(\text{length }\pi)=3\pi\). With \(f(x,y)=x\) on the same wire: \(\int_0^\pi\cos t\,dt=0\)? \(\|\mathbf{r}'\|=1\) here, integrand \(\cos t\), integral \(\int_0^\pi\cos t\,dt=0\). Correct: density \(x\) is negative on the left half — a signed density (charge) netting zero. Physical mass needs \(f\ge0\); the integral formula does not care.

Common mistakes: (i) \(ds\) vs \(d\mathbf{r}\) confusion; (ii) orientation sign; (iii) reading magnitudes off arrow plots.

### Guided practice

- **9.G1:** Work of \(\mathbf{F}=(2,0)\) along \(\mathbf{r}(t)=(t,t^2)\), \(0\le t\le1\).
- **9.G2:** Arc length (scalar integral with \(f\equiv1\)) of \(\mathbf{r}(t)=(3\cos t,3\sin t)\) on \([0,\pi/2]\), and mass if density \(=2\).

## Chapter summary

Vector fields assign vectors to points. Work along an oriented curve integrates \(\mathbf{F}\cdot\mathbf{r}'\,dt\); scalar line integrals integrate \(f\|\mathbf{r}'\|\,dt\) and ignore orientation. The rotation field's nonzero circulation previews Chapter 10: path dependence is measured by curl.

## Independent exercises

### A. Fluency

- **9.01:** \(\mathbf{F}=(-y,x)\) at \((3,4)\).
- **9.02:** Work integral setup for \(\mathbf{F}=(x,y)\) along \(\mathbf{r}(t)=(t,0)\), \(0\le t\le2\), and value.
- **9.03:** \(\int_C 1\,ds\) for the segment \((0,0)\to(3,4)\).
- **9.04:** Unit tangent of \(\mathbf{r}(t)=(\cos t,\sin t)\) at \(t=0\).
- **9.05:** \(\mathbf{F}\cdot\mathbf{r}'\) for \(\mathbf{F}=(1,2)\), \(\mathbf{r}(t)=(t,t^2)\) at \(t=1\).
- **9.06:** Sign of work if orientation reversed in §9.2's quarter circle.

### B. Understanding

- **9.07:** Why does only the tangential component of \(\mathbf{F}\) contribute work?
- **9.08:** Why is \(\int_C f\,ds\) orientation-independent but \(\int_C\mathbf{F}\cdot d\mathbf{r}\) not?
- **9.09:** What physical quantity does \(\int_C f\,ds\) with \(f\ge0\) compute for a wire?

### C. Checks and counterexamples

- **9.10:** Claim: "Work is always path-independent for continuous \(\mathbf{F}\)." Refute with §9.2 data.
- **9.11:** Claim: "\(\int_C f\,ds=\int_a^b f(\mathbf{r}(t))\,dt\)." Counterexample?

### D. Applications

- **9.12:** Constant wind \(\mathbf{F}=(5,0)\) pushes a boat along \(\mathbf{r}(t)=(t,2t)\), \(0\le t\le3\): compute the work.
- **9.13:** Wire along a quarter-turn of the helix \((\cos t,\sin t,t)\), \(0\le t\le\pi/2\), with constant density \(2\): find the mass via \(\int f\,ds\) (speed \(\sqrt2\)).
- **9.14:** Flow flux preview: velocity \(\mathbf{u}=(1,0)\) across vertical segment \(x=1,\ 0\le y\le2\) (rate \(\int u_n\,ds\) with outward normal \((1,0)\)): value \(2\).

### E. Transfer and review

- **9.15:** Work of \(\mathbf{F}=(-y,x)\) around full unit circle.
- **9.16:** \(\int_C x\,ds\) along segment \((0,0)\to(2,0)\) (answer \(2\)).
- **9.17:** Parametrize the line segment \((1,1)\to(3,2)\) and state \(\mathbf{r}(t),\mathbf{r}'(t)\).
- **9.18:** For \(\mathbf{F}=\nabla(x^2+y^2)=(2x,2y)\) along \(\mathbf{r}(t)=(t,0)\), \(0\le t\le1\), compute work by integral and by endpoints (\(f\) difference).
- **9.19:** Scalar integral \(\int_C (x^2+y^2)\,ds\) on unit circle (answer \(2\pi\)).

### F. Optional challenge

- **9.20:** Constant field path-independence: prove \(W=\mathbf{F}_0\cdot(\mathbf{r}(b)-\mathbf{r}(a))\) for any curve, and explain which step fails for variable \(\mathbf{F}\) before Chapter 10.

<!-- SOLUTIONS -->

**9.R1** \(\boxed{1}\) ( \([t^2]_0^1\) ).

**9.R2** \(\mathbf{r}'(t)=(1,2t)\); at \(t=1\): \(\boxed{(1,2)}\).

**9.R3** \(\nabla(x^2+y^2)=(2x,2y)\); at \((1,0)\): \(\boxed{(2,0)}\).

**9.G1** \(\mathbf{r}'=(1,2t)\); integrand \(\mathbf{F}\cdot\mathbf{r}'=2\); \(W=\int_0^1 2\,dt=\boxed2\).

**9.G2** Speed \(3\); length \(3\pi/2\); mass with density \(2\): \(\boxed{3\pi}\).

**9.01** \(\boxed{(-4,3)}\).

**9.02** \(\mathbf{F}(\mathbf{r})=(t,0)\), \(\mathbf{r}'=(1,0)\); integrand \(t\); \(W=\int_0^2t\,dt=\boxed2\).

**9.03** Length \(\sqrt{9+16}=\boxed5\).

**9.04** \(\mathbf{r}'=(-\sin t,\cos t)\); at \(0\): \(\boxed{(0,1)}\) (already unit).

**9.05** \(\mathbf{r}'=(1,2t)=(1,2)\) at \(t=1\); dot \(=1+4=\boxed5\).

**9.06** Negative: \(-\pi/2\) (reversing orientation negates \(\mathbf{r}'\) direction in the integral).

**9.07** \(\mathbf{F}\cdot\mathbf{r}'=\|\mathbf{F}\|\|\mathbf{r}'\|\cos\theta\) depends only on the component of \(\mathbf{F}\) parallel to the tangent; the normal component is perpendicular to displacement and contributes \(0\).

**9.08** \(ds=\|\mathbf{r}'\|dt\ge0\) is unchanged by reversing \(t\) (speed positive); \(\mathbf{r}'\) flips sign under reversal, so \(\mathbf{F}\cdot\mathbf{r}'\) flips sign.

**9.09** Mass of the wire (linear density \(f\) times arc-length element, summed).

**9.10** \(\mathbf{F}=(-y,x)\): work around the unit circle is \(2\pi\ne0\); the zero-length "path" from start back to start would give \(0\). Path dependence: e.g. semicircle upper vs lower routes between \((1,0)\) and \((-1,0)\) give different works (\(\pm\pi\) contributions differ). Continuous \(\mathbf{F}\) is not enough.

**9.11** Take \(f\equiv1\), \(\mathbf{r}(t)=(3t,4t)\), \(0\le t\le1\): \(\int_C ds=5\) but \(\int_0^1 1\,dt=1\). Missing speed factor \(\|\mathbf{r}'\|=5\).

**9.12** \(\mathbf{r}'=(1,2)\); \(\mathbf{F}\cdot\mathbf{r}'=5\); \(W=\int_0^3 5\,dt=\boxed{15}\).

**9.13** Mass \(=\int_0^{\pi/2}2\cdot\sqrt2\,dt=\boxed{\sqrt2\,\pi\approx4.44}\). (Arc length \(\sqrt2\cdot\pi/2=\pi/\sqrt2\); times density \(2\) gives \(\sqrt2\pi\).)

**9.14** Flux across segment \(=\int_0^2 1\,dy=\boxed2\) (units: volume/time for unit density flow). Full flux theory is Chapter 11.

**9.15** \(\int_0^{2\pi}1\,dt=\boxed{2\pi}\).

**9.16** \(\int_0^2 t\,dt=\boxed2\) (speed \(1\)).

**9.17** \(\boxed{\mathbf{r}(t)=(1+2t,1+t)}\), \(\mathbf{r}'=(2,1)\), \(0\le t\le1\).

**9.18** Integral: \(\int_0^1 (2t,0)\cdot(1,0)dt=\int_0^1 2t\,dt=1\). Endpoints: \(f(1,0)-f(0,0)=1-0=\boxed1\). Agreement previews gradient-field path independence (Chapter 10).

**9.19** On unit circle \(x^2+y^2=1\), speed \(1\): \(\int_0^{2\pi}1\,dt=\boxed{2\pi}\).

**9.20** \(W=\int_a^b\mathbf{F}_0\cdot\mathbf{r}'(t)dt=\mathbf{F}_0\cdot\int_a^b\mathbf{r}'(t)dt=\mathbf{F}_0\cdot(\mathbf{r}(b)-\mathbf{r}(a))\) by linearity and FTC. For variable \(\mathbf{F}(\mathbf{r}(t))\) the field cannot be pulled out of the integral; the integrand depends on the route, not just endpoints (Chapter 10 gives the exact criterion).
