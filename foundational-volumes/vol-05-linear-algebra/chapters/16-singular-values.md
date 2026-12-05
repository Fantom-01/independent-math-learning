# 16. Singular Values, Approximation, and Reliable Computing

**Starting point:** Eigenvalues, orthonormal bases, least squares, and symmetric matrices.

**Destination:** Interpret rectangular maps through perpendicular directions, understand low-rank approximation, and distinguish exact structure from numerical reliability.

## Readiness check

- **16.R1:** What size is AᵀA for a 3-by-2 matrix A?
- **16.R2:** Why are its eigenvalues nonnegative?
- **16.R3:** What does an orthogonal matrix do to lengths?

Review Chapters 13–15 if needed.

## 16.1 A decomposition for every real matrix

Eigenvalue decomposition applies to square matrices and may not provide a real eigenbasis. The **singular value decomposition**, or **SVD**, works for every real m-by-n matrix:

\[
A=U\Sigma V^T.
\]

Here U is m-by-m orthogonal, V is n-by-n orthogonal, and Σ is an m-by-n diagonal-shaped matrix. Its nonnegative diagonal entries are the **singular values**, conventionally sorted largest first.

If rank A = r, exactly r singular values are positive. The remaining \(\min(m,n)-r\) are zero.

Read right to left:

1. Vᵀ expresses input in perpendicular unit directions.
2. Σ stretches, shrinks, or kills those coordinates.
3. U expresses the result in perpendicular output directions.

U,V can include reflections, not just rotations. Rectangular Σ changes coordinate dimension as well as scaling.

:::figure svd-circle
The transformed circle becomes an ellipse. Its principal semiaxis lengths are the singular values 3 and 1; perpendicular input and output directions need not be the same.
:::

## 16.2 Where the singular directions come from

By the spectral theorem, symmetric positive semidefinite AᵀA has an orthonormal eigenbasis vᵢ with eigenvalues σᵢ² ≥ 0.

For each positive σᵢ, define

\[
u_i=Av_i/\sigma_i.
\]

These output vectors are orthonormal:

\[
u_i^Tu_j=\frac{v_i^TA^TAv_j}{\sigma_i\sigma_j},
\]

which is 0 for i ≠ j and 1 for i = j. If σᵢ = 0, then \(\|Av_i\|^2=0\), so Avᵢ = 0.

Complete the positive-output list to an orthonormal basis of the output space. These directions produce the stated U,Σ,V.

Thus SVD existence follows from the spectral theorem and orthonormal basis extension. We have not smuggled in the assumption that A itself is diagonalizable.

## 16.3 Work a rectangular example

For

\[
A=\begin{pmatrix}3&0\\0&1\\0&0\end{pmatrix},
\qquad A^TA=\begin{pmatrix}9&0\\0&1\end{pmatrix},
\]

singular values are 3 and 1. Choose U = I₃, V = I₂, Σ = A.

The map sends (x,y) to (3x,y,0). It is injective, but its outputs occupy only a plane in \(\mathbb R^3\). Both singular values are positive even though A is not onto \(\mathbb R^3\).

### Worked example: a rank-one matrix with mixed inputs

Let \(B=\begin{pmatrix}1&1\\0&0\end{pmatrix}\). Then

\[
B^TB=\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\]

Its eigenvalues are 2 and 0, so singular values are √2 and 0. Choose v₁ = (1,1)/√2, v₂ = (1,−1)/√2, and u₁ = (1,0).

The rank-one outer-product formula is

\[
B=\sqrt2\,u_1v_1^T.
\]

Inputs along v₂ disappear. Inputs along v₁ stretch by √2 and emerge along u₁. Eigenvectors and singular vectors are not interchangeable concepts.

### Guided practice

- **16.G1:** Find singular values of diag(−4,2). Why is the first singular value positive despite a negative diagonal entry?

## 16.4 SVD separates a matrix into simple pieces

Writing only positive singular directions gives

\[
A=\sum_{i=1}^r\sigma_i u_iv_i^T.
\]

Each term has rank one. Keeping only the first k terms gives a rank-at-most-k approximation \(A_k\).

The **Frobenius norm** is the square root of the sum of all squared entries. The **matrix 2-norm** is \(\|A\|_2=\max_{\|x\|=1}\|Ax\|\), equal to the largest singular value.

For k < r,

