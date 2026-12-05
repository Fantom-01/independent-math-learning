# 6. Linear Transformations and Geometry

**Starting point:** Matrix multiplication, vectors, and functions.

**Destination:** Recognise linearity, build a matrix from transformed coordinate directions, and interpret composition, shear, reflection, and rotation.

## Readiness check

- **6.R1:** Multiply \(\begin{pmatrix}2&0\\0&3\end{pmatrix}(1,2)\).
- **6.R2:** Find the images of (1,0) and (0,1) under T(x,y) = (x + y,y).
- **6.R3:** What does \(g\circ f\) do first?

Review Chapters 1 and 5 if needed.

## 6.1 Linearity preserves combinations

A map \(T:\mathbb R^n\to\mathbb R^m\) is **linear** when

\[
T(u+v)=T(u)+T(v),\qquad T(cu)=cT(u)
\]

for every allowed u,v and real c. Equivalently, it preserves all linear combinations.

Every matrix map T(x) = Ax is linear by distributivity. Conversely, every such finite-coordinate linear map has a matrix, as we will construct.

A linear map sends zero to zero: \(T(0)=T(0\cdot u)=0T(u)=0\).

This is a necessary test, not a sufficient one. The map T(x) = x² fixes zero but is not linear because T(1 + 1) = 4 whereas T(1) + T(1) = 2.

### Worked example: an affine shift is not linear

T(x,y) = (x + 2,y) sends zero to (2,0), so is not linear. It is **affine**, a linear transformation followed by a translation.

In ordinary graphing language “linear function” sometimes includes y = ax + b. In linear algebra, the map x ↦ ax + b is linear only when b = 0.

### Guided practice

- **6.G1:** Which maps are linear: (a) T(x,y) = (2x − y,3y); (b) S(x,y) = (x,y + 1)? Justify.

## 6.2 The images of coordinate directions determine the map

Let e₁ = (1,0), e₂ = (0,1). Since (x,y) = xe₁ + ye₂,

\[
T(x,y)=xT(e_1)+yT(e_2).
\]

Therefore the matrix's columns are T(e₁),T(e₂). In \(\mathbb R^n\), use all n standard coordinate vectors.

### Worked example: construct a shear

If T(e₁) = (1,0) and T(e₂) = (1,1), then

\[
A=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad T(x,y)=(x+y,y).
\]

Horizontal lines remain horizontal; each point shifts horizontally by its height.

:::figure shear-square
A shear sends the unit square to a parallelogram. The transformed coordinate arrows become the columns (1,0) and (1,1).
:::

The origin is fixed. Lengths and right angles generally are not. “Linear” does not mean “rigid”.

## 6.3 Familiar geometric matrices

| Transformation in the plane | Matrix |
|---|---|
| Scale coordinates by a,b | \(\begin{pmatrix}a&0\\0&b\end{pmatrix}\) |
| Reflect in horizontal axis | \(\begin{pmatrix}1&0\\0&-1\end{pmatrix}\) |
| Exchange x and y | \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\) |
| Project onto horizontal axis | \(\begin{pmatrix}1&0\\0&0\end{pmatrix}\) |
| Rotate counterclockwise by \(\theta\) | \(\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}\) |

The rotation columns are the rotated unit coordinate directions. At \(90^\circ\), the matrix is \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\), taking (x,y) to (−y,x).

Projection loses the vertical component. Reflection reverses one direction but does not lose information.

:::figure rotation-projection
A quarter-turn preserves lengths and retains both coordinates. Projection onto an axis collapses distinct points and cannot be undone.
:::

## 6.4 Composition order changes the geometry

Let S scale the horizontal coordinate by 2 and R rotate counterclockwise by \(90^\circ\).

\[
RS=\begin{pmatrix}0&-1\\2&0\end{pmatrix},\qquad
SR=\begin{pmatrix}0&-2\\1&0\end{pmatrix}.
\]

On (1,0), RS gives (0,2); SR gives (0,1). Scaling before rotation affects a different physical direction from scaling after it.

To describe “first S, then R”, write RS, not SR.

### Guided practice

- **6.G2:** Reflect (2,3) in the horizontal axis, then rotate it counterclockwise by \(90^\circ\). Compare with doing those operations in reverse order.

## 6.5 Images of lines and grids

A line through the origin with direction v consists of tv. Its image is tT(v), another such line if T(v) ≠ 0, or just zero if T(v) = 0.

An arbitrary line p + tv maps to T(p) + tT(v). Thus linear maps send lines to lines **or points**. Saying “always to lines” would miss collapse.

A grid helps show what a matrix does globally, but the proof comes from linearity, not a finite number of drawn lines.

Parallel directions remain parallel or collapse. Lengths, angles, and areas require additional conditions developed later.

## 6.6 Translations with an extra coordinate

Plane translation by (a,b) is not a linear map on \(\mathbb R^2\), but graphics can encode it using homogeneous coordinates:

