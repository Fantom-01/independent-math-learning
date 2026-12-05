# 15. Symmetric Matrices and Quadratic Forms

**Starting point:** Eigenvectors, orthogonality, and matrix products.

**Destination:** Use orthogonal diagonalization, classify quadratic forms, and connect eigen-directions with data variation.

## Readiness check

- **15.R1:** Transpose \(\begin{pmatrix}2&1\\1&3\end{pmatrix}\).
- **15.R2:** Find the dot product of (1,1) and (1,−1).
- **15.R3:** Expand \((x+y)^2\).

Review Chapters 12–13 if needed.

## 15.1 Symmetry produces a stronger eigenvalue theory

A real square matrix is **symmetric** if Aᵀ = A. Its entries mirror across the diagonal.

The real **spectral theorem** states:

> Every real symmetric n-by-n matrix has an orthonormal basis of real eigenvectors. Equivalently, \(A=Q\Lambda Q^T\), where Q is orthogonal and Λ is real diagonal.

This holds even with repeated eigenvalues. It is stronger than the generic diagonalization criterion: symmetry guarantees the required basis exists.

**Proof status:** We use the full finite-dimensional existence theorem without proving it here. Its usual proofs need a careful argument about extrema on a sphere or an equivalent deeper result. We do prove the orthogonality calculation below and verify our concrete examples directly.

If Au = λu and Av = μv for symmetric A, then

\[
\lambda u^Tv=(Au)^Tv=u^TA^Tv=u^TAv=\mu u^Tv.
\]

For λ ≠ μ this forces uᵀv = 0. Thus distinct eigenspaces are perpendicular. Within a repeated eigenspace, choose an orthonormal basis.

### Worked example: rotate to independent directions

Let \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\). The characteristic equation is (2 − λ)² − 1 = 0, so λ = 3,1.

Corresponding orthonormal eigenvectors are

\[
q_1=\frac1{\sqrt2}(1,1),\qquad
q_2=\frac1{\sqrt2}(1,-1).
\]

Putting them into Q gives \(Q^TAQ=\operatorname{diag}(3,1)\), or \(A=Q\operatorname{diag}(3,1)Q^T\).

The diagonal basis separates stretching along two perpendicular directions.

### Guided practice

- **15.G1:** Find an orthonormal eigenbasis of \(\begin{pmatrix}4&0\\0&-2\end{pmatrix}\), and write Q,Λ.

## 15.2 Quadratic forms encode squared-direction costs

A **quadratic form** is

\[
q(x)=x^TAx.
\]

For symmetric 2-by-2 A,

\[
q(x,y)=a_{11}x^2+2a_{12}xy+a_{22}y^2.
\]

The factor 2 matters because off-diagonal contributions occur twice.

The expression 2x² + 2xy + 2y² corresponds to the worked-example matrix, not to off-diagonal entries 2.

Any real square matrix produces the same quadratic form as its symmetric part \((A+A^T)/2\). Indeed xᵀAx is a scalar, equal to its transpose xᵀAᵀx; average the two expressions.

## 15.3 Eigen-coordinates remove cross terms

Set x = Qz in the spectral decomposition. Then

\[
x^TAx=z^T\Lambda z=\sum_i\lambda_i z_i^2.
\]

For the worked example,

\[
z_1=(x+y)/\sqrt2,\quad z_2=(x-y)/\sqrt2,
\qquad q=3z_1^2+z_2^2.
\]

The level set q = 1 is an ellipse with principal-axis radii \(1/\sqrt3\) and 1.

:::figure quadratic-ellipse
The ellipse 2x² + 2xy + 2y² = 1 is aligned with the perpendicular eigen-directions (1,1) and (1,−1), not the original coordinate axes.
:::

A diagonal form makes geometric features visible that cross terms hide.

## 15.4 Positive, negative, semidefinite, or indefinite

For symmetric A:

- **Positive definite:** xᵀAx > 0 for every nonzero x.
- **Positive semidefinite:** xᵀAx ≥ 0 for every x.
- **Negative definite/semidefinite:** the corresponding reversed inequalities.
- **Indefinite:** the form takes both positive and negative values.

The spectral theorem makes the classification exact:

- All eigenvalues positive ⇔ positive definite.
- All eigenvalues nonnegative ⇔ positive semidefinite.
- Both positive and negative eigenvalues ⇔ indefinite.

Positive semidefinite includes positive definite under these definitions. A zero eigenvalue in a semidefinite form gives a nonzero direction of zero cost.

### Worked example: determinant alone is insufficient

diag(−1,−1) has determinant +1, but xᵀAx is negative for nonzero x. A positive determinant does not imply positive definiteness.

For symmetric 2-by-2 \(A=\begin{pmatrix}a&b\\b&d\end{pmatrix}\), a convenient criterion is a > 0 and ad − b² > 0. Completing the square gives

\[
ax^2+2bxy+dy^2
=a(x+by/a)^2+\frac{ad-b^2}{a}y^2.
\]

Both coefficients are positive exactly under the stated conditions.

### Guided practice

- **15.G2:** Classify diag(2,0) and diag(2,−1). Give vectors demonstrating any zero or negative values.

## 15.5 AᵀA is always positive semidefinite

For any real rectangular A,

\[
x^TA^TAx=\|Ax\|^2\ge0.
\]

It is positive definite exactly when A has independent columns. This connects least-squares uniqueness with quadratic-form geometry.

For an objective \(\|Ax-b\|^2\), expanding gives

\[
x^TA^TAx-2x^TA^Tb+b^Tb.
\]