\[
\|A-A_k\|_F=\sqrt{\sum_{i>k}\sigma_i^2},
\qquad
\|A-A_k\|_2=\sigma_{k+1}.
\]

The discarded orthogonal pieces give these error formulas.

**Best-approximation theorem:** This truncated SVD achieves the smallest error among all matrices of rank at most k in either of these norms. We use this optimality theorem without a full proof. The explicit errors above are not being presented as a proof of that universal optimality.

For diag(3,1), keeping diag(3,0) discards singular value 1, so both errors are 1.

:::figure low-rank-pieces
A matrix is the sum of rank-one directional pieces. Dropping the smaller piece gives a simpler approximation with a quantified, nonzero error.
:::

For an m-by-n image-like array, a rank-k representation stores roughly k(m + n + 1) numbers rather than mn, before file-format overhead. Compression occurs only when that count is smaller and the approximation is acceptable.

## 16.5 Minimum-norm least squares

For a target b, SVD separates reachable output components from perpendicular residuals. A particular least-squares coefficient vector is

\[
x^\dagger=\sum_{i=1}^r\frac{u_i^Tb}{\sigma_i}v_i.
\]

It reproduces the projection of b onto the image. Other minimisers add arbitrary kernel vectors.

Since x† uses only positive singular-input directions, it is perpendicular to the kernel. Pythagoras then proves it has the smallest norm among all least-squares coefficient vectors.

The map b ↦ x† is represented by the **Moore–Penrose pseudoinverse**, A†. Here we need its computational interpretation, not its full abstract characterisation.

For B from the worked example and b = (2,3), the closest output is (2,0). All minimisers satisfy x₁ + x₂ = 2. The minimum-norm choice is (1,1), and residual (0,3) has norm 3.

### Guided practice

- **16.G2:** For B and target (4,−1), find the closest output, all minimising inputs, and the minimum-norm input.

## 16.6 Small singular values reveal sensitivity

For invertible square A, define the Euclidean **condition number**

\[
\kappa_2(A)=\frac{\sigma_{\max}}{\sigma_{\min}}.
\]

For diag(1,0.001), κ₂ = 1,000. Solving Ax = b divides the second output component by 0.001. An absolute error of 0.001 in that component changes the recovered coefficient by 1.

For compatible nonzero b and a perturbation δb, the relative sensitivity bound is

\[
\frac{\|\delta x\|}{\|x\|}
\le\kappa_2(A)\frac{\|\delta b\|}{\|b\|}.
\]

It follows from \(\delta x=A^{-1}\delta b\), the norm bounds, and \(\|b\|=\|Ax\|\le\|A\|_2\|x\|\). It is a worst-case bound, not a prediction that every error is maximally amplified.

Multiplying A by a nonzero scalar leaves κ₂ unchanged. Its determinant may change dramatically, which explains why determinant magnitude alone is not a conditioning test.

## 16.7 Exact rank, numerical rank, and practical choices

In exact mathematics, any positive singular value counts toward rank. In measured or floating-point data, a tiny singular value may be indistinguishable from noise.

A **numerical rank** decision uses a tolerance informed by scale, precision, and the application. There is no universal absolute cutoff suitable for every problem.

Discarding tiny singular directions can reduce amplification but changes the problem: it trades exact fitting for robustness. A trusted numerical library should normally compute QR or SVD directly rather than forming AᵀA and taking its eigendecomposition, which can lose accuracy.

## 16.8 A linear-algebra problem-solving checklist

1. Identify the vector spaces, units, and matrix dimensions.
2. State the goal: exact solve, fit, transform, compress, or recover information.
3. Check rank, domain restrictions, and required uniqueness.
4. Choose structure: elimination, a basis, orthogonality, eigenvectors, QR, or SVD.
5. Verify results through substitution, reconstruction, residuals, or invariants.
6. Assess sensitivity and modelling assumptions before trusting a numerical answer.

## Chapter summary

SVD describes every real finite matrix through perpendicular input/output directions and nonnegative stretch factors. It unifies rank, approximation, minimum-norm fitting, and sensitivity. Exact theorems guide computation, but precision and modelling determine what is trustworthy in practice.

## Independent exercises

### A. Fluency

- **16.01:** Find singular values of diag(5,2).
- **16.02:** Find singular values of diag(−3,0).
- **16.03:** What is the rank if singular values are 4,1,0?
- **16.04:** Find κ₂ for diag(6,2).
- **16.05:** Find the Frobenius norm of diag(3,4).
- **16.06:** Find the matrix 2-norm of diag(3,4).

