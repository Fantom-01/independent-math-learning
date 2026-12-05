# 10. Linear Maps, Kernels, and Dimension

**Starting point:** Linear transformations, bases, rank, and subspaces.

**Destination:** Describe a linear map independently of coordinates, prove rank–nullity, and interpret solution sets as a particular answer plus lost directions.

## Readiness check

- **10.R1:** What are the two requirements for a basis?
- **10.R2:** What is the null space of a matrix?
- **10.R3:** How many free variables does a rank-2 matrix with 5 columns have?

Review Chapters 7–9 if needed.

## 10.1 Kernel and image name the structural sets

For a linear map T: V → W:

- Its **kernel** is \(\ker T=\{v:T(v)=0\}\).
- Its **image** is \(\operatorname{im}T=\{T(v):v\in V\}\).

Both are subspaces of their respective spaces. Kernel closure follows from T(au + bv) = aT(u) + bT(v) = 0. Image closure follows by writing aT(u) + bT(v) = T(au + bv).

For T(x) = Ax in standard coordinates, these are Null(A) and Col(A).

The map is **injective** exactly when its kernel is {0}. If T(u) = T(v), then T(u − v) = 0; a zero kernel forces u = v. Conversely, injectivity allows only zero to share zero's image.

It is **surjective onto W** exactly when its image is W. Stating the target space remains essential.

## 10.2 Rank–nullity accounts for every input freedom

For finite-dimensional V,

\[
\dim V=\dim\ker T+\dim\operatorname{im}T.
\]

The image dimension is the map's **rank**; kernel dimension is its **nullity**.

### Why the formula holds

Take a basis \(k_1,\ldots,k_s\) of the kernel and extend it to a basis of V:

\[
k_1,\ldots,k_s,v_1,\ldots,v_r.
\]

The images T(v₁),…,T(vᵣ) span the image because the kernel-basis terms contribute zero to every mapped combination.

They are independent: if \(\sum c_jT(v_j)=0\), then \(\sum c_jv_j\) belongs to the kernel and can be written as a combination of the k's. Independence of the full input basis forces all c's to zero.

Thus the image has basis length r, the kernel has basis length s, and the input basis has length r + s.

This is the proof behind “number of columns = pivots + free variables”.

:::figure rank-nullity
Five input dimensions can split into two invisible kernel directions and three independent output directions. Rank–nullity counts input freedom, not the entire codomain.
:::

### Guided practice

- **10.G1:** A linear map \(\mathbb R^5\to\mathbb R^4\) has rank 3. Find its nullity and decide whether it is injective or onto its stated codomain.

## 10.3 Whole solution sets are translated kernels

If T(p) = b, then

\[
T(x)=b\quad\Longleftrightarrow\quad x=p+k
\text{ for some }k\in\ker T.
\]

Indeed, T(x − p) = b − b = 0. Conversely T(p + k) = b + 0.

The solution set is an **affine subspace**, a translated kernel. It is a vector subspace only if it includes zero, equivalently b = 0 for a reachable target.

### Worked example

For T(x,y,z) = (x + z,y), the kernel is \(\operatorname{span}\{(-1,0,1)\}\). Target (4,2) has particular solution p = (4,2,0). All solutions are

\[
(4,2,0)+t(-1,0,1).
\]

Their outputs agree because movement in the kernel is invisible to T.

## 10.4 Abstract maps still have coordinate matrices

Choose input basis \(\mathcal B=(b_1,\ldots,b_n)\) and output basis \(\mathcal C\). Column j of the matrix M is \([T(b_j)]_{\mathcal C}\). Then

\[
[T(v)]_{\mathcal C}=M[v]_{\mathcal B}.
\]

The matrix depends on the chosen bases; kernel dimension, image dimension, and injectivity do not.

### Worked example: evaluating a polynomial

Let \(T:P_2\to\mathbb R^2\) send p to (p(0),p(1)).

For input basis (1,x,x²), the basis images are (1,1),(0,1),(0,1). Thus

