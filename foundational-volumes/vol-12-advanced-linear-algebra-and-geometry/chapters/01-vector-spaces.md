# 1. Abstract Vector Spaces: Axioms, Subspaces, and Span

**Starting point:** Matrices, vectors, and linear systems from Volume 5.

**Destination:** Work with vector spaces over a general field, test subspaces with the closure criteria, and compute spans without coordinates.

## Readiness check

- **1.R1:** Solve \(2x+y=5,\ x-y=1\) (two equations, two unknowns).
- **1.R2:** Is \(\{(x,y):x+y=1\}\) closed under addition? Test \((1,0)+(0,1)\).
- **1.R3:** Express \((3,1)\) as a combination of \((1,0)\) and \((0,1)\).

## 1.1 Fields and vector spaces

A **field** \(\mathbb{F}\) is a set with addition and multiplication satisfying the field axioms (associativity, commutativity, distributivity, inverses for nonzero elements; \(\mathbb{Q},\mathbb{R},\mathbb{C},\mathbb{F}_p\) examples). A **vector space** \(V\) over \(\mathbb{F}\) is a set with vector addition and scalar multiplication by \(\mathbb{F}\) satisfying eight axioms: addition commutative/associative, zero vector \(\mathbf0\), additive inverses, scalar distributivity \((a+b)\mathbf{v}=a\mathbf{v}+b\mathbf{v}\), \(a(b\mathbf{v})=(ab)\mathbf{v}\), \(1\mathbf{v}=\mathbf{v}\). (*Definitions; no proof obligations. Standard consequences — \(0\mathbf{v}=\mathbf0\), \((-1)\mathbf{v}=-\mathbf{v}\), uniqueness of zero — follow by short algebra from the axioms; see Volume 5.*)

Examples to keep in mind: \(\mathbb{F}^n\) (tuples), polynomials \(\mathbb{F}[x]\), function spaces, \(\mathbb{R}^2\) viewed over \(\mathbb{Q}\) (same addition, more scalars forgotten — dimension explodes, Chapter 2). The scalar field is part of the data: a set can be a vector space over one field and not another.

### Worked example: is this a vector space?

Let \(V=\{(x,y)\in\mathbb{R}^2:y\ge0\}\) with componentwise operations. Take \(\mathbf{v}=(0,1)\in V\); \((-1)\mathbf{v}=(0,-1)\notin V\). Scalar multiplication fails to close, so \(V\) is not a vector space over \(\mathbb{R}\). (It is a cone.) Closure under *both* operations is non-negotiable.

## 1.2 Subspaces

A **subspace** \(W\subseteq V\) is a subset that is itself a vector space under the inherited operations. **Subspace test (proved here from the axioms):** nonempty \(W\) is a subspace iff closed under addition and scalar multiplication (equivalently: closed under all linear combinations \(a\mathbf{u}+b\mathbf{v}\)). Proof sketch: \(\mathbf0\in W\) (take \(0\mathbf{w}\)); inverses via \((-1)\mathbf{w}\); remaining axioms inherited. This test replaces checking eight axioms.

### Worked example: a plane through the origin

\(W=\{(x,y,z):x+2y-z=0\}\subseteq\mathbb{R}^3\). Nonempty (\(0\in W\)). If \(\mathbf{u},\mathbf{v}\in W\) and \(a,b\in\mathbb{R}\), the first coordinate of \(a\mathbf{u}+b\mathbf{v}\) etc. satisfies the equation by linearity: \((au_1+bv_1)+2(au_2+bv_2)-(au_3+bv_3)=a\cdot0+b\cdot0=0\). So \(W\) is a subspace. Contrast \(x+2y-z=1\): same linearity shows the difference of two points lies in the homogeneous plane, but \(\mathbf0\notin W\) — an affine plane, not a subspace (Chapter 15).

:::figure subspace-plane
The subspace \(W=\{(x,y,z):x+2y-z=0\}\) through the origin (a plane), with two vectors \(\mathbf{u},\mathbf{v}\in W\) and their combination \(a\mathbf{u}+b\mathbf{v}\) (dashed) remaining in \(W\). The parallel affine plane \(x+2y-z=1\) (faint) contains no origin and is not a subspace — the visual difference between Chapters 1 and 15.
:::

:::figure span-plane
Span of \((1,0,0),(0,1,0)\) is the \(z=0\) plane (shaded); adding \((1,1,1)\) (arrow leaving the plane) spans \(\mathbb{R}^3\) since \((0,0,1)=(1,1,1)-(1,0,0)-(0,1,0)\) (§1.3). Span is reach from the origin: two vectors reach a plane, three independent directions reach space.
:::

## 1.3 Span and linear combinations