### B. Understanding

- **16.07:** Why are singular values nonnegative?
- **16.08:** Why can SVD apply when A is rectangular?
- **16.09:** Why need singular-input directions and output directions differ?

### C. Error analysis

- **16.10:** A learner calls −4 a singular value. Correct the sign convention.
- **16.11:** A learner chooses numerical rank by an unexplained absolute threshold for all unit systems. Explain the problem.

### D. Applications

- **16.12:** Approximate diag(5,2) by keeping its largest singular piece. Give both 2-norm and Frobenius errors.
- **16.13:** A 100-by-80 array uses rank 5 storage k(m + n + 1). Compare the approximate number of stored scalars with the original.
- **16.14:** Solve diag(1,0.001)x = (1,0.002). What happens if the second target changes to 0.003?

### E. Transfer and review

- **16.15:** Find singular values of \(B=\begin{pmatrix}1&1\\0&0\end{pmatrix}\).
- **16.16:** For Bx ≈ (2,3), find the minimum-norm minimiser.
- **16.17:** If singular values are 5,3,1, find the Frobenius error after keeping only the largest.
- **16.18:** For invertible A, prove κ₂(cA) = κ₂(A) when c ≠ 0.
- **16.19:** Why does computing a good fit not automatically make its coefficients reliable?

### F. Optional challenge

- **16.20:** Prove that among all inputs x with Bx = (2,0), for \(B=\begin{pmatrix}1&1\\0&0\end{pmatrix}\), the unique minimum-norm input is (1,1).

<!-- SOLUTIONS -->

**16.R1** \(\boxed{2\text{ by }2}\).

**16.R2** Its quadratic form is a squared norm, so it is positive semidefinite; the spectral theorem makes its eigenvalues nonnegative.

**16.R3** It preserves them.

**16.G1** Singular values \(\boxed{4,2}\), the square roots of eigenvalues 16 and 4 of AᵀA. A reflection handles the negative sign; stretch magnitudes are nonnegative.

**16.G2** Closest output \(\boxed{(4,0)}\). All minimisers are \(\boxed{(4-t,t)}\). Their minimum-norm member is \(\boxed{(2,2)}\), splitting the required sum equally.

**16.01** \(\boxed{5,2}\).

**16.02** \(\boxed{3,0}\).

**16.03** \(\boxed2\), the number of positive singular values.

**16.04** \(6/2=\boxed3\).

**16.05** \(\sqrt{9+16}=\boxed5\).

**16.06** The largest singular value is \(\boxed4\).

**16.07** They are defined as nonnegative square roots of AᵀA eigenvalues.

**16.08** Input and output use separate orthogonal bases of their respective dimensions, joined by rectangular Σ.

**16.09** A may send a perpendicular input direction to a different output direction. Eigenvectors require remaining on the same line in one square space; singular vectors do not.

**16.10** Use the nonnegative magnitude \(\boxed4\); any reversal belongs in orthogonal direction choices.

**16.11** Changing units rescales entries and singular values. A cutoff must account for relative scale, data uncertainty, and arithmetic precision.

**16.12** Approximation diag(5,0). Both errors are \(\boxed2\), the one discarded singular value.

**16.13** \(5(100+80+1)=\boxed{905}\) scalars versus \(\boxed{8,000}\), before overhead.

**16.14** First solution \(\boxed{(1,2)}\); perturbed solution \(\boxed{(1,3)}\). Target error 0.001 causes coefficient change 1.

**16.15** \(\boxed{\sqrt2,0}\), since BᵀB has eigenvalues 2 and 0.

**16.16** \(\boxed{(1,1)}\). It produces closest output (2,0), and has smallest length among inputs summing to 2.

**16.17** \(\sqrt{3^2+1^2}=\boxed{\sqrt{10}}\).

**16.18** All singular values scale by |c|, because \((cA)^T(cA)=c^2A^TA\). The ratio of largest to smallest is unchanged.

**16.19** Small singular values can allow large coefficient changes with tiny output changes. Model noise and nearly invisible directions may make recovery sensitive.

**16.20** Write x = (1+t,1−t), which parameterises x₁ + x₂ = 2. Its squared norm is \(2+2t^2\), uniquely minimised at t = 0, giving (1,1).
