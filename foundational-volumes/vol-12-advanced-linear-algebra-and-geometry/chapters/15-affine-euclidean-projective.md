# 15. Affine, Euclidean, and Projective Geometry

**Starting point:** Subspaces and affine planes from Chapter 1; linear maps from Chapter 3.

**Destination:** Distinguish affine subspaces from linear ones, coordinatise Euclidean geometry with inner products, construct projective space from lines through the origin, and translate points/lines at infinity correctly.

## Readiness check

- **15.R1:** Is \(\{(x,y):x+y=1\}\) a subspace of \(\mathbb{R}^2\)? (Origin test.)
- **15.R2:** Homogeneous coordinates \((2,2,2)\) in \(\mathbb{R}^3\): affine point in plane \(Z=1\)?
- **15.R3:** Distance in \(\mathbb{R}^2\) between \((0,0)\) and \((3,4)\) (Chapter 7 norm).

## 15.1 Affine spaces and subspaces

An **affine subspace** is a translate \(\mathbf{a}+W\) with \(W\) a linear subspace (direction). Equivalently: nonempty set closed under affine combinations \(\sum t_i\mathbf{x}_i\) with \(\sum t_i=1\). Dimension = \(\dim W\). Points differ by vectors in \(W\). Affine maps \(\mathbf{x}\mapsto A\mathbf{x}+\mathbf{b}\) (\(A\) linear) preserve affine subspaces (*direct check*); translations are affine, not linear (unless \(\mathbf{b}=\mathbf0\)).

### Worked example: affine line vs line through origin

\(L=\{(x,y):x+y=1\}=\mathbf{a}+W\), \(\mathbf{a}=(1,0)\), \(W=\{x+y=0\}=\operatorname{span}\{(1,-1)\}\). Affine combinations: \(t(1,0)+(1-t)(0,1)=(t,1-t)\), sum of coordinates \(t+(1-t)=1\) ✓ stays. Linear combinations escape (\(0\cdot\) gives origin \(\notin L\)). Direction \(W\) is parallel for all translates.

## 15.2 Euclidean geometry

Euclidean space = \(\mathbb{R}^n\) with standard inner product (Chapter 7): distance, angle via \(\cos\theta=\langle\mathbf{u},\mathbf{v}\rangle/(\|\mathbf{u}\|\|\mathbf{v}\|)\), orthogonality. Isometries (Chapter 16) are affine maps preserving distance. Inner product gives affine geometry a metric: the point–line distance formulas of Volume 10 Chapter 1 are Euclidean notions (norm of perpendicular component).

### Worked example: closest point (recap with language)

Distance from \((1,1)\) to line \(x+y=1\) in \(\mathbb{R}^2\): perpendicular component along normal \((1,1)/\sqrt2\): \(((1,1)-(1,0))\cdot(1,1)/2\)... compute directly: foot \((1/2,1/2)\), distance \(\|(1/2,1/2)\|=1/\sqrt2\approx0.71\). Affine line + Euclidean metric = classical geometry.

:::figure affine-projective
Affine plane \(\mathbb{R}^2\) (points \((x,y)\)) embedded in projective plane via \((x,y)\mapsto[x:y:1]\); the two drawn horizontals are the parallel affine lines \(y=1\) and \(y=2\). Their meeting point \([1:0:0]\) on the line at infinity \(Z=0\) cannot be drawn in the affine chart and is declared in the text inside the figure: horizontal direction points \([1:0:0]\) etc. collect directions on \(Z=0\) — projective closure makes parallels meet, at the cost of ideal points.
:::

:::figure homogeneous-chart
Homogeneous chart (§15.3): rays through the origin in \(\mathbb{R}^3\) meet the plane \(Z=1\) at affine points; rays in \(Z=0\) are directions (points at infinity). \([2:2:2]\) and \([1:1:1]\) are the same ray, hence the same projective point \((1,1)\) — scaling is invisible projectively.
:::

## 15.3 Projective space

**Projective space** \(\mathbb{P}^n(\mathbb{F})\) = set of 1-dimensional subspaces (lines through origin) of \(\mathbb{F}^{n+1}\), written in **homogeneous coordinates** \([x_0:\dots:x_n]\) (nonzero vector modulo nonzero scalar multiples). Affine chart \(x_n\ne0\): \([x_0:\dots:x_{n-1}:1]\leftrightarrow (x_0,\dots,x_{n-1})\in\mathbb{F}^n\). Points with \(x_n=0\) are **points at infinity** (directions). Projective transformations come from invertible \((n+1)\times(n+1)\) matrices (linear maps on representatives, well-defined on lines) — they strictly extend affine maps (which fix \(Z=0\) setwise in the \(Z=1\) chart picture... affine maps extended homogeneously preserve the hyperplane at infinity).