The **span** of \(S\subseteq V\) is the set of all finite linear combinations of elements of \(S\); it is the smallest subspace containing \(S\) (*proved*: it satisfies the subspace test, and any subspace containing \(S\) contains all combinations). A set **spans** \(V\) if its span is \(V\). Vectors \(\mathbf{v}_1,\dots,\mathbf{v}_k\) are **linearly dependent** if some nontrivial combination is \(\mathbf0\); otherwise **independent** (Chapter 2 develops this fully). Note \(0\mathbf{v}=\mathbf0\) always, so singletons \(\{\mathbf{v}\ne\mathbf0\}\) are independent, \(\{\mathbf0\}\) is dependent.

### Worked example: span in \(\mathbb{R}^3\)

Span of \((1,0,0)\) and \((0,1,0)\) is \(\{(a,b,0)\}\): the \(xy\)-plane (\(z=0\) plane). Adding \((1,1,1)\) escapes the plane: \((0,0,1)=(1,1,1)-(1,0,0)-(0,1,0)\) is now a combination, and the span becomes all of \(\mathbb{R}^3\) (Exercise 1.15). Spanning is a statement about reach, not about the listed vectors' positions alone.

Common mistakes: (i) calling an affine set a subspace (origin test); (ii) forgetting scalar closure (cone example); (iii) assuming span of two vectors in \(\mathbb{R}^3\) is "the line through them" (it is the plane through origin and both, unless parallel).

### Guided practice

- **1.G1:** Test \(W=\{(x,y):y=2x\}\) in \(\mathbb{R}^2\) for subspace-hood by the closure test.
- **1.G2:** Is \(\{(x,y):x\ge0\}\) a subspace of \(\mathbb{R}^2\)? One-line verdict with a counterexample combination.

## Chapter summary

Vector spaces over a field \(\mathbb{F}\) are defined by eight axioms; subspaces are recognised by the closure test (proved from the axioms). Span is the set of finite linear combinations, the smallest containing subspace. The origin is the fastest subspace screen: no \(\mathbf0\), no subspace.

## Independent exercises

### A. Fluency

- **1.01:** Is \(\{(x,y):x=0\}\) a subspace of \(\mathbb{R}^2\)? Apply the test.
- **1.02:** Span of \(\{(1,2)\}\) in \(\mathbb{R}^2\) in words (a line through origin and point).
- **1.03:** Is \(\mathbb{R}^2\) a vector space over \(\mathbb{Q}\)? (Same operations, restricted scalars.)
- **1.04:** Test \(W=\{(x,y,z):z=x+y\}\) subspace.
- **1.05:** Give a linear combination equation showing \(\mathbf0\) is in every span (trivial combination).
- **1.06:** Is \(\{(x,y):xy=0\}\) (union of axes) a subspace? Test closure.

### B. Understanding

- **1.07:** Why does the subspace test need only closure, not all eight axioms?
- **1.08:** Why is the scalar field part of the space's data (example \(\mathbb{R}\) over \(\mathbb{Q}\) vs \(\mathbb{R}\))?
- **1.09:** Show every subspace contains \(\mathbf0\) from the test's hypotheses.

### C. Checks and counterexamples

- **1.10:** Claim: "Any set containing \(\mathbf0\) and closed under addition is a subspace." Refute.
- **1.11:** Claim: "A line in \(\mathbb{R}^2\) (any line) is a subspace." Refute/correct.

### D. Applications

- **1.12:** Polynomials of degree \(\le2\) inside \(\mathbb{R}[x]\): subspace? Test with \(a p(x)+b q(x)\) degree bound.
- **1.13:** Solutions of homogeneous system \(Ax=\mathbf0\) form a subspace of \(\mathbb{F}^n\) (Volume 5 link): why, in one line via linearity.
- **1.14:** Even functions \(f(-x)=f(x)\) in the space of all functions \(\mathbb{R}\to\mathbb{R}\): subspace test.

### E. Transfer and review

- **1.15:** Show \((0,0,1)\) is in \(\operatorname{span}\{(1,0,0),(0,1,0),(1,1,1)\}\) (worked example follow-up).
- **1.16:** Is \(\operatorname{span}\{(1,1),(2,2)\}\) in \(\mathbb{R}^2\) the line \(y=x\)? Justify.
- **1.17:** Finite field check: is \(\mathbb{F}_2^2\) closed under its operations (list \(\mathbf0\) inverse = itself)?
- **1.18:** Intersection of two subspaces is a subspace (prove via test). Union need not be (hint: axes).
- **1.19:** \(\{(x,y):y=x^2\}\): subspace? Test \((1,1)+(1,1)=(2,2)\) vs parabola.

### F. Optional challenge

