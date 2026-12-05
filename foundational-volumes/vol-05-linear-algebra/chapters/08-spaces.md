# 8. Span, Subspaces, and Vector Spaces

**Starting point:** Linear combinations, homogeneous systems, and matrix maps.

**Destination:** Describe all combinations of available vectors, test subspaces, and recognise vectors beyond coordinate arrows.

## Readiness check

- **8.R1:** Calculate 2(1,0) − 3(0,1).
- **8.R2:** Does the line y = 2x contain the origin?
- **8.R3:** Why does every homogeneous system have the zero solution?

Review Chapters 1, 3, and 6 if needed.

## 8.1 Span is the set of all available combinations

The **span** of v₁,…,vₖ is

\[
\operatorname{span}\{v_1,\ldots,v_k\}
=\{c_1v_1+\cdots+c_kv_k:c_j\in\mathbb R\}.
\]

It is a set, not one particular sum. Coefficients are unrestricted real numbers.

One nonzero vector spans a line through the origin. Two nonparallel plane vectors span the whole plane. Adding a vector already in the span does not enlarge it.

### Worked example: redundant generators

The vectors (1,2) and (2,4) span just the line y = 2x:

\[
s(1,2)+t(2,4)=(s+2t)(1,2).
\]

Every combination lies on the line, and every line vector r(1,2) is obtained with s = r,t = 0.

Showing both containments identifies the whole span, not just part of it.

### Guided practice

- **8.G1:** Determine whether (3,6) and (3,5) belong to the span of (1,2).

## 8.2 A subspace is closed under the vector operations

A subset W of \(\mathbb R^n\) is a **subspace** if:

1. It contains zero.
2. If u,v belong to W, then u + v belongs to W.
3. If u belongs to W and c is real, then cu belongs to W.

The last two properties are closure under addition and scalar multiplication. They ensure every linear combination of members remains in W.

The zero subspace \(\{0\}\) and the whole \(\mathbb R^n\) are valid boundary cases.

To refute a subspace claim, one failed requirement is enough. To prove it, cover all requirements for arbitrary members, not just some examples.

:::figure subspace-affine
A line through the origin is closed under real scaling. A parallel line displaced from the origin is not a subspace, even though it has the same geometric direction.
:::

### Worked example: a plane through the origin

Let \(W=\{(x,y,z):x+y-z=0\}\).

Zero satisfies the equation. If u and v satisfy it, adding their equations shows u + v does too. Multiplying the equation for u by any real c shows cu also satisfies it. Thus W is a subspace.

This argument extends to every homogeneous linear system.

### Worked example: a tempting nonexample

The first quadrant \(\{(x,y):x\ge0,y\ge0\}\) contains zero and is closed under addition. But −1 times (1,0) leaves it. It is not a real vector subspace.

Nonnegative combinations model useful practical sets, but subspace closure requires **all** real scalars.

## 8.3 Every span is a subspace

Zero is obtained using all coefficients zero. Adding two combinations adds their corresponding coefficients. Scaling a combination scales those coefficients. All results remain combinations of the same generators.

Furthermore, the span is the smallest subspace containing the generators: any such subspace must contain all their linear combinations.

The span of an empty list is defined as \(\{0\}\), since the empty vector sum is zero.

## 8.4 Column spaces and null spaces

For m-by-n A:

- The **column space**, \(\operatorname{Col}(A)\), is the span of its columns, a subspace of \(\mathbb R^m\).
- The **null space**, \(\operatorname{Null}(A)\), is \(\{x\in\mathbb R^n:Ax=0\}\).

The first contains reachable outputs; the second contains input directions mapped to zero. They generally live in different coordinate spaces.

### Worked example: two different ambient spaces

Let \(A=\begin{pmatrix}1&2&0\\0&0&1\end{pmatrix}\).

Its columns (1,0),(2,0),(0,1) span \(\mathbb R^2\). Its homogeneous equations are x₁ + 2x₂ = 0 and x₃ = 0, so

\[
\operatorname{Null}(A)=\operatorname{span}\{(-2,1,0)\}\subseteq\mathbb R^3.
\]

The null space is not “all zero columns”; its elements are input vectors, not selected matrix columns.

### Guided practice

- **8.G2:** For \(A=\begin{pmatrix}1&1\\2&2\end{pmatrix}\), describe its column space and null space.

## 8.5 Intersections behave better than unions

If U and W are subspaces of the same vector space, their intersection is a subspace: zero lies in both, and both closure properties hold in each set.

Their union usually is not. The horizontal and vertical axes are each subspaces, but their union contains (1,0),(0,1) without containing their sum (1,1).

The **sum** \(U+W=\{u+w:u\in U,w\in W\}\) is a subspace. It is different from the union. For the two axes, the sum is the entire plane.

## 8.6 Vector spaces need not be arrows

A **real vector space** is a collection with addition and real scalar multiplication obeying the familiar rules: addition is associative and commutative, has a zero and additive inverses; scalar multiplication respects products, the scalar 1, and both distributive laws.

These rules allow the same reasoning even when the objects are not coordinate columns.

