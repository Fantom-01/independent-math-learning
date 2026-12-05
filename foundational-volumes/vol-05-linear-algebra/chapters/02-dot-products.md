# 2. Length, Dot Products, and Angles

**Starting point:** Vectors, square roots, Pythagoras, and elementary cosine.

**Destination:** Calculate lengths and angles, recognise orthogonality, and split a vector into parallel and perpendicular parts.

## Readiness check

- **2.R1:** Calculate \(\sqrt{3^2+4^2}\).
- **2.R2:** Calculate (2,−1) − (−1,3).
- **2.R3:** What is \(\cos90^\circ\)?

Review square roots, coordinates, or right-triangle trigonometry if needed.

## 2.1 Length in any coordinate dimension

The Euclidean **norm**, or length, of v in \(\mathbb R^n\) is

\[
\|\mathbf v\|=\sqrt{v_1^2+\cdots+v_n^2}.
\]

For v = (3,4), the norm is 5. For (1,2,2), it is 3. Repeated use of Pythagoras extends the familiar plane formula to higher dimensions.

Distance between position vectors p and q is \(\|q-p\|\).

Length is nonnegative and zero only for the zero vector. Scaling satisfies \(\|c\mathbf v\|=|c|\|\mathbf v\|\). The absolute value is necessary: a reversed arrow has the same positive length.

### Worked example: a unit direction

A **unit vector** has norm 1. For nonzero v, divide by its norm:

\[
\widehat{\mathbf v}=\frac{\mathbf v}{\|\mathbf v\|}.
\]

For (3,4), this gives (3/5,4/5). Its squared norm is 9/25 + 16/25 = 1.

Normalising the zero vector is undefined because it would divide by zero.

## 2.2 The dot product measures alignment

For vectors in the same \(\mathbb R^n\):

\[
\mathbf u\cdot\mathbf v=u_1v_1+\cdots+u_nv_n.
\]

The result is a scalar, not a vector. The dot product is symmetric, additive in each input, and compatible with scalar multiplication.

Also \(\mathbf v\cdot\mathbf v=\|\mathbf v\|^2\). Do not take a square root when the squared length is what you need.

### Worked example: calculate before interpreting

For u = (1,2), v = (3,−1):

\[
\mathbf u\cdot\mathbf v=1(3)+2(-1)=1.
\]

Their norms are \(\sqrt5,\sqrt{10}\). For nonzero vectors,

\[
\mathbf u\cdot\mathbf v=\|\mathbf u\|\|\mathbf v\|\cos\theta,
\]

where \(0\le\theta\le180^\circ\) is the angle between them. Here \(\cos\theta=1/\sqrt{50}\), so \(\theta\approx81.87^\circ\).

The formula follows by applying the cosine rule to the triangle with sides u,v,u − v and expanding the squared norm of u − v. It is not a new unrelated definition of angle.

### Guided practice

- **2.G1:** Find u · v and the angle between u = (1,0) and v = (1,1).

## 2.3 Orthogonality includes a boundary case

Vectors are **orthogonal** when their dot product is zero. For two nonzero vectors this means a right angle.

For example, (2,1) · (1,−2) = 0.

The zero vector is orthogonal to every vector by this algebraic definition, although its geometric angle is undefined. Use the dot-product criterion rather than forcing an angle onto zero.

For nonzero vectors, a positive dot product means an acute angle, a negative one an obtuse angle.

:::figure dot-signs
With a fixed rightward vector, a positive horizontal component gives a positive dot product; a vertical vector gives zero; a leftward component gives a negative product.
:::

## 2.4 Projection onto one direction

Let u be nonzero. We want the part of v parallel to u. Write that part as cu and require the remainder v − cu to be orthogonal to u:

\[
(\mathbf v-c\mathbf u)\cdot\mathbf u=0.
\]

Expanding gives \(c=(v\cdot u)/(u\cdot u)\). Thus

\[
\operatorname{proj}_{\mathbf u}\mathbf v
=\frac{\mathbf v\cdot\mathbf u}{\mathbf u\cdot\mathbf u}\mathbf u.
\]

The coefficient c is not generally the projected vector's length. If u is unit length, c is the signed component along that unit direction.

### Worked example: project onto a diagonal

For v = (3,1), u = (1,1), the coefficient is 4/2 = 2. The projection is (2,2), and residual v − (2,2) = (1,−1).

Check: the residual dots with u to give zero. Also projection + residual = original.

:::figure projection-line
The projection (2,2) lies on the line spanned by (1,1). The residual from (2,2) to (3,1) is perpendicular to that line.
:::

### Guided practice

- **2.G2:** Project (4,2) onto u = (1,0). Find and check the perpendicular residual.

## 2.5 Length inequalities explain reliable bounds

The **Cauchy–Schwarz inequality** is

\[
|\mathbf u\cdot\mathbf v|\le\|\mathbf u\|\|\mathbf v\|.
\]

For nonzero vectors the angle formula makes this plausible because \(|\cos\theta|\le1\). An algebraic argument avoids dependence on a drawing: with nonzero u, choose \(c=(v\cdot u)/(u\cdot u)\). Expanding \(\|v-cu\|^2\ge0\) gives the inequality after rearrangement. If u = 0, both sides are zero.