\[
M=\begin{pmatrix}1&0&0\\1&1&1\end{pmatrix}.
\]

Its rank is 2 and nullity 1. The kernel polynomials have a = 0 and b + c = 0, so are multiples of x² − x.

Different polynomials can agree at two sample points. Two measurements cannot identify all three coefficient freedoms.

### Guided practice

- **10.G2:** Find the matrix of T(a + bx) = (a,a + b) in input basis (1,x) and standard output coordinates. Is it invertible?

## 10.5 Similarity changes coordinates, not the map

For T: \(\mathbb R^n\to\mathbb R^n\) with standard matrix A, use the same new basis for input and output. If P contains that basis's vectors as columns, then

\[
[T]_{\mathcal B}=P^{-1}AP.
\]

Read right to left: P converts basis coordinates to standard coordinates; A acts; P⁻¹ converts the result back.

Matrices related this way are **similar**. The rule is not PAP⁻¹ for this convention.

Later, an eigenvector basis will make the new matrix diagonal, exposing independent update directions.

## 10.6 Row space and the four fundamental subspaces

The **row space** Row(A) is the span of the rows, treated as vectors in the input space \(\mathbb R^n\). Reversible row operations preserve this span: every new row combines old rows, and the reverse operations recover the old ones.

The nonzero rows of an echelon form are independent because their leading positions step to the right. They therefore form a row-space basis. There are r of them, so row-space dimension equals column-space dimension r.

This contrasts with column spaces: row operations preserve the row space itself, but only the dependency relationships among columns. Use reduced nonzero rows for a row-space basis, and original pivot columns for a column-space basis.

There are four associated spaces for m-by-n A of rank r:

| Space | Ambient space | Dimension |
|---|---|---|
| Row(A) | \(\mathbb R^n\) | r |
| Null(A) | \(\mathbb R^n\) | n − r |
| Col(A) | \(\mathbb R^m\) | r |
| Null(Aᵀ), the left null space | \(\mathbb R^m\) | m − r |

The equation Ax = 0 says x is perpendicular to every row, so Null(A) is exactly the orthogonal complement of Row(A). Likewise, Aᵀy = 0 says y is perpendicular to every column. Chapter 13 develops orthogonal complements further.

### Worked example: separate the two ambient spaces

For \(A=\begin{pmatrix}1&2&0\\0&0&1\end{pmatrix}\), the row space has basis (1,2,0),(0,0,1) in \(\mathbb R^3\). Its perpendicular null direction is (−2,1,0).

The columns span all of \(\mathbb R^2\), leaving only the zero vector perpendicular to them. Thus the left null space is \(\{0\}\). The dimensions are respectively 2,1,2,0.

The same rank r appears in both ambient spaces, but their dimensions and missing directions need not match.

:::figure four-spaces
For this rank-two map, the three-dimensional input has a two-dimensional row space and a one-dimensional null space. The two-dimensional output is entirely reachable; its left null space has dimension zero.
:::

## 10.7 Limits of dimension counting

Rank–nullity applies to linear maps on finite-dimensional spaces here. It does not say any collection of nonlinear measurements loses exactly “input count minus output count” in the same sense.

Even for linear data, exact rank can be unstable under tiny changes. A nearly dependent collection may be mathematically independent but practically difficult to distinguish.

Dimension gives a structural constraint; noise and numerical precision require additional analysis.

## Chapter summary

Kernel measures invisible input directions; image measures reachable outputs. Rank–nullity accounts for all input dimensions. Solution families are translated kernels, and coordinate matrices represent maps relative to explicitly chosen bases.

## Independent exercises

### A. Fluency

- **10.01:** A map from \(\mathbb R^6\) has rank 4. Find its nullity.
- **10.02:** Find the kernel of T(x,y) = (x,0).
- **10.03:** Find its image in \(\mathbb R^2\).
- **10.04:** Is that T injective?
- **10.05:** Is it onto \(\mathbb R^2\)?
- **10.06:** If a map \(\mathbb R^3\to\mathbb R^3\) has zero nullity, find its rank.

