# 2. Curves and Surfaces: Parametrisations, Level Sets, and Quadrics

**Starting point:** Vectors, lines, and planes from Chapter 1; functions of one variable from Volume 3.

**Destination:** Describe curves by vector functions, compute velocity, speed, and arc length, recognise standard surfaces from their equations and level sets, and sketch quadrics by traces.

## Readiness check

- **2.R1:** Differentiate \(\mathbf{r}(t)=(t^2,2t,3-t)\) componentwise.
- **2.R2:** Find the point of the circle \(x^2+y^2=25\) with \(x=3,\ y>0\).
- **2.R3:** Sketch-describe the set \(y=x^2\) in the plane in words: function, vertex, opening direction.

## 2.1 Vector functions and curves

A **curve** is a vector function \(\mathbf{r}(t)=(x(t),y(t),z(t))\) on an interval. The parameter \(t\) need not be time; it is any label traversing the trace. Different parametrisations can trace the same geometric curve at different speeds: \((t,t^2)\) and \((t^3,t^6)\) trace the same parabola for \(t\ge0\) in the same direction but with different timing. A curve is **smooth** when \(\mathbf{r}'(t)\) exists and is continuous; it is **regular** when additionally \(\mathbf{r}'(t)\ne\mathbf{0}\) everywhere — regularity forbids stopping or reversing, and it is the hypothesis most arc-length statements need.

The derivative \(\mathbf{r}'(t)\) is the velocity vector when \(t\) is time, tangent to the trace at \(\mathbf{r}(t)\). Speed is \(\|\mathbf{r}'(t)\|\), and **arc length** from \(a\) to \(b\) is

\[
L=\int_a^b\|\mathbf{r}'(t)\|\,dt,
\]