The first term describes curvature in coefficient directions. A kernel direction contributes no change to the fit; a nearly invisible direction can make coefficients sensitive.

No differentiation is required for these identities or the projection proof of least squares.

## 15.6 Data directions without a statistics prerequisite

Place observations in rows of a data matrix X. Subtract each column's mean first to obtain centred rows. Define the **scatter matrix**

\[
S=X^TX.
\]

For a unit direction v, the squared projected-coordinate total is

\[
\|Xv\|^2=v^TSv.
\]

Write v in S's orthonormal eigenbasis. Since its squared coordinates sum to 1, \(v^TSv=\sum_i\lambda_i z_i^2\) is at most the largest eigenvalue. Equality is attained at a corresponding unit eigenvector.

Thus a leading eigenvector gives a direction of maximum squared spread. This is the core of **principal component analysis**. Dividing S by a common positive normalisation constant does not change its eigenvectors.

Centring matters, and differently scaled features can dominate. Maximum spread does not automatically mean maximum usefulness, fairness, or predictive value.

## Chapter summary

Symmetry guarantees an orthonormal real eigenbasis. Eigen-coordinates simplify quadratic forms and classify directional signs. AᵀA links squared error, least squares, and data directions, while proof status and modelling choices remain explicit.

## Independent exercises

### A. Fluency

- **15.01:** Is \(\begin{pmatrix}1&2\\2&3\end{pmatrix}\) symmetric?
- **15.02:** Write the quadratic form for \(\begin{pmatrix}3&2\\2&4\end{pmatrix}\).
- **15.03:** Write the symmetric matrix for x² + 6xy + 2y².
- **15.04:** Classify diag(3,1).
- **15.05:** Classify diag(3,0).
- **15.06:** Classify diag(3,−1).

### B. Understanding

- **15.07:** What does symmetry guarantee that arbitrary real matrices lack?
- **15.08:** Why does an off-diagonal entry contribute twice in a quadratic form?
- **15.09:** Why is AᵀA always positive semidefinite?

### C. Error analysis

- **15.10:** A learner represents 2xy using both off-diagonal entries 2. Correct them.
- **15.11:** A learner infers positive definiteness from positive determinant alone. Give a counterexample.

### D. Applications

- **15.12:** Find the principal-axis radii of 4x² + y² = 1.
- **15.13:** For scatter matrix diag(9,1), which unit direction maximises squared projected spread?
- **15.14:** Why should centring and feature units be considered before interpreting principal directions?

### E. Transfer and review

- **15.15:** Find eigenvalues of \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\).
- **15.16:** Give an orthonormal eigenbasis for it.
- **15.17:** Use completing the square to show 2x² + 2xy + 2y² is positive for every nonzero (x,y).
- **15.18:** Prove a symmetric matrix's eigenvectors with distinct eigenvalues are orthogonal.
- **15.19:** Is diag(−2,−3) positive definite, negative definite, or indefinite?

### F. Optional challenge

- **15.20:** Prove \(x^TAx=x^T(A+A^T)x/2\) for every real square A and compatible real x.

<!-- SOLUTIONS -->

**15.R1** It is unchanged: \(\boxed{\begin{pmatrix}2&1\\1&3\end{pmatrix}}\).

**15.R2** \(\boxed0\).

**15.R3** \(\boxed{x^2+2xy+y^2}\).

**15.G1** Choose standard unit vectors, so \(\boxed{Q=I_2,\ \Lambda=\operatorname{diag}(4,-2)}\).

**15.G2** diag(2,0) is positive semidefinite but not definite: (0,1) has value zero. diag(2,−1) is indefinite: (1,0) gives 2 and (0,1) gives −1.

**15.01** **Yes**, its transpose agrees with it.

**15.02** \(\boxed{3x^2+4xy+4y^2}\).

**15.03** \(\boxed{\begin{pmatrix}1&3\\3&2\end{pmatrix}}\).

**15.04** **Positive definite**, because both eigenvalues are positive.

**15.05** **Positive semidefinite, not definite**, due to the zero eigenvalue.

**15.06** **Indefinite**, with both positive and negative eigendirections.

**15.07** An orthonormal basis of real eigenvectors, hence orthogonal diagonalization.

**15.08** The terms from positions (1,2) and (2,1) are a₁₂xy and a₂₁yx; symmetry makes them equal.

**15.09** Its quadratic form is \(\|Ax\|^2\), which cannot be negative.

**15.10** Use \(\boxed1\) in each off-diagonal position.

**15.11** \(-I_2\) has determinant 1 but quadratic form −x² − y², negative away from zero.

**15.12** \(\boxed{1/2}\) horizontally and \(\boxed1\) vertically.

**15.13** \(\boxed{(1,0)}\) or its negative. For unit v, \(9v_1^2+v_2^2\le9\).

**15.14** Uncentred data include displacement of the mean from the origin, and changing units changes squared spread and the dominant directions.

**15.15** \(\boxed{3,1}\).

**15.16** \(\boxed{(1,1)/\sqrt2,\ (1,-1)/\sqrt2}\).

**15.17** \(2(x+y/2)^2+(3/2)y^2\). Both terms are nonnegative; both vanish only at x = y = 0.

**15.18** Symmetry gives \(\lambda u^Tv=(Au)^Tv=u^TAv=\mu u^Tv\). Since λ ≠ μ, uᵀv = 0.

**15.19** **Negative definite**, since both eigenvalues are negative.

**15.20** The scalar xᵀAx equals its transpose xᵀAᵀx. Averaging these equal scalars gives the identity.
