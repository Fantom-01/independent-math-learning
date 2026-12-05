# 13. Orthonormal Bases and Orthogonal Projection

**Starting point:** Dot products, subspaces, bases, and transpose.

**Destination:** Build perpendicular unit directions, project onto a subspace, and factor an independent-column matrix as QR.

## Readiness check

- **13.R1:** Are (1,1) and (1,−1) orthogonal?
- **13.R2:** Normalise (3,0).
- **13.R3:** What is the projection of (2,5) onto the horizontal axis?

Review Chapter 2 if needed.

## 13.1 Orthonormal means two things

A list is **orthogonal** if distinct vectors have dot product zero. It is **orthonormal** if, additionally, every vector has norm 1.

Nonzero orthogonal vectors are automatically independent: dot a zero combination with vᵢ. Every other term vanishes, leaving \(c_i\|v_i\|^2=0\), hence cᵢ = 0.

If q₁,…,qᵣ form an orthonormal basis for W and v belongs to W, then its coefficients are simply

\[
v=\sum_{j=1}^r(q_j^Tv)q_j.
\]

To see this, dot its basis representation with each qᵢ. Orthogonality removes the cross terms and unit length removes the denominator.

## 13.2 Project onto several directions

For any v in the ambient space, define

\[
p=\sum_{j=1}^r(q_j^Tv)q_j,\qquad e=v-p.
\]

Then p is in W and e is orthogonal to every qⱼ, hence to every vector of W.

The set of all vectors orthogonal to W is its **orthogonal complement**, \(W^\perp\). We have split v into a component in W and one in \(W^\perp\).

### Worked example: a plane in three dimensions

Let q₁ = (1,1,0)/√2 and q₂ = (0,0,1). These form an orthonormal basis of W = {(a,a,b)}.

For v = (3,1,2), the coefficients are 4/√2 and 2. Thus

\[
p=(2,2,2),\qquad e=(1,-1,0).
\]

The residual is perpendicular to both basis vectors. Projection + residual recovers v.

:::figure subspace-projection
The residual joins the projected point to the original vector and is perpendicular to the target subspace. The diagram illustrates the decomposition; exact coordinates are checked algebraically.
:::

### Guided practice

- **13.G1:** Project (2,−1,4) onto the xy-plane using e₁,e₂. Find the orthogonal residual.

## 13.3 Why the projection is the closest point

For any other w in W,

\[
v-w=(v-p)+(p-w).
\]

The two terms are orthogonal, so

\[
\|v-w\|^2=\|v-p\|^2+\|p-w\|^2\ge\|v-p\|^2.
\]

Equality holds only when w = p. This proves unique closest-point projection, not merely a convenient decomposition.

The relevant distance is Euclidean. Other error criteria can give different best approximations.

## 13.4 Projection matrices

Put orthonormal qⱼ into columns of an n-by-r matrix Q. Then \(Q^TQ=I_r\), and

\[
p=QQ^Tv,\qquad P=QQ^T.
\]

P is symmetric and **idempotent**: P² = P. Projecting a second time changes nothing.

If r < n, QQᵀ is not Iₙ. QᵀQ = I does not permit reversing the factors.

For the line span{(1,1)},

\[
P=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\]

If Q is square and orthonormal, it is an **orthogonal matrix** and Q⁻¹ = Qᵀ. Such a map preserves dot products and lengths:

\[
(Qu)^T(Qv)=u^TQ^TQv=u^Tv.
\]

Reflections as well as rotations are orthogonal; determinant need not be +1.

## 13.5 Gram–Schmidt removes old directions

Given independent a₁,…,aᵣ, build an orthonormal list:

1. Set u₁ = a₁ and q₁ = u₁/‖u₁‖.
2. From a₂ subtract its projection onto q₁, then normalise.
3. From each new aⱼ subtract projections onto all earlier q's, then normalise the residual.

In symbols:

\[
u_j=a_j-\sum_{i<j}(q_i^Ta_j)q_i,\qquad
q_j=u_j/\|u_j\|.
\]

Each residual is perpendicular to the earlier directions. Independence ensures it is nonzero in exact arithmetic; otherwise the new input was already in their span.

### Worked example

Take a₁ = (1,1), a₂ = (1,0). First q₁ = (1,1)/√2. Subtracting the projection of a₂ gives

\[
u_2=(1,0)-(1/2,1/2)=(1/2,-1/2).
\]

Normalise to q₂ = (1,−1)/√2. The new basis spans the same plane but makes coordinates easier to calculate.

:::figure gram-schmidt
Subtract the component of the second vector along the first. The remainder supplies a new perpendicular direction; normalisation changes its length, not its span.
:::

### Guided practice

- **13.G2:** Apply Gram–Schmidt to a₁ = (1,0), a₂ = (1,2).

## 13.6 QR records the same construction

For A with independent columns, Gram–Schmidt gives

\[
A=QR,
\]

where Q has orthonormal columns and R is square upper triangular with nonzero diagonal. In this convention each diagonal entry is the positive residual norm.

For the worked example,

