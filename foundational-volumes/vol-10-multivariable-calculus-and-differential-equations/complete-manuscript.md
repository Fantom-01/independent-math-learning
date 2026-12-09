# Multivariable Calculus and Differential Equations

**Volume 10 · Mathematics for Independent Learners**

## How to use this book

One-variable calculus asks what happens along a line. This volume asks what happens when the input is a point in the plane or in space, and what happens when a quantity's rate of change is prescribed by a differential equation. The two halves belong together: gradients and integrals in several variables are the language in which flows, fields, and dynamical systems are written, and differential equations are the sentences.

The route is deliberate. Chapters 1–2 build geometry: vectors, curves, surfaces. Chapters 3–6 build the calculus: limits (with the path trap), partial derivatives and differentiability, gradient and chain rule, optimisation. Chapters 7–8 integrate in two and three variables and change coordinates. Chapters 9–12 turn fields into theorems: line integrals, conservative fields and Green, divergence and the divergence theorem, surface integrals and Stokes. Chapters 13–16 solve differential equations: first-order, second-order linear, systems and phase portraits, and numerical methods with modelling.

### Prerequisites

Use functions, limits, derivatives, and integrals from Volume 7; vectors and matrices from Volume 5; and basic geometry from Volume 3. Chapter 12 of Volume 12 classifies quadrics fully — this volume only recognises them. No prior multivariable calculus or ODEs are assumed; each notion is introduced before it is used.

### The route through the book

- **Chapters 1–2:** \(\mathbb{R}^n\), dot/cross products, lines, planes, spheres; curves, arc length, level sets, quadrics.
- **Chapters 3–6:** limits and continuity (paths refute, bounds prove); partials, differentiability, tangent planes, Clairaut; gradient, directional derivatives, chain rule, implicit differentiation; critical points, Hessian test, Lagrange multipliers.
- **Chapters 7–8:** double integrals and order exchange; triple integrals; polar/cylindrical/spherical coordinates with Jacobians.
- **Chapters 9–12:** vector fields and work; conservative fields, potentials, Green's theorem; divergence, curl, flux, divergence theorem; surface integrals, Stokes' theorem.
- **Chapters 13–16:** first-order ODEs (separable, linear, qualitative); second-order constant-coefficient equations and resonance; systems, phase portraits, trace–determinant classification; Euler/RK4 numerics and modelling.

### How to study

Recompute every worked example. For each theorem, recite its hypotheses before using it: Fubini needs continuity, Green needs \(C^1\) and positive orientation, the curl test needs simple connectedness, Lagrange needs \(\nabla g\ne\mathbf{0}\), uniqueness needs \(F_y\) continuous. Most errors in this subject are hypothesis errors, and the exercises (category C) train exactly that reflex. Sketch first, compute second, verify by substitution last.

Two distinctions run through the book. *Paths refute limits; only bounds prove them* (Chapter 3). And *a numerical solution evidences behaviour; it does not prove it* (Chapter 16) — the same epistemology as Volume 9, now applied to dynamics.

### Questions, solutions, and navigation

Every indexed question has a solution in the final part, after all chapters and the reference. Click a question label to visit its solution; click the solution label to return. For example, **4.R1** is a readiness check, **4.G1** guided practice, and **4.12** Independent Exercise 12 of Chapter 4. The contents contain actual PDF page numbers, and bookmarks provide further navigation.

### Conventions

- Coordinates are right-handed; surface orientation is always stated (upward/outward/positive) before a flux sign is claimed.
- Spherical coordinates use \(\phi\) from the positive \(z\)-axis, \(\theta\) azimuth — stated wherever used, because conventions vary.
- Theorems are labelled: *proved*, *sketched*, *stated without proof*, with hypotheses in full. Finite computations are evidence, never proof.
- \(\nabla\cdot\mathbf{F}\) is divergence, \(\nabla\times\mathbf{F}\) curl, \(\nabla^2 f\) the Laplacian.

### What finite checks can and cannot do

A direction field, a phase portrait, or an RK4 run exhibits behaviour for the cases computed. It does not prove a general theorem, classify all equilibria, or certify a model. This volume labels every such limit and attaches the theorem (or the explicit "stated without proof") that covers the general claim.

### What this volume does—and does not—promise

It gives a first course: geometry of \(\mathbb{R}^n\), multivariable differentiation and integration with coordinate changes, the great integral theorems with hypotheses, and ODEs through systems and numerics, each with derivations or labelled statements, worked numbers, boundary cases, and common mistakes. It does not treat PDE theory, measure-theoretic integration, or stiff implicit integrators beyond naming them. The aim is independent reasoning: set up correctly, check hypotheses, and know what each computation means.


---

# 1. Geometry of \(\mathbb{R}^n\): Vectors, Distance, Lines, and Planes

**Starting point:** Coordinates, slopes, circles, and basic vectors from Volumes 3 and 5.

**Destination:** Work fluently in \(\mathbb{R}^2\) and \(\mathbb{R}^3\): add and scale vectors, compute dot and cross products, describe lines, planes, and spheres, and judge when two geometric objects meet.

## Readiness check

- **1.R1:** Find the distance between \((1,2)\) and \((4,6)\) in \(\mathbb{R}^2\).
- **1.R2:** Find the midpoint of \((1,2,0)\) and \((3,0,4)\).
- **1.R3:** Give a direction vector for the line through \((0,1)\) and \((2,5)\).

## 1.1 Points, vectors, and the vocabulary of \(\mathbb{R}^n\)

An element of \(\mathbb{R}^n\) is an ordered tuple \((x_1,\dots,x_n)\). The same tuple plays two roles, and confusing them is the first source of error in this subject. As a *point* it names a place; as a *vector* it names a displacement. Vector addition and scalar multiplication act componentwise:

\[
\mathbf{u}+\mathbf{v}=(u_1+v_1,\dots,u_n+v_n),\qquad c\mathbf{u}=(cu_1,\dots,cu_n).
\]

The **norm** \(\|\mathbf{u}\|=\sqrt{u_1^2+\cdots+u_n^2}\) is the length of the displacement, and the **distance** between points \(\mathbf{a}\) and \(\mathbf{b}\) is \(\|\mathbf{b}-\mathbf{a}\|\). The zero vector \(\mathbf{0}\) is the identity for addition and has no direction; the unit vector in direction \(\mathbf{u}\ne\mathbf{0}\) is \(\mathbf{u}/\|\mathbf{u}\|\).

### Worked example: components and length

Let \(\mathbf{u}=(3,-1,2)\) and \(\mathbf{v}=(-1,4,2)\). Then \(\mathbf{u}+\mathbf{v}=(2,3,4)\), \(2\mathbf{u}-\mathbf{v}=(7,-6,2)\), \(\|\mathbf{u}\|=\sqrt{9+1+4}=\sqrt{14}\approx3.74\), and the distance between the points \(\mathbf{u}\) and \(\mathbf{v}\) is \(\|\mathbf{v}-\mathbf{u}\|=\|(-4,5,0)\|=\sqrt{41}\approx6.40\). Note that \(\mathbf{u}+\mathbf{v}\) is a point only after an origin is fixed; as vectors the sum is translation-invariant.

Boundary case: scaling by \(c=0\) collapses every direction to \(\mathbf{0}\). Statements such as "the unit vector in the direction of \(\mathbf{u}\)" silently assume \(\mathbf{u}\ne\mathbf{0}\).

## 1.2 The dot product: angle and projection

The **dot product** is

\[
\mathbf{u}\cdot\mathbf{v}=u_1v_1+\cdots+u_nv_n.
\]

It is commutative, distributes over addition, and satisfies \((c\mathbf{u})\cdot\mathbf{v}=c(\mathbf{u}\cdot\mathbf{v})\). Its geometric content is that

\[
\mathbf{u}\cdot\mathbf{v}=\|\mathbf{u}\|\,\|\mathbf{v}\|\cos\theta,
\]

where \(\theta\) is the angle between the vectors (\(0\le\theta\le\pi\)). Hence \(\mathbf{u}\cdot\mathbf{v}>0\) means acute, \(=0\) means perpendicular (for nonzero vectors), and \(<0\) means obtuse. The scalar projection of \(\mathbf{u}\) onto a nonzero \(\mathbf{v}\) is \((\mathbf{u}\cdot\mathbf{v})/\|\mathbf{v}\|\), and the vector projection is \(\bigl((\mathbf{u}\cdot\mathbf{v})/\|\mathbf{v}\|^2\bigr)\mathbf{v}\). From \(\|\mathbf{u}-\mathbf{v}\|^2\) expanded with the dot product one obtains the **Cauchy–Schwarz inequality** \(|\mathbf{u}\cdot\mathbf{v}|\le\|\mathbf{u}\|\|\mathbf{v}\|\) (*proved* in Volume 5; the proof expands \(\|\mathbf{u}-t\mathbf{v}\|^2\ge0\)). Equality holds exactly when the vectors are parallel.

:::figure dot-product-projection
The dot product of \(\mathbf{u}=(2,1)\) with \(\mathbf{v}=(1,2)\) is \(2+2=4\). With \(\|\mathbf{v}\|=\sqrt5\), the scalar projection is \(4/\sqrt5\approx1.79\), its foot on \(\mathbf{v}\) is \(\tfrac45\mathbf{v}=(0.8,1.6)\) (red dot), and \(\cos\theta=4/(\sqrt5\sqrt5)=4/5=0.8\), so \(\theta\approx36.9^\circ\). The dashed segment is the perpendicular from the tip of \(\mathbf{u}\) to the line of \(\mathbf{v}\).
:::

### Worked example: is the triangle right-angled?

Take points \(A=(0,0)\), \(B=(3,0)\), \(C=(1,2)\). At \(A\) the edge vectors are \(\mathbf{AB}=(3,0)\) and \(\mathbf{AC}=(1,2)\); their dot product is \(3\ne0\), so the angle at \(A\) is acute. At \(B\): \(\mathbf{BA}=(-3,0)\), \(\mathbf{BC}=(-2,2)\), dot \(=6\ne0\). At \(C\): \(\mathbf{CA}=(-1,-2)\), \(\mathbf{CB}=(2,-2)\), dot \(=-2+4=2\ne0\). No angle is right; the triangle has sides \(\sqrt{13},\sqrt8,3\) and satisfies \(8+9>13\), consistent with all angles acute. Checking all three vertices matters: one zero dot product is enough for a right angle, but a single nonzero product rules out nothing elsewhere.

Common mistake: computing \(\mathbf{u}\cdot\mathbf{v}=0\) and concluding the vectors are perpendicular without checking neither is zero. \(\mathbf{0}\) is orthogonal to everything by the algebra, but it has no angle.

## 1.3 The cross product in \(\mathbb{R}^3\)

For \(\mathbf{u}=(u_1,u_2,u_3)\) and \(\mathbf{v}=(v_1,v_2,v_3)\) define

\[
\mathbf{u}\times\mathbf{v}=(u_2v_3-u_3v_2,\;u_3v_1-u_1v_3,\;u_1v_2-u_2v_1).
\]

Three facts carry the subject. First, \(\mathbf{u}\times\mathbf{v}\) is perpendicular to both \(\mathbf{u}\) and \(\mathbf{v}\) (direct expansion; *proved* here by checking the dot products vanish). Second, \(\|\mathbf{u}\times\mathbf{v}\|=\|\mathbf{u}\|\|\mathbf{v}\|\sin\theta\), the area of the parallelogram spanned by the pair. Third, \(\mathbf{u}\times\mathbf{v}=-\mathbf{v}\times\mathbf{u}\), and \(\mathbf{u}\times\mathbf{v}=\mathbf{0}\) exactly when \(\mathbf{u},\mathbf{v}\) are parallel (or one is zero). The cross product exists only in dimension \(3\) (and, in a different guise, \(7\)); there is no cross product in \(\mathbb{R}^4\). Right-hand-rule orientation fixes the sign: curl the fingers from \(\mathbf{u}\) to \(\mathbf{v}\), the thumb gives \(\mathbf{u}\times\mathbf{v}\) for an acute turn.

:::figure cross-product-area
For \(\mathbf{u}=(2,0,0)\) and \(\mathbf{v}=(1,1,0)\) in the plane \(z=0\), \(\mathbf{u}\times\mathbf{v}=(0,0,2)\). Its length \(2\) is the parallelogram area \(|\mathbf{u}||\mathbf{v}|\sin45^\circ=2\sqrt2\cdot(1/\sqrt2)=2\), and the positive \(z\)-direction records that \(\mathbf{v}\) is counterclockwise from \(\mathbf{u}\).
:::

### Worked example: an area and a normal

With \(\mathbf{u}=(1,2,0)\) and \(\mathbf{v}=(0,1,3)\):

\[
\mathbf{u}\times\mathbf{v}=(2\cdot3-0\cdot1,\;0\cdot0-1\cdot3,\;1\cdot1-2\cdot0)=(6,-3,1).
\]

Check orthogonality: \((6,-3,1)\cdot(1,2,0)=6-6+0=0\) and \((6,-3,1)\cdot(0,1,3)=-3+3=0\). The parallelogram area is \(\sqrt{36+9+1}=\sqrt{46}\approx6.78\). If \(\mathbf{u},\mathbf{v}\) are two edges from one corner of a plane region, this vector is also normal to the plane of the region — the bridge to §1.5.

## 1.4 Lines in \(\mathbb{R}^2\) and \(\mathbb{R}^3\)

A line through a point \(\mathbf{a}\) with direction \(\mathbf{d}\ne\mathbf{0}\) is the set \(\{\mathbf{a}+t\mathbf{d}:t\in\mathbb{R}\}\). The parameter \(t\) is a signed distance along the line only if \(\|\mathbf{d}\|=1\). Two nonzero direction vectors describe the same line direction exactly when they are nonzero scalar multiples. In \(\mathbb{R}^2\) the line can also be written as \(Ax+By=C\) with normal \((A,B)\perp\mathbf{d}\); in \(\mathbb{R}^3\) one equation gives a plane, not a line, so parametric form or a pair of plane equations is needed. To test whether lines meet in \(\mathbb{R}^3\), solve the resulting linear system: skew lines (neither parallel nor intersecting) are possible exactly in dimension three.

### Worked example: do two lines meet?

Line \(L_1\): \((1,0,1)+s(1,1,0)\). Line \(L_2\): \((0,1,0)+t(1,0,1)\). Equating components gives \(1+s=t\), \(s=1+t\), and \(1=t\). The first two give \(s=1+t\) and \(t=1+s\), hence \(s=2+s\), impossible. The lines are skew: they do not meet, and their directions \((1,1,0),(1,0,1)\) are not parallel. In the plane this situation cannot occur for non-parallel lines.

## 1.5 Planes and spheres

A plane is the set of points \(\mathbf{x}\) with \(\mathbf{n}\cdot(\mathbf{x}-\mathbf{a})=0\) for a point \(\mathbf{a}\) on it and a normal \(\mathbf{n}\ne\mathbf{0}\); in coordinates this is \(n_1(x-a_1)+n_2(y-a_2)+n_3(z-a_3)=0\). The signed distance from a point \(\mathbf{p}\) to the plane is \((\mathbf{n}\cdot(\mathbf{p}-\mathbf{a}))/\|\mathbf{n}\|\), and the distance is the absolute value. A sphere with centre \(\mathbf{c}\) and radius \(r>0\) is \(\|\mathbf{x}-\mathbf{c}\|=r\), i.e. \((x-c_1)^2+(y-c_2)^2+(z-c_3)^2=r^2\). Completing squares converts a general quadratic \(x^2+y^2+z^2+Dx+Ey+Fz+G=0\) to centre \((-D/2,-E/2,-F/2)\) with \(r^2=(D^2+E^2+F^2)/4-G\); if the right side is negative the equation defines the empty set, and if zero a single point — a boundary case worth checking before sketching anything.

### Worked example: plane through three points

Find the plane through \(A=(1,0,0)\), \(B=(0,1,0)\), \(C=(0,0,1)\). Edge vectors \(\mathbf{AB}=(-1,1,0)\) and \(\mathbf{AC}=(-1,0,1)\) give normal \(\mathbf{AB}\times\mathbf{AC}=(1\cdot1-0\cdot0,\;0\cdot(-1)-(-1)\cdot1,\;(-1)\cdot0-1\cdot(-1))=(1,1,1)\). The plane is \((x-1)+y+z=0\), i.e. \(x+y+z=1\). Its distance from the origin is \(|{-1}|/\sqrt3=1/\sqrt3\approx0.58\).

Common mistakes: (i) using a direction vector as a normal, or vice versa — they are perpendicular, not equal; (ii) forgetting the division by \(\|\mathbf{n}\|\) in distance formulas; (iii) assuming a quadratic always describes a sphere without checking the radius squared.

### Guided practice

- **1.G1:** Find the angle between \((1,1,0)\) and \((1,0,1)\).
- **1.G2:** Write the line through \((2,0,1)\) and \((2,3,1)\) in parametric form, and state its direction.

## Chapter summary

Points and vectors share notation but differ in meaning. The dot product encodes angle and projection and yields Cauchy–Schwarz; the cross product, only in \(\mathbb{R}^3\), encodes a signed area and a normal, vanishing exactly for parallel vectors. Lines are point-plus-direction; planes are point-plus-normal; spheres are distance-to-centre conditions, with a positivity check on \(r^2\). Skew lines are the genuinely three-dimensional phenomenon to watch for.

## Independent exercises

### A. Fluency

- **1.01:** Compute \(\|(2,-3,6)\|\) and the unit vector in its direction.
- **1.02:** Compute \((1,2,-1)\cdot(3,-1,2)\) and state whether the angle is acute, right, or obtuse.
- **1.03:** Compute \((1,2,0)\times(0,1,3)\) and verify orthogonality to both factors.
- **1.04:** Write \(x^2+y^2+z^2-2x+4y-6z=11\) as a sphere: centre and radius.
- **1.05:** Find a normal vector to the plane through \((0,0,0),(1,0,1),(0,1,1)\).
- **1.06:** Find the distance from \((1,1,1)\) to the plane \(x+y+z=1\).

### B. Understanding

- **1.07:** Explain why \(\mathbf{u}\cdot\mathbf{v}=0\) does not say "perpendicular" when one vector is zero.
- **1.08:** Why is there no cross product in \(\mathbb{R}^4\) with the same properties? What fails if you imitate the formula?
- **1.09:** A line in \(\mathbb{R}^3\) is given by one equation \(z=2x\). What is wrong?

### C. Checks and counterexamples

- **1.10:** True or false: if \(\|\mathbf{u}+\mathbf{v}\|=\|\mathbf{u}\|+\|\mathbf{v}\|\) with nonzero \(\mathbf{u},\mathbf{v}\), then \(\mathbf{u},\mathbf{v}\) are positive scalar multiples. Justify.
- **1.11:** A student writes the sphere \(x^2+y^2+z^2+2x+2y+2z+5=0\) and sketches it. Identify the error.

### D. Applications

- **1.12:** A force \(\mathbf{F}=(3,1,2)\) moves a particle from \((0,0,0)\) to \((2,1,1)\). Compute the work for constant force along a straight path, using \(\mathbf{F}\cdot\mathbf{d}\) where \(\mathbf{d}\) is the displacement.
- **1.13:** Two edges of a parallelogram are \((2,0,1)\) and \((1,3,-1)\). Find its area.
- **1.14:** A roof plane passes through \((0,0,3),(4,0,2),(0,3,2)\). Find its equation and the signed distance from \((1,1,0)\) to the plane.

### E. Transfer and review