Consequently,

\[
\|\mathbf u+\mathbf v\|\le\|\mathbf u\|+\|\mathbf v\|.
\]

This **triangle inequality** follows by squaring, using Cauchy–Schwarz on the cross term, then taking nonnegative square roots. Equality can occur, so a strict less-than sign would be wrong.

## 2.6 Similarity depends on the model

For nonzero vectors, **cosine similarity** is \((u\cdot v)/(\|u\|\|v\|)\). It compares directions while ignoring positive scale.

If coordinates measure unrelated features with incompatible units, the raw dot product may not represent useful similarity. Scaling one feature changes lengths and angles. Choosing units and feature weights is a modelling decision, not a cosmetic preprocessing step.

## Chapter summary

The norm measures length; the dot product produces a scalar alignment measure. Orthogonality is a zero dot product. Projection splits a vector into parallel and perpendicular parts, with nonzero-direction and unit conventions checked explicitly.

## Independent exercises

### A. Fluency

- **2.01:** Find the norm of (6,8).
- **2.02:** Find the norm of (2,−1,2).
- **2.03:** Calculate (2,3) · (4,−1).
- **2.04:** Are (3,1) and (1,−3) orthogonal?
- **2.05:** Normalise (0,−5).
- **2.06:** Find the distance between (1,2) and (4,6).

### B. Understanding

- **2.07:** Why is \(\|c v\|=|c|\|v\|\), not always \(c\|v\|\)?
- **2.08:** Can the zero vector be normalised?
- **2.09:** Distinguish a projection coefficient from a projected vector.

### C. Error analysis

- **2.10:** A learner divides (3,4) by 25 to obtain a unit vector. Correct the denominator.
- **2.11:** A learner uses \((v\cdot u)u\) as the projection onto arbitrary nonzero u. State the missing denominator and when it can be omitted.

### D. Applications

- **2.12:** A displacement is (3,0,4) metres. Find its length and unit direction.
- **2.13:** Find the cosine similarity between (1,1) and (2,2).
- **2.14:** Project (5,−2) onto the horizontal axis and find the residual.

### E. Transfer and review

- **2.15:** Project (3,1) onto (1,1).
- **2.16:** Find the angle between (1,0) and (−1,1).
- **2.17:** Show \(\|u+v\|^2=\|u\|^2+2u\cdot v+\|v\|^2\) by expansion.
- **2.18:** For u = (1,0), v = (0,1), compare \(\|u+v\|\) with \(\|u\|+\|v\|\).
- **2.19:** Give nonzero vectors attaining equality in Cauchy–Schwarz.

### F. Optional challenge

- **2.20:** Prove that the projection of v onto nonzero u is unchanged when u is replaced by au for any nonzero real a.

<!-- SOLUTIONS -->

**2.R1** \(\boxed5\).

**2.R2** \(\boxed{(3,-4)}\).

**2.R3** \(\boxed0\).

**2.G1** Dot product 1; norms 1 and \(\sqrt2\). Hence cosine \(1/\sqrt2\), giving \(\boxed{45^\circ}\).

**2.G2** Coefficient \(4/1=4\); projection \(\boxed{(4,0)}\), residual \(\boxed{(0,2)}\). The residual dot (1,0) is zero.

**2.01** \(\sqrt{36+64}=\boxed{10}\).

**2.02** \(\sqrt{4+1+4}=\boxed3\).

**2.03** \(8-3=\boxed5\).

**2.04** **Yes:** 3 − 3 = 0.

**2.05** Norm 5, so \(\boxed{(0,-1)}\).

**2.06** Difference (3,4) has norm \(\boxed5\).

**2.07** Norms cannot be negative. A negative scalar reverses direction without creating negative length.

**2.08** **No:** its norm is zero, so the required division is undefined.

**2.09** The coefficient is a scalar multiplying the direction vector. The projection is that scalar times the vector.

**2.10** Divide by norm \(\boxed5\), yielding (3/5,4/5). Dividing by squared norm does not give unit length here.

**2.11** Use \(\boxed{u\cdot u}\). It may be omitted when u has norm 1.

**2.12** Length \(\boxed5\) metres; unit direction \(\boxed{(3/5,0,4/5)}\).

**2.13** \(4/(\sqrt2\sqrt8)=\boxed1\). They have the same direction.

**2.14** Projection \(\boxed{(5,0)}\); residual \(\boxed{(0,-2)}\).

**2.15** Coefficient 4/2 = 2, so \(\boxed{(2,2)}\).

**2.16** Cosine \(-1/\sqrt2\), hence \(\boxed{135^\circ}\).

**2.17** Expand \((u+v)\cdot(u+v)\). Bilinearity gives u · u + u · v + v · u + v · v; symmetry combines the middle terms.

**2.18** \(\sqrt2<2\). The inequality is strict for these perpendicular nonzero vectors.

**2.19** For example u = (1,0), v = (3,0): both sides equal 3.

**2.20** The new expression is \(\frac{v\cdot(au)}{(au)\cdot(au)}(au)=\frac{a}{a^2}a\frac{v\cdot u}{u\cdot u}u\), the original projection. The cancellations are valid because a and u are nonzero.
