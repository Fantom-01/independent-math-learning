# Quick Reference · Glossary and Symbols

## Vectors and geometry

\[
u\cdot v=\sum_i u_iv_i,\qquad
\|v\|=\sqrt{v\cdot v},\qquad
\operatorname{proj}_u v=\frac{v\cdot u}{u\cdot u}u\quad(u\ne0).
\]

Normalise nonzero v by v/‖v‖. Distance between p,q is ‖q − p‖. A dot product of zero means orthogonality; angles involving a zero vector are undefined.

## Matrices and shapes

An m-by-n A maps n-coordinate columns to m-coordinate columns.

\[
(AB)_{ij}=\sum_k a_{ik}b_{kj},\qquad
(AB)^T=B^TA^T.
\]

The shared inner dimensions must agree. AB applies B first. Multiplication is generally not commutative.

For square invertible factors, \((AB)^{-1}=B^{-1}A^{-1}\).

\[
\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}
=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}
\quad(ad-bc\ne0).
\]

## Systems, rank, and spaces

Row operations: swap; multiply a row by a nonzero scalar; add a multiple of another row. Apply them to the whole augmented row.

A zero coefficient row with nonzero augmented entry is inconsistent. In a consistent system, nonpivot variables are free.

Span is the set of all linear combinations. A subspace contains zero and is closed under addition and real scaling.

Independent vectors have no nonzero coefficient relation producing zero. A basis is independent and spanning; dimension is basis length.

Column space = reachable outputs. Null space = inputs mapped to zero. Rank = pivot count = column-space dimension.

\[
\operatorname{rank}(A)+\dim\operatorname{Null}(A)=n
\quad(A\text{ has }n\text{ columns}).
\]

If Ax = b has particular solution p, its whole solution set is p + Null(A).

Use original pivot columns for a column-space basis. Use free-parameter coefficient vectors for a null-space basis.

The nonzero echelon rows form a row-space basis. Row(A) has dimension rank A and lies in the input space. Null(A) is its orthogonal complement. In the output space, Null(Aᵀ) is the orthogonal complement of Col(A), with dimension m − rank A.

## Coordinates and determinants

If P contains new basis vectors as standard-coordinate columns,

\[
v=P[v]_{\mathcal B},\qquad
[T]_{\mathcal B}=P^{-1}AP.
\]

\[
\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc,\qquad
\det(AB)=\det A\det B.
\]

Swapping rows changes determinant sign; scaling one row scales it; adding a different row's multiple leaves it unchanged.

A triangular determinant is the diagonal product. Whole-matrix scaling gives \(\det(cA)=c^n\det A\) for n-by-n A.

A square matrix is invertible exactly when its determinant is nonzero, equivalently when its rank is n.

## Eigenvectors

Av = λv with v ≠ 0. Find eigenvalues from det(A − λI) = 0, then solve each eigenspace.

An eigenbasis gives \(A=PDP^{-1}\) and \(A^k=PD^kP^{-1}\). Not every real matrix has a real eigenbasis.

## Orthogonality and least squares

Orthonormal columns satisfy QᵀQ = I. Projection onto their span is QQᵀ. A square orthogonal Q has Q⁻¹ = Qᵀ.

Gram–Schmidt subtracts earlier orthonormal projections, then normalises a nonzero residual.

For independent-column A = QR, R is square upper triangular.

\[
A^TA\widehat x=A^Tb
\]

are the least-squares normal equations. Optimal residual b − A\(\widehat x\) is perpendicular to Col(A). QR instead solves \(R\widehat x=Q^Tb\).

Least-squares output is unique; coefficients are unique exactly when A has independent columns.

## Symmetric matrices and SVD

Symmetric A has \(A=Q\Lambda Q^T\) with Q orthogonal and Λ real diagonal.

The quadratic form is \(x^TAx\). Positive definite means strictly positive away from zero; positive semidefinite allows zero. Signs of symmetric eigenvalues determine the classification.

Every real rectangular A has \(A=U\Sigma V^T\). Singular values are nonnegative square roots of eigenvalues of AᵀA, with the appropriate rectangular count. Positive singular values count rank.

\[
A=\sum_{i=1}^r\sigma_i u_iv_i^T,\qquad
x^\dagger=\sum_{i=1}^r\frac{u_i^Tb}{\sigma_i}v_i.
\]

The latter is the minimum-norm least-squares solution.

Keeping the largest k singular pieces gives best rank-at-most-k approximation in Frobenius and matrix 2-norms. Errors are respectively \(\sqrt{\sum_{i>k}\sigma_i^2}\) and \(\sigma_{k+1}\) when k < rank.

For invertible square A, \(\kappa_2(A)=\sigma_{\max}/\sigma_{\min}\). Conditioning describes sensitivity; a tiny residual alone does not guarantee accurate coefficients.

## Check before trusting an answer

Dimensions → assumptions → exact algebra → substitution or reconstruction → residual geometry → numerical sensitivity → practical interpretation.

Full spectral-theorem existence and general truncated-SVD optimality are explicitly used without complete proofs in this volume.