- **1.15:** Show that \(\|\mathbf{u}\times\mathbf{v}\|^2+(\mathbf{u}\cdot\mathbf{v})^2=\|\mathbf{u}\|^2\|\mathbf{v}\|^2\) for the example in §1.3, and state the identity in words.
- **1.16:** Determine whether the lines \((s,1+s,2)\) and \((1-t,3,1+t)\) intersect; if not, explain why in one line.
- **1.17:** Prove the distance from \(\mathbf{p}\) to the plane through \(\mathbf{a}\) with unit normal \(\mathbf{n}\) is \(|\mathbf{n}\cdot(\mathbf{p}-\mathbf{a})|\).
- **1.18:** Give vectors \(\mathbf{u},\mathbf{v}\) with \(\mathbf{u}\cdot\mathbf{v}>0\) but \(\mathbf{u}\times\mathbf{v}=\mathbf{0}\) in \(\mathbb{R}^3\), and explain geometrically.
- **1.19:** Find the point on the line \((1,0,0)+t(1,1,1)\) closest to \((1,1,1)\) by projection, and the distance.

### F. Optional challenge

- **1.20:** The volume of the parallelepiped spanned by \(\mathbf{u},\mathbf{v},\mathbf{w}\) is \(|\mathbf{u}\cdot(\mathbf{v}\times\mathbf{w})|\). Compute it for \(\mathbf{u}=(1,0,0),\mathbf{v}=(1,1,0),\mathbf{w}=(1,1,1)\), and explain why the triple product vanishes exactly when the three vectors are coplanar.



---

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



---

# 3. Limits and Continuity in Several Variables

**Starting point:** Limits and continuity in one variable from Volume 7 Chapter 2; geometry of \(\mathbb{R}^n\) from Chapter 1.

**Destination:** Decide when \(\lim_{(x,y)\to(a,b)}f(x,y)\) exists, prove it with the \(\varepsilon\)-\(\delta\) definition or refute it by two paths, and use continuity under the standard operations.

## Readiness check

- **3.R1:** Find the distance from \((0,0)\) to \((3,4)\).
- **3.R2:** Recall \(\lim_{x\to0}\sin x/x\) (Volume 7) and state what continuity of \(\sin\) at \(0\) means.
- **3.R3:** Evaluate \(\lim_{(x,y)\to(1,2)}(x+y)\) informally by substitution, and say which one-variable limit idea you used.

## 3.1 The definition, with distance doing the work

For \(f\) defined near \((a,b)\) (in a punctured neighbourhood), \(L\) is the limit if for every \(\varepsilon>0\) there is \(\delta>0\) such that

\[
0<\sqrt{(x-a)^2+(y-b)^2}<\delta\ \Longrightarrow\ |f(x,y)-L|<\varepsilon.
\]

Everything is the one-variable story with Euclidean distance replacing absolute value (*definition, no proof needed*). The punctured condition \(0<\text{distance}\) means the value at the point itself is irrelevant to the limit. Two immediate consequences transfer verbatim from Volume 7: sums, products, and quotients (denominator limit nonzero) of limits are limits; and squeezing works. What does *not* transfer is the path test as a sufficient condition: approaching along every straight line, or even along every parabola, does not prove a limit exists. Paths can only *disprove* (two paths, two candidate values) — a one-way tool whose misuse is the classic trap of this chapter.

### Worked example: a limit proved by bounding

Show \(\lim_{(x,y)\to(0,0)}(x^2+y^2)\sin(1/(x^2+y^2))=0\). Since \(|\sin(\cdot)|\le1\), \(|f|\le x^2+y^2=r^2\). Given \(\varepsilon>0\), take \(\delta=\min(1,\sqrt\varepsilon)\): then \(r<\delta\) gives \(r^2<\varepsilon\) (if \(\varepsilon\ge1\), \(\delta=1\) already gives \(r^2<1\le\varepsilon\)). The squeeze, not the path, proves it. Note \(f\) needs any value at \((0,0)\); continuity there then forces the value \(0\).

:::figure paths-disagree
The function \(f(x,y)=xy/(x^2+y^2)\) has no limit at the origin: along \(y=0\) it is \(0\), along \(y=x\) (for \(x\ne0\)) it is \(x^2/(2x^2)=1/2\). The disk in the diagram is the \(\delta\)-neighbourhood; two paths inside every such disk already disagree, so no single \(L\) works for all points in the disk.
:::

:::figure squeeze-disk
The \(\varepsilon\)-\(\delta\) disk for §3.1's worked example: on the disk \(r<1/10\) we have \(x^2+y^2<0.01=\varepsilon\), and \(|f|\le x^2+y^2\) squeezes \(f\) to \(0\) — the \(\delta=0.1\) of exercise 3.19, drawn to scale. Every point of the disk counts, not only points on drawn paths.
:::

## 3.2 Path tests: powerful for refutation, useless for proof

If \(\lim_{(x,y)\to(a,b)}f\) exists, its value along every path is that value. Contrapositive: two paths with different limits kill the limit. The standard paths are lines \(y=mx\), the axes, and — when every line agrees — curves designed to expose the denominator, such as \(y=x^2\).

### Worked example: every line agrees, the limit still fails

Let \(f(x,y)=x^2y/(x^4+y^2)\) for \((x,y)\ne(0,0)\). Along \(y=mx\): \(f=mx^3/(x^4+m^2x^2)=mx/(x^2+m^2)\to0\) for each fixed \(m\) (including the axes). So every straight line suggests limit \(0\). Along the parabola \(y=x^2\): \(f=x^4/(x^4+x^4)=1/2\) for \(x\ne0\). Hence the two-variable limit does **not** exist. Moral, stated once and used throughout: line tests are a filter, never a proof.

Boundary case: restrict the domain. If the domain omits a path, that path says nothing (it is not part of the approach). Always check chosen paths lie in the domain.

## 3.3 Continuity

\(f\) is **continuous at** \((a,b)\) if it is defined there, the limit exists, and they agree: \(f(x,y)\to f(a,b)\). Polynomials and rational functions are continuous wherever defined (denominators nonzero); \(\exp,\sin,\cos,\log\) of continuous arguments follow by composition (*stated without proof; each follows from the one-variable continuity theorems of Volume 7 Chapter 3 and the limit laws — proof status: sketched by reduction to one variable*). A function is continuous on a set if continuous at every point of it (relative to the set).

### Worked example: a removable-looking hole that is essential

\(f(x,y)=(x^2-y^2)/(x^2+y^2)\) is continuous at every \((x,y)\ne(0,0)\) (rational, denominator nonzero). Assigning any value at \((0,0)\) cannot make it continuous there: the paths of §3.1 generalised (\(y=mx\) gives \((1-m^2)/(1+m^2)\), varying with \(m\)) show the limit does not exist. This is an *essential* discontinuity in two variables — no filled value repairs it. Contrast §3.1's example, where filling \(f(0,0)=0\) gives continuity: the difference is existence of the limit, not the size of the hole.

Common mistakes: (i) testing only the two axes; (ii) concluding continuity from "the formula is nice" at a point where the denominator vanishes; (iii) using sequential characterisation (paths \(t\mapsto(x(t),y(t))\) arbitrary) as if it were only straight lines — sequences allow curved approaches, which is exactly why the \(y=x^2\) example matters.

### Guided practice

- **3.G1:** Show \(\lim_{(x,y)\to(2,1)}(x^2y+3)\) by the limit laws, stating continuity used.
- **3.G2:** Find two paths showing \(g(x,y)=(x^2-y)/(xy)\) has no limit at \((0,0)\) (mind domains: pick paths where \(g\) is defined).

## Chapter summary

In several variables the limit is a statement about a full two-dimensional disk: every path, line or curve, must agree. Two disagreeing paths refute a limit; no collection of paths proves one — only \(\varepsilon\)-\(\delta\) bounds or limit laws do. Continuity is limit-equals-value; rational and standard compositions are continuous away from denominator zeros, and some holes are essential because the limit itself fails.

## Independent exercises

### A. Fluency

- **3.01:** Compute \(\lim_{(x,y)\to(0,0)}(x^2+3y^2)\) and justify by limit laws.
- **3.02:** Along which paths does \(h(x,y)=x/y\) (where defined) approach \((0,0)\) with value \(1\)? Give two.
- **3.03:** State the \(\varepsilon\)-\(\delta\) definition of continuity of \(f(x,y)\) at \((a,b)\).
- **3.04:** Give a value at \((0,0)\) making \(k(x,y)=\sin(x^2+y^2)/(x^2+y^2)\) continuous there, with reason.
- **3.05:** Evaluate \(\lim_{(x,y)\to(0,0)}xy\) by squeezing (\(|xy|\le x^2+y^2\)).
- **3.06:** Which is continuous on all of \(\mathbb{R}^2\): \(e^{xy}\), or \(1/(x-y)\)? Why?

### B. Understanding

- **3.07:** Explain why identical limits along all straight lines do not prove a two-variable limit.
- **3.08:** Why is the punctured condition \(0<\text{distance}\) in the definition?
- **3.09:** A student proves a limit by checking the \(x\)-axis, \(y\)-axis, and \(y=x\). List a class of approaches never tested.

### C. Checks and counterexamples

- **3.10:** Claim: "If \(f\) is unbounded near \((0,0)\) then \(\lim f\) cannot be \(0\)." True or false? Exhibit or refute.
- **3.11:** Claim: "Every line through \((0,0)\) gives limit \(0\) for \(x^2y/(x^4+y^2)\), so the limit is \(0\)." The error?

### D. Applications

- **3.12:** Temperature \(T(x,y)=20+x^2-y^2\) (where \(x\) is east, \(y\) north, metres). Is \(T\) continuous at \((0,0)\)? Compute \(T(0,0)\).
- **3.13:** A pressure formula \(p(x,y)=x/(x+y)\) governs a quadrant \(x,y>0\). Discuss \(\lim_{(x,y)\to(0,0)}\) restricted to that quadrant along \(y=x\) and \(y=3x\).
- **3.14:** Resistivity map \(R(x,y)=1/(1+x^2+y^2)\). At which points is it continuous, and what is \(\lim\) at infinity behaviour in words (values approach \(0\) along every ray)?

### E. Transfer and review

- **3.15:** Prove \(\lim_{(x,y)\to(0,0)}(x^2+y^2)^{1/2}\cos(1/(x^2+y^2))=0\) by squeeze.
- **3.16:** Show \(m(x,y)=(x-y)/(x+y)\) (where defined) has no limit at \((0,0)\) using two lines in its domain.
- **3.17:** Let \(f(x,y)=1\) if \(x=y\ne0\), \(0\) otherwise (and \(f(0,0)=0\)). Limits along \(y=x\) and along \(y=0\)? Conclusion?
- **3.18:** Explain why continuity of \(f(x,y)=\ln(x^2+y^2)\) at \((1,0)\) follows, naming the theorems used.
- **3.19:** Give \(\delta\) for \(\varepsilon=0.01\) in the worked example of §3.1.

### F. Optional challenge

- **3.20:** Let \(f(x,y)=x^2y/(x^4+y^2)\) for \((x,y)\ne(0,0)\), \(f(0,0)=0\). Is \(f\) bounded near \((0,0)\)? Use \(x^4+y^2\ge2x^2|y|\) (AM–GM). State whether \(f\) is continuous at \((0,0)\).



---

# 4. Partial Derivatives, Differentiability, and Tangent Planes

**Starting point:** Limits and continuity from Chapter 3; one-variable derivatives from Volume 7.

**Destination:** Compute partial derivatives, distinguish them from differentiability, prove Clairaut's theorem in the smooth case, and write tangent-plane equations.

## Readiness check

- **4.R1:** Find the distance between \((1,2)\) and \((4,6)\).
- **4.R2:** Find the midpoint of \((1,2,0)\) and \((3,0,4)\).
- **4.R3:** Give a direction vector for the line through \((0,1)\) and \((2,5)\).

## 4.1 Partial derivatives

Freeze all but one variable. \(f_x(a,b)=\frac{\partial f}{\partial x}(a,b)\) is the one-variable derivative of \(x\mapsto f(x,b)\) at \(a\); \(f_y\) likewise. Notation: \(f_x,f_y\); second partials \(f_{xx},f_{xy},f_{yx},f_{yy}\), where \(f_{xy}=\partial_y(f_x)\). Existence of both partials at a point does **not** imply continuity there, and continuity does not imply the partials exist — the implications in this subject are delicate, which is why differentiability (§4.3) is the notion that matters.

### Worked example: partials of \(f=x^2y+e^{xy}\)

\(f_x=2xy+ye^{xy}\), \(f_y=x^2+xe^{xy}\). At \((1,2)\): \(f_x=4+2e^2\approx18.78\), \(f_y=1+e^2\approx8.39\). Second partials: \(f_{xx}=2y+y^2e^{xy}\), \(f_{xy}=2x+e^{xy}+xye^{xy}=f_{yx}\). At \((1,2)\): \(f_{xy}=2+e^2+2e^2=2+3e^2\approx24.17\). The equality \(f_{xy}=f_{yx}\) here is not luck — §4.4 explains when it is guaranteed.

## 4.2 The classic counterexample: partials exist, function discontinuous

Define \(f(0,0)=0\) and \(f(x,y)=xy/(x^2+y^2)\) elsewhere. At the origin \(f_x(0,0)=\lim_{h\to0}f(h,0)/h=0\), likewise \(f_y(0,0)=0\); but §3 showed no limit at \((0,0)\) exists (values \(1/2\) along \(y=x\)). So: partials exist \(\not\Rightarrow\) continuous. The partials only interrogate two axes; continuity interrogates the whole disk. This single example refutes the most common false implication in the chapter.

:::figure partials-vs-continuity
For \(f(x,y)=xy/(x^2+y^2)\) the two axis traces are identically \(0\) (open dots at the origin mark the assigned value), while the diagonal trace \(y=x\) is the constant \(1/2\). Partial derivatives at the origin read only the axis traces and report \(0,0\); continuity fails because the diagonal approaches with value \(1/2\ne f(0,0)\).
:::

## 4.3 Differentiability and the tangent plane

\(f\) is **differentiable** at \((a,b)\) if there are numbers \(A,B\) with

\[
f(a+h,b+k)=f(a,b)+Ah+Bk+o\!\left(\sqrt{h^2+k^2}\right)\quad\text{as }(h,k)\to(0,0).
\]

Then \(A=f_x(a,b),B=f_y(a,b)\) (set \(k=0\), resp. \(h=0\)), differentiability implies continuity (*proved*: the error term tends to \(0\)), and the graph has the **tangent plane**

\[
z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b)
\]

touching to first order. The converse needs work: partials existing everywhere nearby **and continuous** at the point imply differentiable (*stated without proof here — proof via the mean value theorem in each variable; see references*). Continuous partials are the working sufficient condition used in every application below; label it every time.

### Worked example: tangent plane to \(z=x^2y\) at \((1,2)\)

\(f=2\); \(f_x=2xy=4\); \(f_y=x^2=1\). Tangent plane: \(z=2+4(x-1)+(y-2)=4x+y-4\). At \((1.1,2)\): plane gives \(4(1.1)+2-4=2.4\); true \(f=1.21\cdot2=2.42\). Error \(0.02\) is second-order in the displacement \(0.1\) (order \(h^2\) along this direction), as differentiability promises. At \((1,2.1)\): plane gives \(2.1\) and \(f(1,2.1)=2.1\) exactly — the function is linear in \(y\), so the plane is exact in that direction.

:::figure tangent-plane
Tangent plane \(z=4x+y-4\) to \(z=x^2y\) at \((1,2,2)\) (the worked example). Along \(y=2\) the surface trace is \(z=2x^2\) (parabola) and the plane trace is the tangent line \(z=4x-2\) at \(x=1\): locally the plane sits above the parabola, with gap \(2(x-1)^2\) — second-order contact made visible.
:::

## 4.4 Equality of mixed partials (Clairaut)

**Theorem (Clairaut).** *If \(f_{xy}\) and \(f_{yx}\) are continuous on an open set, they are equal there.* (*Proof status: stated without proof here; the proof compares two ways of computing a rectangle difference quotient \(\Delta_h\Delta_k f/(hk)\) and passes to limits — the argument assumes continuity of the mixed partials and is standard; see references.*) Without continuity hypotheses mixed partials can differ: the standard counterexample is \(f(x,y)=xy(x^2-y^2)/(x^2+y^2)\) ( \(f(0,0)=0\)), where \(f_{xy}(0,0)=-1\) but \(f_{yx}(0,0)=1\). Smooth (\(C^\infty\) away from the origin, non-smooth at it) functions are safe; the theorem is a licence with hypotheses, not a slogan.

Common mistakes: (i) differentiating \(f_x\) with respect to \(x\) to get \(f_{xy}\) (order matters in notation); (ii) quoting Clairaut where mixed partials are discontinuous; (iii) concluding differentiability from existence of partials alone (§4.2).

### Guided practice

- **4.G1:** For \(f(x,y)=x^3-y^2\), compute all second partials and check Clairaut.
- **4.G2:** Find the tangent plane to \(z=e^{x+y}\) at \((0,0)\).

## Chapter summary

Partials are one-variable derivatives along coordinate directions. They can exist where the function is discontinuous, so differentiability — approximation by a tangent plane with little-\(o\) error — is the real smoothness notion; continuous partials suffice (labelled). Mixed partials commute when continuous (Clairaut, labelled), and can disagree at a nonsmooth point.

## Independent exercises

### A. Fluency

- **4.01:** For \(f=x^2+xy+y^2\), compute \(f_x,f_y\) and their values at \((1,-1)\).
- **4.02:** For \(f=\sin(xy)\), compute \(f_x(1,0)\) and \(f_y(1,0)\).
- **4.03:** Compute \(f_{xx}\) for \(f=e^{x^2y}\) at \((0,1)\).
- **4.04:** Write the tangent plane to \(z=x^2+y^2\) at \((1,1)\).
- **4.05:** Compute \(f_{xy}\) and \(f_{yx}\) for \(f=x^3y^2\) and confirm equality.
- **4.06:** For \(f(x,y)=xy/(x^2+y^2)\), \(f(0,0)=0\), compute \(f_x(0,0)\) from the definition.

### B. Understanding

- **4.07:** Why does differentiability imply continuity, in one sentence?
- **4.08:** Give the precise hypothesis of Clairaut's theorem that the nonsmooth counterexample violates.
- **4.09:** A function has continuous partials on a disk. What may you conclude at each interior point, and what is the proof status?

### C. Checks and counterexamples

- **4.10:** Claim: "If \(f_x,f_y\) exist at \((a,b)\) then \(f\) is continuous at \((a,b)\)." True or false?
- **4.11:** Claim: "If \(f\) is continuous at \((a,b)\) then \(f_x(a,b)\) exists." True or false? Give a one-variable-style reason in two variables, e.g. \(f(x,y)=|x|\).

### D. Applications

- **4.12:** Height \(h(x,y)=10-x^2-2y^2\) metres. Find \(\partial h/\partial x\) at \((1,1)\) in words (rate eastward) and its value.
- **4.13:** Cost \(C(q_1,q_2)=q_1^2+4q_2^2+q_1q_2\). Marginal cost of good 1 at \((q_1,q_2)=(2,1)\): compute \(C_{q_1}\).
- **4.14:** Potential \(V(x,y)=x^2-y^2\) near \((0,0)\). Partial derivatives at \((0,0)\) and tangent plane there.

### E. Transfer and review