independent of parametrisation for a fixed trace traversed once without backtracking (*stated without proof here; the change-of-variables argument is in Chapter 8*). If the curve stops (\(\mathbf{r}'=\mathbf{0}\)) or backtracks, the integral counts traversed length with multiplicity — the first boundary warning of the chapter.

### Worked example: a helix

Let \(\mathbf{r}(t)=(\cos t,\sin t,t)\). Then \(\mathbf{r}'(t)=(-\sin t,\cos t,1)\) and speed \(=\sqrt{\sin^2t+\cos^2t+1}=\sqrt2\), constant. Arc length over \(0\le t\le2\pi\) is \(2\pi\sqrt2\approx8.89\). Geometrically one turn of the helix rises \(2\pi\) while winding once around a unit cylinder; the length is the hypotenuse formula \(\sqrt{(2\pi)^2+(2\pi)^2}\), agreement that checks the integral.

:::figure helix-curve
Schematic pseudo-3D view of the helix \((\cos t,\sin t,t)\) for \(0\le t\le2\pi\) around the cylinder \(x^2+y^2=1\): the horizontal screen axis shows \(x=\cos t\) (dashed lines \(x=\pm1\)), the vertical screen axis shows \(z=t\) compressed (one turn drawn over height \(2\) units), with a small \(\sin t\) offset for depth — this is not a coordinate projection. The curve rises from \(z=0\) (bottom right) to \(z=2\pi\approx6.28\) (top right); the true proportion is in the worked example, where speed \(\sqrt2\) gives length \(2\pi\sqrt2\).
:::

## 2.2 Surfaces as graphs and as level sets

A function \(z=f(x,y)\) graphs a surface over its domain. But many surfaces — spheres, cylinders' sides — are not graphs over either coordinate plane globally: the vertical line test fails. The general description is a **level set** \(F(x,y,z)=c\), or a parametrisation \(\mathbf{r}(u,v)\). Level curves of \(f(x,y)\) are \([f(x,y)=c]\); level surfaces of \(F(x,y,z)\) are \([F=c]\). Chapter 5 shows that \(\nabla F\) is normal to a level surface where \(\nabla F\ne\mathbf{0}\) (proof status: proved there via the chain rule). A point where \(\nabla F=\mathbf{0}\) can be singular — the cone \(x^2+y^2-z^2=0\) at the origin is the standard exhibit: two nappes meet at a point with no tangent plane.

:::figure level-curves-bowl
Level curves of \(f(x,y)=x^2+2y^2\): the ellipses \(x^2+2y^2=1,2,4\) through the points computed in the text. Closer spacing in the \(y\)-direction reflects the steeper rise (\(f_y=4y\) against \(f_x=2x\)); equal level gaps with unequal geometric gaps are the first picture of the gradient's size.
:::

### Worked example: reading a surface from traces

For \(f(x,y)=x^2+2y^2\), the trace \(y=0\) is the parabola \(z=x^2\); the trace \(x=0\) is \(z=2y^2\), narrower. Level curve \(f=2\) is the ellipse \(x^2+2y^2=2\) with semi-axes \(\sqrt2\) (in \(x\)) and \(1\) (in \(y\)). The point \((1,0)\) has \(f=1\); moving in \(y\) from \((1,0)\) at unit rate initially leaves \(f\) unchanged to first order (\(f_y(1,0)=0\)), correctly predicting that the level curve \(f=1\) has a horizontal tangent there.

## 2.3 Quadric surfaces

A **quadric** is a degree-2 equation in three variables. After translation and rotation (Chapter 12 of Volume 12 classifies them fully; here we recognise the axis-aligned forms) the standard list is:

- Ellipsoid: \(x^2/a^2+y^2/b^2+z^2/c^2=1\) — bounded, like a stretched sphere.
- Hyperboloid of one sheet: \(x^2/a^2+y^2/b^2-z^2/c^2=1\) — a cooling-tower waist, unbounded, connected.
- Hyperboloid of two sheets: \(z^2/c^2-x^2/a^2-y^2/b^2=1\) — two disjoint bowls.
- Elliptic paraboloid: \(z=x^2/a^2+y^2/b^2\) — a bowl, unbounded above.
- Hyperbolic paraboloid (saddle): \(z=x^2/a^2-y^2/b^2\) — rises in \(x\), falls in \(y\).
- Elliptic cone: \(z^2/c^2=x^2/a^2+y^2/b^2\) — two nappes meeting at the vertex.

Strategy: find intercepts, take traces \(x=\text{const},y=\text{const},z=\text{const}\), and check boundedness sign-wise. A trace that is empty for a range of constants locates gaps (two sheets) rather than holes in the surface.

### Worked example: identify \(4x^2+y^2+4z^2=16\)

Divide by \(16\): \(x^2/4+y^2/16+z^2/4=1\): an ellipsoid with semi-axes \(2\) in \(x\) and \(z\), \(4\) in \(y\). Intercepts: \((\pm2,0,0),(0,\pm4,0),(0,0,\pm2)\). Every trace is an ellipse or empty point; the surface is bounded. Contrast \(4x^2+y^2-4z^2=16\): traces \(z=\text{const}\) are ellipses of radius growing with \(|z|\) — one sheet, unbounded.

Common mistakes: (i) calling every \(z=\text{quadratic}\) a paraboloid bowl when signs differ (saddle); (ii) forgetting the cone's vertex singularity; (iii) treating the parameter in a curve as arc length without reparametrising.

### Guided practice

- **2.G1:** Compute speed and arc length of \(\mathbf{r}(t)=(3t,4t)\), \(0\le t\le2\).
- **2.G2:** Identify the quadric \(x^2/9+y^2/4-z^2=1\), giving semi-axis data and \(z\)-trace behaviour.

## Chapter summary

Curves are vector functions; velocity is the derivative, speed its norm, arc length its integral (reparametrisation-invariant for regular curves traced once). Surfaces appear as graphs, level sets, or parametrisations; level-set pictures reveal steepness before gradients are defined. Quadrics are read from intercepts and traces, with sign patterns distinguishing bowl, saddle, cone, and the one- and two-sheeted hyperboloids.

## Independent exercises

### A. Fluency

- **2.01:** For \(\mathbf{r}(t)=(t^2,\sin t,5)\), compute \(\mathbf{r}'(t)\) and speed at \(t=0\).
- **2.02:** Give two parametrisations of the segment from \((0,0)\) to \((1,1)\) traversed at different speeds.
- **2.03:** Identify \(x^2+y^2+z^2=9\) and state its intercepts.
- **2.04:** For \(z=x^2-y^2\), describe traces \(x=0\) and \(y=0\) and name the surface type.
- **2.05:** Find the level curve \(f(x,y)=x^2+y^2=4\) points with \(y=0\).
- **2.06:** Compute arc length of \(\mathbf{r}(t)=(3\cos t,3\sin t)\), \(0\le t\le\pi/2\).

### B. Understanding

- **2.07:** Why does regularity (\(\mathbf{r}'\ne\mathbf{0}\)) matter for arc length as geometric length?
- **2.08:** Why is a sphere not the graph of a single function \(z=f(x,y)\) on its whole extent?
- **2.09:** How does a \(z\)-trace distinguish one-sheeted from two-sheeted hyperboloids?

### C. Checks and counterexamples

- **2.10:** Claim: "\(\mathbf{r}(t)=(t^3,t^6)\) has speed zero at \(t=0\), so its arc length there is not defined." Evaluate.
- **2.11:** Claim: "The cone \(x^2+y^2=z^2\) has a tangent plane at the origin." Evaluate with \(\nabla F\).

### D. Applications

- **2.12:** A particle moves on \(\mathbf{r}(t)=(t, t^2/2, 0)\), \(0\le t\le2\). Find distance travelled using the arc-length integral (you may leave the integral evaluated numerically to 3 decimals via substitution \(u=1+t^2\), speed \(=\sqrt{1+t^2}\)).
- **2.13:** A satellite orbit is approximated by \(\mathbf{r}(t)=(5\cos t,3\sin t,0)\). State the trace's shape and its \(x\)-intercepts.
- **2.14:** A cooling tower profile is modelled by \(x^2/4-z^2/9=1\) in the \((x,z)\) half-plane \(x\ge0\). Explain the waist at \(z=0\) with radius \(2\).

### E. Transfer and review

- **2.15:** Reparametrise the helix of §2.1 by arc length \(s\), stating \(\tilde{\mathbf{r}}(s)\).
- **2.16:** Find where \(f(x,y)=x^2+2y^2\) equals \(9\) on the \(y\)-axis, and the local steepness direction there in words.
- **2.17:** Trace \(y=1\) on \(z=x^2/a^2-y^2/b^2\) is a parabola; state its equation for \(a=2,b=1\).
- **2.18:** Show \((t,t^2)\) and \((t^3,t^6)\), \(t\ge0\), have the same trace and direction but different speeds at corresponding points.
- **2.19:** Classify \(x^2/4+y^2-z^2/4=4\) by dividing through and naming the type.

### F. Optional challenge

- **2.20:** The curve \(\mathbf{r}(t)=(t^2-1,t^3-t)\) passes through the origin with \(\mathbf{r}'(0)\ne\mathbf{0}\)? Decide, and sketch-describe the trace near \(t=0\) (it is a nodal cubic; state whether the trace is smooth at the origin as a set).

<!-- SOLUTIONS -->

**2.R1** \(\boxed{(2t,2, -1)}\).

**2.R2** \(y=\sqrt{25-9}=\boxed{4}\), point \((3,4)\).

**2.R3** Parabola \(y=x^2\), vertex \((0,0)\), opens upward.

**2.G1** \(\mathbf{r}'=(3,4)\), speed \(5\); length over \([0,2]\) is \(\boxed{10}\).

**2.G2** \(z\)-traces: \(x^2/9+y^2/4=1+z^2\), ellipses growing with \(|z|\), never empty: hyperboloid of one sheet, waist semi-axes \(3,2\) at \(z=0\).

**2.01** \(\mathbf{r}'=(2t,\cos t,0)\); at \(0\): \((0,1,0)\), speed \(\boxed{1}\).

**2.02** \((t,t)\) and \((t^2,t^2)\), \(0\le t\le1\) (different speeds, same segment and direction).

**2.03** Sphere centre origin radius \(3\); intercepts \((\pm3,0,0),(0,\pm3,0),(0,0,\pm3)\).

**2.04** \(x=0\): \(z=-y^2\) downward parabola; \(y=0\): \(z=x^2\) upward; hyperbolic paraboloid (saddle).

**2.05** \(y=0\Rightarrow x=\pm2\): \(\boxed{(\pm2,0)}\).

**2.06** Speed \(3\); length \(3\cdot\pi/2=\boxed{3\pi/2\approx4.71}\).

**2.07** If \(\mathbf{r}'=\mathbf{0}\) somewhere the curve may stop or reverse; \(\int\|\mathbf{r}'\|\) then counts backtracked portions repeatedly, so it need not equal the length of the trace set.

**2.08** Vertical lines \(x=\text{const},y=\text{const}\) meet the sphere in two points \(z=\pm\sqrt{r^2-x^2-y^2}\) (except at the equator), violating the graph (function) requirement. It is two graphs (upper/lower) glued.

**2.09** One sheet: every \(z\)-trace is a (nonempty) ellipse. Two sheets: traces are empty for \(|z|\) below the threshold and ellipses beyond — the gap is visible in traces.

**2.10** False as stated: speed \(0\) at one parameter value does not make the integral undefined; \(\int_0^1\sqrt{9t^4+36t^{10}}\,dt\) converges. Regularity fails at \(t=0\) (the parametrisation stalls), but the trace is the smooth parabola \(y=x^2\) for \(x\ge0\); arc-length additivity still applies after splitting at any stall point. The claim confuses parametrisation regularity with trace regularity.

**2.11** False: \(F=x^2+y^2-z^2\) has \(\nabla F=(0,0,0)\) at the origin, so Chapter 5's normal argument fails; the cone has no single tangent plane there (two nappes meet at an angle).

**2.12** Speed \(\sqrt{1+t^2}\); length \(=\int_0^2\sqrt{1+t^2}\,dt=\bigl[\tfrac t2\sqrt{1+t^2}+\tfrac12\operatorname{arsinh}t\bigr]_0^2\approx2.958\). \(\boxed{2.958}\) (3 d.p.).

**2.13** Ellipse semi-axes \(5\) (\(x\)) and \(3\) (\(y\)); \(x\)-intercepts \(\boxed{(\pm5,0,0)}\).

**2.14** At \(z=0\), \(x^2/4=1\), \(x=2\) (in \(x\ge0\)): the narrowest radius ("waist") is \(2\); \(|x|\) grows with \(|z|\) as \(2\sqrt{1+z^2/9}\), the hyperboloid-of-one-sheet profile.

**2.15** \(s=\sqrt2\,t\), so \(t=s/\sqrt2\): \(\boxed{\tilde{\mathbf{r}}(s)=(\cos(s/\sqrt2),\sin(s/\sqrt2),s/\sqrt2)}\) with unit speed.

**2.16** \(2y^2=9\Rightarrow y=\pm3/\sqrt2\). At \((0,3/\sqrt2)\), \(f_y=4y=6\sqrt2\ne0\), \(f_x=0\): steepest (to first order) in the \(y\)-direction.

**2.17** \(z=x^2/4-1\): upward parabola, vertex \((0,1,-1)\) in trace coordinates, i.e. points \((x,1,x^2/4-1)\).

**2.18** For \(t\ge0\) both give \(y=x^2,x\ge0\); speeds \(\sqrt{1+4t^2}\) vs \(\sqrt{9t^4+36t^{10}}\) differ (at \(t=1\): \(\sqrt5\) vs \(3\sqrt5\)); direction of \(\mathbf{r}'\) corresponds under \(x=t\) vs \(x=t^3\).

**2.19** Divide by \(4\): \(x^2/16+y^2/4-z^2/16=1\): hyperboloid of one sheet (ellipse traces for all \(z\)).

**2.20** \(\mathbf{r}(t)=(t^2-1,t^3-t)\) has \(\mathbf{r}'(t)=(2t,3t^2-1)\), so \(\mathbf{r}'(0)=(0,-1)\ne\mathbf{0}\) — but \(\mathbf{r}(0)=(-1,0)\), not the origin: regularity at \(t=0\) says nothing about the origin. The trace passes through the origin at \(t=1\) and \(t=-1\), with tangent directions \(\mathbf{r}'(1)=(2,2)\) and \(\mathbf{r}'(-1)=(-2,2)\), which are not parallel: two branches cross at the origin, so as a set it has a node, not a single smooth tangent line there. Regularity of a parametrisation at a parameter value is not smoothness of the trace set at a different point.