For example, \(P_2\), the real polynomials of degree at most 2 **including the zero polynomial**, is a vector space under ordinary addition and scaling. The polynomial a + bx + cx² can be represented by coefficient vector (a,b,c).

The set of polynomials of **exactly** degree 2 is not a subspace: it excludes zero and can lose its leading term under addition.

Likewise, real 2-by-2 matrices form a vector space under entrywise addition and scaling. Matrix multiplication is extra structure, not required by the vector-space definition.

## Chapter summary

Span collects all linear combinations. Subspaces retain zero and both closure properties. Column and null spaces encode reachable outputs and lost input directions. Vector-space reasoning also applies to polynomials and matrices when their operations satisfy the same rules.

## Independent exercises

### A. Fluency

- **8.01:** Describe the span of (1,0).
- **8.02:** Is (4,8) in the span of (1,2)?
- **8.03:** Is (4,7) in that span?
- **8.04:** Is the line y = 3x a subspace of \(\mathbb R^2\)?
- **8.05:** Is y = 3x + 1 a subspace?
- **8.06:** Find the null space of \(\begin{pmatrix}1&0\\0&0\end{pmatrix}\).

### B. Understanding

- **8.07:** Why is every span a subspace?
- **8.08:** Why is containing zero necessary but not enough?
- **8.09:** In which ambient spaces do the column and null spaces of a 4-by-3 matrix lie?

### C. Error analysis

- **8.10:** A learner calls the first quadrant a subspace because it is closed under addition. Identify the missing condition.
- **8.11:** A learner identifies the null space with zero columns of a matrix. Explain the type error.

### D. Applications

- **8.12:** Available moves are arbitrary real multiples of (1,1) and (2,2). Can their combinations reach (3,4)?
- **8.13:** Why is a nonnegative-inventory set generally not a real subspace?
- **8.14:** Encode polynomial 2 − 3x + 5x² as a coefficient vector in the order 1,x,x².

### E. Transfer and review

- **8.15:** Find the column space of \(\begin{pmatrix}1&2\\2&4\end{pmatrix}\).
- **8.16:** Find its null space.
- **8.17:** Prove the intersection of two subspaces is a subspace.
- **8.18:** Give two subspaces whose union is not a subspace.
- **8.19:** Explain why polynomials of exactly degree 2 do not form a subspace.

### F. Optional challenge

- **8.20:** Prove the set of symmetric real 2-by-2 matrices is a subspace of the space of all real 2-by-2 matrices.

<!-- SOLUTIONS -->

**8.R1** \(\boxed{(2,-3)}\).

**8.R2** **Yes**, x = y = 0 satisfies it.

**8.R3** Substituting zero gives zero in each equation.

**8.G1** (3,6) = 3(1,2), so it belongs. If (3,5) = c(1,2), the first coordinate forces c = 3 but the second would be 6; it does not belong.

**8.G2** Column space \(\boxed{\operatorname{span}\{(1,2)\}}\); null space \(\boxed{\operatorname{span}\{(-1,1)\}}\), since x₁ + x₂ = 0.

**8.01** The horizontal axis: \(\boxed{\{(t,0):t\in\mathbb R\}}\).

**8.02** **Yes**, coefficient 4.

**8.03** **No**, coefficient 4 would require second component 8.

**8.04** **Yes**, it is the span of (1,3).

**8.05** **No**, it does not contain zero.

**8.06** x₁ = 0 and x₂ is free: \(\boxed{\{(0,t):t\in\mathbb R\}}\).

**8.07** Zero coefficients yield zero; sums and scalar multiples of combinations remain combinations of the same generators.

**8.08** The first quadrant contains zero but fails closure under negative scaling.

**8.09** Column space lies in \(\boxed{\mathbb R^4}\); null space in \(\boxed{\mathbb R^3}\).

**8.10** Closure under every real scalar fails, for example −(1,0) is outside.

**8.11** Null-space members are vectors x satisfying Ax = 0. A zero column only tells us one standard input vector lies in that null space; nonzero-column dependencies can also produce null vectors.

**8.12** **No.** Every reachable vector has equal coordinates.

**8.13** Negative scaling makes a nonzero nonnegative inventory negative. The feasible set imposes restrictions absent from a real subspace.

**8.14** \(\boxed{(2,-3,5)}\).

**8.15** \(\boxed{\operatorname{span}\{(1,2)\}}\), since the second column is twice the first.

**8.16** x₁ + 2x₂ = 0, so \(\boxed{\operatorname{span}\{(-2,1)\}}\).

**8.17** Zero belongs to both. If u,v belong to both, each subspace contains u + v. Each also contains cu for every real c. Thus all conditions hold in their intersection.

**8.18** Horizontal and vertical axes: their union misses (1,1), the sum of (1,0) and (0,1).

**8.19** Zero is excluded. Also x² and −x² add to zero, so addition closure fails.

**8.20** Zero is symmetric. If Aᵀ = A and Bᵀ = B, then \((A+B)^T=A+B\); also \((cA)^T=cA\). Both closure properties follow.
