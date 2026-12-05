# 12. Eigenvectors and Repeated Transformations

**Starting point:** Matrices, determinants, bases, and powers.

**Destination:** Find simple eigenpairs, diagonalise when possible, and interpret long-term updates without assuming every matrix has a real eigenbasis.

## Readiness check

- **12.R1:** Multiply diag(2,3) by (1,0).
- **12.R2:** Solve \((2-\lambda)(3-\lambda)=0\).
- **12.R3:** What does \(P^{-1}AP\) represent when P contains a new basis?

Review Chapters 9–11 if needed.

## 12.1 Directions that remain on their own line

An **eigenvector** v of a square matrix A is a nonzero vector satisfying

\[
Av=\lambda v.
\]

The scalar \(\lambda\) is its **eigenvalue**. A stretches, shrinks, reverses, or annihilates that direction without mixing in a new direction.

Zero is excluded because A0 = λ0 for every λ and would reveal nothing. The eigenvalue itself may be zero.

For diag(2,−1), e₁ has eigenvalue 2 and e₂ has eigenvalue −1. Every nonzero multiple of an eigenvector has the same eigenvalue.

:::figure eigen-directions
Along one eigenvector, the map doubles vectors. Along another, it reverses them. A general vector combines these different behaviours.
:::

## 12.2 Find eigenvalues, then eigenspaces

Rewrite Av = λv as

\[
(A-\lambda I)v=0.
\]

A nonzero solution exists exactly when

\[
\det(A-\lambda I)=0.
\]

This is the **characteristic equation**. For each eigenvalue, solve the homogeneous system to find the eigenspace, then exclude zero when naming individual eigenvectors.

### Worked example: two independent eigendirections

Let \(A=\begin{pmatrix}2&1\\0&3\end{pmatrix}\). Its characteristic determinant is (2 − λ)(3 − λ), so eigenvalues are 2 and 3.

- For λ = 2, the equations force y = 0. Eigenspace: span{(1,0)}.
- For λ = 3, −x + y = 0. Eigenspace: span{(1,1)}.

Check: A(1,0) = 2(1,0), and A(1,1) = (3,3).

### Guided practice

- **12.G1:** Find eigenvalues and eigenspaces of \(\begin{pmatrix}3&0\\0&1\end{pmatrix}\).

## 12.3 An eigenbasis diagonalises the update

Put independent eigenvectors into columns of P, with corresponding eigenvalues in diagonal D. Then

\[
AP=PD,\qquad A=PDP^{-1}.
\]

In that eigenvector basis the matrix is D. Repeated updates become

\[
A^k=PD^kP^{-1}\qquad(k\ge0).
\]

The adjacent P⁻¹P factors cancel in the product; matrix powers do not require repeatedly multiplying a dense A.

For the worked example,

\[
P=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\quad D=\begin{pmatrix}2&0\\0&3\end{pmatrix},
\quad A^k=\begin{pmatrix}2^k&3^k-2^k\\0&3^k\end{pmatrix}.
\]

The k = 0 case gives I, a useful boundary check.

Eigenvectors associated with distinct eigenvalues are independent. For two vectors, if v₂ = cv₁ with c ≠ 0, applying A would force their eigenvalues equal. The general distinct-eigenvalue statement follows by a similar elimination argument on a shortest nontrivial relation.

## 12.4 Repetition is not enough

For \(J=\begin{pmatrix}1&1\\0&1\end{pmatrix}\), the only eigenvalue is 1, repeated twice in its characteristic polynomial. But (J − I)v = 0 forces y = 0, giving only one independent eigenvector.

J is not diagonalizable. In fact

\[
J^k=\begin{pmatrix}1&k\\0&1\end{pmatrix},
\]

which shows growth despite every eigenvalue being 1.

Repeated eigenvalues do not automatically prevent diagonalization either: I has one repeated eigenvalue but every nonzero vector is an eigenvector.

The criterion is having n independent eigenvectors for an n-by-n matrix.

### Guided practice

- **12.G2:** Is \(\begin{pmatrix}2&0\\0&2\end{pmatrix}\) diagonalizable? Give an eigenbasis and compare with J.

## 12.5 Real maps may need complex eigenvalues

A \(90^\circ\) plane rotation has characteristic equation λ² + 1 = 0. There are no real roots, and no nonzero real direction maps to a scalar multiple of itself.

Over complex numbers the roots are i and −i. A full complex eigenvalue theory is beyond this volume, but the boundary matters: a real matrix need not have even one real eigenvector.

Symmetric real matrices behave better, as Chapter 15 explains.

## 12.6 A two-state mixing model

Let x = (x₁,x₂) contain nonnegative proportions summing to 1. Each update moves some mass between two states:

\[
M=\begin{pmatrix}0.8&0.3\\0.2&0.7\end{pmatrix},\qquad x_{\text{new}}=Mx.
\]

Columns sum to 1 and entries are nonnegative, so total mass and nonnegativity are preserved. This is a column-stochastic transition matrix; other conventions use row vectors instead.

The vector s = (0.6,0.4) satisfies Ms = s, an eigenvector with eigenvalue 1. It is a **stationary distribution**.

The difference direction d = (1,−1) satisfies Md = 0.5d. Every total-one initial vector can be written s + td, so

