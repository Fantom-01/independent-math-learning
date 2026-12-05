# 9. Independence, Bases, and Coordinates

**Starting point:** Span, subspaces, and elimination.

**Destination:** Separate essential directions from redundancy, find bases, and change coordinate descriptions without changing the vector.

## Readiness check

- **9.R1:** Is (2,4) a multiple of (1,2)?
- **9.R2:** Solve s(1,0) + t(0,1) = (3,−2).
- **9.R3:** How many pivots does \(I_3\) have?

Review Chapters 4 and 8 if needed.

## 9.1 Independence rules out nontrivial cancellation

Vectors v₁,…,vₖ are **linearly independent** if

\[
c_1v_1+\cdots+c_kv_k=0
\]

forces every coefficient to be zero. Otherwise they are **dependent**.

“Nontrivial” refers to the coefficients, not the vector result: the result is zero in both cases.

For (1,2),(2,4), coefficients 2 and −1 cancel, so the list is dependent. Two nonparallel plane vectors are independent.

A list containing zero is dependent: assign coefficient 1 to that zero vector and 0 elsewhere. A single nonzero vector is independent.

The empty list is independent by convention and spans \(\{0\}\).

### Worked example: test columns by solving

For v₁ = (1,0,1), v₂ = (0,1,1), v₃ = (1,1,2), observe v₁ + v₂ − v₃ = 0. They are dependent.

Without an obvious relationship, put the vectors into columns of A and solve Ac = 0. Free variables mean a nonzero relation exists.

### Guided practice

- **9.G1:** Are (1,1) and (1,−1) independent? Solve the zero-combination equations.

## 9.2 A basis gives exactly one description

A **basis** of W is an independent list that spans W. Its **dimension** is the number of vectors in a basis.

Every vector has a unique combination in a basis:

- Spanning gives at least one coefficient list.
- If two lists represented the same vector, subtracting would give a zero combination. Independence forces all coefficient differences to be zero.

Conversely, uniqueness of every representation implies independence.

:::figure basis-directions
Two nonparallel directions build every plane vector uniquely. Two parallel directions give redundant descriptions and do not span the plane.
:::

All bases of a finite-dimensional space have the same length. The key reason is the **replacement principle**: inserting a new independent direction into a spanning list allows a generator with nonzero coefficient to be replaced; repeating shows an independent list cannot be longer than a spanning list.

Thus in \(\mathbb R^n\), more than n vectors are dependent, and fewer than n cannot span the whole space.

## 9.3 Find column-space bases using original columns

Reduce A and identify its pivot **column indices**. The corresponding columns of the **original A** form a basis for its column space.

Row operations preserve all linear relationships among columns because they apply the same invertible operation to every column. But they can change the column space as an actual subset of the output coordinates.

### Worked example: avoid the transformed-column trap

For \(A=\begin{pmatrix}1&2\\2&4\end{pmatrix}\), the RREF is \(\begin{pmatrix}1&2\\0&0\end{pmatrix}\). Column 1 is pivot.

A basis for the original column space is \(\{(1,2)\}\), not \(\{(1,0)\}\). The latter spans the RREF's column space, a different line.

The number of selected basis vectors equals the pivot count, connecting rank with column-space dimension.

For a null-space basis, parameterise Ax = 0 and collect the coefficient vector for each free variable. Each parameter controls a distinct free coordinate, ensuring independence.

### Guided practice

- **9.G2:** Find bases for the column and null spaces of \(A=\begin{pmatrix}1&2&0\\0&0&1\end{pmatrix}\). State both dimensions.

## 9.4 Nonstandard coordinates describe the same vector

Let \(\mathcal B=(b_1,b_2)\), where b₁ = (1,0), b₂ = (1,2). The basis-coordinate column \([v]_{\mathcal B}\) records coefficients, not standard components.

For v = (5,4), Chapter 1 gave v = 3b₁ + 2b₂. Therefore

\[
[v]_{\mathcal B}=\begin{pmatrix}3\\2\end{pmatrix},
\qquad
v=P[v]_{\mathcal B},\quad
P=\begin{pmatrix}1&1\\0&2\end{pmatrix}.
\]

Hence \([v]_{\mathcal B}=P^{-1}v\).

:::figure basis-coordinates
The vector (5,4) has standard coordinates (5,4) and basis coordinates (3,2) in the directions (1,0),(1,2). The vector itself has not moved.
:::

Coordinate change and physical transformation can use the same matrix algebra but mean different things. Always say what each column represents.

## 9.5 Bases for polynomial and matrix spaces

For \(P_2\), the ordered list (1,x,x²) is a basis: every polynomial a + bx + cx² has exactly those coefficients. Thus \(\dim P_2=3\), not 2.

For symmetric 2-by-2 matrices, every element is