- **4.15:** Show \(f(x,y)=x^2y\) is differentiable at \((1,2)\) by exhibiting \(A,B\) and bounding the error \(\bigl|(1+h)^2(2+k)-2-4h-k\bigr|/\sqrt{h^2+k^2}\to0\).
- **4.16:** For \(f=x^2y\), verify directly that \(f(1+h,2)-[2+4h]=2h^2\), and interpret this as \(\tfrac{h^2}{2}f_{xx}(1,2)\), computing \(f_{xx}\).
- **4.17:** For \(f=xy(x^2-y^2)/(x^2+y^2)\) (\(f(0,0)=0\)), state \(f_{xy}(0,0)\) and \(f_{yx}(0,0)\) as given in §4.4 and pinpoint the failed hypothesis.
- **4.18:** Find tangent plane to \(z=\ln(x+y)\) at \((1,1)\) (note \(f_x=f_y=1/2\)).
- **4.19:** If \(f_{xx}=f_{yy}=0\) identically on a disk and \(f_{xy}=2\), what is \(f\) up to linear terms? (Integrate: \(f=2xy+\) linear.)

### F. Optional challenge

- **4.20:** Prove: if \(f\) is differentiable at \((a,b)\) then \(A=f_x(a,b)\) must hold, by setting \(k=0\) in the definition and dividing by \(h\).



---

# 5. Gradient, Directional Derivatives, and the Chain Rule

**Starting point:** Partial derivatives and tangent planes from Chapter 4.

**Destination:** Use the gradient as steepest-ascent direction and normal to level sets, compute directional derivatives in any direction, and apply the multivariable chain rule to composite functions.

## Readiness check

- **5.R1:** For \(f(x,y)=x^2+y^2\), compute \(f_x\) and \(f_y\) at \((1,2)\).
- **5.R2:** Find the point of the circle \(x^2+y^2=25\) with \(x=3,\ y>0\).
- **5.R3:** Differentiate \(z(t)=t^5\) and \(z(t)=e^{t^2}\).

## 5.1 The gradient

The **gradient** is \(\nabla f=(f_x,f_y)\) in two variables, \((f_x,f_y,f_z)\) in three. Its defining property: for a unit vector \(\mathbf{u}\),

\[
D_{\mathbf{u}}f(\mathbf{a})=\nabla f(\mathbf{a})\cdot\mathbf{u}
\]

is the *directional derivative* — the rate of change of \(f\) along the line through \(\mathbf{a}\) in direction \(\mathbf{u}\) (*proved* here for differentiable \(f\): parametrise \(\mathbf{r}(t)=\mathbf{a}+t\mathbf{u}\), then \(d/dt\,f(\mathbf{r}(t))\) at \(t=0\) is \(\nabla f\cdot\mathbf{u}\) by the chain rule of §5.3; the computation is shown, so this is proved modulo that rule). If \(\mathbf{u}\) is not a unit vector, \(D_{\mathbf{u}}f/\|\mathbf{u}\|\) is the rate per unit distance; forgetting the normalisation is the standard scaling error.

Consequences (each a one-line consequence of the dot-product formula):
- \(|\nabla f|\) is the maximum rate of increase per unit distance, attained in direction \(\nabla f\) itself (if \(\nabla f\ne\mathbf{0}\)).
- The level curve/surface through \(\mathbf{a}\) has normal \(\nabla f(\mathbf{a})\) where \(\nabla f\ne\mathbf{0}\): moving tangentially changes \(f\) to first order by \(0\).
- Where \(\nabla f=\mathbf{0}\) every directional derivative is \(0\) (to first order): a candidate extremum — Chapter 6.

### Worked example: steepest ascent on a hill

For \(h(x,y)=10-x^2-2y^2\) at \((1,1)\): \(\nabla h=(-2x,-4y)=(-2,-4)\), \(|\nabla h|=\sqrt{20}=2\sqrt5\approx4.47\). Steepest ascent direction is \((-2,-4)/|\cdot|\); the rate eastward (\(+x\)) is \(-2\), northward \(-4\), and northeast unit \((1/\sqrt2,1/\sqrt2)\) gives \((-2-4)/\sqrt2=-3\sqrt2\approx-4.24\) (descent, since we climb away from the north-east downhill side). Level curve \(h=7\) through \((1,1)\) has tangent direction perpendicular to \((-2,-4)\), e.g. \((2,-1)/\sqrt5\).

:::figure gradient-field
Gradient vectors of \(h(x,y)=10-x^2-2y^2\) at grid points, shortening toward the summit \((0,0)\) and lengthening outward. Each arrow is perpendicular to the level ellipse through its tail and points uphill; in the \(y\)-direction arrows are twice as long per unit distance because \(h_y=-4y\) against \(h_x=-2x\) — the ellipse's eccentricity made visible.
:::

:::figure level-normal
Level curve \(xy=6\) at \((2,3)\): \(\nabla(xy)=(y,x)=(3,2)\) is normal to the curve (arrow), and the tangent direction \((2,-3)/\sqrt{13}\) is perpendicular to it. Moving tangentially changes \(xy\) to first order by \(0\); moving along \(\nabla\) changes it fastest per unit distance (rate \(|\nabla(2,3)|=\sqrt{13}\)).
:::

## 5.2 The chain rule in several variables

Let \(z=f(x,y)\), \(x=x(t),y=y(t)\). Then

\[
\frac{dz}{dt}=f_x\frac{dx}{dt}+f_y\frac{dy}{dt}.
\]

More generally (the form used in optimisation and ODEs): if \(\mathbf{w}=\mathbf{f}(\mathbf{u})\), \(\mathbf{u}=\mathbf{g}(t)\), then \(d\mathbf{w}/dt = D\mathbf{f}\cdot\mathbf{g}'\) — Jacobian times vector. Tree diagrams help bookkeeping but the formula is the content. Hypotheses: the inner functions differentiable, \(f\) differentiable at the relevant points (*proof status: proved here by reduction to §5.1's directional derivative along the curve; the error-term argument is the multivariable analogue of Volume 7 Chapter 6*).

### Worked example: a path through a surface

Let \(f(x,y)=x^2y\), path \(x=t^2,\ y=t\). Then \(z(t)=t^4\cdot t=t^5\), \(dz/dt=5t^4\). Chain rule: \(f_x=2xy=2t^3\), \(dx/dt=2t\); \(f_y=x^2=t^4\), \(dy/dt=1\); sum \(=2t^3\cdot2t+t^4=5t^4\). Agreement verified.

## 5.3 Implicit differentiation and level-set normals