### Worked example: parallel lines meet

In \(\mathbb{P}^2\): lines \(y=1\) and \(y=2\) homogenise to \(Y=Z\) and \(Y=2Z\) in \([X:Y:Z]\). Intersection: \(Y=Z\) and \(Y=2Z\Rightarrow Z=0,Y=0\), \(X\) free nonzero: point \([1:0:0]\) — the horizontal direction at infinity. Parallelism becomes incidence: a theorem of the projective plane, invisible affinely.

Common mistakes: (i) affine = linear (origin); (ii) homogeneous coordinates treated as unique (\(\lambda[x:y:z]=[x:y:z]\)); (iii) points at infinity treated as "far away points" (they are directions — \([1:0:0]\) vs \([2:0:0]\) are the same projective point).

### Guided practice

- **15.G1:** Direction of affine line \(\{(t,1-t)\}\) (Chapter 15.1 example): spanning vector of \(W\).
- **15.G2:** Homogeneous coordinates of affine point \((2,3)\) and of direction \((1,0)\) (point at infinity).

## Chapter summary

Affine subspaces are translates of linear ones (affine combinations, \(\sum t_i=1\)); affine maps add a translation. Euclidean structure adds inner-product metric (distance/angle/projection). Projective space quotients \(\mathbb{F}^{n+1}\setminus\{\mathbf0\}\) by scaling: affine chart plus points at infinity (directions); parallels meeting there is the motivating theorem. Three geometries, three invariance groups — Chapter 16 classifies isometries.

## Independent exercises

### A. Fluency

- **15.01:** Direction \(W\) of line \(x+y=1\) (spanning vector).
- **15.02:** Affine point \((2,3)\) homogeneous coordinates.
- **15.03:** \([2:4:4]\) affine point in chart \(Z=1\)?
- **15.04:** Is translation \(\mathbf{x}\mapsto\mathbf{x}+\mathbf{b}\) (\(\mathbf{b}\ne\mathbf0\)) linear? Affine?
- **15.05:** Distance \((0,0)\) to line \(x=1\) in \(\mathbb{R}^2\).
- **15.06:** \([1:0:0]=[\lambda:0:0]\) for \(\lambda\ne0\)? (Same projective point — yes/no.)

### B. Understanding

- **15.07:** Why \(\sum t_i=1\) in affine combinations (origin-independence)?
- **15.08:** What is a point at infinity \([1:0:0]\) geometrically?
- **15.09:** Why do affine maps preserve incidence of parallels (in projective completion, they fix \(Z=0\))?

### C. Checks and counterexamples

- **15.10:** Claim: "Affine subspace is a subspace." Correction (example).
- **15.11:** Claim: "Homogeneous coordinates \([x:y:z]\) are unique." Refute.

### D. Applications

- **15.12:** Line through \((0,1),(1,0)\) as affine subspace: direction + point form.
- **15.13:** Intersection in \(\mathbb{P}^2\): lines \(Y=Z,\ Y=2Z\) meet at \([1:0:0]\) (verify homogeneous equations).
- **15.14:** Angle between lines directions \((1,0),(1,1)\) in Euclidean \(\mathbb{R}^2\): \(\cos\theta=1/\sqrt2\).

### E. Transfer and review

- **15.15:** Affine combination \(0.3(2,0)+0.7(0,2)\) lies on \(x+y=2\)? Compute point.
- **15.16:** Dehomogenise \([3:6:3]\) (chart \(Z=1\)).
- **15.17:** Vertical direction point at infinity in \(\mathbb{P}^2\): \([0:1:0]\).
- **15.18:** Distance formula isometry-invariance preview: translation preserves distances (norm of difference unchanged).
- **15.19:** Plane \(z=1\) in \(\mathbb{R}^3\) affine dimension/direction (\(z=0\) plane).

### F. Optional challenge