\[
\begin{pmatrix}1&0&a\\0&1&b\\0&0&1\end{pmatrix}
\begin{pmatrix}x\\y\\1\end{pmatrix}
=\begin{pmatrix}x+a\\y+b\\1\end{pmatrix}.
\]

This is a linear map on the three-coordinate ambient space. The slice with last coordinate 1 represents plane positions and is not itself a vector subspace.

Represent a displacement as (dx,dy,0); the translation terms then disappear, as they should. This separates moving points from changing directions.

## Chapter summary

Linearity preserves combinations and fixes zero, but fixing zero alone is not enough. Columns are images of standard coordinate directions. Matrix products encode ordered composition; collapse, distortion, and translation must not be confused with rigid motion.

## Independent exercises

### A. Fluency

- **6.01:** Find the matrix of T(x,y) = (3x,−y).
- **6.02:** Apply the quarter-turn matrix to (3,−2).
- **6.03:** Reflect (−1,4) in the horizontal axis.
- **6.04:** Project (5,7) onto the horizontal axis.
- **6.05:** Find the matrix with T(e₁) = (2,1), T(e₂) = (−1,3).
- **6.06:** Apply the shear T(x,y) = (x + y,y) to (2,3).

### B. Understanding

- **6.07:** Why does knowing T(e₁),T(e₂) determine a linear plane map?
- **6.08:** Why does fixing zero not prove linearity?
- **6.09:** Why can a line collapse to a point?

### C. Error analysis

- **6.10:** A learner calls T(x,y) = (x + 1,y) linear. Refute it.
- **6.11:** A learner writes AB for “first A, then B”. Correct the order.

### D. Applications

- **6.12:** Write a 3-by-3 homogeneous-coordinate matrix translating by (2,−3).
- **6.13:** Apply that translation to position (4,5,1).
- **6.14:** Apply it to direction (4,5,0). Explain the difference.

### E. Transfer and review

- **6.15:** Find the matrix reflecting across the line y = x.
- **6.16:** Apply a horizontal scale by 2, then a quarter-turn, to (1,1).
- **6.17:** Find the image of the line t(0,1) under horizontal-axis projection.
- **6.18:** Prove a linear map sends p + tv to T(p) + tT(v).
- **6.19:** Give a linear map that changes lengths but preserves the origin.

### F. Optional challenge

- **6.20:** Prove that a linear map is determined by its values on the n standard coordinate vectors of \(\mathbb R^n\).

<!-- SOLUTIONS -->

**6.R1** \(\boxed{(2,6)}\).

**6.R2** \(\boxed{(1,0),(1,1)}\).

**6.R3** It applies f first, then g.

**6.G1** (a) **Linear**, with matrix \(\begin{pmatrix}2&-1\\0&3\end{pmatrix}\). (b) **Not linear**, since it sends zero to (0,1).

**6.G2** Reflection gives (2,−3), then rotation gives \(\boxed{(3,2)}\). Reverse order: rotate to (−3,2), reflect to \(\boxed{(-3,-2)}\).

**6.01** \(\boxed{\begin{pmatrix}3&0\\0&-1\end{pmatrix}}\).

**6.02** (x,y) ↦ (−y,x), so \(\boxed{(2,3)}\).

**6.03** \(\boxed{(-1,-4)}\).

**6.04** \(\boxed{(5,0)}\).

**6.05** Place images as columns: \(\boxed{\begin{pmatrix}2&-1\\1&3\end{pmatrix}}\).

**6.06** \(\boxed{(5,3)}\).

**6.07** Every vector is xe₁ + ye₂; linearity forces the corresponding combination of their images.

**6.08** T(x) = x² is a counterexample: it fixes zero but does not preserve sums.

**6.09** If the line's direction v satisfies T(v) = 0, all p + tv map to the single point T(p).

**6.10** T(0,0) = (1,0), contradicting the necessary zero-image property.

**6.11** \(\boxed{BA}\), since B acts on A's output.

**6.12** \(\boxed{\begin{pmatrix}1&0&2\\0&1&-3\\0&0&1\end{pmatrix}}\).

**6.13** \(\boxed{(6,2,1)}\).

**6.14** \(\boxed{(4,5,0)}\). A translation changes positions but not displacements.

**6.15** \(\boxed{\begin{pmatrix}0&1\\1&0\end{pmatrix}}\).

**6.16** (1,1) → (2,1) → \(\boxed{(-1,2)}\).

**6.17** Every vector maps to zero, so the image is the single point \(\boxed{\mathbf0}\).

**6.18** Apply additivity to T(p + tv), then homogeneity to T(tv).

**6.19** For example T(x,y) = (2x,2y), which doubles every length.

**6.20** Write \(x=\sum_jx_je_j\). Linearity gives \(T(x)=\sum_jx_jT(e_j)\). The right side uses only the specified images, so any two linear maps agreeing on those images agree everywhere.