\[
Q=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad
R=\begin{pmatrix}\sqrt2&1/\sqrt2\\0&1/\sqrt2\end{pmatrix}.
\]

Column j of A is expressed using q₁,…,qⱼ, which explains the upper triangular shape. Also R = QᵀA.

QR is useful for least squares. In floating-point software, Householder reflections or modified Gram–Schmidt are generally preferable to the simplest classical implementation; near dependence can spoil computed orthogonality.

## Chapter summary

Orthonormal bases turn coefficients into dot products. Projection is a unique closest-point decomposition. Gram–Schmidt constructs perpendicular directions, while QR records their coefficients and supports stable solving methods.

## Independent exercises

### A. Fluency

- **13.01:** Normalise (1,1).
- **13.02:** Is ((1,0),(0,2)) orthonormal?
- **13.03:** Project (3,4,5) onto the xy-plane.
- **13.04:** Find its residual.
- **13.05:** For q = (1,0), compute \(qq^T\).
- **13.06:** What is P² when P is an orthogonal projection?

### B. Understanding

- **13.07:** Why are nonzero orthogonal vectors independent?
- **13.08:** Why does QᵀQ = I not generally imply QQᵀ = I?
- **13.09:** Why is the projection the closest point in its subspace?

### C. Error analysis

- **13.10:** A learner calls (2,0),(0,3) orthonormal. Correct the terminology.
- **13.11:** Gram–Schmidt produces a zero residual. A learner divides by its norm. Explain the mistake and what zero means.

### D. Applications

- **13.12:** Project (5,1) onto the line span{(1,1)}.
- **13.13:** Find the distance from (5,1) to that line.
- **13.14:** Does reflection in the horizontal axis preserve lengths? Is it orthogonal?

### E. Transfer and review

- **13.15:** Apply Gram–Schmidt to (1,1),(1,0).
- **13.16:** Find a basis of the orthogonal complement of span{(1,1)} in the plane.
- **13.17:** Verify P² = P for \(P=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}\).
- **13.18:** Prove Qᵀ is the inverse of a square orthogonal Q.
- **13.19:** In a thin QR factorisation of a 5-by-3 independent-column matrix, state Q and R dimensions.

### F. Optional challenge

- **13.20:** Prove \(\ker P=W^\perp\) for orthogonal projection P onto W.

<!-- SOLUTIONS -->

**13.R1** **Yes**, 1 − 1 = 0.

**13.R2** \(\boxed{(1,0)}\).

**13.R3** \(\boxed{(2,0)}\).

**13.G1** Projection \(\boxed{(2,-1,0)}\); residual \(\boxed{(0,0,4)}\), perpendicular to both coordinate directions.

**13.G2** q₁ = (1,0). Subtract its projection from a₂: (1,2) − (1,0) = (0,2). Normalise to \(\boxed{q_2=(0,1)}\).

**13.01** \(\boxed{(1/\sqrt2,1/\sqrt2)}\).

**13.02** **No.** They are orthogonal, but the second has norm 2.

**13.03** \(\boxed{(3,4,0)}\).

**13.04** \(\boxed{(0,0,5)}\).

**13.05** \(\boxed{\begin{pmatrix}1&0\\0&0\end{pmatrix}}\).

**13.06** \(\boxed P\).

**13.07** Dotting a zero combination with each vector isolates its coefficient times a positive squared norm.

**13.08** For a tall Q, QQᵀ acts on a larger space and projects onto only the column space. For example Q = (1,0)ᵀ gives diag(1,0).

**13.09** Orthogonality gives \(\|v-w\|^2=\|v-p\|^2+\|p-w\|^2\). The added term is nonnegative and vanishes only at p.

**13.10** They are **orthogonal**, not normalised.

**13.11** Zero cannot be normalised. It means that input column was already in the earlier columns' span in exact arithmetic.

**13.12** Coefficient 6/2 = 3; projection \(\boxed{(3,3)}\).

**13.13** Residual (2,−2) has norm \(\boxed{2\sqrt2}\).

**13.14** **Yes to both.** Matrix diag(1,−1) satisfies QᵀQ = I.

**13.15** \(\boxed{q_1=(1,1)/\sqrt2,\ q_2=(1,-1)/\sqrt2}\), obtained by subtracting (1/2,1/2) from the second vector and normalising.

**13.16** \(\boxed{\{(1,-1)\}}\), because x + y = 0 characterises perpendicular vectors.

**13.17** The all-ones 2-by-2 matrix squares to twice itself, so \(P^2=(1/4)2\begin{pmatrix}1&1\\1&1\end{pmatrix}=P\).

**13.18** QᵀQ = I gives independent columns, so square Q is invertible. Multiply on the right by Q⁻¹ to get Qᵀ = Q⁻¹, hence also QQᵀ = I.

**13.19** \(\boxed{Q:5\text{ by }3,\ R:3\text{ by }3}\).

**13.20** If v is orthogonal to W, all its orthonormal-basis dot products are zero, so Pv = 0. Conversely, if Pv = 0, the decomposition v − Pv is perpendicular to W, so v itself is in \(W^\perp\).
