# 7. Inverses, Rank, and Solvability

**Starting point:** Elimination, matrix products, and linear transformations.

**Destination:** Find inverses, recognise information loss, and connect pivots with unique solutions and reachable outputs.

## Readiness check

- **7.R1:** What does an identity matrix do?
- **7.R2:** Can horizontal-axis projection recover an original point's vertical coordinate?
- **7.R3:** Solve 2x + y = 5, y = 1.

Review Chapters 4–6 if needed.

## 7.1 An inverse undoes the whole map

For a square n-by-n matrix A, an **inverse** B satisfies

\[
BA=AB=I_n.
\]

It is written \(A^{-1}\). An invertible matrix is also called **nonsingular**; a noninvertible square matrix is **singular**.

An inverse is not the entrywise reciprocal. Zero entries do not automatically prevent inversion, and nonzero entries do not guarantee it.

If Ax = b and A is invertible, multiplying on the left by \(A^{-1}\) gives \(x=A^{-1}b\). Every b has exactly one solution.

Uniqueness of the inverse follows from associativity: if B and C are inverses, \(B=B(AC)=(BA)C=C\).

## 7.2 Find an inverse by solving all coordinate targets

Column j of an inverse must solve \(Ax=e_j\). Solve all these systems together by reducing

\[
[\,A\mid I\,]\longrightarrow[\,I\mid A^{-1}\,].
\]

The same row operations act on every target column.

### Worked example: eliminate on both halves

For \(A=\begin{pmatrix}1&2\\1&3\end{pmatrix}\), start with

\[
\left[\begin{array}{cc|cc}1&2&1&0\\1&3&0&1\end{array}\right].
\]

Subtract row 1 from row 2, then subtract twice the new row 2 from row 1:

\[
\left[\begin{array}{cc|cc}1&0&3&-2\\0&1&-1&1\end{array}\right].
\]

Thus \(A^{-1}=\begin{pmatrix}3&-2\\-1&1\end{pmatrix}\). Multiplication in either order gives I. For b = (5,7), the inverse gives x = (1,2); substitution confirms Ax = b.

### Guided practice

- **7.G1:** Find the inverse of \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\), and verify the product is I.

## 7.3 The two-by-two formula

For \(A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\), direct multiplication gives

\[
A\begin{pmatrix}d&-b\\-c&a\end{pmatrix}=(ad-bc)I.
\]

If ad − bc ≠ 0, divide by that scalar:

\[
A^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.
\]

If ad − bc = 0, elimination cannot provide two pivots, so A is singular. Chapter 11 develops the determinant that appears here.

This formula is for 2 by 2 matrices. Reversing arbitrary diagonal entries of a larger matrix is not a general inversion method.

## 7.4 Rank counts independent pivot information

The **rank** of A is the number of pivots in its row echelon form. Later we show this equals the dimension of its column space.

For m-by-n A, rank is at most \(\min(m,n)\).

- A pivot in every column means no free variables in Ax = 0.
- A pivot in every row means every target b is reachable.
- For square A, either property requires n pivots, so they occur together.

For a square n-by-n matrix, the following are equivalent:

1. A is invertible.
2. Its RREF is I.
3. Its rank is n.
4. Ax = 0 has only the zero solution.
5. Ax = b has exactly one solution for every b.

Elimination explains the links: a missing column pivot gives a nonzero homogeneous solution; a missing row pivot permits a contradictory target. Full pivots permit the inverse construction.

:::figure rank-collapse
An invertible plane map retains two independent directions. A rank-one map sends all outputs onto one line, so different inputs can share an output.
:::

## 7.5 Rectangular matrices separate injective from onto

A 3-by-2 matrix of rank 2 has a pivot in every column: different inputs give different outputs. But not every three-coordinate target is reachable.

A 2-by-3 matrix of rank 2 reaches every plane target, but its three-coordinate inputs include free-variable ambiguity.

For example,

\[
A=\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix}
\]

embeds (x,y) as (x,y,0). It has a left inverse \(L=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}\), with LA = I₂. Yet AL is a 3-by-3 projection, not I₃.

A one-sided inverse is not a two-sided inverse. Throughout this book an unqualified matrix inverse means the square, two-sided one.

### Guided practice

- **7.G2:** For \(B=\begin{pmatrix}1&0&1\\0&1&0\end{pmatrix}\), find the rank, decide whether every plane target is reached, and describe all solutions of Bx = 0.

## 7.6 Inverse identities preserve factor order

For invertible square A,B,

\[
(AB)^{-1}=B^{-1}A^{-1}.
\]

Undo A first, then B, reversing the forward composition. Verify by multiplying and grouping adjacent inverse pairs.

Also \((A^T)^{-1}=(A^{-1})^T\), by transposing AA⁻¹ = I and A⁻¹A = I.

Do not write A⁻¹b as b/A without an explicit convention; matrices do not have a general commutative division operation.

## 7.7 Solve systems without explicitly forming the inverse