If \(F(x,y)=c\) defines \(y\) implicitly as \(y=g(x)\) near a point where \(F_y\ne0\), differentiating \(F(x,g(x))=c\) gives \(F_x+F_y\,g'(x)=0\), so \(g'=-F_x/F_y\). The hypothesis \(F_y\ne0\) is exactly "the level set is locally a graph over \(x\)": where \(F_y=0\) the tangent is vertical and \(g'\) blows up — not a failure of the curve, only of representing it as \(y(x)\). (*Proof status: the differentiability of the implicit function itself is stated without proof here — inverse/implicit function theorem; see references. Given it, the derivative formula is proved by the chain rule above.*)

Common mistakes: (i) unnormalised direction vectors in \(D_{\mathbf{u}}\); (ii) chain rule with a missing term when both \(x,y\) depend on \(t\); (iii) dividing by \(F_y=0\) in implicit differentiation.

### Guided practice

- **5.G1:** Directional derivative of \(f(x,y)=x^2+xy\) at \((1,1)\) in direction \((1,1)\) (normalise!) and in direction \((3,4)\).
- **5.G2:** If \(z=x^2y\), \(x=\cos t\), \(y=\sin t\), compute \(dz/dt\) at \(t=0\) by the chain rule.

## Chapter summary

The gradient packages all directional rates: \(D_{\mathbf{u}}f=\nabla f\cdot\mathbf{u}\) for unit \(\mathbf{u}\); \(\nabla f\) is steepest ascent and level-set normal where nonzero. The chain rule sums over intermediate variables; implicit differentiation is its corollary under the \(F_y\ne0\) (hypothesis stated) licence. Normalising directions and including every term are the two discipline points.

## Independent exercises

### A. Fluency

- **5.01:** Compute \(\nabla f\) for \(f=x^2y^2\) at \((1,2)\).
- **5.02:** Directional derivative of \(f(x,y)=x-y^2\) at \((0,1)\) toward \((1,0)\).
- **5.03:** State the direction of fastest increase of \(f=e^{-(x^2+y^2)}\) at \((1,0)\) and its rate magnitude.
- **5.04:** Chain rule: \(z=xy\), \(x=t^2\), \(y=e^t\); compute \(dz/dt\).
- **5.05:** Implicit: \(x^2+y^2=25\); find \(dy/dx\) at \((3,4)\) by \(-F_x/F_y\).
- **5.06:** Gradient of \(F(x,y,z)=x^2+y^2+z^2\) at \((1,2,2)\) and its meaning for the sphere \(F=9\).

### B. Understanding

- **5.07:** Why can the level set \(F=c\) fail to be a graph \(y=g(x)\) exactly where \(F_y=0\)?
- **5.08:** Explain why \(D_{\mathbf{u}}f=\nabla f\cdot\mathbf{u}\) requires \(\|\mathbf{u}\|=1\) when \(D\) means rate per unit distance.
- **5.09:** A student differentiates \(z=f(x(t),y(t))\) as only \(f_x\,dx/dt\). What is missing in general?

### C. Checks and counterexamples

- **5.10:** Claim: "If \(\nabla f(a,b)=\mathbf{0}\) then \(f\) has a local extremum at \((a,b)\)." True or false?
- **5.11:** Claim: "Steepest ascent direction is always the gradient direction." True or false, and what hypothesis repairs it?

### D. Applications

- **5.12:** Trail height \(h=100-0.01x^2-0.04y^2\). At \((10,5)\), gradient and steepest-descent direction (unit).
- **5.13:** Temperature \(T(x,y)=30-x^2+y\). Flux-like rate eastward at \((2,1)\) vs northward.
- **5.14:** Circle \(x^2+y^2=25\): tangent slope at \((0,5)\) by implicit differentiation, and at \((5,0)\) explain what happens to \(-F_x/F_y\) and to the representation \(y=g(x)\).

### E. Transfer and review

- **5.15:** For \(f(x,y)=x^2+y^2\), show \(D_{\mathbf{u}}f\) at \((a,b)\) toward the origin is \(-2\sqrt{a^2+b^2}\) (unit direction \(-(a,b)/r\)).
- **5.16:** Two-step chain: \(w=u^2+v\), \(u=st\), \(v=s+t\); compute \(\partial w/\partial s\) at \((s,t)=(1,2)\).
- **5.17:** Level curve \(xy=6\) at \((2,3)\): normal vector and tangent direction.
- **5.18:** Path-independence sanity: \(f(x,y)=e^{xy}\) along \(x=t,y=t\) gives \(dz/dt\) both directly and by chain rule at \(t=1\).
- **5.19:** If \(\nabla f=(3,4)\) at a point, fastest rate per unit distance and direction (unit).

### F. Optional challenge

- **5.20:** Show the directional derivative \(D_{\mathbf{u}}f\) as a function of unit \(\mathbf{u}=(\cos\theta,\sin\theta)\) is \(|\nabla f|\cos(\theta-\phi)\), where \(\phi\) is the gradient's angle; locate maxima/minima in \(\theta\).



---

# 6. Optimisation: Critical Points, the Hessian Test, and Lagrange Multipliers

**Starting point:** Gradient and level sets from Chapter 5; one-variable optimisation from Volume 7 Chapter 11.

**Destination:** Find and classify critical points with the second-derivative (Hessian) test, handle boundary extrema on closed domains, and solve equality-constrained problems with Lagrange multipliers under stated hypotheses.

## Readiness check

- **6.R1:** For \(f(x)=x^2-4x\), find \(f'(x)\), the critical point, and classify it (Volume 7).
- **6.R2:** Solve \(\nabla f=\mathbf0\) for \(f(x,y)=x^2+y^2\) (system \(2x=0,\ 2y=0\)).
- **6.R3:** Find the maximum of \(f=x+y\) on the segment from \((0,0)\) to \((1,1)\) and say where it occurs (endpoint phenomenon).

## 6.1 Critical points and the first-order condition

At an interior local extremum of a differentiable \(f\), \(\nabla f=\mathbf{0}\) (Fermat's theorem in several variables; *proved* by restricting to lines through the point and applying the one-variable theorem — a proof sketch by reduction). Points with \(\nabla f=\mathbf{0}\) are **critical points**. The condition is necessary, not sufficient: saddles also satisfy it. On a closed bounded domain a continuous \(f\) attains max/min (extreme value theorem, Volume 11 treats it fully; *stated without proof here with hypothesis "closed and bounded"*), and the extremum is at a critical point **or on the boundary** — forgetting the boundary is the most common optimisation error in practice.

### Worked example: critical points of a cubic surface

Let \(f(x,y)=x^3+y^3-3xy\). \(f_x=3x^2-3y=0\Rightarrow y=x^2\); \(f_y=3y^2-3x=0\Rightarrow x=y^2\). Substituting: \(x=x^4\), so \(x=0\) or \(x^3=1\), \(x=1\) (real). Critical points \((0,0)\) and \((1,1)\), with \(f=-2\) at \((1,1)\). Classification needs §6.2.

## 6.2 The Hessian test

Let \(D=f_{xx}f_{yy}-f_{xy}^2\) at a critical point (assuming second partials continuous nearby so Clairaut applies).

- \(D>0,\ f_{xx}>0\): strict local minimum. \(D>0,\ f_{xx}<0\): strict local maximum.
- \(D<0\): saddle point (neither extremum).
- \(D=0\): inconclusive — higher-order terms decide; no test conclusion may be drawn.

(*Proof status: stated without proof here — proof via Taylor expansion to second order with \(C^2\) remainder (Volume 7 Taylor, several variables); see references. The \(D=0\) warnings are part of the theorem.*)

### Worked example: classifying the two points above

\(f_{xx}=6x,\ f_{yy}=6y,\ f_{xy}=-3\). At \((0,0)\): \(D=0-9=-9<0\): saddle. Indeed \(f(t,0)=t^3\) changes sign. At \((1,1)\): \(D=36-9=27>0,\ f_{xx}=6>0\): strict local minimum, value \(-2\). Note \(f\) is unbounded below globally (e.g. \(x\to-\infty,y=0\)), so this is local only; global statements need the boundary/coercivity discussion of §6.1.

:::figure hessian-classification
Three quadratic models \(q(x,y)=\tfrac12(f_{xx}x^2+2f_{xy}xy+f_{yy}y^2)\) near a critical point. Left: \(D>0,f_{xx}>0\) (bowl, minimum). Centre: \(D<0\) (saddle, rises one way, falls the other — here \(x^2-y^2\)). Right: \(D>0,f_{xx}<0\) (dome, maximum). The case \(D=0\) is deliberately not pictured as a bowl: e.g. \(y^2\) (a trough, neither strict min in the plane sense of an isolated point nor saddle) shows why the test is silent there.
:::

Boundary exhibit for \(D=0\): \(f=x^4+y^4\) at \((0,0)\) is a strict minimum with \(D=0\); \(f=x^4-y^4\) is neither extremum with \(D=0\); \(f=x^2\) has a non-strict minimum \(0\) along the entire \(y\)-axis, also with \(D=0\) at \((0,0)\). Three different behaviours, one test outcome: silence required.

:::figure lagrange-tangent
Minimising \(f=x^2+y^2\) subject to \(x+y=1\) (§6.3 worked example): level circles of \(f\) touch the constraint line first at \((1/2,1/2)\), where \(\nabla f=(1,1)\) is parallel to the constraint normal \(\nabla g=(1,1)\) (\(\lambda=1\)). The smallest touching circle has radius \(\sqrt{1/2}\approx0.71\); larger circles cross the line in two points.
:::

## 6.3 Equality constraints: Lagrange multipliers

Problem: extremise \(f\) subject to \(g(x,y)=c\). At a constrained extremum where \(\nabla g\ne\mathbf{0}\) (the constraint qualification), \(\nabla f=\lambda\nabla g\) for some \(\lambda\) (*proof status: stated without proof here; proof idea — tangent direction \(\mathbf{v}\perp\nabla g\) must satisfy \(\nabla f\cdot\mathbf{v}=0\) for all such \(\mathbf{v}\), where \(\nabla g\ne0\) guarantees a spanning tangent space; the "all \(\mathbf{v}\)" step needs the implicit function theorem, §5.3*). Solve \(\nabla f=\lambda\nabla g,\ g=c\) simultaneously, then compare candidate values, including any points where \(\nabla g=\mathbf{0}\) on the constraint (excluded points must be checked separately — e.g. cusps of the constraint curve).

### Worked example: closest point on a line

Minimise \(f=x^2+y^2\) subject to \(x+y=1\). \(\nabla f=(2x,2y)\), \(\nabla g=(1,1)\). \(2x=\lambda,\ 2y=\lambda\Rightarrow x=y\); with \(x+y=1\): \((1/2,1/2)\), distance \(1/\sqrt2\). Geometrically the radius to the foot of the perpendicular is normal to the line — the picture the algebra encodes.

Common mistakes: (i) reporting Lagrange candidates without checking constraint qualification points; (ii) claiming a constrained local max is global without compactness (the constraint set \(x+y=1\) is unbounded; here \(f\to\infty\) at both ends, which must be argued, not assumed); (iii) sign/scaling slips: \(\lambda\) absorbs scaling of \(g\).

### Guided practice

- **6.G1:** Classify the critical point of \(f=x^2+2y^2\) at \((0,0)\) by the Hessian test (preview of §6.2).
- **6.G2:** Maximise \(f=xy\) subject to \(x+y=10,\ x,y\ge0\) by Lagrange, then state the boundary check.

## Chapter summary

Interior extrema of differentiable functions have \(\nabla f=\mathbf{0}\); the Hessian determinant \(D\) classifies nondegenerate cases and is silent at \(D=0\). Global extrema on closed bounded sets also live on the boundary. Equality-constrained extrema satisfy \(\nabla f=\lambda\nabla g\) where \(\nabla g\ne\mathbf{0}\), with qualification failures checked separately and global claims requiring compactness or growth arguments.

## Independent exercises

### A. Fluency

- **6.01:** Critical points of \(f=x^2+y^2\).
- **6.02:** \(D\) and \(f_{xx}\) for \(f=x^2-y^2\) at \((0,0)\); classification.
- **6.03:** Lagrange: extremise \(x^2+y^2\) subject to \(x+y=1\) (value and point).
- **6.04:** Hessian test data for \(f=-x^2-y^2\) at \((0,0)\).
- **6.05:** Critical points of \(f=xy\) (solve \(\nabla f=\mathbf{0}\)).
- **6.06:** \(D\) for \(f=x^4+y^4\) at \((0,0)\) and the correct conclusion.

### B. Understanding

- **6.07:** Why must boundary points be checked for extrema on a closed disk?
- **6.08:** What does \(D=0\) forbid you to conclude? Give two functions with \(D=0\) at a critical point but different behaviour there.
- **6.09:** What goes wrong with Lagrange's equations at a point where \(\nabla g=\mathbf{0}\) on the constraint?

### C. Checks and counterexamples

- **6.10:** Claim: " \(\nabla f=\mathbf{0}\) implies local extremum." Refute.
- **6.11:** Claim: "Lagrange condition \(\nabla f=\lambda\nabla g\) is also sufficient for a (global) maximum." Refute or qualify.

### D. Applications

- **6.12:** Farmer with \(40\) m fencing, three sides against a wall (rectangle \(x\) by \(y\), wall along the \(4\)th side): maximise area \(xy\) subject to \(2y+x=40\) by Lagrange/reduction, state dimensions.
- **6.13:** Closest point on \(2x+y=4\) to origin (Lagrange).
- **6.14:** On the closed disk \(x^2+y^2\le1\), maximise \(f=x+y\): candidates interior + boundary value.

### E. Transfer and review

- **6.15:** Classify \((0,0)\) for \(f=x^3+y^3-3xy\) (recompute \(D\)).
- **6.16:** Extremise \(f=xy\) on \(x^2+y^2=1\) by Lagrange (all sign combinations).
- **6.17:** Show that for \(f=x^2+y^4\) at \((0,0)\): the point is critical with \(D=0\), yet it is a strict local minimum. Why does this not contradict the Hessian test?
- **6.18:** Minimise \(f=x^2+2y^2\) subject to \(x+y=3\) (Lagrange).
- **6.19:** A critical point has \(D>0,f_{xx}>0\). State the conclusion and name the missing hypothesis in the chapter's labelled theorem.

### F. Optional challenge

- **6.20:** Constraint curve \(g(x,y)=(x^2+y^2-1)^3-x^2y^3=0\) has singular points where \(\nabla g=\mathbf{0}\) on it; explain why a constrained extremum of a generic \(f\) could hide there, escaping Lagrange's equations, and what computational habit catches it.



---

# 7. Double Integrals: Iterated Integration, Regions, and Volumes

**Starting point:** Definite integrals and areas from Volume 7 Chapter 12; optimisation/bounds from Chapter 6.

**Destination:** Set up and evaluate double integrals over rectangles and general regions by choosing the order of integration, interpret them as volumes and masses, and change the order deliberately.

## Readiness check

- **7.R1:** Evaluate \(\int_0^2 x\,dx\) and \(\int_0^1 3\,dy\).
- **7.R2:** Find the area under \(y=x\) from \(0\) to \(2\) (one-variable integral).
- **7.R3:** Sketch-describe the region \(\{(x,y):0\le x\le1,\ 0\le y\le x\}\): bounds in words.

## 7.1 The double integral over a rectangle

For \(f\) continuous on \(R=[a,b]\times[c,d]\),

\[
\iint_R f\,dA=\int_a^b\!\!\int_c^d f(x,y)\,dy\,dx=\int_c^d\!\!\int_a^b f(x,y)\,dx\,dy
\]

(Fubini's theorem for continuous \(f\) on a rectangle; *proof status: stated without proof here — proof by Riemann sums factoring, or by defining the iterated integral and differentiating; see references*). Geometrically \(\iint_R f\) with \(f\ge0\) is the volume under \(z=f(x,y)\) over \(R\). Units: \(f\)-units times area units.

### Worked example: volume over a rectangle

\(\iint_R (x+2y)\,dA\), \(R=[0,1]\times[0,2]\). Inner in \(y\): \(\int_0^2(x+2y)dy=2x+4\) (at \(y=2\): \(2x+4\); at \(0\): \(0\)). Outer: \(\int_0^1(2x+4)dx=1+4=5\). Volume \(\boxed{5}\). Check by reversing order: \(\int_0^2\!\!\int_0^1(x+2y)dx\,dy=\int_0^2(\tfrac12+2y)dy=1+4=5\). Agreement is Fubini, not luck.

## 7.2 General regions and order choice

A **\(y\)-simple** region: \(a\le x\le b,\ g_1(x)\le y\le g_2(x)\). An **\(x\)-simple** region: \(c\le y\le d,\ h_1(y)\le x\le h_2(y)\). The same region may be simple in one order and not the other; splitting is sometimes unavoidable. Set up the iterated integral by: (1) sketch; (2) decide outer variable; (3) inner limits from the sketch; (4) integrate inner first. For continuous \(f\) the value is order-independent only with correct limits — wrong limits are not a Fubini failure.

:::figure double-integral-region
The triangular region \(0\le x\le1,\ 0\le y\le x\) (italics: \(y\)-simple). As an \(y\)-outer (\(x\)-simple) description it is \(0\le y\le1,\ y\le x\le1\), with the same area \(1/2\) either way: \(\int_0^1x\,dx=1/2\) and \(\int_0^1(1-y)dy=1/2\). A circular sector would force a choice between one order with \(\sqrt{\phantom{x}}\) limits and splitting — see §7.2's warning.
:::

### Worked example: changing the order

Region \(T\): \(0\le x\le1,\ 0\le y\le x\), integrand \(1\) (area). \(y\)-simple order: \(\int_0^1\!\int_0^x1\,dy\,dx=\int_0^1x\,dx=1/2\). Exchanged: \(0\le y\le1,\ y\le x\le1\): \(\int_0^1\!\int_y^1 1\,dx\,dy=\int_0^1(1-y)dy=1/2\). For integrand \(x\): \(\int_0^1\!\int_0^x x\,dy\,dx=\int_0^1x^2dx=1/3\); exchanged: \(\int_0^1\!\int_y^1x\,dx\,dy=\int_0^1\tfrac12(1-y^2)dy=\tfrac12(1-\tfrac13)=1/3\).

:::figure iterated-volume
The volume of §7.1's worked example sliced two ways over \(R=[0,1]\times[0,2]\), \(f=x+2y\), drawn as bar charts of the inner integrals (bar heights proportional to the values shown): vertical slices at fixed \(x\) have inner integral \(2x+4\) (integrating in \(y\) first, bars rising with \(x\)), horizontal strips at fixed \(y\) have inner integral \(\tfrac12+2y\) (integrating in \(x\) first, bars rising with \(y\)). Both iterate to \(5\): Fubini drawn as two slicings of one solid.
:::

## 7.3 Averages, mass, and centroids (formulas)

If \(f\) is density (mass per unit area), mass \(M=\iint_R f\,dA\), centroid \(\bar x=\frac1M\iint_R xf\,dA\), \(\bar y=\frac1M\iint_R yf\,dA\). Average value \(\bar f=\frac1{\text{Area}(R)}\iint_R f\). These are definitions; their computation is iterated integration as above. Boundary warning: centroid formulas need \(M\ne0\); sign-changing \(f\) ("mass") loses the physical reading though the integrals still exist for continuous \(f\).

Common mistakes: (i) inner limits depending on the outer variable in the wrong slot (e.g. \(\int_0^1\!\int_0^2\) constants for a triangle — that integrates over a rectangle); (ii) forgetting that the outer integral's variable appears in inner limits; (iii) volume claims for sign-changing \(f\) (signed volume instead).

### Guided practice

- **7.G1:** Evaluate \(\iint_R xy\,dA\) over \([0,1]\times[0,1]\) either order.
- **7.G2:** Set up (do not evaluate) \(\iint_T x\,dA\) for the triangle \(0\le y\le1,\ 0\le x\le y\) in \(y\)-outer order.

## Chapter summary

Double integrals over rectangles iterate by Fubini (continuous case, labelled); over general regions the sketch decides limits and order. Exchanging order means re-reading the same region with the other variable outer. Volumes, masses, averages, and centroids are the same integral with weights \(1,x,y\).

## Independent exercises

### A. Fluency

- **7.01:** \(\iint_{[0,1]^2}1\,dA\) and its meaning.
- **7.02:** \(\int_0^1\!\!\int_0^2 (2x+y)\,dy\,dx\).
- **7.03:** Area of triangle \(0\le x\le2,\ 0\le y\le x/2\) as iterated integral.
- **7.04:** \(\iint_R 3\,dA\) for \(R=[1,2]\times[0,2]\).
- **7.05:** Average of \(f=x\) over \([0,2]\times[0,1]\).
- **7.06:** Inner integral \(\int_0^x y\,dy\) as a function of \(x\).

### B. Understanding

- **7.07:** Why does region shape, not integrand, dictate whether limits are constants?
- **7.08:** When is splitting a region unavoidable for iterated integration?
- **7.09:** Explain signed volume for \(f\) taking both signs on \(R\).

### C. Checks and counterexamples

- **7.10:** Claim: "\(\iint_R f\,dA\) with constant limits always equals the iterated integral in either order." What is hidden?
- **7.11:** A student integrates \(1\) over a triangle using rectangle limits \(0\le x\le1,\ 0\le y\le1\) and reports area \(1\). Correct (true area?) and diagnose.

### D. Applications

- **7.12:** Volume under \(z=4-x^2\) (independent of \(y\)) over \([0,2]\times[0,3]\): set up and value (factor the \(y\)-integral \(3\)).
- **7.13:** Plate density \(\rho=2\) constant on unit square: mass.
- **7.14:** Centroid \(\bar x\) for density \(1\) on triangle \(0\le y\le x\le1\) (use symmetry/knowledge or compute \(\iint x\) over it: \(\int_0^1\!\int_0^x x\,dy\,dx=1/3\), area \(1/2\)).

### E. Transfer and review

- **7.15:** Exchange order: \(\int_0^1\!\int_{x}^1 f\,dy\,dx\) region description in \(x\)-simple form.
- **7.16:** \(\iint_R e^{x+y}\) over \([0,1]\times[0,1]\) (separable: \((e-1)^2\)).
- **7.17:** Compute \(\iint_T y\,dA\) for the triangle \(T\) of §7.2 (\(0\le x\le1,\ 0\le y\le x\)) in both orders and compare with \(\iint_T x\,dA=1/3\) from §7.2.
- **7.18:** Average of \(f=xy\) over unit square.
- **7.19:** Volume under \(z=x+y\) over triangle \(x\ge0,y\ge0,x+y\le1\) as iterated integral value.

### F. Optional challenge

- **7.20:** Region between \(y=x^2\) and \(y=x\) (\(0\le x\le1\)): compute the area by an iterated integral, and give the exchanged (\(x\)-simple) description, checking limit order.



---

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



---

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



---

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



---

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



---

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



---

# 13. First-Order ODEs: Separable, Linear, and Qualitative Analysis

**Starting point:** Derivatives and integrals from Volume 7; direction fields previewed here.

**Destination:** Solve separable and linear first-order equations with integrating factors, read direction fields and equilibria qualitatively, and state existence–uniqueness hypotheses with the standard non-uniqueness exhibit.

## Readiness check

- **13.R1:** Integrate \(\int dx/x\) and \(\int e^x dx\).
- **13.R2:** Solve \(y'=2y\) by inspection (exponential family).
- **13.R3:** Differentiate \(e^{-2t}\) and \(1/(1+t)\).

## 13.1 What an ODE asks

A first-order ODE \(y'=F(t,y)\) asks for functions whose slope at each \(t\) equals the prescribed value. An **initial value problem (IVP)** adds \(y(t_0)=y_0\). Direction fields plot slope segments \(F(t,y)\) on a grid; solutions are curves following the field. Qualitative reading — equilibria (\(F=0\)), sign of \(F\) above/below them, stability — often answers modelling questions without any formula.

**Existence–uniqueness (labelled).** *If \(F\) and \(F_y\) are continuous near \((t_0,y_0)\), the IVP has a unique local solution* (*stated without proof here — Picard iteration; see references; Volume 11/14 develop the analysis*). The continuity hypotheses matter: \(y'=3y^{2/3}\), \(y(0)=0\) has solutions \(y=0\) and \(y=t^3\) (and glued hybrids): non-uniqueness exactly where \(F_y\) blows up. Always ask which branch an initial condition/construction selects.

### Worked example: equilibria and stability for \(y'=y(1-y)\)

Equilibria \(y=0,1\). Sign chart: for \(0<y<1\), \(F=y(1-y)>0\) (solutions rise toward \(1\)); for \(y>1\), \(F<0\) (fall toward \(1\)); for \(y<0\), \(F=y(1-y)<0\) — e.g. \(y=-1\) gives \(F=-2\) — so solutions below \(0\) fall further down, away from \(0\). Hence \(0\) is unstable (above it solutions move up away, below it down away), while \(1\) attracts from both sides. Sign chart decides; the explicit solution \(y=1/(1+Ce^{-t})\) (separable, §13.2) confirms for \(y_0>0\).

:::figure decay-equilibrium
Direction field of \(y'=-2y+4\) (the §13.2 worked equation): slope segments are horizontal on the equilibrium line \(y=2\); above it slopes are negative (solutions fall toward \(2\)), below it positive (solutions rise toward \(2\)). The drawn solutions \(y(0)=10\) (\(y=2+8e^{-2t}\)) and \(y(0)=0\) converge to \(2\) from opposite sides.
:::

## 13.2 Separable equations

\(y'=g(t)h(y)\): divide by \(h(y)\) (losing equilibria where \(h=0\) — record them separately!), integrate both sides. Lost solutions are the classic boundary case: dividing by \(y\) in \(y'=y\) loses \(y\equiv0\), which must be listed by hand.

### Worked example: exponential decay with production

\(y'=-2y+4\), \(y(0)=10\). Separable/linear: equilibrium \(y=2\); set \(u=y-2\), \(u'=-2u\), \(u=8e^{-2t}\); \(y=2+8e^{-2t}\). Long-term: \(2\) (production balances decay). Check \(y(0)=10\), \(y'=-16e^{-2t}\cdot... = -2(y-2)\) correct.

## 13.3 Linear equations and integrating factors

\(y'+p(t)y=q(t)\). Multiply by \(\mu(t)=e^{\int p\,dt}\): \((\mu y)'=\mu q\) (*derived here* by the product rule; any antiderivative works since \(\mu\) up to constant factor). Integrate: \(y=\mu^{-1}\bigl(\int\mu q\,dt+C\bigr)\). Domain warning: \(p,q\) continuous on an interval \(I\); choose \(I\) containing \(t_0\) where they are continuous — across a discontinuity of \(p\) (e.g. \(p=1/t\) at \(0\)) solutions on each side need not glue.

### Worked example: a forced linear equation

\(y'+y=e^t\), \(y(0)=0\). \(\mu=e^t\); \((ye^t)'=e^{2t}\); \(ye^t=e^{2t}/2+C\); \(y(0)=0\Rightarrow C=-1/2\); \(y=\tfrac12(e^t-e^{-t})=\sinh t\). Check: \(y'=\cosh t\) and \(y'+y=\cosh t+\sinh t=e^t\). Correct.

:::figure direction-field-logistic
Direction field of \(y'=y(1-y)\) with solution curves from \(y_0=-0.5,0.5,2\). Slopes vanish on \(y=0\) and \(y=1\) (equilibrium lines, drawn solid). Solutions below \(0\) fall; between \(0\) and \(1\) rise to \(1\); above \(1\) fall to \(1\): the sign chart of the worked example, drawn.
:::

Common mistakes: (i) dividing away equilibrium solutions; (ii) integrating factor with \(\int p\) missing a branch (e.g. \(p=1/t\) gives \(\mu=|t|\) — use \(\mu=t\) on \(t>0\), \(|t|\) sign care on \(t<0\)); (iii) asserting uniqueness where \(F_y\) fails.

### Guided practice

- **13.G1:** Solve \(y'=y^2\), \(y(0)=1\) (separable; state interval).
- **13.G2:** Solve \(y'-2y=3t\) by integrating factor (particular \(at+b\) guess acceptable, then verify).

## Chapter summary

First-order ODEs are slope prescriptions. Separable equations divide (recording lost equilibria); linear equations \(y'+py=q\) are solved by \(\mu=e^{\int p}\) (derived). Direction fields and sign charts give stability information formulas may hide. Existence–uniqueness needs continuity of \(F\) and \(F_y\) (labelled counterexample \(y'=3y^{2/3}\)).

## Independent exercises

### A. Fluency

- **13.01:** Equilibria of \(y'=y^2-y\).
- **13.02:** Solve \(y'=2ty\), \(y(0)=3\).
- **13.03:** Give the integrating factor \(\mu(t)\) (\(t>0\)) for \(y'+(2/t)y=q(t)\).
- **13.04:** Solve \(y'=-y\), \(y(0)=5\).
- **13.05:** Lost solution when dividing in \(y'=3y\).
- **13.06:** Direction sign: \(y'=t-y\) at \((0,5)\) (slope value).

### B. Understanding

- **13.07:** Why must equilibria with \(h(y)=0\) be recorded separately in separable solution?
- **13.08:** What does \(F_y\) continuity buy in uniqueness, in the \(3y^{2/3}\) example?
- **13.09:** Why do direction fields show non-intersecting solution curves under uniqueness hypotheses?

### C. Checks and counterexamples

- **13.10:** Claim: " \(y'=3y^{2/3}\), \(y(0)=0\) has only \(y=t^3\)." Refute.
- **13.11:** Claim: "The IVP \(y'=1/(1+t^2)\), \(y(0)=0\) has no solution because slopes vary." Verdict?

### D. Applications

- **13.12:** Drug decay with infusion: \(y'=-0.5y+10\), \(y(0)=0\): equilibrium and \(y(t)\) formula.
- **13.13:** Cooling: \(T'=-0.1(T-20)\), \(T(0)=80\): \(T(t)\).
- **13.14:** Population logistic \(P'=2P(1-P/100)\): equilibria and stability by sign chart.

### E. Transfer and review

- **13.15:** Solve \(y'+2y=4\), \(y(0)=0\) (answer \(2-2e^{-2t}\)).
- **13.16:** Solve the separable equation \(y'=-y/(1+t)\) with \(y(0)=2\) (domain \(t>-1\)).
- **13.17:** Solve \(y'+y=\sin t\) with \(y(0)=0\) via the integrating factor (evaluate \(\int e^t\sin t\,dt\) by parts).
- **13.18:** Show \(y=t^3\) and \(y=0\) both satisfy \(y'=3y^{2/3}\) (\(y^{2/3}=(y^{1/3})^2\) real cube root).
- **13.19:** Break-even analysis: \(y'=y(1-y)\) sign chart on \((-\infty,0),(0,1),(1,\infty)\).

### F. Optional challenge

- **13.20:** Glue solutions of \(y'=3y^{2/3}\), \(y(0)=0\): \(y=0\) for \(t\le c\), \(y=(t-c)^3\) for \(t\ge c\) (any \(c\ge0\)) — verify \(C^1\) at \(c\) (derivative \(0\) both sides) and state why uniqueness fails.



---

# 14. Second-Order Linear ODEs with Constant Coefficients

**Starting point:** First-order linear equations from Chapter 13; quadratics and exponentials/trigonometric functions from Volume 7.

**Destination:** Solve \(y''+ay'+by=f(t)\) by the characteristic equation in all three root cases, handle resonance, and apply initial conditions correctly.

## Readiness check

- **14.R1:** Solve \(m^2+3m+2=0\) (factor).
- **14.R2:** Differentiate \(e^{2t}\sin t\) twice (product rule).
- **14.R3:** Recall \(\frac{d^2}{dt^2}e^{mt}=m^2e^{mt}\) for constant \(m\).

## 14.1 Homogeneous equations: the characteristic equation

For \(y''+ay'+by=0\) (homogeneous), try \(y=e^{mt}\): \(m^2+am+b=0\) (**characteristic equation**). Cases:

- **Distinct real roots** \(m_1\ne m_2\): \(y=C_1e^{m_1t}+C_2e^{m_2t}\).
- **Repeated root** \(m\): \(y=(C_1+C_2t)e^{mt}\) (the \(te^{mt}\) term is essential; *derived* by differentiating in \(m\) / reduction of order — sketched in most texts; here: verify directly that \(te^{mt}\) solves when \(m\) is a double root: substitution gives \((2m+a)te^{mt}\), and the coefficient vanishes because a double root satisfies \(2m+a=0\), shown in the worked example).
- **Complex conjugate roots** \(\alpha\pm i\beta\) (\(\beta>0\)): \(y=e^{\alpha t}(C_1\cos\beta t+C_2\sin\beta t)\).

The general solution is a 2-dimensional space (*stated*: solution space dimension = order for linear equations with continuous coefficients — Wronskian theory; see references). Two independent solutions + constants fixed by \(y(0),y'(0)\).


### Worked example: repeated root

\(y''-4y'+4y=0\): \(m^2-4m+4=(m-2)^2\): \(y=(C_1+C_2t)e^{2t}\). Verify \(te^{2t}\): \(y'=e^{2t}+2te^{2t}\), \(y''=4e^{2t}+4te^{2t}\); \(y''-4y'+4y=(4+4t)e^{2t}-4(1+2t)e^{2t}+4te^{2t}=0\). The \(2m+a=2\cdot2-4=0\) cancellation is the double-root condition at work.

### Worked example: damped oscillation

\(y''+2y'+5y=0\): \(m=-1\pm2i\): \(y=e^{-t}(C_1\cos2t+C_2\sin2t)\). With \(y(0)=1,\ y'(0)=0\): \(C_1=1\); \(y'(0)=-C_1+2C_2=0\Rightarrow C_2=1/2\). Solution \(y=e^{-t}(\cos2t+\tfrac12\sin2t)\), decaying oscillation, period \(\pi\).

:::figure second-order-cases
Solution curves for the three characteristic cases with \(y(0)=1,y'(0)=0\): distinct real roots \((-1,-2)\): \(y=2e^{-t}-e^{-2t}\), monotone decay with zero initial slope (no oscillation); repeated root \(-1\): \(y=(1+t)e^{-t}\), also monotone decay from a flat start, but slower; complex \(-1\pm2i\): decaying oscillation crossing zero. Same initial data, qualitatively different futures — the root type is the classification.
:::

:::figure resonance-growth
Resonant response of \(y''+y=\sin t\) with zero initial data: \(y=\sin t-\tfrac t2\cos t\) (so \(C_1=0,\ C_2=1\)). The envelope grows like \(t/2\) (dashed): bounded forcing, unbounded response — resonance with numbers, over \(0\le t\le4\pi\).
:::

## 14.2 Particular solutions and resonance

For \(y''+ay'+by=f(t)\) with \(f\) built from polynomials, exponentials, sines/cosines: undetermined coefficients — guess the form of \(f\) (with \(t\)-multiplication by the multiplicity if \(f\)'s exponential rate is a characteristic root: **resonance**). Resonance produces secular growth (\(t\)-multiplied responses) even for bounded forcing. General solution \(=\) homogeneous \(+\) particular (*linearity, direct verification*).

### Worked example: resonance

\(y''+y=\sin t\). Characteristic \(m=\pm i\); forcing \(e^{it}\) resonates. Particular \(y_p=-\tfrac t2\cos t\) (try \(At\cos t+Bt\sin t\), solve: \(A=-1/2,B=0\)). General: \(y=C_1\cos t+C_2\sin t-\tfrac t2\cos t\). Amplitude grows linearly in \(t\) despite bounded forcing — the physical resonance warning, with numbers.

## 14.3 Initial values and verification

Always verify by substitution at the end (both ODE and initial conditions). Intervals: constant-coefficient linear equations with continuous forcing have global solutions (*stated; linear theory*) unless forcing itself blows up. Nonlinear \(y''=F(t,y,y')\) is beyond this chapter.

Common mistakes: (i) omitting \(te^{mt}\) for repeated roots; (ii) resonance without the extra \(t\); (iii) omitting the \(y'(0)\) equation when solving for constants; (iv) sign errors in complex-root real forms.

### Guided practice

- **14.G1:** Solve \(y''-3y'+2y=0\), \(y(0)=0,y'(0)=3\) (roots \(1,2\)).
- **14.G2:** Particular solution of \(y''+y=3\) (constant forcing).

## Chapter summary

Constant-coefficient second-order linear ODEs reduce to a quadratic: distinct real, repeated (\(te^{mt}\)), or complex (\(\alpha\pm i\beta\), damped oscillations). Forcing is handled by undetermined coefficients with resonance multiplicity. Two constants from two initial conditions; verify by substitution.

## Independent exercises

### A. Fluency

- **14.01:** Roots for \(m^2-5m+6=0\).
- **14.02:** General solution \(y''-5y'+6y=0\).
- **14.03:** Repeated-root general solution for \(y''+6y'+9y=0\).
- **14.04:** Complex case \(y''+4y'+13y=0\) general solution (roots \(-2\pm3i\)).
- **14.05:** \(y(0)\) for \(y=e^{-t}(C_1\cos2t+C_2\sin2t)\).
- **14.06:** Particular for \(y''+y=0\) forcing zero — homogeneous reminder: is \(y_p=0\) valid? (Yes, trivially.)

### B. Understanding

- **14.07:** Why does a repeated root need \(te^{mt}\) (dimension counting)?
- **14.08:** What is resonance, physically and algebraically?
- **14.09:** Why do two initial conditions determine a second-order solution (under linear theory)?

### C. Checks and counterexamples

- **14.10:** Claim: "Repeated root \(m\): \(y=C_1e^{mt}+C_2e^{mt}\) suffices." Refute by dimension/verification.
- **14.11:** Claim: "For \(y''+y=\sin t\), \(y_p=A\sin t\) works." Test by substitution.

### D. Applications

- **14.12:** Spring \(y''+4y=0\), \(y(0)=1,y'(0)=0\): solution and period.
- **14.13:** RC-circuit analogue \(y''+3y'+2y=0\) with forcing \(y_p\) for constant input \(6\): particular constant.
- **14.14:** Damped oscillator \(y''+0.4y'+y=0\): damping regime (under/critical/over) by roots.

### E. Transfer and review

- **14.15:** Solve \(y''+2y'+y=0\), \(y(0)=2,y'(0)=0\) (repeated \(-1\)).
- **14.16:** \(y''-2y'+10y=0\), \(y(0)=1,y'(0)=0\) (roots \(1\pm3i\): growing oscillation).
- **14.17:** Particular for \(y''+4y=8\cos2t\) (resonance: \(t\sin2t\) term; guess \(At\sin2t\), find \(A\)).
- **14.18:** Verify \(y=(C_1+C_2t)e^{2t}\) solves §14.1 worked equation for arbitrary constants (linearity + check \(te^{2t}\)).
- **14.19:** IVP \(y''+y=0\), \(y(0)=0,y'(0)=2\): solution.

### F. Optional challenge

- **14.20:** Beats: \(y''+y=\cos((1+\varepsilon)t)\) off-resonance amplitude \(\sim1/(2\varepsilon)\) — state qualitatively (without full derivation) how small detuning \(\varepsilon\to0\) recovers linear-in-\(t\) resonant growth on \(t\ll1/\varepsilon\). (Extension: variation of parameters in references.)



---

# 15. Systems of ODEs and Phase Portraits

**Starting point:** Second-order equations (Chapter 14, convertible to systems) and linear algebra from Volume 5.

**Destination:** Convert higher-order equations to first-order systems, solve constant-coefficient linear systems by eigendecomposition, and classify planar equilibria from eigenvalues with the trace–determinant picture.

## Readiness check

- **15.R1:** Eigenvalues of \(\begin{pmatrix}2&0\\0&3\end{pmatrix}\) (diagonal matrix).
- **15.R2:** Write \(y''=F(y,y')\) as a system with \(x_1=y,\ x_2=y'\).
- **15.R3:** Solve \(x'=2x\) (one-variable linear ODE).

## 15.1 From order to system

Any \(y''=F(t,y,y')\) becomes \(\mathbf{x}'=\mathbf{f}(t,\mathbf{x})\) with \(\mathbf{x}=(y,y')\): \(x_1'=x_2,\ x_2'=F(t,x_1,x_2)\). Existence–uniqueness applies componentwise under continuity of \(\mathbf{f}\) and its Jacobian (*stated, as Chapter 13*). The **phase portrait** in the plane (for autonomous 2D systems) draws trajectory arrows; equilibria are points with \(\mathbf{f}=\mathbf0\). Trajectories of an autonomous system with uniqueness cannot cross (they would violate uniqueness at the crossing point).

### Worked example: pendulum linearised? (harmonic oscillator)

\(y''+y=0\) as system: \(x_1'=x_2,\ x_2'=-x_1\). Matrix \(A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\), eigenvalues \(\pm i\): trajectories are circles \(x_1^2+x_2^2=\text{const}\) (check: derivative \(2x_1x_2+2x_2(-x_1)=0\)). At \((1,0)\), \(\mathbf{x}'=(0,-1)\) points down, toward the \((0,-1)\) region: the circles are traversed clockwise. Phase portrait: concentric circles, clockwise, centre at the origin — a centre for the linear system (neutrally stable: nearby circles stay nearby but do not approach).

## 15.2 Linear systems \(\mathbf{x}'=A\mathbf{x}\)

If \(A\) has eigenpairs \((\lambda_j,\mathbf{v}_j)\) (Volume 12 develops the theory; here we use \(2\times2\) real/complex cases), then \(\mathbf{x}(t)=\sum c_j e^{\lambda_j t}\mathbf{v}_j\) solves the system (*verified by differentiation: \(A\mathbf{v}=\lambda\mathbf{v}\)*). Real forms for complex pairs: with \(\lambda=\alpha\pm i\beta\), eigenvectors \(\mathbf{p}\pm i\mathbf{q}\), real solutions \(e^{\alpha t}(\cos\beta t\,\mathbf{p}-\sin\beta t\,\mathbf{q})\) etc. Repeated eigenvalue with one eigenvector: generalised term \(t e^{\lambda t}\mathbf{v}\) appears (analogue of Chapter 14).

Constant-coefficient linear systems with continuous \(A(t)\) have global unique solutions (*stated*).

:::figure phase-portraits
Three planar phase portraits (eigenvalues): (a) saddle: \(\lambda=2,-1\) — axes repelling/attracting, hyperbolas; (b) stable node: \(\lambda=-1,-2\) — trajectories \(y=Cx^2\) into the origin, tangent there to the slow (\(x\)-axis) direction, with the \(y\)-axis as the fast trajectory; (c) unstable spiral: \(\lambda=1\pm i\) — outward spirals. The fourth case, (d) centre \(\lambda=\pm i\) (closed circles), is Figure 15.2 (left) and §15.1. The trace \(\tau=\lambda_1+\lambda_2\) and determinant \(\Delta=\lambda_1\lambda_2\) separate the cases (§15.3).
:::

### Worked example: a saddle system solved

\(\mathbf{x}'=A\mathbf{x}\), \(A=\begin{pmatrix}2&0\\0&-1\end{pmatrix}\): \(x=C_1e^{2t},\ y=C_2e^{-t}\). Initial \((1,1)\): \(\mathbf{x}=(e^{2t},e^{-t})\). Trajectories: \(y=1/x^{1/2}\) hyperbolas in \((x,y)\) ( \(x>0\) branch). Origin: saddle (unstable: \(x\)-direction escapes).

:::figure centre-vs-spiral
Left: a true centre (linear oscillator): closed circular trajectories, radius constant. Right: the nonlinear system of exercise 15.20, whose linearisation is also a centre, drawn by integrating \(\dot r=r^3,\ \dot\theta=1\) from \(r_0=0.45\): trajectories spiral outward and leave the window. Identical linearisations, opposite conclusions — the non-hyperbolic warning of §15.3.
:::

## 15.3 Classification by trace and determinant

For real \(2\times2\) \(A\), \(\tau=\operatorname{tr}A\), \(\Delta=\det A\):

- \(\Delta<0\): saddle (real eigenvalues opposite signs).
- \(\Delta>0,\ \tau^2-4\Delta>0\): node (stable if \(\tau<0\), unstable if \(\tau>0\)).
- \(\Delta>0,\ \tau^2-4\Delta<0\): spiral (stable if \(\tau<0\), unstable if \(\tau>0\); centre if \(\tau=0\) — purely imaginary pair).
- \(\Delta>0,\ \tau^2-4\Delta=0\): degenerate node (repeated eigenvalue; star or improper node depending on eigenvectors — *stated*).

(*Proof status: stated without proof here — derived from the eigenvalue formula \(\lambda=(\tau\pm\sqrt{\tau^2-4\Delta})/2\) and the solution forms of §15.2; the derivation is sketched by the formula, the eigenvector completeness is Volume 12.*) Nonlinear systems: linearisation (Jacobian at equilibrium) predicts behaviour for hyperbolic equilibria (eigenvalues off the imaginary axis) — *Hartman–Grobman, stated without proof*; centres are the non-hyperbolic exception where linearisation can mislead (e.g. \(x'=-y+x(x^2+y^2)\)-type spirals vs centres with identical linear parts — exercise 15.20 touches the warning).

Common mistakes: (i) classifying from \(\tau\) alone; (ii) treating centres as stable (they are neutral for the linear system; nonlinear perturbations decide); (iii) crossing trajectories in sketches (uniqueness forbids).

### Guided practice

- **15.G1:** Classify origin for \(A=\begin{pmatrix}-1&0\\0&-2\end{pmatrix}\) and solve with \(\mathbf{x}(0)=(1,1)\).
- **15.G2:** Convert \(y''+3y'+2y=0\) to a system and write its matrix exponential-type solution form via eigenvalues \(-1,-2\).

## Chapter summary

Second-order equations are planar systems in disguise. Linear systems \(\mathbf{x}'=A\mathbf{x}\) solve by eigen-decomposition (Volume 12); real \(2\times2\) portraits — saddle, node, spiral, centre — are read from \(\tau,\Delta\). Nonlinear classification via linearisation needs hyperbolicity (labelled Hartman–Grobman); centres warn that linear pictures can lie nonlinearly.

## Independent exercises

### A. Fluency

- **15.01:** System for \(y''+y=0\) (matrix).
- **15.02:** Eigenvalues of \(A=\begin{pmatrix}0&2\\-2&0\end{pmatrix}\) (pure imaginary?).
- **15.03:** \(\tau,\Delta\) for \(A=\begin{pmatrix}1&2\\3&4\end{pmatrix}\); \(\Delta\) sign and consequence.
- **15.04:** Solution \(\mathbf{x}'=\operatorname{diag}(-1,-2)\mathbf{x}\), \(\mathbf{x}(0)=(3,4)\).
- **15.05:** Equilibrium of \(\mathbf{x}'=(y-x,\ x-y)\) (solve linear equations).
- **15.06:** Trace/determinant type for \(\tau=-2,\Delta=5\).

### B. Understanding

- **15.07:** Why do phase trajectories not cross (autonomous, uniqueness)?
- **15.08:** Distinguish node vs spiral by \(\tau^2-4\Delta\) sign.
- **15.09:** What is a centre, and why "neutrally stable"?

### C. Checks and counterexamples

- **15.10:** Claim: " \(\tau<0\) implies stable spiral/node (no saddle)." Missing?
- **15.11:** Claim: "If linearisation is a centre, the nonlinear equilibrium is a centre." Counterexample idea?

### D. Applications

- **15.12:** Predator–prey linearised at coexistence: matrix \(\begin{pmatrix}0&1\\-1&0\end{pmatrix}\)-type: portrait type.
- **15.13:** Damped spring system \(x_1'=x_2,\ x_2'=-x_1-0.4x_2\): classification via \(\tau,\Delta\).
- **15.14:** Epidemic linear model \(\mathbf{x}'=A\mathbf{x}\) with \(A\) triangular eigenvalues \(-0.1,-0.3\): long-term behaviour.

### E. Transfer and review

- **15.15:** Solve \(\mathbf{x}'=\begin{pmatrix}2&0\\0&-1\end{pmatrix}\mathbf{x}\), \(\mathbf{x}(0)=(1,2)\).
- **15.16:** \(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\) (repeated \(1\), one eigenvector): general solution form (include \(t\mathbf{v}\) term).
- **15.17:** Spiral \(A=\begin{pmatrix}-1&2\\-2&-1\end{pmatrix}\): eigenvalues, \(\tau,\Delta\), classification.
- **15.18:** Convert \(y''=ty\) to first-order system form (no closed form required).
- **15.19:** Node \(A=\operatorname{diag}(-3,-3)\): portrait (star node) and solution.

### F. Optional challenge

- **15.20:** Nonlinear system \(x'=-y+x(x^2+y^2)\), \(y'=x+y(x^2+y^2)\) at the origin: show the linearisation is a centre, but compute \(\frac{d}{dt}(x^2+y^2)\) to prove solutions spiral outward (unstable), despite the centre linearisation.



---

# 16. Numerical Solution of ODEs and Modelling Synthesis

**Starting point:** ODE theory from Chapters 13–15; floating-point/error ideas from Volume 9 Chapter 1.

**Destination:** Implement Euler and Runge–Kutta steps by hand, estimate their errors by step-halving, state stability limits for stiff/decaying modes, and assemble the whole volume into modelling workflows (growth, oscillators, flows).

## Readiness check

- **16.R1:** One Euler step for \(y'=-y\), \(y_0=1\), \(h=0.1\): \(y_1\).
- **16.R2:** Taylor: \(e^{-0.1}\approx0.9048\) (recall), compare with 16.R1.
- **16.R3:** Arithmetic: \((1-0.1)^2=0.81\).

## 16.1 Euler's method and global error

Euler: \(y_{n+1}=y_n+hF(t_n,y_n)\). Local truncation error \(O(h^2)\) per step (Taylor: \(y(t+h)=y+hy'+\tfrac{h^2}2y''+\cdots\), Euler keeps \(hy'\)); global error \(O(h)\) over a fixed interval (*stated without proof here — error accumulation via Lipschitz constant; Volume 9 treats the numerical-analysis framework. Proof status labelled.*). For \(y'=\lambda y\) with \(\lambda<0\), Euler factor \(1+h\lambda\) must satisfy \(|1+h\lambda|\le1\) for non-growing numerical solutions: **stability limit** \(h\le2/|\lambda|\). Violating it produces growing oscillations that are pure numerical artifacts (worked example).

### Worked example: Euler vs exact decay

\(y'=-y\), \(y_0=1\), \(h=0.5\) to \(t=1\): Euler: \(1\to0.5\to0.25\). Exact: \(e^{-1}\approx0.368\). Error \(0.118\). Halve \(h=0.25\): factor \(0.75\) four times: \(0.75^4=0.316\); error \(0.052\). Ratio \(\approx2.3\) for halving — consistent with first order (error \(\propto h\)). Step-halving is the practical error estimator: difference between \(h\) and \(h/2\) results estimates the finer error (here \(|0.316-0.25|=0.066\), same order as true error \(0.052\) — an estimate, not a certificate).

:::figure euler-stability
Euler iterates for \(y'=-y\) with \(h=0.5\) (factor \(0.5\), monotone decay: \(0.25\) at \(t=1\) vs exact \(e^{-1}\approx0.37\)) and \(h=2.5\) (factor \(-1.5\): iterates \(1,-1.5,2.25\) at their true times \(t=0,2.5,5\), drawn connected, oscillate with growing magnitude — stability limit \(h\le2\) violated). The exact curve \(e^{-t}\) decays monotonically; the \(h=2.5\) sawtooth is entirely numerical error.
:::

:::figure rk4-steps
Exact decay \(e^{-t}\) (solid) with Euler steps \(h=0.5\) (squares: \(1,0.5,0.25\) at \(t=0,0.5,1\)) and RK4 steps \(h=0.5\) (circles: \(1\) and \(0.60677\) at \(t=0.5\), continuing near the exact curve). One RK4 step at \(h=0.5\) errs by \(2.4\times10^{-4}\); one Euler step errs by \(0.107\) (§16.2). Step size alone does not compare methods — order does.
:::

## 16.2 Runge–Kutta (RK4) and higher order

RK4 samples the slope four times per step (weights \(1,2,2,1\) over \(h/6\)) and has local error \(O(h^5)\), global \(O(h^4)\) (*stated without proof; Taylor matching in Volume 9's spirit*). For \(y'=\lambda y\), RK4's stability function is the truncated exponential \(1+z+z^2/2+z^3/6+z^4/24\), \(z=h\lambda\), stable (magnitude \(\le1\)) for \(z\in[-2.78,0]\) on the negative real axis approximately (*stated*). Higher order does not remove stability limits; stiff problems (widely separated decay rates) need implicit methods (named here, treated in references).

### Worked example: one RK4 step

\(y'=-y\), \(y_0=1\), \(h=0.5\): \(k_1=-1\); \(k_2=-(1-0.25)=-0.75\); \(k_3=-(1-0.1875)=-0.8125\); \(k_4=-(1-0.40625)=-0.59375\). \(y_1=1+\tfrac{0.5}6(-1-1.5-1.625-0.59375)=1-0.39323=0.60677\). Exact \(e^{-0.5}=0.60653\). Error \(2.4\times10^{-4}\) in one step — vs Euler's \(|0.5-0.6065|=0.107\). Order matters enormously at fixed \(h\).

## 16.3 Modelling synthesis

The volume's arc in one workflow: (1) state variables and units; (2) write balance/rate laws as ODEs (Chapters 13–15); (3) check equilibria/stability qualitatively; (4) solve analytically where possible, numerically otherwise with step-halving error control (this chapter); (5) validate against data/limits (conservation: e.g. divergence-free flow \(\nabla\cdot\mathbf{u}=0\), Chapter 11, for incompressible models; energy for oscillators). A model whose numerical solution changes qualitatively under step-halving is not yet a result.

### Worked example: SIR-lite (two-species sketch)

Prey–predator \(x'=x(1-y),\ y'=y(x-1)\) type (Lotka–Volterra form, coefficients \(1\) for computation): equilibrium \((1,1)\), linearisation centre (Chapter 15). Numerically: Euler with large \(h\) drifts outward spuriously (energy growth artifact); RK4 with small \(h\) stays on near-closed orbits. Lesson: centres are numerically fragile — step-halving is mandatory before claiming periodicity. (Exact closed orbits need a conserved quantity proof, not numerics.)

Common mistakes: (i) trusting one \(h\) without halving; (ii) stability-limit violations read as physics; (iii) global error claims from local order alone; (iv) modelling without units/equilibria checks (Chapters 13–15 first, numerics second).

### Guided practice

- **16.G1:** Euler \(h=0.25\) two steps for \(y'=-y\), \(y_0=1\); exact \(e^{-0.5}\) comparison.
- **16.G2:** Stability limit for Euler on \(y'=-10y\).

## Chapter summary

Euler (global \(O(h)\), stability \(h|\lambda|\le2\) for decay) and RK4 (global \(O(h^4)\), stability \(z\gtrsim-2.78\)) turn ODEs into arithmetic; step-halving estimates error, stability limits forbid artefacts. Modelling closes the loop: balance laws \(\to\) equilibria/stability \(\to\) analytic or numerical solution \(\to\) validation. Finite computations evidence behaviour; they do not prove it (the volume's refrain since Chapter 1).

## Independent exercises

### A. Fluency

- **16.01:** Euler step \(y'=-2y\), \(y_0=3\), \(h=0.1\): \(y_1\).
- **16.02:** Stability limit \(h\) for Euler on \(y'=-10y\).
- **16.03:** Global order of Euler and RK4 (state).
- **16.04:** Exact \(e^{-1}\) to 3 decimals.
- **16.05:** RK4 factor for \(y'=\lambda y\), \(h=1,\lambda=-1\): \(k\)-sum formula value (use §16.2 polynomial at \(z=-1\)).
- **16.06:** Error \(|0.25-0.368|\) for §16.1 Euler \(h=0.5\) at \(t=1\).

### B. Understanding

- **16.07:** Why does local \(O(h^2)\) become global \(O(h)\) for Euler?
- **16.08:** What is a stability limit, and what artifact signals its violation?
- **16.09:** Why step-halve instead of trusting a single run?

### C. Checks and counterexamples

- **16.10:** Claim: "RK4 has no stability limit because it is fourth order." Refute.
- **16.11:** Claim: "Euler with \(h=2.5\) on \(y'=-y\) shows solutions oscillate." Diagnose.

### D. Applications

- **16.12:** Population \(P'=0.5P\), Euler \(h=0.2\), \(P_0=100\): \(P_1,P_2\) and exact comparison at \(t=0.4\).
- **16.13:** Cooling \(T'=-0.1(T-20)\) Euler \(h=1\), \(T_0=80\): \(T_1\).
- **16.14:** Oscillator system Euler \(h=0.5\) on \(x'=y,y'=-x\) from \((1,0)\): two steps, norm growth artifact? Compute.

### E. Transfer and review

- **16.15:** Euler \(h=0.5\) vs \(h=0.25\) errors at \(t=1\) for \(y'=-y\) (values \(0.25,0.316\); exact \(0.368\)): observed ratio and order inference.
- **16.16:** RK4 one step \(h=0.5\) for \(y'=-y\) gave \(0.60677\): error vs \(e^{-0.5}\).
- **16.17:** Modelling checklist: list five steps from §16.3 in order.
- **16.18:** Divergence-free check: \(\mathbf{u}=(x,-y)\)? \(\nabla\cdot=0\)? Compute and state incompressibility verdict.
- **16.19:** Stiff example name: \(y'=-1000y+\ldots\) why explicit RK struggles (stability \(h\lesssim0.0028\)).

### F. Optional challenge

- **16.20:** Richardson extrapolation for Euler: improved estimate \((2y_{h/2}-y_h)\) (first-order cancellation). Apply to §16.1: \((2\cdot0.316-0.25)=0.383\) vs exact \(0.368\): error \(0.015\). State assumption (smooth error expansion) and limit (stability unchanged).



---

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


---

# Worked Solutions


---

## Chapter 1



**1.R1** Differences \((3,4)\); distance \(\sqrt{9+16}=\boxed{5}\).

**1.R2** Midpoint \(((1+3)/2,(2+0)/2,(0+4)/2)=\boxed{(2,1,2)}\).

**1.R3** Direction \((2,4)\), e.g. \(\boxed{(1,2)}\) (any nonzero multiple).

**1.G1** Dot \(=1\); norms \(\sqrt2,\sqrt2\); \(\cos\theta=1/2\), so \(\boxed{\theta=60^\circ}\).

**1.G2** \(\boxed{(2,0,1)+t(0,3,1)}\), direction \((0,3,1)\) (or unit multiple).

**1.01** Norm \(\sqrt{4+9+36}=\boxed{7}\); unit vector \(\boxed{(2/7,-3/7,6/7)}\).

**1.02** Dot \(=3-2-2=\boxed{-1}<0\): obtuse angle.

**1.03** \(\boxed{(6,-3,1)}\); dot with \((1,2,0)\): \(6-6=0\); with \((0,1,3)\): \(-3+3=0\).

**1.04** Centre \(\boxed{(1,-2,3)}\); \(r^2=1+4+9+11=25\), \(\boxed{r=5}\).

**1.05** Edges \((1,0,1),(0,1,1)\); cross \(=(0\cdot1-1\cdot1,\;1\cdot0-1\cdot1,\;1\cdot1-0\cdot0)=\boxed{(-1,-1,1)}\) (sign free).

**1.06** \(|1+1+1-1|/\sqrt3=\boxed{2/\sqrt3\approx1.15}\).

**1.07** The algebra gives \(0\) for any \(\mathbf{v}\) when \(\mathbf{u}=\mathbf{0}\), but the zero vector has no direction and no angle; "perpendicular" presumes two nonzero directions.

**1.08** The 3-component formula uses the cyclic structure of \(\mathbb{R}^3\); imitating it in \(\mathbb{R}^4\) produces a 4-vector that cannot be orthogonal to two independent vectors in the required bilinear antisymmetric way with \(\|\mathbf{u}\times\mathbf{v}\|=\|\mathbf{u}\|\|\mathbf{v}\|\sin\theta\) for all pairs (a dimension-counting obstruction; stated without proof here, existence only in dimensions \(3\) and \(7\) is a deep theorem — see references).

**1.09** One linear equation in three variables defines a plane (2-dimensional), not a line; a line needs a parametrisation or two independent equations.

**1.10** True. Equality in \(\|\mathbf{u}+\mathbf{v}\|^2=\|\mathbf{u}\|^2+2\mathbf{u}\cdot\mathbf{v}+\|\mathbf{v}\|^2\) against \((\|\mathbf{u}\|+\|\mathbf{v}\|)^2\) forces \(\mathbf{u}\cdot\mathbf{v}=\|\mathbf{u}\|\|\mathbf{v}\|\), equality in Cauchy–Schwarz with positive sign, which holds exactly for positive multiples (Volume 5, proved there).

**1.11** Centre \((-1,-1,-1)\) would need \(r^2=3-5=-2<0\): the equation is empty. Completing squares exposes this; there is nothing to sketch.

**1.12** Work \(=\mathbf{F}\cdot\mathbf{d}=(3,1,2)\cdot(2,1,1)=6+1+2=\boxed{9}\) (units of force\(\times\)distance, for constant \(\mathbf{F}\) along the straight segment).

**1.13** Cross product \(=(0\cdot(-1)-1\cdot3,\;1\cdot1-2\cdot(-1),\;2\cdot3-0\cdot1)=(-3,3,6)\); area \(=\sqrt{9+9+36}=\boxed{\sqrt{54}=3\sqrt6\approx7.35}\).

**1.14** Edges \((4,0,-1),(0,3,-1)\); normal \(=(0\cdot(-1)-(-1)\cdot3,\;(-1)\cdot0-4\cdot(-1),\;4\cdot3-0)=(3,4,12)\). Plane: \(3x+4y+12(z-3)=0\), i.e. \(3x+4y+12z=36\). Signed distance from \((1,1,0)\): \((3+4+0-36)/13=\boxed{-29/13}\); distance \(29/13\approx2.23\).

**1.15** For \(\mathbf{u}=(1,2,0),\mathbf{v}=(0,1,3)\): dot \(=2\), square \(4\); \(\|\mathbf{u}\times\mathbf{v}\|^2=46\); sum \(50\). And \(\|\mathbf{u}\|^2\|\mathbf{v}\|^2=5\cdot10=50\). In words: \(\cos^2\theta+\sin^2\theta=1\) scaled by \(\|\mathbf{u}\|^2\|\mathbf{v}\|^2\).

**1.16** Components: \(s=1-t\), \(1+s=3\), \(2=1+t\). Second gives \(s=2\); third \(t=1\); first would need \(2=0\). No intersection (skew or parallel check: directions \((1,1,0)\) and \((-1,0,1)\) not parallel, so skew).

**1.17** The displacement \(\mathbf{p}-\mathbf{a}\) decomposes into a component along \(\mathbf{n}\) of length \(|\mathbf{n}\cdot(\mathbf{p}-\mathbf{a})|\) (unit \(\mathbf{n}\)) plus a component in the plane; the former is the perpendicular distance by definition of projection.

**1.18** E.g. \(\mathbf{u}=(1,0,0),\mathbf{v}=(2,0,0)\): dot \(=2>0\), cross \(=\mathbf{0}\). Same direction, so the parallelogram degenerates to a segment with zero area.

**1.19** Vector from \((1,0,0)\) to target: \((0,1,1)\). Project onto direction \((1,1,1)\): \(t=(0+1+1)/3=2/3\). Closest point \(\boxed{(5/3,2/3,2/3)}\); distance \(\|(-2/3,1/3,1/3)\|=\sqrt{6}/3\approx0.82\).

**1.20** \(\mathbf{v}\times\mathbf{w}=(1\cdot1-0\cdot1,\;0\cdot1-1\cdot1,\;1\cdot1-1\cdot1)=(1,-1,0)\). Triple product \(=1\). \(\boxed{1}\). The triple product is (base area vector) dotted with \(\mathbf{w}\): the height component of \(\mathbf{w}\) off the \(\mathbf{u},\mathbf{v}\) plane; it vanishes exactly when \(\mathbf{w}\) lies in that plane.


---

## Chapter 2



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


---

## Chapter 3



**3.R1** \(\sqrt{3^2+4^2}=\boxed{5}\).

**3.R2** \(\lim_{x\to0}\sin x/x=\boxed{1}\); continuity at \(0\) means \(\sin x\to\sin0=0\) as \(x\to0\) (limit equals value), which is used as \(\sin u/u\to1\) for \(u\to0\).

**3.R3** \(\boxed{3}\): the sum limit law — each coordinate tends to its limit, so \(x+y\) tends to \(1+2\). (This pattern becomes the two-variable limit laws in §3.1, valid when proven per-coordinate.)

**3.G1** Polynomial, continuous everywhere; limit \(=\boxed{2^2\cdot1+3=7}\) by limit laws (product, sum rules).

**3.G2** Along \(y=x^2\) (\(x\ne0\)): \(g=(x^2-x^2)/(x\cdot x^2)=0\). Along \(y=2x\) (\(x\ne0\), \(y\ne0\) where needed): \(g=(x^2-2x)/(2x^2)\to\infty\) in magnitude (unbounded as \(x\to0\)). Different behaviour ( \(0\) vs unbounded), so no (finite) limit. (Both paths lie in the domain for small \(x\ne0\).)

**3.01** \(\boxed{0}\) by sum/product limit laws (polynomial).

**3.02** Any path with \(x/y\to1\) while \(x,y\to0\), e.g. \(y=x\) gives \(1\); \(y=x-x^2\) gives \(x/(x-x^2)\to1\).

**3.03** For every \(\varepsilon>0\) there is \(\delta>0\) with \(\sqrt{(x-a)^2+(y-b)^2}<\delta\Rightarrow|f(x,y)-f(a,b)|<\varepsilon\) (with \(f\) defined on that disk, relative to its domain).

**3.04** \(\boxed{k(0,0)=1}\): \(\sin u/u\to1\) as \(u=x^2+y^2\to0\) (Volume 7), composition of continuous maps.

**3.05** \(|xy|\le x^2+y^2\to0\); squeeze gives \(\boxed{0}\).

**3.06** \(e^{xy}\) (composition of continuous). \(1/(x-y)\) fails/undefined on the line \(x=y\); continuous only on its domain \(\{(x,y):x\ne y\}\).

**3.07** Lines are a measure-zero subset of approaches; curved paths (e.g. \(y=x^2\) in §3.2) can carry different values while every straight line agrees.

**3.08** So the limit depends only on nearby values, not the assigned value at the point; continuity then separately imposes equality with that value.

**3.09** Curved approaches such as parabolas \(y=x^2\), cubics, or spiral/variable approaches not equal to any of the three tested lines.

**3.10** True. If \(\lim f=L\) finite, take \(\varepsilon=1\): some punctured \(\delta\)-disk has \(|f-L|<1\), so \(|f|<|L|+1\) there. "Unbounded in every neighbourhood" therefore contradicts any finite limit. (The converse is false: boundedness near a point does not imply a limit exists, e.g. \(\sin(1/(x^2+y^2))\).)

**3.11** The \(\varepsilon\)-\(\delta\) disk contains the parabola \(y=x^2\) where \(f=1/2\); lines agree at \(0\) but the full limit fails (§3.2). Lines are necessary, not sufficient.

**3.12** Polynomial, continuous; \(T(0,0)=\boxed{20}\).

**3.13** Along \(y=x\): \(p=1/2\). Along \(y=3x\): \(p=1/4\). Different limits along paths in the quadrant, so no limit at \((0,0)\) even restricted to \(x,y>0\).

**3.14** Continuous wherever defined, i.e. everywhere \(\mathbb{R}^2\) (denominator \(\ge1\)). As \(\|(x,y)\|\to\infty\), \(R\to0\) along every ray (and in fact uniformly in direction, since it depends only on radius).

**3.15** \(|f|\le\sqrt{x^2+y^2}\to0\); squeeze: \(\boxed{0}\).

**3.16** Along \(y=0\) (\(x\ne0\)): \(m=1\). Along \(x=0\): \(m=-1\). Both in domain, limits differ: no limit.

**3.17** Along \(y=x\): \(1\). Along \(y=0\): \(0\). Hence no limit at \((0,0)\), despite \(f(0,0)=0\).

**3.18** \((x,y)\mapsto x^2+y^2\) is polynomial hence continuous, value \(1\) at \((1,0)\); \(\ln\) is continuous at \(1\) (Volume 7); composition of continuous maps is continuous (limit law for composition, sketched in §3.3).

**3.19** Need \(r^2<0.01\), i.e. \(r<0.1\): \(\boxed{\delta=0.1}\) works.

**3.20** Bounded: if \(x=0\) or \(y=0\) then \(f=0\); otherwise \(|f|=x^2|y|/(x^4+y^2)\le x^2|y|/(2x^2|y|)=1/2\) by AM–GM \(x^4+y^2\ge2x^2|y|\). Along \(y=x^2\), \(f=1/2\) identically (\(x\ne0\)), so values \(1/2\) occur arbitrarily close to \(0\) while \(f(0,0)=0\): not continuous at \(0\) (limit does not exist). Boundedness does not rescue continuity.


---

## Chapter 4



**4.R1** Differences \((4-1,6-2)=(3,4)\); distance \(\boxed{5}\).

**4.R2** Midpoint \(((1+3)/2,(2+0)/2,(0+4)/2)=\boxed{(2,1,2)}\).

**4.R3** Direction \((2-0,5-1)=(2,4)\), e.g. \(\boxed{(1,2)}\).

**4.G1** \(f_x=3x^2,\ f_y=-2y\); \(f_{xx}=6x,\ f_{yy}=-2,\ f_{xy}=f_{yx}=0\). Clairaut holds (polynomial).

**4.G2** \(f(0,0)=1,\ f_x=f_y=1\); plane \(\boxed{z=1+x+y}\).

**4.01** \(f_x=2x+y,\ f_y=x+2y\); at \((1,-1)\): \(\boxed{1,-1}\).

**4.02** \(f_x=y\cos(xy)\) so \(f_x(1,0)=\boxed{0}\); \(f_y=x\cos(xy)\), \(f_y(1,0)=\boxed{1}\).

**4.03** \(f_x=2xy\,e^{x^2y}\); \(f_{xx}=(2y+4x^2y^2)e^{x^2y}\); at \((0,1)\): \(\boxed{2}\).

**4.04** \(f=2,\ f_x=f_y=2\); plane \(z=2+2(x-1)+2(y-1)\), i.e. \(\boxed{z=2x+2y-2}\).

**4.05** \(f_x=3x^2y^2,\ f_{xy}=6x^2y\); \(f_y=2x^3y,\ f_{yx}=6x^2y\). Equal.

**4.06** \(f(h,0)=0\), so \(f_x(0,0)=\lim 0/h=\boxed{0}\).

**4.07** \(f(a+h,b+k)-f(a,b)=Ah+Bk+o(\sqrt{h^2+k^2})\to0\) as \((h,k)\to0\).

**4.08** Continuity of both mixed partials on an open set containing the point; at \((0,0)\) the mixed partials of the counterexample are discontinuous (value at \(0\) differs from nearby limits). Also \(f\) must have the mixed partials in a neighbourhood.

**4.09** Differentiable at each point (tangent plane exists); proof status: stated without proof here (sufficient condition via MVT; see references).

**4.10** False: §4.2, \(xy/(x^2+y^2)\) has \(f_x=f_y=0\) at origin but no limit there, hence discontinuous.

**4.11** False: \(f(x,y)=|x|\) is continuous everywhere but \(f_x(0,y)\) does not exist (corner in \(x\) at \(0\) for every \(y\)).

**4.12** \(h_x=-2x\); at \((1,1)\): \(\boxed{-2\ \text{m per m eastward}}\): height falls \(2\) m per metre east there.

**4.13** \(C_{q_1}=2q_1+q_2\); at \((2,1)\): \(\boxed{5}\).

**4.14** \(V_x=2x,\ V_y=-2y\); both \(0\) at origin; tangent plane \(\boxed{z=0}\) (the surface itself is a saddle through it).

**4.15** Expand: \((1+2h+h^2)(2+k)=2+4h+k+2h^2+2hk+h^2k\); error \(=2h^2+2hk+h^2k\). Divide bound: \(|error|\le2h^2+2|h||k|+h^2|k|\le C(h^2+k^2)\) for \((h,k)\) near \((0,0)\) (using \(2|h||k|\le h^2+k^2\)), and \((h^2+k^2)/\sqrt{h^2+k^2}=\sqrt{h^2+k^2}\to0\). So \(A=4,B=1\): differentiable.

**4.16** \(f(1+h,2)=(1+h)^2\cdot2=2+4h+2h^2\); linear part \(2+4h\); remainder \(2h^2=(h^2/2)\cdot4\), and \(f_{xx}=2y\) gives \(f_{xx}(1,2)=4\). Agrees with Taylor in \(x\).

**4.17** \(f_{xy}(0,0)=-1,\ f_{yx}(0,0)=1\) (direct difference-quotient computation, §4.4). Failed hypothesis: continuity of the mixed partials at \((0,0)\) (they are unbounded/discontinuous there), so Clairaut does not apply.

**4.18** \(f=\ln2\); plane \(z=\ln2+\tfrac12(x-1)+\tfrac12(y-1)=\boxed{\ln2+(x+y-2)/2}\).

**4.19** Integrate \(f_{xy}=2\) in \(y\): \(f_x=2y+g(x)\); \(f_{xx}=g'(x)=0\Rightarrow g\) constant \(a\): \(f=2xy+ay+b(y)\); \(f_{yy}=b''(y)=0\Rightarrow b=cy+d\). So \(f=\boxed{2xy+ax+cy+d}\).

**4.20** Set \(k=0\): \(f(a+h,b)-f(a,b)=Ah+o(|h|)\). Divide by \(h\ne0\) and let \(h\to0\): difference quotient \(\to A\). But that limit is \(f_x(a,b)\) by definition. Hence \(A=f_x(a,b)\) (likewise \(B=f_y\)).


---

## Chapter 5



**5.R1** \(f_x=2x,\ f_y=2y\); at \((1,2)\): \(\boxed{(2,4)}\).

**5.R2** \(y=\sqrt{25-9}=\boxed{4}\), point \((3,4)\).

**5.R3** \(\boxed{5t^4}\) and \(\boxed{2te^{t^2}}\) by the one-variable chain rule.

**5.G1** \(\nabla f=(2x+y,x)=(3,2)\) at \((1,1)\). Direction \((1,1)\): unit \((1/\sqrt2,1/\sqrt2)\); rate \(=(3+2)/\sqrt2=\boxed{5/\sqrt2\approx3.54}\). Direction \((3,4)\): unit \((3/5,4/5)\); rate \(=(9+8)/5=\boxed{17/5=3.4}\).

**5.G2** \(dz/dt=f_x(-\sin t)+f_y\cos t\); at \(0\): \(f_x=2xy=0\), \(f_y=x^2=1\): \(\boxed{1}\). (Direct: \(z=\cos^2t\sin t\), derivative at \(0\) is \(1\).)

**5.01** \(\nabla f=(2xy^2,2x^2y)\); at \((1,2)\): \(\boxed{(8,4)}\).

**5.02** \(\nabla f=(1,-2y)=(1,-2)\); toward \((1,0)\): \(\boxed{1}\).

**5.03** \(\nabla f=-2(x,y)e^{-(x^2+y^2)}\); at \((1,0)\): \((-2/e,0)\). Fastest increase toward \(\boxed{(-1,0)}\), magnitude \(\boxed{2/e\approx0.74}\) per unit distance.

**5.04** \(z=t^2e^t\); \(dz/dt=e^t(2t+t^2)\). Chain: \(f_x\,2t+f_y\,e^t=2te^t+t^2e^t\). Matches.

**5.05** \(dy/dx=-x/y\); at \((3,4)\): \(\boxed{-3/4}\).

**5.06** \(\nabla F=(2,4,4)\), twice the position vector; normal to sphere \(F=9\) at \((1,2,2)\) (point lies on it: \(1+4+4=9\)).

**5.07** Where \(F_y=0\) the tangent to the level set is vertical (normal horizontal), so locally the set is a graph \(x=g(y)\), not \(y=g(x)\); the formula \(g'=-F_x/F_y\) blows up correspondingly.

**5.08** \(\mathbf{a}+t\mathbf{u}\) moves distance \(|t|\,\|\mathbf{u}\|\) when the parameter changes by \(t\); differentiating in \(t\) gives change per unit \(t\), not per unit distance, unless \(\|\mathbf{u}\|=1\).

**5.09** The \(f_y\,dy/dt\) term: \(f\) generally depends on both intermediates, each a function of \(t\).

**5.10** False: \(f=x^2-y^2\) at \((0,0)\) has \(\nabla f=\mathbf{0}\) but is a saddle (values both signs nearby). Chapter 6's second-derivative test is needed.

**5.11** True only where \(\nabla f\ne\mathbf{0}\): there steepest ascent is in direction \(\nabla f\). At \(\nabla f=\mathbf{0}\) all first-order rates vanish; second-order behaviour decides. Corrected: rate per unit distance is maximised at \(\mathbf{u}=\nabla f/\|\nabla f\|\) (when nonzero).

**5.12** \(\nabla h=(-0.02x,-0.08y)=(-0.2,-0.4)\) at \((10,5)\). Steepest descent direction \(=-\nabla h/|\nabla h|=(0.2,0.4)/\sqrt{0.2}= \boxed{(1/\sqrt5,2/\sqrt5)\approx(0.45,0.89)}\), descent rate \(\sqrt{0.2}\approx0.45\) m per m.

**5.13** \(T_x=-2x=-4\) at \((2,1)\); \(T_y=1\). Eastward cooling \(4\) units/m; northward warming \(1\) unit/m.

**5.14** At \((0,5)\): \(dy/dx=-x/y=0/5=0\) (horizontal tangent). At \((5,0)\): \(dy/dx=-5/0\) is undefined/infinite — \(F_y=2y=0\) there, the tangent is vertical, and locally the circle is a graph \(x=g(y)\), not \(y=g(x)\). Moral: check which partial vanishes.

**5.15** \(\nabla f=(2a,2b)\); unit toward origin \(\mathbf{u}=-(a,b)/r\); \(D= (2a,2b)\cdot(-(a,b)/r)=-2(a^2+b^2)/r=-2r\).

**5.16** \(w=(st)^2+(s+t)\); \(\partial w/\partial s=2(st)(t)+1\); at \((1,2)\): \(2\cdot2\cdot2+1=\boxed{9}\).

**5.17** \(F=xy\); \(\nabla F=(y,x)=(3,2)\) at \((2,3)\): normal. Tangent direction perpendicular: \((2,-3)/\sqrt{13}\) (or opposite).

**5.18** Direct: \(z=e^{t^2}\), \(dz/dt=2te^{t^2}=2e\) at \(1\). Chain: \(f_x=ye^{xy}=e\), \(f_y=xe^{xy}=e\), \(dx/dt=dy/dt=1\): sum \(2e\). Matches.

**5.19** Max rate \(=|\nabla f|=\boxed{5}\) per unit distance, direction \(\boxed{(3/5,4/5)}\).

**5.20** \(D=\nabla f\cdot(\cos\theta,\sin\theta)=|\nabla f|\cos(\theta-\phi)\) writing \(\nabla f=|\nabla f|(\cos\phi,\sin\phi)\). Max at \(\theta=\phi\) (value \(|\nabla f|\)), min at \(\theta=\phi+\pi\) (value \(-|\nabla f|\), i.e. steepest descent), zero at \(\phi\pm\pi/2\) (level direction).


---

## Chapter 6



**6.R1** \(f'=2x-4=0\) at \(x=2\); \(f''=2>0\): local (global) minimum, value \(\boxed{-4}\).

**6.R2** \(\boxed{(0,0)}\) is the unique solution.

**6.R3** \(f=x+y\) increases along the segment (\(f(t,t)=2t\)); maximum \(\boxed{2}\) at the endpoint \((1,1)\) — extrema need not be interior critical points, hence §6.1's boundary warning.

**6.G1** \(f_x=2x,f_y=4y\): critical \((0,0)\). \(f_{xx}=2,f_{yy}=4,f_{xy}=0\); \(D=8>0\), \(f_{xx}>0\): strict local (indeed global) minimum.

**6.G2** \(y=\lambda,\ x=\lambda\Rightarrow x=y=5\), \(f=25\). Boundary \(x=0\) or \(y=0\) gives \(f=0\); maximum \(\boxed{25}\) at \((5,5)\).

**6.01** \(f_x=2x=0,\ f_y=2y=0\): \(\boxed{(0,0)}\) only.

**6.02** \(f_{xx}=2,f_{yy}=-2,f_{xy}=0\); \(D=-4<0\): saddle.

**6.03** \((1/2,1/2)\), value \(\boxed{1/2}\) (minimum; global because \(f\to\infty\) along the line at both ends — \(x^2+(1-x)^2\) is a quadratic opening upward).

**6.04** \(f_{xx}=-2<0\), \(D=4>0\): strict local maximum.

**6.05** \(f_x=y=0,\ f_y=x=0\): \(\boxed{(0,0)}\) (saddle: \(D=-1\)).

**6.06** \(f_{xx}=12x^2=0,\ f_{yy}=0,\ f_{xy}=0\) at \(0\); \(D=0\): test inconclusive. Directly \(x^4+y^4\ge0\) with equality only at \(0\): strict minimum anyway.

**6.07** Extreme value theorem guarantees the global extremum is attained somewhere in the closed disk; if not interior-critical, it lies on the boundary circle, which needs its own (one-variable or Lagrange-on-circle) analysis.

**6.08** \(D=0\) forbids any classification from the test: \(x^4+y^4\) (strict minimum at \(0\)) and \(x^4-y^4\) (neither maximum nor minimum at \(0\), since \(f(t,0)=t^4>0\) but \(f(0,t)=-t^4<0\)) both have \(D=0\) there.

**6.09** The tangent-space argument collapses (\(\nabla g=\mathbf{0}\) gives no normal/tangent splitting); the constraint set may have a cusp/corner there, and an extremum can occur at such a point without satisfying \(\nabla f=\lambda\nabla g\) for any \(\lambda\). Those points must be tested directly.

**6.10** \(f=x^2-y^2\) at \((0,0)\): \(\nabla f=\mathbf0\), but \(f>0\) along \(x\)-axis and \(f<0\) along \(y\)-axis arbitrarily near: saddle, no extremum.

**6.11** False as stated: Lagrange points are merely candidates (necessary under qualification); e.g. \(f=xy\) on \(x^2+y^2=1\) (§6.16) satisfies the condition at minima and maxima alike. Global conclusion needs comparison of all candidates plus behaviour at infinity/boundary, or compactness + full candidate list.

**6.12** Area \(A=xy\), wall side \(x=40-2y\): \(A=40y-2y^2\), max at \(y=10\), \(x=20\): \(\boxed{20\text{ m}\times10\text{ m}}\), area \(200\ \text{m}^2\). (Lagrange gives the same: \(\nabla(xy)=\lambda\nabla(x+2y)\) \(\Rightarrow y=\lambda,\ x=2\lambda\).)

**6.13** \(2x=\lambda\cdot2\Rightarrow x=\lambda\); \(2y=\lambda\Rightarrow y=\lambda/2\); constraint \(2\lambda+\lambda/2=4\Rightarrow\lambda=8/5\): point \(\boxed{(8/5,4/5)}\), distance \(\sqrt{(64+16)/25}=4/\sqrt5\approx1.79\).

**6.14** Interior: \(\nabla f=(1,1)\ne0\), none. Boundary \(x=\cos\theta,y=\sin\theta\): \(f=\cos\theta+\sin\theta=\sqrt2\sin(\theta+\pi/4)\le\sqrt2\), max \(\sqrt2\) at \((1/\sqrt2,1/\sqrt2)\). Global max \(\boxed{\sqrt2}\).

**6.15** \(D=f_{xx}f_{yy}-f_{xy}^2=0\cdot0-9=-9<0\) (see §6.2): saddle at \((0,0)\).

**6.16** \(\nabla f=(y,x)=\lambda(2x,2y)\): \(y=2\lambda x,\ x=2\lambda y\Rightarrow x=4\lambda^2x\). Cases: \(\lambda=\pm1/2\) gives \(y=\pm x\) combos; \(x=0\) or \(y=0\) forces the other \(0\), off-constraint. Points: \((1/\sqrt2,1/\sqrt2)\): \(f=1/2\) (max); \((-1/\sqrt2,-1/\sqrt2)\): \(f=1/2\); \((1/\sqrt2,-1/\sqrt2)\): \(f=-1/2\) (min); \((-1/\sqrt2,1/\sqrt2)\): \(f=-1/2\). Max value \(\boxed{1/2}\), min \(\boxed{-1/2}\).

**6.17** \(f_x=2x,f_y=4y^3\): unique critical point \((0,0)\). \(f_{xx}=2,\ f_{yy}=12y^2=0,\ f_{xy}=0\) there, so \(D=0\): test inconclusive. Directly, \(x^2+y^4>0=f(0,0)\) for \((x,y)\ne(0,0)\): a strict local (indeed global) minimum. No contradiction — the theorem makes no claim at \(D=0\); higher-order terms (\(y^4\)) decide here.

**6.18** \(2x=\lambda,\ 4y=\lambda\Rightarrow x=2y\); \(x+y=3\Rightarrow y=1,x=2\): \(\boxed{(2,1)}\), value \(4+2=6\) (minimum, since \(f\to\infty\) along the line).

**6.19** Strict local minimum. Missing hypothesis as labelled: \(C^2\) (continuous second partials) near the point, plus criticality \(\nabla f=\mathbf0\).

**6.20** At singular constraint points the linearised tangent space is undefined/too large; Lagrange derivations assume \(\nabla g\ne0\) so the level set is a smooth curve with a well-defined tangent line. Habit: always list points of the constraint set where \(\nabla g=\mathbf0\) (solve \(g=c,\ \nabla g=\mathbf0\)), evaluate \(f\) there, and include them in the candidate comparison; likewise check boundary/infinity behaviour.



---

## Chapter 7



**7.R1** \(\boxed2\), \(\boxed3\).

**7.R2** \(\int_0^2x\,dx=\boxed2\).

**7.R3** Triangle with vertices \((0,0),(1,0),(1,1)\); below the diagonal \(y=x\) inside the unit square.

**7.G1** \(\int_0^1x\,dx\int_0^1y\,dy=\frac12\cdot\frac12=\boxed{1/4}\).

**7.G2** \(\boxed{\int_0^1\!\!\int_0^y x\,dx\,dy}\) (\(y\)-outer).

**7.01** \(\boxed1\): area of unit square (integrand \(1\) gives area).

**7.02** Inner: \(4x+2\) ( \(y=2\): \(2x+2\); sign: \(\int_0^2(2x+y)dy=4x+2\)). Outer \(\int_0^1(4x+2)dx=2+2=\boxed4\).

**7.03** \(\int_0^2 (x/2)\,dx=\boxed1\).

**7.04** \(3\cdot(\text{area }2)=\boxed6\).

**7.05** \(\iint x =1\cdot2=2\) ( \(\int_0^2x\,dx=2\), \(y\)-length \(1\)); area \(2\); average \(\boxed1\).

**7.06** \(\boxed{x^2/2}\).

**7.07** Limits express the region's boundary: straight sides parallel to axes give constants; slanted/curved boundaries give functions of the outer variable.

**7.08** When no single \(y\)-simple (resp. \(x\)-simple) description with one pair of boundary functions covers the region (e.g. a disk in Cartesian order needs two halves or \(\pm\sqrt{}\) branches; here one order suffices with \(\pm\sqrt{}\) but splitting at the widest point is cleaner).

**7.09** Positive parts add, negative parts subtract; the double integral is net signed volume, not total geometric volume \(\iint|f|\).

**7.10** Hidden: \(f\) continuous (Fubini hypotheses) and region a rectangle; for general regions "either order" needs correct region-dependent limits, not the same constant limits.

**7.11** True area is \(1/2\) (triangle). Error: integrated over the unit square instead of the triangle — limits must encode the region.

**7.12** \(\int_0^3dy\int_0^2(4-x^2)dx=3\bigl[4x-x^3/3\bigr]_0^2=3(8-8/3)=3\cdot16/3=\boxed{16}\).

**7.13** Mass \(=2\cdot1=\boxed2\).

**7.14** \(\bar x=(1/3)/(1/2)=\boxed{2/3}\). (Symmetry \(\bar y\): \(\iint y=\int_0^1\!\int_0^x y\,dy\,dx=\int_0^1x^2/2\,dx=1/6\); \(\bar y=1/3\).)

**7.15** Region \(0\le x\le1,\ x\le y\le1\) equals \(0\le y\le1,\ 0\le x\le y\): \(\boxed{\int_0^1\!\!\int_0^y f\,dx\,dy}\).

**7.16** \(\int_0^1 e^xdx\int_0^1e^ydy=(e-1)^2=\boxed{e^2-2e+1\approx2.952}\).

**7.17** \(y\)-simple: \(\int_0^1\!\int_0^x y\,dy\,dx=\int_0^1 x^2/2\,dx=1/6\). Exchanged (\(0\le y\le1,\ y\le x\le1\)): \(\int_0^1 y(1-y)\,dy=1/2-1/3=1/6\). Consistent: \(\boxed{\iint_T y\,dA=1/6}\). It differs from \(\iint_T x\,dA=1/3\) because \(T\) is not symmetric in \(x\) and \(y\).

**7.18** \(\iint xy=\frac12\cdot\frac12=\boxed{1/4}\); area \(1\), average \(1/4\).

**7.19** \(\int_0^1\!\int_0^{1-x}(x+y)\,dy\,dx=\int_0^1\bigl[x(1-x)+(1-x)^2/2\bigr]dx\). Compute: \(\int_0^1[x-x^2]dx=1/2-1/3=1/6\); \(\frac12\int_0^1(1-x)^2dx=1/6\); total \(\boxed{1/3}\).

**7.20** Area \(=\int_0^1(x-x^2)\,dx=1/2-1/3=\boxed{1/6}\). Exchanged: for \(0\le y\le1\), \(x\) runs between the two curves written as \(x=y\) (from \(y=x\)) and \(x=\sqrt y\) (from \(y=x^2\)). Since \(y\le\sqrt y\) on \([0,1]\), the order is \(\int_0^1\!\int_y^{\sqrt y}dx\,dy=\int_0^1(\sqrt y-y)\,dy=2/3-1/2=1/6\). Limit order matters: \(\sqrt y\) first would give the negative.


---

## Chapter 8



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


---

## Chapter 9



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


---

## Chapter 10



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


---

## Chapter 11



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


---

## Chapter 12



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


---

## Chapter 13



**13.R1** \(\ln|t|+C\) (\(t\ne0\)), \(e^t+C\).

**13.R2** \(y=Ce^{2t}\).

**13.R3** \(-2e^{-2t}\); \(-1/(1+t)^2\).

**13.G1** \(-1/y=t+C\); \(y(0)=1\Rightarrow C=-1\); \(y=\boxed{1/(1-t)}\) on \(t<1\) (blows up at \(t=1\): interval of existence matters).

**13.G2** \(\mu=e^{-2t}\); \((\!ye^{-2t}\!)'=3te^{-2t}\); particular \(y_p=-\tfrac32t-\tfrac34\) (verify: \(y_p'-2y_p=(-\tfrac32)-2(-\tfrac32t-\tfrac34)=3t\)). General \(y=Ce^{2t}-\tfrac32t-\tfrac34\).

**13.01** \(y^2-y=y(y-1)=0\): \(\boxed{y=0,1}\).

**13.02** \(\ln|y|=t^2+C\); \(y=\boxed{3e^{t^2}}\).

**13.03** \(\mu=e^{\int 2/t\,dt}=\boxed{t^2}\) (\(t>0\)).

**13.04** \(y=\boxed{5e^{-t}}\).

**13.05** Dividing by \(y\) loses \(y\equiv\boxed0\) unless it is recorded; here it is the \(C=0\) member of \(Ce^{3t}\), so no solution is actually lost — contrast \(y'=y^2\), where \(y\equiv0\) is not in the family \(y=1/(C-t)\) and must be added by hand.

**13.06** Slope \(0-5=\boxed{-5}\).

**13.07** Dividing by \(h(y)\) assumes \(h(y)\ne0\) along the solution; constant solutions \(y\equiv y_*\) with \(h(y_*)=0\) satisfy the ODE but are invisible after division (unless they appear as limits of the family).

**13.08** \(F_y=2y^{-1/3}\) blows up at \(y=0\), so the uniqueness theorem's hypothesis fails exactly at the initial point — permitting the extra branches through \((0,0)\).

**13.09** Two solution curves through one point would violate uniqueness (both would be solutions of the same IVP); with \(F,F_y\) continuous the direction field's integral curves cannot cross.

**13.10** \(y\equiv0\) also satisfies it (\(0=0\)) with \(y(0)=0\); also glued hybrids (13.20). The claim misses non-uniqueness.

**13.11** False alarm: solution exists, \(y=\arctan t\) ( \(y'=1/(1+t^2)\), \(y(0)=0\)). Varying slopes are normal; uniqueness hypotheses hold ( \(F\) independent of \(y\)).

**13.12** Equilibrium \(y=20\); \(y=20-20e^{-0.5t}\) ( \(y(0)=0\) ).

**13.13** \(T-20=60e^{-0.1t}\); \(T=\boxed{20+60e^{-0.1t}}\).

**13.14** Equilibria \(0\) (unstable) and \(100\) (stable): sign: \(P'=2P(1-P/100)>0\) for \(0<P<100\), \(<0\) for \(P>100\).

**13.15** \(\mu=e^{2t}\); \(y=2-2e^{-2t}\) (\(y(0)=0\)). \(\boxed{2-2e^{-2t}}\).

**13.16** \(\ln|y|=-\ln|1+t|+C\); \(y=2/(1+t)\) (\(t>-1\)). \(\boxed{y=2/(1+t)}\).

**13.17** \(\mu=e^t\); \((ye^t)'=e^t\sin t\); \(\int e^t\sin t\,dt=\tfrac12e^t(\sin t-\cos t)\); \(y=\tfrac12(\sin t-\cos t)+Ce^{-t}\); with \(y(0)=0\): \(0=\tfrac12(0-1)+C\), so \(C=1/2\) and \(\boxed{y=\tfrac12(\sin t-\cos t+e^{-t})}\). Check: \(y'+y=\tfrac12(\cos t+\sin t-e^{-t})+\tfrac12(\sin t-\cos t+e^{-t})=\sin t\).

**13.18** \(y=t^3\): LHS \(3t^2\); RHS \(3(t^3)^{2/3}=3t^2\) (real cube root squared). \(y=0\): \(0=0\).

**13.19** \(F=y(1-y)\): \((-\infty,0)\): \((-)(+)=-\) (falling, away from \(0\)); \((0,1)\): \(+\) (rising to \(1\)); \((1,\infty)\): \(-\) (falling to \(1\)). Hence \(0\) unstable, \(1\) stable (from both sides in \(y>0\) region).

**13.20** At \(t=c\): left value/slope \(0,0\); right \((t-c)^3\) value \(0\), derivative \(3(t-c)^2=0\). \(C^1\) glue satisfies ODE on each piece and at \(c\) (both one-sided derivatives \(0=F(c,0)\)). Continuum of solutions through \((0,0)\) for all \(c\ge0\) (plus \(y=0\) forever): uniqueness fails because \(F_y\) is singular at \(y=0\).


---

## Chapter 14



**14.R1** \((m+1)(m+2)=0\): \(\boxed{m=-1,-2}\).

**14.R2** \((e^{2t}\sin t)''=e^{2t}(3\sin t+4\cos t)\) — compute: first derivative \(e^{2t}(2\sin t+\cos t)\); second \(e^{2t}(4\sin t+2\cos t+2\cos t-\sin t)=e^{2t}(3\sin t+4\cos t)\).

**14.R3** \((e^{mt})''=m^2e^{mt}\).

**14.G1** \(y=C_1e^t+C_2e^{2t}\); \(y(0)=C_1+C_2=0\); \(y'(0)=C_1+2C_2=3\Rightarrow C_2=3,C_1=-3\): \(\boxed{y=3e^{2t}-3e^t}\).

**14.G2** Constant particular \(\boxed{y_p=3}\) (\(0+3=3\)).

**14.01** \(\boxed{m=2,3}\).

**14.02** \(\boxed{y=C_1e^{2t}+C_2e^{3t}}\).

**14.03** \(m=-3\) repeated: \(\boxed{y=(C_1+C_2t)e^{-3t}}\).

**14.04** \(\boxed{y=e^{-2t}(C_1\cos3t+C_2\sin3t)}\).

**14.05** \(y(0)=\boxed{C_1}\).

**14.06** Yes: \(y_p\equiv0\) always solves the nonhomogeneous equation when \(f\equiv0\) — that is the homogeneous solution itself; "particular" adds nothing for zero forcing.

**14.07** \(e^{mt}\) alone is one function; the solution space is 2-dimensional. With only \(C_1e^{mt}\) the IVP \(y(0)=0,y'(0)=1\) would force \(C_1=0\) and slope \(0\), contradiction. \(te^{mt}\) supplies the missing direction (verified in §14.1).

**14.08** Forcing whose exponential rate matches a characteristic root: the naive particular fails (it solves the homogeneous equation), the true particular needs a \(t\) factor, giving amplitude growing linearly (secular) — a driven oscillator at its natural frequency.

**14.09** The solution space is 2-dimensional (two free constants); \(y(t_0),y'(t_0)\) give two equations, determining them uniquely when the coefficient matrix (the basis evaluated with derivatives) is invertible — for distinct basis solutions it is (Wronskian nonzero, stated).

**14.10** \(C_1e^{mt}+C_2e^{mt}=(C_1+C_2)e^{mt}\) is a 1-parameter family; \(y(0)=0,y'(0)=1\) at \(m\) repeated (e.g. \(y''-4y'+4y=0\), \(m=2\)) needs \(te^{2t}\); the claimed family cannot meet both conditions.

**14.11** \(y_p=A\sin t\): \(y_p''+y_p=0\ne\sin t\) for any \(A\) (sin is homogeneous solution). Resonance needs \(t\cos\)-type terms (§14.2 gives \(-\tfrac t2\cos t\) for sin forcing).

**14.12** \(y=C_1\cos2t+C_2\sin2t\); ICs: \(C_1=1,C_2=0\): \(\boxed{y=\cos2t}\), period \(\boxed\pi\).

**14.13** Constant \(y_p=c\): \(2c=6\Rightarrow\boxed{c=3}\).

**14.14** Roots \(m=-0.2\pm i\sqrt{1-0.04}\): complex with negative real part: \(\boxed{\text{underdamped}}\) (oscillatory decay).

**14.15** \(y=(C_1+C_2t)e^{-t}\); \(y(0)=C_1=2\); \(y'(0)=-C_1+C_2=0\Rightarrow C_2=2\): \(\boxed{y=(2+2t)e^{-t}}\).

**14.16** \(y=e^{t}(C_1\cos3t+C_2\sin3t)\); \(C_1=1\); \(y'(0)=C_1+3C_2=0\Rightarrow C_2=-1/3\): \(\boxed{y=e^t(\cos3t-\tfrac13\sin3t)}\), growing oscillation.

**14.17** Resonant guess \(y_p=At\sin2t\): \(y_p'=A\sin2t+2At\cos2t\); \(y_p''=4A\cos2t-4At\sin2t\); hence \(y_p''+4y_p=4A\cos2t\). Matching \(8\cos2t\) gives \(A=2\): \(\boxed{y_p=2t\sin2t}\).

**14.18** \(te^{2t}\) verified in §14.1; \(e^{2t}\) solves directly (\(m=2\) root); linear combinations solve by linearity (substitute \(C_1,C_2\) terms, factor).

**14.19** \(y=C_1\cos t+C_2\sin t\); \(C_1=0,C_2=2\): \(\boxed{y=2\sin t}\).

**14.20** For forcing \(\cos((1+\varepsilon)t)\) with \(\varepsilon\ne0\), a particular solution is \(A\cos((1+\varepsilon)t)\) with \(A=1/(1-(1+\varepsilon)^2)\approx-1/(2\varepsilon)\); imposing \(y(0)=y'(0)=0\) adds \(-A\cos t\), giving \(y=A[\cos((1+\varepsilon)t)-\cos t]\), a beat of amplitude \(\sim1/(2\varepsilon)\) and period \(\sim2\pi/\varepsilon\). At fixed \(t\), as \(\varepsilon\to0\): \(\cos((1+\varepsilon)t)-\cos t\approx-\varepsilon t\sin t\), so \(y\approx(-1/(2\varepsilon))(-\varepsilon t\sin t)=(t/2)\sin t\) — exactly the resonant response to \(\cos t\) forcing with zero initial data (check: \(y=(t/2)\sin t\) gives \(y''+y=\cos t\)). Thus small detuning recovers linear-in-\(t\) resonant growth on times \(t\ll1/\varepsilon\). (Qualitative statement; full derivation via undetermined coefficients with complex exponentials in references.)


---

## Chapter 15



**15.R1** \(\boxed{2,3}\).

**15.R2** \(x_1'=x_2,\ x_2'=F(t,x_1,x_2)\).

**15.R3** \(x=Ce^{2t}\).

**15.G1** Eigenvalues \(-1,-2\): stable node. \(\mathbf{x}=(e^{-t},e^{-2t})\).

**15.G2** \(x_1'=x_2,\ x_2'=-3x_2-2x_1\); \(y=C_1e^{-t}+C_2e^{-2t}\) (eigenvalues \(-1,-2\) of companion matrix).

**15.01** \(\mathbf{x}'=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\mathbf{x}\).

**15.02** \(\lambda^2+4=0\): \(\boxed{\lambda=\pm2i}\), centre.

**15.03** \(\tau=5\), \(\Delta=4-6=-2<0\): \(\boxed{\text{saddle}}\).

**15.04** \(\boxed{(3e^{-t},4e^{-2t})}\).

**15.05** \(y-x=0,\ x-y=0\Rightarrow\) line \(x=y\) of equilibria (non-isolated; classification theorems need isolated equilibria — flag).

**15.06** \(\Delta>0,\ \tau^2-4\Delta=4-20<0,\ \tau<0\): \(\boxed{\text{stable spiral}}\).

**15.07** If two trajectories met at a point with same time-direction they'd be two solutions of the same IVP (uniqueness gives one); autonomous trajectories through a point are unique curves.

**15.08** \(\tau^2-4\Delta>0\): real eigenvalues (node/saddle by \(\Delta\)); \(<0\): complex pair (spiral/centre). The discriminant separates monotonic approach from rotation.

**15.09** Closed periodic orbits around the equilibrium (purely imaginary eigenvalues, \(\tau=0,\Delta>0\) in linear case). Neutral: distance neither grows nor shrinks to first order; nonlinear terms decide stability.

**15.10** \(\Delta\) sign missing: \(\tau<0,\Delta<0\) is a saddle (one positive eigenvalue) — still unstable. Need \(\Delta>0\) for node/spiral stability.

**15.11** 15.20's system: linearisation centre, but \(\frac{d}{dt}r^2=2r^4>0\) for \((x,y)\ne(0,0)\) (computed in 15.20), so \(r\) strictly increases along every nonzero trajectory — unstable spiral, not a centre. Linearisation at non-hyperbolic points does not determine the portrait (Hartman–Grobman excludes this case).

**15.12** Centre (closed orbits in linearised predator–prey): \(\tau=0,\Delta=1>0\), eigenvalues \(\pm i\). Nonlinear Lotka–Volterra also has closed orbits (separate conserved quantity — not proved here).

**15.13** \(\tau=-0.4,\Delta=1\): \(\tau^2-4\Delta<0\): stable spiral (underdamped, cf. 14.14).

**15.14** Both eigenvalues negative: \(\mathbf{x}(t)\to\mathbf0\) exponentially: \(\boxed{\text{stable node, decay to zero}}\).

**15.15** \(\boxed{(e^{2t},\,2e^{-t})}\).

**15.16** \(\lambda=1\) repeated, eigenvector \((1,0)\); generalised \((t,1)\)-type: \(\mathbf{x}=e^{t}\bigl[C_1(1,0)+C_2\bigl((1,0)t+(0,1)\bigr)\bigr]=\boxed{e^t(C_1+C_2t,\;C_2)}\) with eigenvector \((1,0)\) and generalised vector \((0,1)\) satisfying \((A-I)(0,1)=(1,0)\).

**15.17** \(\tau=-2,\Delta=1+4=5\); \(\lambda=-1\pm2i\): \(\boxed{\text{stable spiral}}\).

**15.18** \(x_1=y,\ x_2=y'\): \(x_1'=x_2,\ x_2'=tx_1\). (Airy-type; no elementary closed form needed — system form only.)

**15.19** Every direction eigenvalue \(-3\): \(\mathbf{x}=e^{-3t}\mathbf{x}(0)\): star node, straight-line trajectories into origin.

**15.20** Linearisation (drop cubic terms): \(x'=-y,\ y'=x\), matrix \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\), eigenvalues \(\pm i\): a centre. But with \(r^2=x^2+y^2\): \(\frac{d}{dt}r^2=2xx'+2yy'=2x(-y+xr^2)+2y(x+yr^2)=2r^2(x^2+y^2)=2r^4>0\) for \((x,y)\ne(0,0)\). So \(r\) strictly increases along every nonzero trajectory: the origin is an unstable spiral (source), not a centre. Linearisation at a non-hyperbolic equilibrium (purely imaginary eigenvalues) does not determine stability — Hartman–Grobman excludes this case.


---

## Chapter 16



**16.R1** \(y_1=1+0.1(-1)=\boxed{0.9}\).

**16.R2** Euler \(0.9\) vs exact \(\approx0.9048\): error \(\approx0.0048\) (local \(O(h^2)=0.01\) scale).

**16.R3** \(\boxed{0.81}\).

**16.G1** \(1\to0.75\to0.5625\); exact \(e^{-0.5}\approx0.6065\); error \(\approx0.044\).

**16.G2** \(h\le2/10=\boxed{0.2}\).

**16.01** \(y_1=3+0.1(-6)=\boxed{2.4}\).

**16.02** \(\boxed{h\le0.2}\).

**16.03** Euler global \(\boxed{O(h)}\); RK4 global \(\boxed{O(h^4)}\) (stated, §16.1–16.2).

**16.04** \(\boxed{0.368}\).

**16.05** Polynomial at \(z=-1\): \(1+z+z^2/2+z^3/6+z^4/24=1-1+0.5-1/6+1/24=0.375\). RK4 amplification \(\boxed{0.375}\) per step \(h=1\) (exact \(e^{-1}=0.368\), close).

**16.06** \(\boxed{0.118}\) (\(0.368-0.25\)).

**16.07** \(O(1/h)\) steps each contributing local \(O(h^2)\) errors (propagated with Lipschitz control): total \(O(h)\). The stated accumulation is the labelled theorem of §16.1.

**16.08** Max step for numerical stability of a decaying mode (\(|1+h\lambda|\le1\) Euler). Violation: growing oscillations alternating in sign — artifact, not solution behaviour (exact \(e^{\lambda t}\) decays monotonically for real \(\lambda<0\)).

**16.09** One run gives no error information; comparing \(h\) vs \(h/2\) estimates the error by the observed order and detects stability/artefact problems before modelling conclusions are drawn.

**16.10** RK4 amplification \(R(z)=1+z+z^2/2+z^3/6+z^4/24\) exceeds \(1\) in magnitude for \(z<-2.78\) (real): e.g. \(z=-10\): \(R(-10)=1-10+50-1000/6+10000/24=291\). Fourth order improves accuracy inside the stability region, not its existence. (Stated polynomial; direct substitution refutes the claim.)

**16.11** Factor \(1-2.5=-1.5\): iterates \(1,-1.5,2.25,\dots\) grow in magnitude with alternating sign. Exact solution \(e^{-t}\) does neither: pure stability-limit artifact (\(h>2\)).

**16.12** \(P_1=100+0.2\cdot50=110\); \(P_2=110+0.2\cdot55=121\). Exact \(100e^{0.2}=122.14\) at \(t=0.4\)? \(e^{0.5\cdot0.4}=e^{0.2}\approx1.2214\): \(122.14\). Euler error \(\approx1.14\).

**16.13** \(T_1=80+1\cdot(-0.1\cdot60)=\boxed{74}\).

**16.14** \((1,0)\to(1,-0.5)\to(0.75,-1.0)\)? Step: \(\mathbf{x}_1=(1+0.5\cdot0,\ 0+0.5\cdot(-1))=(1,-0.5)\); \(\mathbf{x}_2=(1+0.5(-0.5),\ -0.5+0.5(-1))=(0.75,-1.0)\). Norms: \(1\to\sqrt{1.25}\approx1.118\to1.25\): growing — Euler energy artifact on a centre (exact flow preserves radius \(1\)). Step-halving/RK4 needed.

**16.15** Errors: \(h{=}0.5: 0.118\); \(h{=}0.25: 0.052\). Ratio \(2.27\approx2\): consistent with order \(1\) (error halves with \(h\)). (Finite-computation evidence, not a proof of order — labelled theorem in §16.1.)

**16.16** \(|0.60677-0.60653|\approx\boxed{2.4\times10^{-4}}\).

**16.17** (1) variables/units; (2) rate/balance ODEs; (3) equilibria & stability; (4) analytic/numerical solution with step-halving; (5) validation (conservation, data, limits).

**16.18** \(\nabla\cdot(x,-y)=1-1=\boxed0\): divergence-free (incompressible-model compatible on domains where the field is \(C^1\) — everywhere here).

**16.19** Decay rate \(|\lambda|=1000\): RK4 stability needs \(h\lesssim2.78/1000\approx0.0028\) regardless of accuracy needs — thousands of forced steps: stiffness. Implicit methods (named) remove the stability barrier.

**16.20** With smooth global error \(y_h=y_{exact}+Ch+O(h^2)\): \(2y_{h/2}-y_h=y_{exact}+O(h^2)\) (the \(Ch\) terms cancel). Numbers: \(2(0.3164)-0.25=0.3828\); error \(|0.3828-0.3679|=0.0149\), better than both raw Eulers. Assumption: asymptotic error expansion (smooth \(F\), step in stability region); extrapolation does not fix instability.