\[
M^kx=s+t(0.5)^kd\longrightarrow s.
\]

:::figure mixing-decay
The stationary component stays fixed while deviations in direction (1,−1) halve each update. Starting from (1,0), the first-state proportion approaches 0.6.
:::

This explicit decomposition proves convergence for this model. It does not establish that every stochastic matrix converges: exchanging the two states each step can oscillate forever.

## Chapter summary

Eigenvectors expose invariant directions. An eigenbasis makes repeated updates diagonal, but repeated eigenvalues and complex roots require care. Long-term claims must consider the actual decomposition and assumptions, not just a list of eigenvalues.

## Independent exercises

### A. Fluency

- **12.01:** Find eigenvalues of diag(4,−2).
- **12.02:** Is (1,1) an eigenvector of diag(2,3)?
- **12.03:** Find the eigenspace for eigenvalue 0 of diag(1,0).
- **12.04:** Is the zero vector an eigenvector?
- **12.05:** Find \(D^3\) for D = diag(2,3).
- **12.06:** Find eigenvalues of \(\begin{pmatrix}2&5\\0&4\end{pmatrix}\).

### B. Understanding

- **12.07:** Why must eigenvectors be nonzero?
- **12.08:** What makes an n-by-n matrix diagonalizable?
- **12.09:** Why does a quarter-turn have no real eigenvectors?

### C. Error analysis

- **12.10:** A learner says a repeated eigenvalue always prevents diagonalization. Refute this.
- **12.11:** A learner says J is diagonalizable because its characteristic polynomial has two roots counting repetition. Identify the missing requirement.

### D. Applications

- **12.12:** For the mixing matrix M, verify that (0.6,0.4) is stationary.
- **12.13:** Starting from (1,0), compute one update under M.
- **12.14:** From that start, find the first-state proportion after k updates.

### E. Transfer and review

- **12.15:** Find eigenvectors for eigenvalues 2 and 3 of \(\begin{pmatrix}2&1\\0&3\end{pmatrix}\).
- **12.16:** Use the chapter's formula to find its square.
- **12.17:** Find \(J^4\).
- **12.18:** Give a stochastic matrix that swaps two states and does not converge from (1,0).
- **12.19:** Prove that a nonzero scalar multiple of an eigenvector has the same eigenvalue.

### F. Optional challenge

- **12.20:** Prove that an eigenvalue of A is zero exactly when A is singular.

<!-- SOLUTIONS -->

**12.R1** \(\boxed{(2,0)}\).

**12.R2** \(\boxed{\lambda=2,3}\).

**12.R3** The same map expressed in the new input and output basis.

**12.G1** Eigenvalues \(\boxed{3,1}\); corresponding eigenspaces \(\boxed{\operatorname{span}\{(1,0)\},\operatorname{span}\{(0,1)\}}\).

**12.G2** **Yes:** standard coordinate vectors form an eigenbasis, both with eigenvalue 2. Unlike J, its eigenspace has dimension 2.

**12.01** \(\boxed{4,-2}\).

**12.02** **No:** the output (2,3) is not a scalar multiple of (1,1).

**12.03** \(\boxed{\operatorname{span}\{(0,1)\}}\).

**12.04** **No**, by definition.

**12.05** \(\boxed{\operatorname{diag}(8,27)}\).

**12.06** The triangular characteristic determinant is (2 − λ)(4 − λ), so \(\boxed{2,4}\).

**12.07** Zero satisfies the equation for every scalar and would not distinguish eigenvalues or directions.

**12.08** Having n independent eigenvectors, allowing them to form the basis columns of P.

**12.09** Every nonzero real vector is rotated perpendicular to itself rather than remaining on its line. Equivalently λ² + 1 has no real root.

**12.10** I₂ has repeated eigenvalue 1 and is already diagonal with a full eigenbasis.

**12.11** Algebraic root multiplicity does not count independent eigenvectors. J has only a one-dimensional eigenspace.

**12.12** \(M(0.6,0.4)=(0.48+0.12,0.12+0.28)=\boxed{(0.6,0.4)}\).

**12.13** \(\boxed{(0.8,0.2)}\), the first column.

**12.14** Since (1,0) = s + 0.4(1,−1), the first-state proportion is \(\boxed{0.6+0.4(0.5)^k}\).

**12.15** For λ = 2 choose \(\boxed{(1,0)}\); for λ = 3 choose \(\boxed{(1,1)}\). Their nonzero multiples give all eigenvectors in each eigenspace.

**12.16** \(\boxed{\begin{pmatrix}4&5\\0&9\end{pmatrix}}\).

**12.17** \(\boxed{\begin{pmatrix}1&4\\0&1\end{pmatrix}}\).

**12.18** \(\boxed{\begin{pmatrix}0&1\\1&0\end{pmatrix}}\). Successive states alternate (1,0),(0,1).

**12.19** If Av = λv and c ≠ 0, then A(cv) = cAv = λ(cv), with cv nonzero.

**12.20** Eigenvalue zero means Av = 0 for some nonzero v, so the kernel is nonzero and A is singular. Conversely a singular square matrix has a nonzero kernel vector, which is an eigenvector for zero.