The inverse is conceptually important, but elimination or a matrix factorisation usually solves Ax = b more efficiently and reliably than computing A⁻¹ first.

Near-singular data can cause sensitivity even when an exact inverse exists. Exact invertibility answers whether a unique answer exists, not whether that answer is stable under measurement error.

## Chapter summary

An inverse is a two-sided undoing map, not an entrywise reciprocal. Pivots connect rank, uniqueness, and reachability. Rectangular matrices separate the last two properties, and numerical stability requires more than exact invertibility.

## Independent exercises

### A. Fluency

- **7.01:** Invert \(\begin{pmatrix}2&0\\0&4\end{pmatrix}\).
- **7.02:** Invert \(\begin{pmatrix}1&2\\0&1\end{pmatrix}\).
- **7.03:** Find the rank of \(\begin{pmatrix}1&2\\2&4\end{pmatrix}\).
- **7.04:** Find the rank of \(I_3\).
- **7.05:** Is the 2-by-2 zero matrix invertible?
- **7.06:** What is the largest possible rank of a 3-by-5 matrix?

### B. Understanding

- **7.07:** Why is a projection losing a coordinate not invertible?
- **7.08:** Why does Ax = b have at most one solution when A has a pivot in every column?
- **7.09:** Why can a tall matrix be injective but not onto?

### C. Error analysis

- **7.10:** A learner inverts a matrix by reciprocating its entries. Refute this using the chapter's shear.
- **7.11:** A learner writes \((AB)^{-1}=A^{-1}B^{-1}\). Correct the order.

### D. Applications

- **7.12:** Undo T(x,y) = (2x,3y) on output (8,−6).
- **7.13:** An exact model has rank 1 but two input coordinates. Can its output uniquely recover every input?
- **7.14:** For A embedding (x,y) as (x,y,0), is (1,2,3) reachable?

### E. Transfer and review

- **7.15:** Invert \(\begin{pmatrix}1&2\\1&3\end{pmatrix}\).
- **7.16:** Solve Ax = (5,7) for the matrix in 7.15.
- **7.17:** If a square 4-by-4 matrix has rank 3, how many free variables does Ax = 0 have?
- **7.18:** Find all solutions of \(\begin{pmatrix}1&2\\2&4\end{pmatrix}x=0\).
- **7.19:** Prove that an invertible matrix has zero kernel, meaning Ax = 0 implies x = 0.

### F. Optional challenge

- **7.20:** Prove the inverse is unique using associativity and identity matrices.

<!-- SOLUTIONS -->

**7.R1** Leaves every compatible vector unchanged.

**7.R2** **No**, the discarded coordinate is not encoded in the output.

**7.R3** y = 1 gives 2x = 4, so \(\boxed{(2,1)}\).

**7.G1** \(\boxed{\begin{pmatrix}1&-1\\0&1\end{pmatrix}}\). The upper-right product entry is −1 + 1 = 0, with diagonal entries 1 and lower-left 0.

**7.G2** Rank \(\boxed2\), so every plane target is reached. For the homogeneous system x₁ + x₃ = 0, x₂ = 0, the solutions are \(\boxed{t(-1,0,1)}\).

**7.01** \(\boxed{\begin{pmatrix}1/2&0\\0&1/4\end{pmatrix}}\).

**7.02** \(\boxed{\begin{pmatrix}1&-2\\0&1\end{pmatrix}}\).

**7.03** Second row is twice the first; one pivot gives \(\boxed1\).

**7.04** \(\boxed3\).

**7.05** **No**, it maps every input to zero.

**7.06** \(\boxed3\), the smaller dimension.

**7.07** Distinct inputs share an output, so there is no unique original to return.

**7.08** If u,v are solutions, A(u − v) = 0. Full column pivots force u − v = 0.

**7.09** It can retain all input directions while its output space has additional directions not attained.

**7.10** The shear \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\) has inverse \(\begin{pmatrix}1&-1\\0&1\end{pmatrix}\). Entrywise reciprocals are not even defined at its zero entry.

**7.11** \(\boxed{B^{-1}A^{-1}}\).

**7.12** Divide corresponding coordinates: \(\boxed{(4,-2)}\).

**7.13** **No.** A missing column pivot gives a nonzero homogeneous direction, so different inputs can share an output.

**7.14** **No:** every output has last coordinate zero.

**7.15** \(\boxed{\begin{pmatrix}3&-2\\-1&1\end{pmatrix}}\).

**7.16** Multiply the inverse by (5,7): (15 − 14,−5 + 7) = \(\boxed{(1,2)}\).

**7.17** \(\boxed1\), because four variables minus three coefficient pivots leaves one.

**7.18** x₁ = −2x₂, so \(\boxed{t(-2,1)}\).

**7.19** Multiply Ax = 0 by A⁻¹ on the left to obtain x = 0.

**7.20** If B,C both invert A, then \(B=B(AC)=(BA)C=C\), so no two different inverses exist.
