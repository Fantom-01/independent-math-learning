# 5. Matrix Arithmetic and Composition

**Starting point:** Vectors, dot products, and coefficient arrays.

**Destination:** Check matrix dimensions, multiply using rows and columns, and explain why order matters.

## Readiness check

- **5.R1:** Calculate (1,2) · (3,4).
- **5.R2:** Calculate 2(3,−1).
- **5.R3:** How many entries are in an array with 2 rows and 3 columns?

Review Chapters 1–2 if needed.

## 5.1 Dimensions tell you what can happen

An m-by-n matrix has m rows and n columns. Entry \(a_{ij}\) lies in row i, column j. In this book matrix entry indices start at 1.

For

\[
A=\begin{pmatrix}1&2&0\\-1&3&4\end{pmatrix},
\]

the dimensions are 2 by 3, \(a_{12}=2\), and \(a_{23}=4\).

Matrices of the same dimensions add entrywise. Scalars multiply every entry. Subtraction is addition of a negative.

An m-by-n zero matrix has every entry zero. Its size matters even when we abbreviate it as 0.

## 5.2 Matrix–vector multiplication combines columns

If A is m by n and x has n entries, Ax has m entries:

\[
A\mathbf x=x_1\mathbf a_1+\cdots+x_n\mathbf a_n,
\]

where \(\mathbf a_j\) is column j of A.

Equivalently, output entry i is the dot product of row i with x. These are the column and row viewpoints of Chapter 3.

### Worked example: a rectangular product

\[
\begin{pmatrix}1&2&0\\-1&3&4\end{pmatrix}
\begin{pmatrix}2\\1\\-1\end{pmatrix}
=\begin{pmatrix}4\\-3\end{pmatrix}.
\]

First output: 1(2) + 2(1) + 0(−1) = 4. Second: −1(2) + 3(1) + 4(−1) = −3.

As columns this is \(2(1,-1)+(2,3)-(0,4)\), the same result.

### Guided practice

- **5.G1:** Multiply \(\begin{pmatrix}2&-1\\0&3\end{pmatrix}(4,2)\). Show a row calculation and a column combination.

## 5.3 Matrix multiplication applies one rule after another

Suppose B takes n-coordinate inputs to k-coordinate outputs, and A takes those k-coordinate outputs to m-coordinate outputs. Their product AB takes n-coordinate inputs to m-coordinate outputs.

\[
(m\times k)(k\times n)\longrightarrow(m\times n).
\]

The inner dimensions must agree. Entry (i,j) of AB is row i of A dotted with column j of B:

\[
(AB)_{ij}=\sum_{\ell=1}^{k}a_{i\ell}b_{\ell j}.
\]

Why this rule? Column j of AB must be A applied to column j of B, so that \(A(Bx)=(AB)x\) for every x.

:::figure matrix-product
One output entry is formed by matching a row of the left matrix with a column of the right matrix. The shared dimension counts paired products.
:::

### Worked example: calculate both orders

Let

\[
A=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
B=\begin{pmatrix}2&0\\0&3\end{pmatrix}.
\]

Then

\[
AB=\begin{pmatrix}2&6\\0&3\end{pmatrix},\qquad
BA=\begin{pmatrix}2&4\\0&3\end{pmatrix}.
\]

Both products exist, but are different. In AB, B acts first.

With rectangular matrices, one order may not even be defined. Dimensions must be checked before any arithmetic.

### Guided practice

- **5.G2:** If A is 2 by 3 and B is 3 by 4, state the dimensions of AB. Is BA defined?

## 5.4 Rules that survive—and rules that do not

Matrix multiplication is associative:

\[
A(BC)=(AB)C
\]

when dimensions fit. It distributes over addition, but is generally **not commutative**.

The n-by-n **identity** \(I_n\) has diagonal entries 1 and all others zero. For m-by-n A:

\[
I_mA=A=AI_n.
\]

A square matrix can be multiplied repeatedly: \(A^2=AA\), with \(A^0=I\).

From AB = AC one cannot generally cancel A. If A maps two different vectors or columns to the same result, information has been lost. Chapter 7 gives the invertibility condition that permits cancellation.

Also AB = 0 need not make either factor zero. For example, diagonal matrices with diagonals (1,0) and (0,1) multiply to zero.

## 5.5 Transpose exchanges rows and columns

The **transpose** \(A^T\) has entry \(a_{ji}\) in position (i,j). A 2-by-3 matrix becomes 3 by 2.

For the first matrix in this chapter,

\[
A^T=\begin{pmatrix}1&-1\\2&3\\0&4\end{pmatrix}.
\]

The key product rule reverses order:

\[
(AB)^T=B^TA^T.
\]

Entry (i,j) on either side is the same sum of paired entries with their row/column roles exchanged. Writing \(A^TB^T\) instead would often have the wrong dimensions.

For column vectors, \(u^Tv\) is their scalar dot product. By contrast, \(uv^T\) is an **outer product**, a matrix. Types and dimensions distinguish them.

## 5.6 Computing conventions are not universal

