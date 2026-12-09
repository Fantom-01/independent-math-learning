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

<!-- SOLUTIONS -->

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