- **15.20:** Chart (dehomogenisation) map: \([X:Y:Z]\mapsto[X/Z:Y/Z:1]\), defined for \(Z\ne0\), is the identification of the affine chart \(Z\ne0\) with \(\mathbb{R}^2\) (projection from the origin in \(\mathbb{R}^3\) to the plane \(Z=1\)). Explain why a projective line not contained in \(Z=0\) meets the chart in an affine line, and what happens to its points with \(Z=0\).

<!-- SOLUTIONS -->

**15.R1** No: \(\mathbf0\notin\) set (\(0+0\ne1\)).

**15.R2** \((2/2,2/2)=\boxed{(1,1)}\) in \(\mathbb{R}^2\).

**15.R3** \(\boxed5\).

**15.G1** \(\boxed{(1,-1)}\) (differences \((t,1-t)-(0,1)=(t,-t)\)).

**15.G2** Affine: \(\boxed{[2:3:1]}\); direction \((1,0)\): \(\boxed{[1:0:0]}\).

**15.01** \(\boxed{\operatorname{span}\{(1,-1)\}}\).

**15.02** \(\boxed{[2:3:1]}\).

**15.03** Scale by \(1/4\): \([1/2:1:1]\): affine \(\boxed{(1/2,1)}\).

**15.04** Affine yes; linear no (\(T(\mathbf0)=\mathbf{b}\ne\mathbf0\) unless \(\mathbf{b}=\mathbf0\)).

**15.05** \(\boxed1\) (perpendicular distance to vertical line).

**15.06** Yes: scalar multiples represent one projective point.

**15.07** Coefficients summing to 1 make the combination origin-independent: replacing origin \(\mathbf{a}\to\mathbf{a}+\mathbf{w}\) leaves \(\sum t_i\mathbf{x}_i\) shifted by \(\mathbf{w}\) exactly when \(\sum t_i=1\) (otherwise origin-dependent scaling). Affine geometry has points but no distinguished origin.

**15.08** The horizontal direction: equivalence class of vectors \((t,0,0)\), \(t\ne0\) — ideal point where horizontal parallels meet (15.13).

**15.09** Homogeneous extension of affine map has last row \((0,\dots,0,1)\): it preserves hyperplane \(Z=0\) setwise, hence incidence among infinity points; parallels (meeting on \(Z=0\)) stay parallel.

**15.10** False: \(x+y=1\) line is affine, not linear (no origin). Subspaces are exactly affine subspaces with \(\mathbf0\) in them.

**15.11** \([1:2:3]=[2:4:6]\) (scale by 2): homogeneous coordinates unique only up to nonzero scalar.

**15.12** Direction \((1,-1)\), point \((0,1)\): \(\{(0,1)+t(1,-1)\}=\{(t,1-t)\}\) ✓.

**15.13** \(Y=Z,\ Y=2Z\Rightarrow Z=0\Rightarrow Y=0\); \(X=1\) representative: \(\boxed{[1:0:0]}\) ✓ common point.

**15.14** Dot \(=1\), norms \(1,\sqrt2\): \(\cos\theta=1/\sqrt2\), \(\boxed{\theta=45^\circ}\).

**15.15** \(0.3(2,0)+0.7(0,2)=(0.6,1.4)\); sum \(2.0\) ✓ on line (affine combination, coeffs sum to 1).

**15.16** Divide by 3: \([1:2:1]\): affine \(\boxed{(1,2)}\).

**15.17** \([0:1:0]\) (class of \((0,t,0)\)): vertical direction.

**15.18** \(\|(\mathbf{x}+\mathbf{b})-(\mathbf{y}+\mathbf{b})\|=\|\mathbf{x}-\mathbf{y}\|\): translation is an isometry (Chapter 16).

**15.19** Affine plane dimension 2, direction \(W=\{(x,y,0)\}\) (\(z=0\) plane).

**15.20** A projective line is \(aX+bY+cZ=0\) in homogeneous coordinates. On the chart \(Z\ne0\), writing \(x=X/Z,\ y=Y/Z\) gives the affine line \(ax+by+c=0\) (if \((a,b)\ne(0,0)\); the line \(Z=0\) itself has no chart points). The map is projection from the origin in \(\mathbb{R}^3\) to \(Z=1\): each ray meets \(Z=1\) at most once. Points of the line with \(Z=0\) (at most one unless the line is \(Z=0\)) are points at infinity — directions, invisible in the chart: the affine line loses that one ideal point. Projective transformations preserve lines because linear equations in representatives stay linear under invertible linear substitution.