Some software uses `*` for entrywise multiplication and a different operator for matrix multiplication. A row vector and column vector may also be different array shapes.

This book uses AB for matrix multiplication. Entrywise multiplication, when intended, will be named explicitly. Do not infer a library's behaviour from mathematical notation alone.

## Chapter summary

Dimensions determine valid operations. Matrix multiplication represents composition and combines columns, so its row-by-column rule is purposeful. Preserve factor order, use identities of the correct size, and reverse order when transposing a product.

## Independent exercises

### A. Fluency

- **5.01:** State the dimensions of \(\begin{pmatrix}1&2&3\\4&5&6\end{pmatrix}\).
- **5.02:** Add \(\begin{pmatrix}1&2\\3&4\end{pmatrix}\) and \(\begin{pmatrix}2&-1\\0&5\end{pmatrix}\).
- **5.03:** Multiply \(\begin{pmatrix}1&2\\3&4\end{pmatrix}(2,-1)\).
- **5.04:** Transpose \(\begin{pmatrix}1&2&3\\4&5&6\end{pmatrix}\).
- **5.05:** Find \(I_2(3,-2)\).
- **5.06:** If A is 4 by 2 and B is 2 by 5, what size is AB?

### B. Understanding

- **5.07:** Why must the inner dimensions agree in a matrix product?
- **5.08:** Why does AB apply B before A?
- **5.09:** Distinguish \(u^Tv\) and \(uv^T\) for n-coordinate columns.

### C. Error analysis

- **5.10:** A learner assumes AB = BA for all square matrices. Use the chapter's A,B to refute it.
- **5.11:** A learner transposes AB as \(A^TB^T\). Give the correct rule.

### D. Applications

- **5.12:** A price row (2,5) multiplies quantity column (3,4). Find total cost.
- **5.13:** A 3-by-2 matrix maps two inputs to how many outputs?
- **5.14:** A program multiplies a 2-by-3 matrix by a 2-component column. Explain the shape error.

### E. Transfer and review

- **5.15:** Square \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\).
- **5.16:** For u = (1,2), v = (3,4), compute \(uv^T\).
- **5.17:** Give two nonzero 2-by-2 matrices whose product is zero.
- **5.18:** Verify \((AB)^T=B^TA^T\) for the chapter's A,B.
- **5.19:** Show \(A(x+y)=Ax+Ay\) using the column-combination definition.

### F. Optional challenge

- **5.20:** Expand \((A+B)^2\) for square matrices of the same size. Under what condition may the middle terms be combined as 2AB?

<!-- SOLUTIONS -->

**5.R1** \(3+8=\boxed{11}\).

**5.R2** \(\boxed{(6,-2)}\).

**5.R3** \(\boxed6\).

**5.G1** Row outputs are 8 − 2 = 6 and 6, giving \(\boxed{(6,6)}\). Columns give \(4(2,0)+2(-1,3)=(6,6)\).

**5.G2** AB is \(\boxed{2\text{ by }4}\). BA would require 4 = 2 as inner dimensions, so it is undefined.

**5.01** \(\boxed{2\text{ by }3}\).

**5.02** \(\boxed{\begin{pmatrix}3&1\\3&9\end{pmatrix}}\).

**5.03** Outputs 2 − 2 and 6 − 4 give \(\boxed{(0,2)}\).

**5.04** \(\boxed{\begin{pmatrix}1&4\\2&5\\3&6\end{pmatrix}}\).

**5.05** \(\boxed{(3,-2)}\).

**5.06** \(\boxed{4\text{ by }5}\).

**5.07** Each row and column dot product needs matching numbers of entries; composition also requires the intermediate output/input dimensions to match.

**5.08** \(ABx=A(Bx)\), so B first transforms x and A transforms that result.

**5.09** The first is a 1-by-1 scalar dot product; the second is an n-by-n outer-product matrix.

**5.10** Their products have upper-right entries 6 and 4, respectively, so are unequal.

**5.11** \(\boxed{(AB)^T=B^TA^T}\).

**5.12** \(2(3)+5(4)=\boxed{26}\) cost units.

**5.13** \(\boxed3\).

**5.14** The matrix needs 3 input components, not 2.

**5.15** \(\boxed{\begin{pmatrix}1&2\\0&1\end{pmatrix}}\), by row-by-column multiplication.

**5.16** \(\boxed{\begin{pmatrix}3&4\\6&8\end{pmatrix}}\).

**5.17** For example \(\begin{pmatrix}1&0\\0&0\end{pmatrix}\) and \(\begin{pmatrix}0&0\\0&1\end{pmatrix}\). Their nonzero diagonal entries occupy different positions, so every product entry is zero.

**5.18** Both sides equal \(\boxed{\begin{pmatrix}2&0\\6&3\end{pmatrix}}\).

**5.19** The coefficient of column j on the left is \(x_j+y_j\). Distribute each scalar sum, then group all x terms and all y terms.

**5.20** \(\boxed{A^2+AB+BA+B^2}\). The middle sum equals 2AB when AB = BA; that condition is also necessary over the reals.