\[
\begin{pmatrix}a&b\\b&c\end{pmatrix}
=a\begin{pmatrix}1&0\\0&0\end{pmatrix}
+b\begin{pmatrix}0&1\\1&0\end{pmatrix}
+c\begin{pmatrix}0&0\\0&1\end{pmatrix}.
\]

The displayed generators are independent, so this space has dimension 3 despite having four entry positions.

Dimension counts independent freedom, not the number of symbols in a display.

## Chapter summary

Independence eliminates redundant descriptions. A basis combines independence and spanning, yielding unique coordinates. Use original pivot columns for column-space bases, parameter vectors for null spaces, and distinguish changed coordinates from changed vectors.

## Independent exercises

### A. Fluency

- **9.01:** Are (1,0),(0,1) independent?
- **9.02:** Are (1,2),(3,6) independent?
- **9.03:** Is a list containing the zero vector independent?
- **9.04:** State the dimension of \(\mathbb R^4\).
- **9.05:** State the dimension of \(P_2\).
- **9.06:** What is a basis for the zero subspace?

### B. Understanding

- **9.07:** Why do basis representations have unique coefficients?
- **9.08:** Can four vectors in \(\mathbb R^3\) be independent?
- **9.09:** Why can RREF columns fail to span the original column space?

### C. Error analysis

- **9.10:** A learner takes (1,0) as a column-space basis of \(\begin{pmatrix}1&2\\2&4\end{pmatrix}\) after reduction. Correct it.
- **9.11:** A learner says every spanning list is a basis. Give a counterexample.

### D. Applications

- **9.12:** Find coordinates of (7,6) in the basis ((1,0),(1,2)).
- **9.13:** Convert basis coordinates (−1,3) in that basis into standard coordinates.
- **9.14:** Encode 4 + 2x − x² in basis (1,x,x²).

### E. Transfer and review

- **9.15:** Find a basis for the span of (1,1),(2,2),(0,1).
- **9.16:** Find a null-space basis of \(\begin{pmatrix}1&2&3\end{pmatrix}\).
- **9.17:** Are (1,0,1),(0,1,1),(1,1,2) independent? Give a relation.
- **9.18:** State the dimension of symmetric real 2-by-2 matrices.
- **9.19:** Explain why adding a vector already in a span does not increase dimension.

### F. Optional challenge

- **9.20:** Prove any independent list of n vectors in \(\mathbb R^n\) is a basis, using elimination.

<!-- SOLUTIONS -->

**9.R1** **Yes**, it is twice (1,2).

**9.R2** \(\boxed{s=3,t=-2}\).

**9.R3** \(\boxed3\).

**9.G1** s + t = 0 and s − t = 0 force s = t = 0. Thus they are independent.

**9.G2** Pivot columns are 1 and 3. A column-space basis is \(\boxed{\{(1,0),(0,1)\}}\), dimension 2. Null vectors are t(−2,1,0), so a null-space basis is \(\boxed{\{(-2,1,0)\}}\), dimension 1.

**9.01** **Yes**, a zero combination forces each coordinate coefficient to zero.

**9.02** **No**, 3(1,2) − (3,6) = 0 is nontrivial.

**9.03** **No**, coefficient 1 on zero already gives a nontrivial relation.

**9.04** \(\boxed4\).

**9.05** \(\boxed3\).

**9.06** The **empty list**, not a list containing zero.

**9.07** Subtract two representations; independence forces all coefficient differences to vanish.

**9.08** **No**, the 3-by-4 column matrix has at most three pivots, so its homogeneous system has a free variable.

**9.09** Row operations change output coordinates and may move the entire spanned subspace. They preserve column dependencies, not necessarily the actual column vectors' span.

**9.10** Use original column 1: \(\boxed{\{(1,2)\}}\).

**9.11** (1,0),(0,1),(1,1) span the plane but are dependent because the third is the sum of the first two.

**9.12** Second coordinate gives 2t = 6; first gives s + t = 7. Thus \(\boxed{(4,3)}\).

**9.13** \(-(1,0)+3(1,2)=\boxed{(2,6)}\).

**9.14** \(\boxed{(4,2,-1)}\).

**9.15** For example \(\boxed{\{(1,1),(0,1)\}}\). They are nonparallel and span the original list.

**9.16** x₁ = −2s − 3t with x₂ = s,x₃ = t, giving basis \(\boxed{\{(-2,1,0),(-3,0,1)\}}\).

**9.17** **Dependent:** v₁ + v₂ − v₃ = 0.

**9.18** \(\boxed3\), corresponding to the independent entries a,b,c in \(\begin{pmatrix}a&b\\b&c\end{pmatrix}\).

**9.19** The set of reachable combinations stays unchanged: substitute that vector's old combination wherever it appears in a new combination.

**9.20** Independence forces a pivot in each of the n columns of their n-by-n matrix. There are then n row pivots as well, so every target has a solution. Thus the list also spans.