### B. Understanding

- **10.07:** Why is zero kernel equivalent to injectivity?
- **10.08:** Why can rank be smaller than the codomain dimension?
- **10.09:** What changes, and what stays intrinsic, when bases change?

### C. Error analysis

- **10.10:** A learner says rank + nullity equals the number of rows of every matrix. Correct it.
- **10.11:** A learner calls the solution set of x + y = 1 a subspace. Refute this and give the correct description.

### D. Applications

- **10.12:** A 4-by-7 measurement matrix has rank 4. How many independent input freedoms are invisible? Find its row-space and left-null-space dimensions as well.
- **10.13:** Give two different polynomials in \(P_2\) agreeing at 0 and 1.
- **10.14:** For T(x,y,z) = (x + z,y), find all inputs producing (2,−1).

### E. Transfer and review

- **10.15:** Find the matrix of p ↦ (p(0),p(1)) on \(P_2\) in basis (1,x,x²).
- **10.16:** Give a basis for that map's kernel.
- **10.17:** State the coordinate-change formula for a square map when P contains the new basis columns.
- **10.18:** Prove the image of a linear map is a subspace.
- **10.19:** Can a linear map \(\mathbb R^4\to\mathbb R^2\) be injective? Justify.

### F. Optional challenge

- **10.20:** If S and T are composable linear maps, prove \(\operatorname{rank}(S\circ T)\le\operatorname{rank}(T)\).

<!-- SOLUTIONS -->

**10.R1** Independence and spanning the space.

**10.R2** All input vectors x with Ax = 0.

**10.R3** \(\boxed3\).

**10.G1** Nullity \(5-3=\boxed2\), so not injective. Rank 3 < 4, so not onto \(\mathbb R^4\).

**10.G2** Images of 1 and x are (1,1),(0,1), giving \(\boxed{\begin{pmatrix}1&0\\1&1\end{pmatrix}}\). It has two pivots, so is invertible.

**10.01** \(\boxed2\).

**10.02** \(\boxed{\operatorname{span}\{(0,1)\}}\).

**10.03** \(\boxed{\operatorname{span}\{(1,0)\}}\).

**10.04** **No**, the kernel contains nonzero vectors.

**10.05** **No**, outputs always have second component zero.

**10.06** \(\boxed3\).

**10.07** Equal outputs mean the input difference lies in the kernel. If that kernel is zero, the inputs are equal; the converse follows by comparing any kernel vector with zero.

**10.08** Some codomain directions may be unreachable. Rank counts only the image's dimension.

**10.09** Coordinate entries and matrices can change; the map and its kernel/image dimensions do not.

**10.10** It equals the input dimension, the \(\boxed{\text{number of columns}}\).

**10.11** Zero is absent, so it is not a subspace. It is the affine line \((1,0)+t(-1,1)\).

**10.12** Nullity \(7-4=\boxed3\). Row-space dimension equals rank, \(\boxed4\); left-null-space dimension is \(4-4=\boxed0\).

**10.13** For example zero and x² − x both evaluate to zero at 0 and 1.

**10.14** \(\boxed{(2-t,-1,t),\ t\in\mathbb R}\).

**10.15** \(\boxed{\begin{pmatrix}1&0&0\\1&1&1\end{pmatrix}}\).

**10.16** \(\boxed{\{x^2-x\}}\), since a = 0 and b = −c.

**10.17** \(\boxed{P^{-1}AP}\).

**10.18** Zero is T(0). If outputs are T(u),T(v), their combination aT(u) + bT(v) = T(au + bv) is another output. Thus the image has zero and closure.

**10.19** **No.** Rank ≤ 2 forces nullity ≥ 2 by rank–nullity, contradicting the zero kernel required for injectivity.

**10.20** If w₁,…,wᵣ span im T, then S(w₁),…,S(wᵣ) span im(S ∘ T). Their span has dimension at most r, proving the bound.