- **1.20:** \(V=\mathbb{R}^2\) over \(\mathbb{Q}\): explain why \((1,0),(\sqrt2,0)\) are linearly independent over \(\mathbb{Q}\) but dependent over \(\mathbb{R}\), foreshadowing Chapter 2's field-dependence of dimension.

<!-- SOLUTIONS -->

**1.R1** Adding: \(3x=6\), \(x=2\); then \(y=x-1=1\) (check \(2\cdot2+1=5\)): \(\boxed{(2,1)}\).

**1.R2** \((1,0)+(0,1)=(1,1)\) has sum \(2\ne1\): not closed under addition.

**1.R3** \(\boxed{3(1,0)+1(0,1)}\).

**1.G1** Contains \(\mathbf0\); if \(y_1=2x_1,\ y_2=2x_2\) then \(a y_1+b y_2=2(ax_1+bx_2)\): subspace.

**1.G2** No: \((-1)(1,0)=(-1,0)\) leaves the set.

**1.01** Yes: first coordinate of \(a\mathbf{u}+b\mathbf{v}\) is \(a\cdot0+b\cdot0=0\); contains \(\mathbf0\).

**1.02** Line \(\{t(1,2)\}\) through origin and \((1,2)\).

**1.03** Yes: \(\mathbb{Q}\subseteq\mathbb{R}\) scalars act componentwise; axioms restrict. (Dimension over \(\mathbb{Q}\) is uncountable — Chapter 2's warning.)

**1.04** Yes: \(z\)-coordinate of combination is \(a(x_1+y_1)+b(x_2+y_2)=(ax_1+bx_2)+(ay_1+by_2)\).

**1.05** Empty combination \(=\mathbf0\) (or \(0\mathbf{v}_1+\cdots+0\mathbf{v}_k\)).

**1.06** No: \((1,0),(0,1)\) in set, sum \((1,1)\) has \(xy=1\ne0\), outside.

**1.07** The other axioms are inherited from \(V\); only closure plus nonemptiness (giving \(\mathbf0\) and inverses via \((-1)\mathbf{w}\)) needs checking. Proof in §1.2.

**1.08** Independence/span quantifies over scalars: over \(\mathbb{R}\), \((1,0),(\sqrt2,0)\) are dependent (real multiple); over \(\mathbb{Q}\) no rational multiple works. Same set, different field, different dimension.

**1.09** \(W\) nonempty gives \(\mathbf{w}\in W\); \(0\mathbf{w}=\mathbf0\) (axiom consequence) lies in \(W\) by scalar closure.

**1.10** Counterexample: upper half-plane \(\{y\ge0\}\) contains \(\mathbf0\), closed under addition, but \((-1)(0,1)=(0,-1)\) outside. Scalar closure is essential.

**1.11** False: only lines through the origin are subspaces. \(y=1\) line lacks \(\mathbf0\) and is not closed under scaling.

**1.12** Yes: \(\deg(ap+bq)\le2\) (degree of sum \(\le\max\) degrees \(\le2\), with the zero polynomial counted as degree \(-\infty\)/inside by convention). Subspace test passes.

**1.13** \(A(a\mathbf{u}+b\mathbf{v})=aA\mathbf{u}+bA\mathbf{v}=\mathbf0\).

**1.14** Yes: \((af+bg)(-x)=af(-x)+bg(-x)=af(x)+bg(x)\); closed.

**1.15** \((0,0,1)=(1,1,1)-(1,0,0)-(0,1,0)\): coefficients \((-1,-1,1)\) on the three spanning vectors.

**1.16** Yes: combinations \(a(1,1)+b(2,2)=(a+2b,a+2b)\), all points \((t,t)\); conversely \((t,t)=t(1,1)\).

**1.17** In \(\mathbb{F}_2\), \(-1=1\), so \(\mathbf{v}+\mathbf{v}=\mathbf0\): every element is its own inverse; closure holds componentwise (field operations). It is a vector space over \(\mathbb{F}_2\).

**1.18** Intersection: \(\mathbf0\) in both; combinations stay in each, hence in intersection. Union: axes \(\{(x,0)\}\cup\{(0,y)\}\) are subspaces whose union is not closed under addition (§1.06).

**1.19** No: \((1,1)+(1,1)=(2,2)\notin\) parabola (\(2\ne4\)), though both summands lie on it.

**1.20** Over \(\mathbb{Q}\): \(a(1,0)+b(\sqrt2,0)=(a+b\sqrt2,0)=\mathbf0\) with \(a,b\in\mathbb{Q}\) forces \(a=b=0\) (irrationality of \(\sqrt2\): if \(b\ne0\), \(\sqrt2=-a/b\in\mathbb{Q}\)). Over \(\mathbb{R}\): \((\sqrt2,0)=\sqrt2(1,0)\) is a nontrivial relation. Dimension depends on \(\mathbb{F}\).
