# Advanced Linear Algebra and Geometry

**Volume 12 · Mathematics for Independent Learners**

## How to use this book

Volume 5 taught you to compute with matrices in \(\mathbb{R}^n\). This volume asks what those computations mean when the scalars are an arbitrary field, the vectors are functions or polynomials, and no basis is privileged. The payoff is that results proved once — rank–nullity, Cayley–Hamilton, the spectral theorem — apply everywhere, and geometry (forms, conics, isometries) becomes linear algebra with a metric or a signature attached.

The route is deliberate. Chapters 1–3 build the abstract language: vector spaces over a field, bases and dimension, linear maps with kernel/image. Chapter 4 handles coordinates honestly (change of basis, similarity). Chapters 5–6 introduce the two canonical constructions: duals and forms. Chapters 7–8 add inner products, orthogonality, adjoints, and least squares. Chapters 9–11 are the eigenvalue core: eigenpairs, characteristic/minimal polynomials with Cayley–Hamilton, and the spectral theorem. Chapters 12–13 go beyond diagonalisation: invariant subspaces, triangularisation/Schur, Jordan and rational forms. Chapter 14 builds tensor products concretely. Chapters 15–16 return to geometry: affine/Euclidean/projective spaces, conics/quadrics, isometries, and SVD/PCA as spectral corollaries.

### Prerequisites

Use matrices, systems, determinants, and eigenpairs from Volume 5; functions and polynomials from Volumes 2–3. Inner products generalise the dot product you already know. No prior abstract algebra beyond fields-as-scalar-systems is assumed; fields are introduced in Chapter 1.

### The route through the book

- **Chapters 1–4:** fields and vector spaces, subspaces/span; independence, bases, dimension (Steinitz); linear maps, kernel/image, rank–nullity; transition matrices and similarity \(P[T]P^{-1}\).
- **Chapters 5–6:** dual spaces/bases, dual maps (transpose), annihilators; bilinear/quadratic forms, polarisation, congruence, Sylvester's law.
- **Chapters 7–8:** inner products (\(\mathbb{R}\) and \(\mathbb{C}\)), Cauchy–Schwarz, Gram–Schmidt, projections; adjoints, normal operators, abstract least squares.
- **Chapters 9–11:** eigenvalues/diagonalisability; characteristic/minimal polynomials, Cayley–Hamilton (stated); spectral theorem for Hermitian/symmetric operators (lemmas proved, existence sketched).
- **Chapters 12–14:** invariant subspaces, triangularisation/Schur over \(\mathbb{C}\); Jordan and rational canonical forms (stated where deep); tensor products via the universal property.
- **Chapters 15–16:** affine/Euclidean/projective geometry; conics/quadrics by signature, isometry classification, SVD/PCA applications.

### How to study

For every theorem, recite its hypotheses: finite-dimensional? splitting field? simply connected analogues here are "characteristic polynomial splits" (Jordan/dualisability) and "orthonormal basis" (adjoint = transpose). Most errors are hypothesis/field errors — the characteristic-2 and non-splitting exhibits in Chapters 2, 9, 13 exist to train that reflex. Compute in a basis, then translate: ask what is basis-free in your answer.

Two warnings run through the book. *Matrices represent maps; maps are basis-free* (Chapter 4). And *finite-dimensional intuition fails in infinite dimensions* (shift operator, Chapters 2–3) — always note where finiteness was used.

### Questions, solutions, and navigation

Every indexed question has a solution in the final part, after all chapters and the reference. Click a question label to visit its solution; click the solution label to return. For example, **4.R1** is a readiness check, **4.G1** guided practice, and **4.12** Independent Exercise 12 of Chapter 4. The contents contain actual PDF page numbers, and bookmarks provide further navigation.

### Conventions

- \(\mathbb{F}\) is a general field; \(\mathbb{R},\mathbb{Q},\mathbb{C}\) are named when used. Inner products are linear in the **first** argument (Chapter 7 convention, stated wherever conjugation matters).
- Spherical-style convention conflicts do not arise here; basis order for \([T]_{\mathcal{B}}\) is columns = images of basis vectors (Chapter 3).
- Theorems are labelled: *proved*, *sketched*, *stated without proof*, with hypotheses in full. Matrix verifications are evidence, never proof of the general theorem.
- Cayley–Hamilton, Jordan/rational forms, Sylvester uniqueness (sketched), and Schur existence are labelled exactly where used.

### What finite checks can and cannot do

Verifying \(p_A(A)=0\) on three matrices does not prove Cayley–Hamilton; diagonalising symmetric examples does not prove the spectral theorem. This volume computes exhibits honestly (labelled "verification on examples") and states the general theorems with their proof status, so you always know what is proved, what is sketched, and what is borrowed.

### What this volume does—and does not—promise

It gives a first graduate-style course in abstract linear algebra and its geometry: spaces, maps, duals, forms, inner products, spectra, canonical forms (Jordan/rational stated), tensors concretely, and classical geometries. It does not prove the module structure theorem, develop algebraic geometry of varieties, or treat infinite-dimensional functional analysis beyond naming the obstructions. The aim is independent reasoning: know what is canonical, what is chosen, and what the hypotheses buy.


---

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



---

# 2. Linear Independence, Bases, and Dimension

**Starting point:** Span and subspaces from Chapter 1; linear systems from Volume 5.

**Destination:** Test independence over a general field, recognise bases, prove and use dimension invariance, and apply the infinite-dimensional warnings (polynomials, shifting).

## Readiness check

- **2.R1:** Are \((1,0),(2,0)\) in \(\mathbb{R}^2\) linearly independent? Give a nontrivial relation or prove none.
- **2.R2:** Solve \(a(1,1)+b(1,-1)=(3,1)\) for \(a,b\).
- **2.R3:** Express \((0,1)\) in the basis \(\{(1,1),(1,-1)\}\).

## 2.1 Independence and dependence

Vectors \(\mathbf{v}_1,\dots,\mathbf{v}_k\) are **linearly independent** if \(a_1\mathbf{v}_1+\cdots+a_k\mathbf{v}_k=\mathbf0\) implies all \(a_i=0\); otherwise **dependent**: some nontrivial combination gives \(\mathbf0\). Equivalent tests (*proved* in Volume 5 for \(\mathbb{R}^n\), same proofs over any field avoiding division by zero only — field axioms suffice): for \(k\ge2\), dependence iff one vector lies in the span of the others; a set containing \(\mathbf0\) or a repeated vector is dependent; any dependent set has a minimal dependent subset whose removal preserves span.

### Worked example: independence by coordinates

Are \((1,2),(2,1)\) independent in \(\mathbb{R}^2\)? \(a(1,2)+b(2,1)=\mathbf0\) gives \(a+2b=0,\ 2a+b=0\). Multiply/doubling: subtract: \(-3b=0\), \(b=0\), then \(a=0\). Independent. The determinant \(1\cdot1-2\cdot2=-3\ne0\) is the same test in matrix clothing (Volume 5).

Over \(\mathbb{F}_2\) the same-looking pair \((1,1),(1,1)\) is dependent (equal vectors), while \((1,0),(0,1),(1,1)\) in \(\mathbb{F}_2^2\) is dependent since \((1,0)+(0,1)+(1,1)=\mathbf0\) (characteristic 2: \(1+1=0\)). Field arithmetic is not decoration.

## 2.2 Bases and coordinates

A **basis** is an independent spanning set. Every \(\mathbf{v}\in V\) then has a **unique** expression as a combination of basis vectors (*proved*: two expressions subtracted give a dependence relation, forcing coefficients equal). Those coefficients are the **coordinates** of \(\mathbf{v}\) in that basis. Standard basis of \(\mathbb{F}^n\): \(e_i\).

### Worked example: coordinates in a skewed basis

Basis \(\mathbf{b}_1=(1,1),\ \mathbf{b}_2=(1,-1)\) of \(\mathbb{R}^2\) (independent: \(a\mathbf{b}_1+b\mathbf{b}_2=\mathbf0\Rightarrow a+b=0,\ a-b=0\Rightarrow a=b=0\); spanning: dimension count or solve). Coordinates of \((3,1)\): \(a+b=3,\ a-b=1\Rightarrow a=2,b=1\). So \((3,1)=2\mathbf{b}_1+\mathbf{b}_2\); coordinates \((2,1)_{\mathcal{B}}\) — different numbers from standard coordinates \((3,1)\), same vector. Coordinates are basis-relative, vectors are not.

:::figure basis-coordinates
Basis vectors \(\mathbf{b}_1=(1,1),\mathbf{b}_2=(1,-1)\) (diagonals) and the vector \((3,1)=2\mathbf{b}_1+\mathbf{b}_2\) drawn as the parallelogram sum: two steps along \(\mathbf{b}_1\) then one along \(\mathbf{b}_2\) reach \((3,1)\). The grid is the \(\mathcal{B}\)-grid (skew); the vector is basis-free.
:::

:::figure shift-polynomials
Polynomials \(1,x,x^2,x^3,\dots\) on a line (degrees increasing): any finite set spans only up to its maximal degree \(D\), and \(x^{D+1}\) lies outside — \(\mathbb{F}[x]\) has no finite basis. The shift \(S(p)=xp\) moves each basis vector one step right: injective, never surjective onto \(1\) (§2.3).
:::

## 2.3 Dimension

**Steinitz exchange / dimension theorem (stated with proof sketch).** *Any two bases of \(V\) (finite-dimensional) have the same number of elements* — the **dimension** \(\dim V\). Proof idea: each basis vector of one basis is a combination of the other; counting nonzero coefficients gives both inequalities \(|\mathcal{B}|\le|\mathcal{C}|\) and reverse via the exchange argument (standard linear-algebra proof; *sketched here, full proof in references*). Consequences used constantly: \(k\) independent vectors span a \(k\)-dimensional subspace; \(k\) vectors in an \(n\)-dimensional space with \(k>n\) are dependent; an independent set of size \(n=\dim V\) is a basis; spanning set of size \(n\) is a basis.

Infinite-dimensional spaces exist: \(\mathbb{F}[x]\) has basis \(1,x,x^2,\dots\) (no finite spanning set). The **shift operator** \(S(p)=xp\) on \(\mathbb{F}[x]\) is injective but not surjective (\(1\) has no preimage) — finite-dimensional intuition ("injective \(\Leftrightarrow\) surjective") fails exactly beyond finite dimension (Chapter 3 states the finite version with proof).

### Worked example: dimension of a solution space

Solutions of \(x+2y-z=0\) in \(\mathbb{R}^3\) (Chapter 1 subspace): parametrise \(z=x+2y\): \((x,y,x+2y)=x(1,0,1)+y(0,1,2)\). Two independent spanning vectors \(\Rightarrow\) dimension \(2\) (a plane, as pictured). Rank–nullity (Chapter 3) generalises: \(\dim\ker A+\dim\operatorname{im}A=n\).

Common mistakes: (i) calling a spanning set a basis without independence (or vice versa); (ii) assuming dimension is field-independent (Exercise 1.20); (iii) extending finite-dim counting ("\(n\) vectors in \(\mathbb{R}^n\) always independent") — falsely, e.g. \((1,0),(2,0)\).

### Guided practice

- **2.G1:** Coordinates of \((1,0)\) in basis \(\{(1,1),(1,-1)\}\).
- **2.G2:** Is \(\{(1,0),(0,1),(1,1)\}\) a basis of \(\mathbb{R}^2\)? Which property fails?

## Chapter summary

Independence means only the trivial combination gives zero; bases are independent spanning sets with unique coordinates. Finite bases all have the same size: dimension (Steinitz, sketched). Counting consequences (more vectors than dimension \(\Rightarrow\) dependent; size-\(n\) independent \(\Rightarrow\) basis) are the daily tools. Infinite-dimensional spaces need care: shifting breaks finite intuition.

## Independent exercises

### A. Fluency

- **2.01:** Independent or dependent: \((1,1),(2,2)\) in \(\mathbb{R}^2\)?
- **2.02:** Coordinates of \((5,3)\) in standard basis (trivially?) — state them.
- **2.03:** Dimension of \(\operatorname{span}\{(1,0,0),(0,1,0)\}\).
- **2.04:** Relation witnessing dependence of \((1,0),(0,1),(1,1)\) over \(\mathbb{R}\).
- **2.05:** Is \(\{(1,0,0),(0,1,0),(0,0,1)\}\) a basis of \(\mathbb{R}^3\)?
- **2.06:** \(a(1,2)+b(2,1)=\mathbf0\) forces \(a=b=0\) — which determinant?

### B. Understanding

- **2.07:** Why are coordinates unique in a basis (proof in one line)?
- **2.08:** State two counting consequences of dimension invariance.
- **2.09:** Why is \(\mathbb{F}[x]\) infinite-dimensional (no finite spanning set)?

### C. Checks and counterexamples

- **2.10:** Claim: "Any \(n\) vectors in \(\mathbb{R}^n\) form a basis." Refute.
- **2.11:** Claim: "An independent set always spans." Refute.

### D. Applications

- **2.12:** Basis for solution space of \(x-y+z=0\) (two vectors) and dimension.
- **2.13:** Change coordinates: \((2,2)\) in \(\mathcal{B}=\{(1,1),(1,-1)\}\).
- **2.14:** Shift \(S\) on \(\operatorname{span}\{1,x\}\): matrix in that basis? (Is it closed under \(S\)? \(S(x)=x^2\) escapes — state the issue.)

### E. Transfer and review

- **2.15:** Over \(\mathbb{F}_2\): \((1,0),(0,1),(1,1)\) dependent — relation with \(1+1=0\).
- **2.16:** Show \(\{(1,0),(1,1)\}\) is a basis of \(\mathbb{R}^2\) (independence + span or counting).
- **2.17:** Dimension of \(\{(x,y,z):x+y+z=0\}\).
- **2.18:** Minimal dependent subset argument: dependence of \(\{\mathbf{v}_1,\mathbf{v}_2,\mathbf{v}_3\}\) with \(\mathbf{v}_3=\mathbf{v}_1+\mathbf{v}_2\) — relation.
- **2.19:** Polynomials \(1,x,x^2\) independent in \(\mathbb{F}[x]\) (coefficient comparison).

### F. Optional challenge

- **2.20:** Exchange lemma in miniature: basis \(\mathcal{B}=\{e_1,e_2\}\) of \(\mathbb{R}^2\), independent set \(\mathcal{S}=\{(1,1)\}\). Show \(\{(1,1),e_2\}\) is a basis by coordinates (one exchange step), illustrating Steinitz.



---

# 3. Linear Maps, Matrices as Representations, Rank–Nullity

**Starting point:** Bases and dimension from Chapter 2.

**Destination:** Define linear maps abstractly, compute kernel and image, prove rank–nullity, and understand matrices as coordinate-dependent representations of maps.

## Readiness check

- **3.R1:** Matrix of the map \((x,y)\mapsto(2x-y,x)\) in the standard basis (columns are images of \(e_i\)).
- **3.R2:** Kernel of that map: solve \(2x-y=0,\ x=0\).
- **3.R3:** Image dimension guess from 3.R2 via rank–nullity if domain dimension is 2.

## 3.1 Linear maps

\(T:V\to W\) is **linear** if \(T(\mathbf{u}+\mathbf{v})=T\mathbf{u}+T\mathbf{v}\) and \(T(a\mathbf{u})=aT\mathbf{u}\) for all \(\mathbf{u},\mathbf{v},a\). Equivalent single test: \(T(a\mathbf{u}+b\mathbf{v})=aT\mathbf{u}+bT\mathbf{v}\). Consequences (*proved* from linearity): \(T(\mathbf0)=\mathbf0\); \(T\) is determined by values on a basis (extend by coordinates — the extension formula); linear maps preserve combinations, dependence (images of independent vectors can become dependent if kernel meets their span — kernel is the obstruction).

### Worked example: the shift and differentiation

\(D:\mathbb{F}[x]\to\mathbb{F}[x]\), \(D(p)=p'\). Linear (differentiation rules). Kernel = constants (over \(\mathbb{R}/\mathbb{Q}\); over \(\mathbb{F}_p\), \(x^p\) also differentiates to \(0\) — characteristic matters again). Image = all polynomials (integrate termwise, char \(0\)). On \(\operatorname{span}\{1,x,x^2\}\), \(D\) has matrix (standard monomial basis) with columns \(D(1)=0,D(x)=1,D(x^2)=2x\): \(\begin{pmatrix}0&1&0\\0&0&2\\0&0&0\end{pmatrix}\).

## 3.2 Kernel, image, rank–nullity

\(\ker T=\{\mathbf{v}:T\mathbf{v}=\mathbf0\}\) (subspace, Chapter 1 test via linearity), \(\operatorname{im}T=\{T\mathbf{v}\}\) (subspace). \(T\) injective iff \(\ker T=\{\mathbf0\}\) (*proved*: \(T\mathbf{u}=T\mathbf{v}\Rightarrow T(\mathbf{u}-\mathbf{v})=\mathbf0\)).

**Rank–nullity theorem.** *For \(T:V\to W\) with \(\dim V=n\) finite: \(\dim\ker T+\dim\operatorname{im}T=n\).* (*Proof (sketched, standard): extend a basis of \(\ker T\) to a basis of \(V\); images of the extension vectors form a basis of \(\operatorname{im}T\) (spanning by linearity, independent because a relation would lift to a kernel vector in the span of the complement — the one step we label as the proof's core; full details in references.*) Surjective onto \(W\) iff \(\operatorname{im}T=W\); injective iff nullity \(0\), then \(\dim\operatorname{im}T=n\) (isomorphism onto image).

:::figure kernel-image
A linear map \(T:\mathbb{R}^3\to\mathbb{R}^2\) pictured schematically (ellipse = image plane \(\mathbb{R}^2\)): the kernel line \(\ker T\) (through the origin, \(\dim\ker=1\)) collapses to \(\mathbf0\); complementary directions map onto the image plane. Dimensions: \(\dim\ker=1,\ \dim\operatorname{im}=2,\ 1+2=3=n\) (rank–nullity). Fibres \(T^{-1}(\mathbf{w})\) are translates of \(\ker T\) (Figure 3.2).
:::

:::figure fibres-projection
Fibres of the projection \(T(x,y,z)=(x,y)\) (§3.2): vertical lines over points of the plane — translates of \(\ker T\) (the \(z\)-axis, highlighted). All points on a fibre share an image; moving along the kernel changes nothing. Rank–nullity \(1+2=3\) drawn.
:::

### Worked example: projection

\(T(x,y,z)=(x,y)\) from \(\mathbb{R}^3\) to \(\mathbb{R}^2\): \(\ker=\{(0,0,z)\}\) (nullity 1), \(\operatorname{im}=\mathbb{R}^2\) (rank 2): \(1+2=3\). Fibres are vertical lines — the dashed translates in the figure.

## 3.3 Matrices as representations; change of basis preview

Fix bases \(\mathcal{B}\) of \(V\), \(\mathcal{C}\) of \(W\). The **matrix** \([T]_{\mathcal{B}}^{\mathcal{C}}\) has columns = coordinates (in \(\mathcal{C}\)) of \(T(\mathbf{b}_j)\). Then \([T\mathbf{v}]_{\mathcal{C}}=[T]_{\mathcal{B}}^{\mathcal{C}}[\mathbf{v}]_{\mathcal{B}}\) (*proved* by linearity from the basis expansion). Same map, different bases \(\Rightarrow\) different matrices, related by change-of-basis matrices (Chapter 4): \([T]_{\mathcal{B}'}^{\mathcal{C}'}=P_{\mathcal{C}'\leftarrow\mathcal{C}}[T]_{\mathcal{B}}^{\mathcal{C}}P_{\mathcal{B}\leftarrow\mathcal{B}'}\) (equivalently \(P_{\mathcal{C}'\leftarrow\mathcal{C}}[T]_{\mathcal{B}}^{\mathcal{C}}P_{\mathcal{B}'\leftarrow\mathcal{B}}^{-1}\)) — formula stated here, derived in Chapter 4. Direction check: converting domain coordinates \(\mathcal{B}'\to\mathcal{B}\) uses \(P_{\mathcal{B}\leftarrow\mathcal{B}'}\); converting codomain coordinates \(\mathcal{C}\to\mathcal{C}'\) uses \(P_{\mathcal{C}'\leftarrow\mathcal{C}}\) (no inverse). Matrix multiplication corresponds to composition (in matching bases); transpose, rank (dimension computations: \(\operatorname{rank}=\dim\operatorname{im}\), \(\operatorname{nullity}=\dim\ker\) for the associated \(\mathbb{F}^n\to\mathbb{F}^m\) map) complete the bridge to Volume 5's computational practice.

Common mistakes: (i) testing linearity on products (\(T(\mathbf{u}\mathbf{v})\)) — products of vectors are meaningless here; (ii) assuming injective \(\Leftrightarrow\) surjective in infinite dimensions (shift, Chapter 2); (iii) reading a matrix's columns in the wrong basis order.

### Guided practice

- **3.G1:** Kernel/image/rank of \(T(x,y)=(x+y,x-y)\).
- **3.G2:** Matrix of differentiation \(D\) on \(\operatorname{span}\{1,x,x^2\}\) (see §3.1) — row/column convention check: first column?

## Chapter summary

Linear maps preserve combinations; they are fixed by basis values. Kernel and image are subspaces linked by rank–nullity (proof core labelled): injective \(\Leftrightarrow\) trivial kernel, surjective \(\Leftrightarrow\) full-rank image. Matrices represent maps relative to chosen bases — the map is basis-free, its matrix is not (Chapter 4 quantifies the change).

## Independent exercises

### A. Fluency

- **3.01:** \(T(x,y)=(x,0)\): kernel, image, dimensions.
- **3.02:** Linear? \(T(x)=x^2\) on \(\mathbb{R}\) (as \(\mathbb{R}\to\mathbb{R}\)): test \(T(1+1)\).
- **3.03:** Rank–nullity for \(T:\mathbb{R}^3\to\mathbb{R}^3\) with nullity 1: rank?
- **3.04:** \(D(1),D(x),D(x^2)\) values.
- **3.05:** Matrix \([T]\) for \(T(e_1)=(1,2),T(e_2)=(3,4)\) in standard bases.
- **3.06:** Is \(T(\mathbf{v})=\mathbf{v}+\mathbf{v}_0\) (\(\mathbf{v}_0\ne\mathbf0\) fixed) linear? Test \(T(\mathbf0)\).

### B. Understanding

- **3.07:** Why does a basis determine a linear map (extension formula)?
- **3.08:** Prove \(T\) injective iff \(\ker T=\{\mathbf0\}\) (one line each direction).
- **3.09:** Why can injective fail to imply surjective only in infinite dimensions (rank–nullity contrapositive)?

### C. Checks and counterexamples

- **3.10:** Claim: " \(T(x,y)=(x^2,y)\) is linear." Refute by additivity test.
- **3.11:** Claim: "Kernel trivial implies \(T\) is an isomorphism \(V\to W\) (same codomain)." Missing dimension condition?

### D. Applications

- **3.12:** Rotation by \(90^\circ\) in \(\mathbb{R}^2\): matrix, kernel, rank.
- **3.13:** Evaluation map \(\operatorname{ev}_1:\operatorname{span}\{1,x,x^2\}\to\mathbb{R}\), \(p\mapsto p(1)\): linear? kernel dimension (rank–nullity, domain dim 3, image 1-dim \(\mathbb{R}\) if nonzero)?
- **3.14:** Trace map on \(2\times2\) matrices \(A\mapsto\operatorname{tr}A\): linear by formula; kernel = trace-zero matrices, dimension 3 (basis exhibit).

### E. Transfer and review

- **3.15:** \(T(x,y,z)=(x+z,y+z,z)\): matrix, kernel dim by solving.
- **3.16:** Composition: \([S\circ T]=[S][T]\) in standard bases — verify with \(T(x,y)=(y,x)\), \(S(x,y)=(x+y,0)\) by acting on \((1,2)\).
- **3.17:** Fibres: \(T(x,y)=(x+y)\): level sets are lines parallel to \(\ker\) (direction \((1,-1)\)) — state.
- **3.18:** \(T\) injective on finite-dim \(V\) with \(\dim W=\dim V\): conclude bijective (rank–nullity).
- **3.19:** Matrix of identity in any basis pair (same basis both sides): identity matrix, why?

### F. Optional challenge

- **3.20:** Shift \(S\) on \(\mathbb{F}[x]\): injective (kernel \(0\): \(xp=0\Rightarrow p=0\)), not surjective (\(1\notin\operatorname{im}\)). Explain precisely which finite-dimensional theorem fails and why rank–nullity's proof breaks (no finite basis to extend).



---

# 4. Change of Basis, Similarity, and Dual Maps (Preview)

**Starting point:** Linear maps and matrices from Chapter 3.

**Destination:** Convert coordinates between bases with transition matrices, derive the similarity formula for one map in two bases, and state what eigenvalues will mean basis-freely (Chapter 9).

## Readiness check

- **4.R1:** Coordinates of \((3,1)\) in \(\mathcal{B}=\{(1,1),(1,-1)\}\) (Chapter 2).
- **4.R2:** Matrix whose columns are \((1,1),(1,-1)\).
- **4.R3:** Inverse of \(\begin{pmatrix}1&1\\1&-1\end{pmatrix}\) times itself (compute \(P^{-1}\) pattern: \(P^2=2I\)).

## 4.1 Transition matrices

For bases \(\mathcal{B},\mathcal{B}'\) of \(V\), the **transition (change-of-basis) matrix** \(P_{\mathcal{B}'\leftarrow\mathcal{B}}\) has columns = \(\mathcal{B}'\)-coordinates of \(\mathcal{B}\)-basis vectors. Then \([\mathbf{v}]_{\mathcal{B}'}=P_{\mathcal{B}'\leftarrow\mathcal{B}}[\mathbf{v}]_{\mathcal{B}}\) (*proved* by expanding \(\mathbf{v}=\sum a_j\mathbf{b}_j\) and linearity of coordinate conversion). Inverse transition \(P_{\mathcal{B}\leftarrow\mathcal{B}'}=P_{\mathcal{B}'\leftarrow\mathcal{B}}^{-1}\) (*proved* by composing conversions both ways giving identity). Composition: \(P_{\mathcal{C}\leftarrow\mathcal{A}}=P_{\mathcal{C}\leftarrow\mathcal{B}}P_{\mathcal{B}\leftarrow\mathcal{A}}\).

### Worked example: standard to skewed

\(\mathcal{B}=\{e_1,e_2\}\), \(\mathcal{B}'=\{(1,1),(1,-1)\}\). \(P_{\mathcal{B}'\leftarrow\mathcal{B}}\): columns are \(\mathcal{B}'\)-coordinates of \(e_1,e_2\): \(e_1=\tfrac12\mathbf{b}_1+\tfrac12\mathbf{b}_2\) (solve \(a+b=1,a-b=0\)), \(e_2=\tfrac12\mathbf{b}_1-\tfrac12\mathbf{b}_2\). So \(P=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\). Check \(\mathbf{v}=(3,1)\): \([\mathbf{v}]_{\mathcal{B}'} =P\binom{3}{1}=\tfrac12\binom{4}{2}=\binom{2}{1}\), matching Chapter 2's \((2,1)_{\mathcal{B}'}\). And \(P^{-1}=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\) (since \(P^2=I\): \(P\cdot P=\tfrac14\begin{pmatrix}2&0\\0&2\end{pmatrix}=I\) — verify: \(P=\tfrac12M\), \(M^2=2I\)).

:::figure transition-directions
Transition directions tested on \(e_1\): \(P_{\mathcal{B}'\leftarrow\text{std}}e_1=(1/2,1/2)\) (\(\mathcal{B}'\)-coordinates of \(e_1\), §4.1) while \(P^{-1}e_1=(1,1)\) (standard vector \(\mathbf{b}_1\)). The two answers differ — testing \(P\) on one vector (Exercise 4.07) catches \(P\) vs \(P^{-1}\) confusion before it propagates into similarity computations.
:::

## 4.2 Similarity: one map, two matrices

**Formula (derived here).** With \([T]_{\mathcal{B}}\) in basis \(\mathcal{B}\) and \(\mathcal{B}'\) another basis of both domain/codomain (same space, \(V\to V\)), let \(P=P_{\mathcal{B}'\leftarrow\mathcal{B}}\) (so \([\mathbf{v}]_{\mathcal{B}'}=P[\mathbf{v}]_{\mathcal{B}}\)). Then

\[
[T]_{\mathcal{B}'}=P\,[T]_{\mathcal{B}}\,P^{-1}.
\]

Derivation: \([\mathbf{v}]_{\mathcal{B}}=P^{-1}[\mathbf{v}]_{\mathcal{B}'}\); apply \([T]_{\mathcal{B}}\); convert the result to \(\mathcal{B}'\)-coordinates with \(P\): \([T\mathbf{v}]_{\mathcal{B}'}=P[T]_{\mathcal{B}}P^{-1}[\mathbf{v}]_{\mathcal{B}'}\) for all \(\mathbf{v}\), hence matrices equal. (Equivalently, with \(Q=P^{-1}=P_{\mathcal{B}\leftarrow\mathcal{B}'}\), \([T]_{\mathcal{B}'}=Q^{-1}[T]_{\mathcal{B}}Q\) — the familiar form; the content is: convert in, apply, convert out. Test the direction on one vector whenever unsure.) Maps related this way are **similar**; similarity preserves determinant, trace, rank, eigenvalues (Chapter 9 proves the eigenvalue invariance from this formula).

For \(T:V\to W\) with bases changing on both sides: \([T]_{\mathcal{B}'}^{\mathcal{C}'}=P_{\mathcal{C}'\leftarrow\mathcal{C}}\,[T]_{\mathcal{B}}^{\mathcal{C}}\,P_{\mathcal{B}'\leftarrow\mathcal{B}}^{-1}\) (same derivation: convert domain coords \(\mathcal{B}'\to\mathcal{B}\) with the inverse transition, apply, convert codomain \(\mathcal{C}\to\mathcal{C}'\)).

:::figure change-of-basis
The same vector \((3,1)\) in standard coordinates (3,1) and in \(\mathcal{B}'\)-coordinates (2,1): \(\mathbf{b}_1=(1,1),\mathbf{b}_2=(1,-1)\) drawn as axes of a skewed grid; \(2\mathbf{b}_1+\mathbf{b}_2=(3,1)\) is the parallelogram path. Transition matrix \(P=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\) converts standard \(\to\mathcal{B}'\) ( §4.1 computation).
:::

### Worked example: similarity in action

\(T(x,y)=(2x-y,x)\), \([T]_{\text{std}}=\begin{pmatrix}2&-1\\1&0\end{pmatrix}\) (Chapter 3 readiness). In \(\mathcal{B}'\) as above, with \(P=P_{\mathcal{B}'\leftarrow\text{std}}=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\), \(P^{-1}=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\): \([T]_{\mathcal{B}'}=P[T]_{\text{std}}P^{-1}\). Compute \([T]_{\text{std}}P^{-1}=\begin{pmatrix}2&-1\\1&0\end{pmatrix}\begin{pmatrix}1&1\\1&-1\end{pmatrix}=\begin{pmatrix}1&3\\1&1\end{pmatrix}\); then \(P[T]_{\text{std}}P^{-1}=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}1&3\\1&1\end{pmatrix}=\tfrac12\begin{pmatrix}2&4\\0&2\end{pmatrix}=\begin{pmatrix}1&2\\0&1\end{pmatrix}\). Trace \(2\) and determinant \(1\) preserved (both matrices: trace \(2+0=2=1+1\); det \(0+1=1=1\cdot1-0\)). The map is a shear-ish Jordan block in \(\mathcal{B}'\) — Chapter 13's territory, glimpsed.

## 4.3 Dual maps (preview; Chapter 5)

Given \(T:V\to W\), the **dual (transpose) map** \(T^*:W^*\to V^*\) is defined by \(T^*(\varphi)=\varphi\circ T\) (Chapter 5 defines \(V^*\)). Its matrix in dual bases is the transpose. Similarity preview: eigenvalues are similarity invariants (Chapter 9), and dual maps share eigenvalues (Chapter 5, stated there).

Common mistakes: (i) \(P\) vs \(P^{-1}\) direction (always test on one vector); (ii) multiplying transitions in wrong order; (iii) treating "the matrix of \(T\)" as basis-free.

### Guided practice

- **4.G1:** Convert \([\mathbf{v}]_{\mathcal{B}'}=(2,1)\) (\(\mathcal{B}'\) as above) to standard coordinates.
- **4.G2:** \(P_{\mathcal{B}\leftarrow\mathcal{B}'}\) for \(\mathcal{B}\) standard, \(\mathcal{B}'\) skewed: write it and verify \(P_{\mathcal{B}'\leftarrow\mathcal{B}}P_{\mathcal{B}\leftarrow\mathcal{B}'}=I\) numerically.

## Chapter summary

Transition matrices convert coordinates by multiplication (derived from basis expansions); inverses convert back. One endomorphism in two bases gives similar matrices \([T]_{\mathcal{B}'}=P[T]_{\mathcal{B}}P^{-1}\) with \(P=P_{\mathcal{B}'\leftarrow\mathcal{B}}\) (derived), preserving trace/det/rank. Direction errors are caught by testing \(P\) on a single vector.

## Independent exercises

### A. Fluency

- **4.01:** \(P_{\text{std}\leftarrow\mathcal{B}'}\) for \(\mathcal{B}'=\{(1,1),(1,-1)\}\) (columns in standard coords).
- **4.02:** Standard coords of vector with \(\mathcal{B}'\)-coords \((1,3)\).
- **4.03:** Trace/det of \(\begin{pmatrix}2&-1\\1&0\end{pmatrix}\) vs its similar form in §4.2.
- **4.04:** \(P^{-1}\) for \(P=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\).
- **4.05:** Composition \(P_{\mathcal{C}\leftarrow\mathcal{B}}P_{\mathcal{B}\leftarrow\mathcal{A}}\) meaning in words.
- **4.06:** Similarity: \(\begin{pmatrix}1&2\\0&1\end{pmatrix}\) similar to §4.2 matrix? (Trace/det match is necessary, not sufficient in general — state carefully.)

### B. Understanding

- **4.07:** Why does testing \(P\) on one vector catch direction errors?
- **4.08:** Derive \([T]_{\mathcal{B}'}=P[T]_{\mathcal{B}}P^{-1}\) (with \(P=P_{\mathcal{B}'\leftarrow\mathcal{B}}\) as in §4.2) in two lines from coordinate conversion.
- **4.09:** What does similarity preserve (list three) and where will eigenvalues fit?

### C. Checks and counterexamples

- **4.10:** Claim: "Same trace and determinant \(\Rightarrow\) similar (2×2)." True or false?
- **4.11:** Claim: "\(P_{\mathcal{B}'\leftarrow\mathcal{B}}^{-1}=P_{\mathcal{B}\leftarrow\mathcal{B}'}\) always." True/false with reason.

### D. Applications

- **4.12:** Diagonalise-by-change preview: \(T=\operatorname{diag}(2,3)\) in std basis; in basis \(\mathcal{B}'=\{(1,0),(1,1)\}\) compute \([T]_{\mathcal{B}'}\) via similarity and verify trace 5.
- **4.13:** Coordinates: vector \((1,2)\) in \(\mathcal{B}'=\{(1,1),(1,-1)\}\).
- **4.14:** Permutation basis swap \((e_2,e_1)\): transition matrix and its inverse (same matrix).

### E. Transfer and review

- **4.15:** Verify \(P_{\mathcal{B}'\leftarrow\mathcal{B}}\) from §4.1 sends \([e_1]_{\mathcal{B}}=(1,0)\) to \(\mathcal{B}'\)-coords of \(e_1\).
- **4.16:** Two-step conversion \(\mathcal{B}\to\mathcal{B}'\to\mathcal{B}\) is identity: matrix statement.
- **4.17:** \([T]_{\mathcal{B}'}^{\mathcal{C}'}\) formula for \(T:V\to W\) (state both transitions).
- **4.18:** Similar matrices have same determinant: from \(\det(P^{-1}AP)=\det A\) (multiplicativity) — one line.
- **4.19:** If \([T]_{\mathcal{B}'}=\begin{pmatrix}1&2\\0&1\end{pmatrix}\), what are possible \([T]_{\text{std}}\)? (Similar class only; not unique.)

### F. Optional challenge

- **4.20:** Show \(A=\begin{pmatrix}0&1\\1&0\end{pmatrix}\) and \(B=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\) are similar over \(\mathbb{R}\) by exhibiting \(P\) (eigenvector basis of \(A\): \((1,1),(1,-1)\) with eigenvalues \(1,-1\)): compute \(P^{-1}AP\).



---

# 5. Dual Spaces, Dual Maps, and Annihilators

**Starting point:** Linear maps from Chapter 3; change of basis from Chapter 4.

**Destination:** Construct the dual space \(V^*\), compute dual bases and annihilators, define dual maps with the transpose matrix law, and state double-dual reflexivity in finite dimensions.

## Readiness check

- **5.R1:** Is \(f(x,y)=2x-y\) a linear functional \(\mathbb{R}^2\to\mathbb{R}\)? Test homogeneity.
- **5.R2:** Coordinates of \((3,1)\) in \(\mathcal{B}=\{(1,1),(1,-1)\}\).
- **5.R3:** For \(T(x,y)=(x+y,x-y)\), compute \(\ker T\).

## 5.1 The dual space

\(V^*=\{\)linear maps \(V\to\mathbb{F}\}\), with pointwise operations, is a vector space over \(\mathbb{F}\) (*verified directly: sums/scalar multiples of linear functionals are linear*). Elements are **functionals**. If \(\{\mathbf{e}_i\}\) is a basis of \(V\), the **dual basis** \(\{\mathbf{e}^i\}\) is defined by \(\mathbf{e}^i(\mathbf{e}_j)=\delta_{ij}\) (evaluation extracts the \(i\)-th coordinate: \(\mathbf{e}^i(\sum a_j\mathbf{e}_j)=a_i\)). For a general basis \(\{\mathbf{b}_j\}\), dual basis \(\{\mathbf{b}^j\}\) similarly: \(\mathbf{b}^j(\mathbf{b}_k)=\delta_{jk}\).

### Worked example: dual basis for a skewed basis

\(\mathcal{B}=\{\mathbf{b}_1=(1,1),\mathbf{b}_2=(1,-1)\}\) in \(\mathbb{R}^2\). Seek \(\mathbf{b}^1(x,y)=\alpha x+\beta y\) with \(\mathbf{b}^1(\mathbf{b}_1)=1,\ \mathbf{b}^1(\mathbf{b}_2)=0\): \(\alpha+\beta=1,\ \alpha-\beta=0\Rightarrow\alpha=\beta=1/2\). So \(\mathbf{b}^1(x,y)=(x+y)/2\). Similarly \(\mathbf{b}^2(x,y)=(x-y)/2\) (check: \(\mathbf{b}^2(\mathbf{b}_1)=0,\ \mathbf{b}^2(\mathbf{b}_2)=1\)). Indeed \(\mathbf{b}^1(3,1)=2,\ \mathbf{b}^2(3,1)=1\): the \(\mathcal{B}\)-coordinates of Chapter 2, recovered as dual evaluations. Dual basis computation is solving the transpose system.

:::figure dual-basis
Functionals \(\mathbf{b}^1(x,y)=(x+y)/2,\ \mathbf{b}^2(x,y)=(x-y)/2\) as level lines: \(\mathbf{b}^1\)-levels are lines \(x+y=\)const (perpendicular to \((1,1)\) in the standard picture), \(\mathbf{b}^2\)-levels \(x-y=\)const. Evaluating at \((3,1)\) (dot) reads coordinates \((2,1)\) — dual basis as coordinate extractors, drawn.
:::

:::figure annihilator
Annihilator of \(\operatorname{span}\{(1,1)\}\) in \((\mathbb{R}^2)^*\) (Exercise 5.G2): functionals \(a(x-y)\) (one-dimensional, drawn as level lines \(x-y=\)const with the direction \((1,1)\) along a level line). Vanishing on the span direction is exactly constancy along it: \(S^\circ\) is the space of functionals vanishing on \(S\).
:::

## 5.2 Dimension of \(V^*\), double dual

**Theorem (finite-dimensional).** *If \(\dim V=n\) finite, \(\dim V^*=n\), and \(V^{**}\cong V\) canonically via \(\operatorname{ev}_{\mathbf{v}}(\varphi)=\varphi(\mathbf{v})\).* (*Proof status: dual basis has \(n\) elements, independent (evaluate a combination on basis vectors) and spanning (any \(\varphi=\sum\varphi(\mathbf{b}_j)\mathbf{b}^j\) — both steps shown here, so dimension is proved for finite \(n\). Canonical double-dual map: injective (functionals separate points: coordinate functionals do), hence isomorphism by dimension equality — proved/sketched. Infinite-dimensional spaces need not be reflexive (stated; see references).*)

## 5.3 Dual maps and annihilators

For \(T:V\to W\), define \(T^*:W^*\to V^*\) by \(T^*(\psi)=\psi\circ T\). Linearity of \(T^*\) (*direct check*). Matrix law: in dual bases, \([T^*]=[T]^{\mathsf{T}}\) (*proved*: \((T^*\psi)(\mathbf{v})=\psi(T\mathbf{v})\); components: \((T^*\psi)_j=\sum_i [T]_{ij}\psi_i\) — the transpose action; computation shown in references sketch §5.3 below). Rank: \(\operatorname{rank}T^*=\operatorname{rank}T\) (row rank = column rank for matrices — Volume 5; dimension consequence).

**Annihilator:** for \(S\subseteq V\), \(S^\circ=\{\varphi\in V^*:\varphi|_S=0\}\), a subspace of \(V^*\). \(\dim S^\circ=\dim V-\dim\operatorname{span}S\) (finite-dim; *proved via dual basis extension / rank–nullity applied to restriction map — sketched*). Double annihilator: \((S^\circ)^\circ=\operatorname{span}S\) under the canonical identification (finite-dim, stated).

### Worked example: transpose in coordinates

\(T(x,y)=(2x-y,x)\), \([T]=\begin{pmatrix}2&-1\\1&0\end{pmatrix}\) (std). \([T^*]=\begin{pmatrix}2&1\\-1&0\end{pmatrix}\). Check directly: \(\psi(u,v)=au+bv\); \((T^*\psi)(x,y)=\psi(2x-y,x)=a(2x-y)+b x=(2a+b)x-a y\). So \(T^*(a,b)=(2a+b,-a)\) in std dual coordinates — matrix \(\begin{pmatrix}2&1\\-1&0\end{pmatrix}\) acting on \((a,b)\): first component \(2a+b\) ✓, second \(-a\) ✓.

Common mistakes: (i) confusing \(V\) with \(V^*\) (no canonical identification without extra structure — inner product in Chapter 7 provides one, basis-dependently via Riesz); (ii) dual basis = reciprocal vectors only in the dual-basis definition (coordinate extraction), not "perpendicular vectors" unless an inner product is fixed; (iii) annihilator of a span vs of a set (equal: \(S^\circ=(\operatorname{span}S)^\circ\), by linearity).

### Guided practice

- **5.G1:** Dual basis of standard basis in \(\mathbb{R}^2\): \(\mathbf{e}^1(x,y),\mathbf{e}^2(x,y)\).
- **5.G2:** Annihilator of \(\operatorname{span}\{(1,1)\}\) in \((\mathbb{R}^2)^*\): conditions on \(\varphi(x,y)=ax+by\).

## Chapter summary

Functionals form \(V^*\); dual bases extract coordinates. Finite-dimensionally \(\dim V^*=\dim V\) and \(V^{**}\cong V\) canonically (proved/sketched). Dual maps transpose matrices; annihilators measure codimension of spans. Duality is canonical in a way bases are not: no choices were made to define \(V^*\) or \(T^*\).

## Independent exercises

### A. Fluency

- **5.01:** \(\mathbf{e}^1(3,4)\) in \(\mathbb{R}^2\) standard dual basis.
- **5.02:** \(\mathbf{b}^1(3,1),\mathbf{b}^2(3,1)\) for §5.1 basis (values).
- **5.03:** \(\dim(\mathbb{R}^3)^*\).
- **5.04:** Is \(f(x,y)=xy\) in \((\mathbb{R}^2)^*\)? Test \(f(2,0)\) vs \(2f(1,0)\).
- **5.05:** \(T^*\) matrix for \([T]=\begin{pmatrix}1&2\\3&4\end{pmatrix}\).
- **5.06:** Annihilator dimension: \((\operatorname{span}\{(1,0,0),(0,1,0)\})^\circ\) in \((\mathbb{R}^3)^*\).

### B. Understanding

- **5.07:** Why is \(V^*\) a vector space (closure argument)?
- **5.08:** Why is there no canonical \(V\cong V^*\) without extra structure (basis or inner product)?
- **5.09:** Show \(S^\circ=(\operatorname{span}S)^\circ\) in one line.

### C. Checks and counterexamples

- **5.10:** Claim: "Dual basis vectors are perpendicular to primal basis vectors." Missing structure?
- **5.11:** Claim: "\(\dim V^*=\dim V\) for all \(V\)." Counterexample dimension (infinite)?

### D. Applications

- **5.12:** Constraint functional: \(x+2y=0\) line annihilator in dual: \(\varphi\) proportional to \((1,2)\) — state.
- **5.13:** \(T^*(a,b)\) for \(T(x,y)=(x+y,x-y)\) (compute via \(\psi(T\mathbf{v})\)).
- **5.14:** Let \(\{\mathbf{b}_j\}\) be a basis of \(V\) with dual basis \(\{\mathbf{b}^j\}\). Show that the evaluations \(\operatorname{ev}_{\mathbf{b}_j}\in V^{**}\) form the dual basis of \(\{\mathbf{b}^j\}\) in \(V^*\) (i.e. \(\operatorname{ev}_{\mathbf{b}_j}(\mathbf{b}^k)=\delta_{jk}\)), so they correspond to \(\{\mathbf{b}_j\}\) under \(V^{**}\cong V\).

### E. Transfer and review

- **5.15:** Verify \(\mathbf{b}^1(\mathbf{b}_1)=1,\mathbf{b}^1(\mathbf{b}_2)=0\) for §5.1 formulas.
- **5.16:** Double dual: \(\operatorname{ev}_{(3,1)}(\mathbf{b}^1)=2\) (value).
- **5.17:** \(\ker T^*\) vs \(\operatorname{im}T\): \((\operatorname{im}T)^\circ=\ker T^*\) (state dimension consequence for rank).
- **5.18:** Functional \(f(p)=\) coefficient of \(x^2\) on \(\operatorname{span}\{1,x,x^2\}\): dual basis element \(\mathbf{e}^3\)? Name it.
- **5.19:** Restriction map \(V^*\to(\operatorname{span}S)^*\): kernel is \(S^\circ\) (state).

### F. Optional challenge

- **5.20:** Show functionals separate points: if \(\mathbf{v}\ne\mathbf0\) in finite-dim \(V\), some \(\varphi\) has \(\varphi(\mathbf{v})\ne0\) (extend \(\{\mathbf{v}\}\) to a basis, take its dual coefficient functional). Why does this fail to give reflexivity in infinite dimensions without algebraic dual care? (Statement only.)



---

# 6. Bilinear and Quadratic Forms: Congruence and Sylvester's Law

**Starting point:** Dual spaces from Chapter 5; matrices from Volume 5.

**Destination:** Recognise bilinear and quadratic forms, convert between them via matrices, diagonalise symmetric forms by congruence, and count positive/negative/zero signature (Sylvester) with its invariance proved for the diagonalisation process.

## Readiness check

- **6.R1:** Symmetric matrix for \(B((x_1,y_1),(x_2,y_2))=x_1x_2+y_1y_2\) (identity — state).
- **6.R2:** \(Q(x,y)=x^2+2xy+y^2\) factorisation \((x+y)^2\) (expand).
- **6.R3:** Matrix \(\begin{pmatrix}1&1\\1&1\end{pmatrix}\) symmetric? Quadratic form (sum \(a_{ij}x_ix_j\))?

## 6.1 Bilinear forms

\(B:V\times V\to\mathbb{F}\) is **bilinear** if linear in each argument separately. In a basis, \(B(\mathbf{u},\mathbf{v})=\mathbf{u}^{\mathsf{T}}A\mathbf{v}\) with \(A_{ij}=B(\mathbf{e}_i,\mathbf{e}_j)\) (matrix of the form; *derived* by expanding \(\mathbf{u}=\sum u_i\mathbf{e}_i,\ \mathbf{v}=\sum v_j\mathbf{e}_j\) and bilinearity). \(B\) is **symmetric** if \(B(\mathbf{u},\mathbf{v})=B(\mathbf{v},\mathbf{u})\) (\(A^{\mathsf{T}}=A\)), **alternating/skew** if \(B(\mathbf{v},\mathbf{v})=0\) (\(A^{\mathsf{T}}=-A\), char \(\ne2\) discussion in §6.3).

### Worked example: a form and its matrix

On \(\mathbb{R}^2\), \(B(\mathbf{u},\mathbf{v})=u_1v_1+u_1v_2+u_2v_1+2u_2v_2\). Matrix \(A=\begin{pmatrix}1&1\\1&2\end{pmatrix}\) (\(A_{12}=B(e_1,e_2)=1\)). Symmetric: yes. \(B(\mathbf{u},\mathbf{u})=u_1^2+2u_1u_2+2u_2^2\).

## 6.2 Quadratic forms and polarisation

\(Q(\mathbf{v})=B(\mathbf{v},\mathbf{v})\) for symmetric bilinear \(B\) is a **quadratic form**: \(Q(a\mathbf{v})=a^2Q(\mathbf{v})\), \(Q(\mathbf{v}+\mathbf{w})=Q\mathbf{v}+Q\mathbf{w}+2B(\mathbf{v},\mathbf{w})\). Conversely \(Q\) determines \(B\) by **polarisation**: \(B(\mathbf{u},\mathbf{v})=\tfrac14[Q(\mathbf{u}+\mathbf{v})-Q(\mathbf{u}-\mathbf{v})]\) (char \(\ne2\); *derived* by expanding \(Q(\mathbf{u}\pm\mathbf{v})\)). In coordinates \(Q(\mathbf{x})=\mathbf{x}^{\mathsf{T}}A\mathbf{x}\) with \(A\) symmetric (off-diagonals halved: coefficient of \(x_ix_j\) is \(2A_{ij}\)).

### Worked example: from \(Q\) to \(A\)

\(Q(x,y)=2x^2+3xy-y^2\). Then \(A=\begin{pmatrix}2&3/2\\3/2&-1\end{pmatrix}\): check \(\mathbf{x}^{\mathsf{T}}A\mathbf{x}=2x^2+\tfrac32xy+\tfrac32yx-y^2\). Forgetting the \(1/2\) is the standard slip.

:::figure quadratic-levels
Level sets \(Q(x,y)=x^2+2xy+y^2=(x+y)^2\) (degenerate: parallel lines \(x+y=\pm1\) for \(Q=1\); a trough along \(y=-x\) where \(Q=0\)) versus \(Q_+(x,y)=x^2+y^2\) (circles) and indefinite \(Q_-(x,y)=x^2-y^2\) (hyperbolas). The three pictures are the signature types \((2,0),(1,1)\) indefinite, and degenerate \((1,0)+\)nullity — Sylvester's trichotomy drawn.
:::

:::figure completing-square
Completing the square for \(Q=2x^2+3xy-y^2\) (§6.3): contours of \(Q\) are hyperbolas; the change \(X=x+\tfrac34y\) shears coordinates so \(Q=2X^2-\tfrac{17}8Y^2\) — signature \((1,1)\) visible as opposite signs in the two square terms along the sheared axes.
:::

## 6.3 Congruence and Sylvester's law of inertia

Change of basis acts on forms by **congruence**: \(A\mapsto P^{\mathsf{T}}AP\) (*derived*: coordinates transform \(\mathbf{x}=P\mathbf{x}'\), so \(Q=\mathbf{x}'^{\mathsf{T}}P^{\mathsf{T}}AP\mathbf{x}'\)). Congruence \(\ne\) similarity (Chapter 4): \(P^{\mathsf{T}}\) not \(P^{-1}\).

**Sylvester's law (stated; proof idea sketched).** *A real symmetric form is congruent to a unique diagonal \(\operatorname{diag}(I_p,-I_q,0_r)\) (after scaling nonzero diagonal entries to \(\pm1\) by basis rescaling); \((p,q,r)\) — positive/negative/zero counts, the **signature** — is basis-independent.* Proof idea (sketched): diagonalise by congruence (completing squares / Lagrange reduction, terminating process shown in examples); uniqueness: a subspace on which \(Q>0\) has dimension \(\le p\) for any diagonal form with \(p\) positives (dimension argument on the positive subspace intersected with the nonpositive coordinate subspace — the standard linear-algebra step, labelled sketched). Over \(\mathbb{C}\), symmetric bilinear forms diagonalise to \(\operatorname{diag}(1,\dots,1,0)\) by congruence (no sign — \(i\) scaling absorbs it; *stated*).

### Worked example: completing the square (Lagrange)

\(Q=2x^2+3xy-y^2\). Complete in \(x\): \(2(x+\tfrac34 y)^2-\tfrac98y^2-y^2=2X^2-\tfrac{17}8Y^2\) with \(X=x+\tfrac34y,\ Y=y\) (new basis of coordinates). Rescale: \(p=1,q=1,r=0\): **indefinite**, signature \((1,1)\). Eigenvalues of \(A\) have the same signs here (Chapter 11 will explain why for symmetric matrices: inertia is a congruence invariant, eigenvalues are similarity invariants, and symmetric diagonalisation bridges them) — do not confuse the two diagonalisations mid-computation.

Common mistakes: (i) \(A_{ij}\) vs \(2A_{ij}\) in \(Q\); (ii) congruence vs similarity \(P^{\mathsf{T}}AP\) vs \(P^{-1}AP\); (iii) char 2 polarisation failure (symmetric \(\ne\) alternating subtleties; \(B(\mathbf{v},\mathbf{v})\) can vanish identically for nonzero skew \(B\) — over \(\mathbb{F}_2\) symmetric with zero diagonal is alternating).

### Guided practice

- **6.G1:** Matrix \(A\) for \(Q(x,y)=x^2-4xy+3y^2\).
- **6.G2:** Signature of \(Q=x^2+y^2-z^2\) on \(\mathbb{R}^3\) (already diagonal).

## Chapter summary

Bilinear forms are matrices \(A\) with \(B=\mathbf{u}^{\mathsf{T}}A\mathbf{v}\); quadratic forms are their diagonals, polarised back when char \(\ne2\) (with the \(1/2\) tracked). Basis change is congruence \(P^{\mathsf{T}}AP\). Sylvester: real symmetric forms have invariant signature \((p,q,r)\) (proof sketched); completing squares computes it. Congruence, similarity, and eigenvalue diagonalisation are three different actions — Chapter 11 reconciles the symmetric case.

## Independent exercises

### A. Fluency

- **6.01:** \(A\) for \(B(\mathbf{u},\mathbf{v})=2u_1v_2+u_2v_1\) in std basis (matrix entries)?
- **6.02:** \(Q(\mathbf{v})\) for \(A=I_2\): formula.
- **6.03:** Signature of \(Q=-x^2-y^2\) on \(\mathbb{R}^2\).
- **6.04:** Polarisation: \(B(\mathbf{u},\mathbf{v})\) from \(Q=x^2+y^2\) for basis vectors \(e_1,e_2\) (value \(B(e_1,e_2)\)).
- **6.05:** \(Q(2,1)\) for \(Q=x^2+2xy+y^2\).
- **6.06:** Is \(B(\mathbf{u},\mathbf{v})=u_1v_2-u_2v_1\) symmetric? Skew?

### B. Understanding

- **6.07:** Why is basis change for forms congruence, not similarity (coordinate derivation)?
- **6.08:** Why does polarisation need char \(\ne2\)?
- **6.09:** What does signature \((p,q,r)\) count, invariantly?

### C. Checks and counterexamples

- **6.10:** Claim: " \(Q(x,y)=x^2+2xy+y^2\) is positive definite." Verdict by \(Q(1,-1)\).
- **6.11:** Claim: "Congruent matrices have same eigenvalues." Refute/correct (what is preserved?).

### D. Applications

- **6.12:** Classify \(Q(x,y)=3x^2-y^2\) (definite/indefinite/semidefinite) + signature.
- **6.13:** Conic \(Q(x,y)=x^2-y^2=1\): indefinite hyperbola (Chapter 15 link in words).
- **6.14:** \(Q\) on \(\operatorname{span}\{1,x\}\) in \(\mathbb{F}[x]\): \(Q(p)=p(1)^2\) as form? Matrix in basis \(\{1,x\}\): \(p=a+bx\), \(Q=(a+b)^2\): matrix \(\begin{pmatrix}1&1\\1&1\end{pmatrix}\) — verify entries.

### E. Transfer and review

- **6.15:** Complete square: \(Q=x^2+4xy+5y^2\) signature (compute \((x+2y)^2+y^2\): \((2,0)\)).
- **6.16:** \(B\) matrix for \(Q(x,y,z)=x^2+y^2+z^2+2xy\) (off-diag 1 in (1,2)).
- **6.17:** Degenerate example: \(Q=(x+y)^2\) signature \((p,q,r)=(1,0,1)\) on \(\mathbb{R}^2\).
- **6.18:** Congruence scaling: \(\operatorname{diag}(2,-3)\) congruent to \(\operatorname{diag}(1,-1)\) over \(\mathbb{R}\) by \(P=\operatorname{diag}(1/\sqrt2,1/\sqrt3)\) (verify \(P^{\mathsf{T}}AP\)).
- **6.19:** Over \(\mathbb{C}\): \(Q=z^2\) congruent to \(w^2\) trivially; \(Q=2z^2\) via \(w=\sqrt2 z\) (complex scaling) — indefinite concept vanishes.

### F. Optional challenge

- **6.20:** Alternating forms: \(B(\mathbf{u},\mathbf{v})=u_1v_2-u_2v_1\) on \(\mathbb{R}^2\): matrix \(\begin{pmatrix}0&1\\-1&0\end{pmatrix}\), \(Q\equiv0\). Why can't alternating forms be diagonalised by congruence to diagonal \(\ne0\)? (Diagonal of \(P^{\mathsf{T}}AP\) for skew \(A\) is zero — \(B(\mathbf{v},\mathbf{v})=0\) for all \(\mathbf{v}\).)



---

# 7. Inner Products, Orthogonality, and Gram–Schmidt

**Starting point:** Bilinear forms from Chapter 6; vectors from Volume 5.

**Destination:** Use inner products over \(\mathbb{R}\) and \(\mathbb{C}\) (conjugate symmetry, norms, Cauchy–Schwarz), orthonormal bases, Gram–Schmidt orthonormalisation, and orthogonal projections/complements.

## Readiness check

- **7.R1:** Dot product \((1,2)\cdot(3,-1)\) in \(\mathbb{R}^2\).
- **7.R2:** Norm of \((3,4)\).
- **7.R3:** Is \(\{(1,0),(0,1)\}\) orthonormal for the dot product? (Check norms + pairwise dot.)

## 7.1 Inner products

An **inner product** on \(V\) (over \(\mathbb{R}\), or Hermitian over \(\mathbb{C}\)) satisfies: conjugate-symmetry \(\langle\mathbf{u},\mathbf{v}\rangle=\overline{\langle\mathbf{v},\mathbf{u}\rangle}\); linearity in the **first** argument in this book's convention (mathematics texts vary — stated here, used consistently); \(\langle\mathbf{u},\mathbf{u}\rangle>0\) for \(\mathbf{u}\ne\mathbf0\). Norm \(\|\mathbf{u}\|=\sqrt{\langle\mathbf{u},\mathbf{u}\rangle}\). Standard: \(\langle\mathbf{u},\mathbf{v}\rangle=\sum u_i\overline{v_i}\) on \(\mathbb{C}^n\) (linear first slot), \(\sum u_iv_i\) on \(\mathbb{R}^n\). Function spaces: \(\langle f,g\rangle=\int_a^b f\overline{g}\) (finite intervals / square-integrable — hypotheses matter, §7.3).

**Cauchy–Schwarz** \(|\langle\mathbf{u},\mathbf{v}\rangle|\le\|\mathbf{u}\|\|\mathbf{v}\|\) (*proved*: \(0\le\|\mathbf{u}-t\mathbf{v}\|^2\) optimised over \(t\) (real case; complex case via phase rotation — standard argument sketched: choose \(t\) to make the cross term real negative). Equality iff dependent. **Parallelogram law** \(\|\mathbf{u}+\mathbf{v}\|^2+\|\mathbf{u}-\mathbf{v}\|^2=2\|\mathbf{u}\|^2+2\|\mathbf{v}\|^2\) (*direct expansion*). **Triangle inequality** follows from Cauchy–Schwarz (*proved* there).

### Worked example: complex inner product

\(\mathbf{u}=(1,i),\ \mathbf{v}=(i,1)\) in \(\mathbb{C}^2\) (linear-first convention): \(\langle\mathbf{u},\mathbf{v}\rangle=1\cdot\overline{i}+i\cdot\overline{1}=-i+i=0\): orthogonal despite both coordinates nonzero. \(\|\mathbf{u}\|=\sqrt2=\|\mathbf{v}\|\). Conjugate placement is load-bearing: with the opposite convention the value conjugates; orthogonality (zero) is convention-free, nonzero values are not — always state the convention (this book: linear in first argument).

## 7.2 Orthogonal sets, orthonormal bases, Gram–Schmidt

\(\mathbf{u}\perp\mathbf{v}\) if \(\langle\mathbf{u},\mathbf{v}\rangle=0\). Nonzero mutually orthogonal vectors are independent (*proved*: apply \(\langle\cdot,\mathbf{v}_j\rangle\) to a dependence relation). **Orthonormal basis**: orthonormal and spanning. **Gram–Schmidt** (*algorithm; correctness proved by construction*): from independent \(\mathbf{v}_1,\dots,\mathbf{v}_k\), set \(\mathbf{w}_1=\mathbf{v}_1\), \(\mathbf{w}_j=\mathbf{v}_j-\sum_{i<j}\langle\mathbf{v}_j,\hat{\mathbf{w}}_i\rangle\hat{\mathbf{w}}_i\), \(\hat{\mathbf{w}}_j=\mathbf{w}_j/\|\mathbf{w}_j\|\) (\(\mathbf{w}_j\ne\mathbf0\) by independence — the hypothesis that keeps denominators nonzero). Output orthonormal basis of the same span.

### Worked example: Gram–Schmidt in \(\mathbb{R}^2\)

\(\mathbf{v}_1=(1,1),\ \mathbf{v}_2=(1,0)\): \(\hat{\mathbf{w}}_1=(1/\sqrt2,1/\sqrt2)\); \(\langle\mathbf{v}_2,\hat{\mathbf{w}}_1\rangle=1/\sqrt2\); \(\mathbf{w}_2=(1,0)-\tfrac1{\sqrt2}(\tfrac1{\sqrt2},\tfrac1{\sqrt2})=(\tfrac12,-\tfrac12)\), \(\|\mathbf{w}_2\|=1/\sqrt2\), \(\hat{\mathbf{w}}_2=(1/\sqrt2,-1/\sqrt2)\). Check orthogonal: dot \(=1/2-1/2=0\) ✓.

:::figure gram-schmidt
Gram–Schmidt (§7.2 worked example): \(\mathbf{v}_2=(1,0)\) decomposed into its \(\hat{\mathbf{w}}_1\)-component (projection along \((1,1)/\sqrt2\)) and the perpendicular remainder \(\mathbf{w}_2=(1/2,-1/2)\) (dashed), whose direction is \(\hat{\mathbf{w}}_2\). The right angle at the foot is \(\langle\mathbf{w}_2,\hat{\mathbf{w}}_1\rangle=0\) by construction.
:::

:::figure orthogonal-complement
Decomposition \(\mathbf{v}=\mathbf{w}+\mathbf{w}^\perp\) with \(\mathbf{w}\in W\) (projection, along \(W\)) and \(\mathbf{w}^\perp\in W^\perp\) (perpendicular remainder), right angle at the foot of \(\mathbf{w}^\perp\) on \(W\). Finite-dimensionally \(V=W\oplus W^\perp\) (§7.3) with \(\dim W+\dim W^\perp=\dim V\).
:::

## 7.3 Orthogonal complement and projection

\(S^\perp=\{\mathbf{v}:\langle\mathbf{v},\mathbf{s}\rangle=0\ \forall\mathbf{s}\in S\}\) is a subspace (*closure by linearity of inner product in each slot*). Finite-dimensional: \(V=W\oplus W^\perp\) for any subspace \(W\) (*proved via orthonormal basis of \(W\) extended by Gram–Schmidt*), \(\dim W+\dim W^\perp=\dim V\) (compare annihilator, Chapter 5). **Orthogonal projection** onto \(W\) (orthonormal basis \(\{\mathbf{q}_i\}\)): \(P_W\mathbf{v}=\sum\langle\mathbf{v},\mathbf{q}_i\rangle\mathbf{q}_i\) — basis-independent (*the operator is characterised by \(\mathbf{v}-P_W\mathbf{v}\perp W\); uniqueness by direct sum*).

Boundary warning: in infinite dimensions \(W^\perp\) can be larger than expected / \(W\oplus W^\perp\) algebraic vs closure issues (Hilbert spaces complete the story — *stated; see references*). Function-space inner products \(\int f\overline{g}\) on all continuous functions on \([0,1]\) are fine (inner product space, incomplete norm) — projection formulas via finite orthonormal sets still work; infinite expansions need completeness care.

Common mistakes: (i) conjugate dropped in \(\mathbb{C}^n\); (ii) Gram–Schmidt on dependent input (\(\mathbf{w}_j=\mathbf0\), division by zero — independence hypothesis); (iii) assuming \(W^\perp\) complement in infinite dimensions without closure/completeness hypotheses.

### Guided practice

- **7.G1:** \(\langle(1,i),(i,1)\rangle\) in \(\mathbb{C}^2\) (linear-first) — recompute as in §7.1.
- **7.G2:** Orthonormalise \(\{(2,0),(1,1)\}\) in \(\mathbb{R}^2\) by Gram–Schmidt.

## Chapter summary

Inner products give norms with Cauchy–Schwarz (proved), orthogonality, and projections. Gram–Schmidt turns any independent set into an orthonormal basis of its span (independence is the licence). Finite-dimensionally \(V=W\oplus W^\perp\) with dimension additivity; infinite dimensions demand completeness hypotheses (labelled).

## Independent exercises

### A. Fluency

- **7.01:** \(\|(2,-1,2)\|\) in \(\mathbb{R}^3\).
- **7.02:** \(\langle(1,2),(2,1)\rangle\) real dot.
- **7.03:** \(\|\mathbf{u}-\mathbf{v}\|\) for \(\mathbf{u}=(1,0),\mathbf{v}=(0,1)\).
- **7.04:** Are \((1,1),(1,-1)\) orthogonal in \(\mathbb{R}^2\)? Norms?
- **7.05:** Cauchy–Schwarz equality case for \(\mathbf{u}=(1,1),\mathbf{v}=(2,2)\): values.
- **7.06:** Projection of \((3,4)\) onto \(\operatorname{span}\{(1,0)\}\).

### B. Understanding

- **7.07:** Why do mutually orthogonal nonzero vectors form an independent set (proof)?
- **7.08:** Where does Gram–Schmidt break for dependent input?
- **7.09:** Why state the linear-first vs linear-second convention (complex case)?

### C. Checks and counterexamples

- **7.10:** Claim: " \(\langle\mathbf{u},\mathbf{v}\rangle=0\) in \(\mathbb{C}^n\) (linear-first) iff \(\sum u_i v_i=0\)." Verdict?
- **7.11:** Claim: "Every subspace \(W\) in an inner product space satisfies \(V=W\oplus W^\perp\)." Missing hypothesis?

### D. Applications

- **7.12:** Fourier coefficient: \(\langle f,e_1\rangle\) with \(f(t)=t\) on \([0,2\pi]\), \(e_1(t)=\sin t\) (real inner product \(\int_0^{2\pi}\)): compute \(\int_0^{2\pi} t\sin t\,dt=-2\pi\) (integration by parts).
- **7.13:** Closest point: projection of \((1,2,3)\) onto plane \(z=0\) (span \(e_1,e_2\)).
- **7.14:** Orthonormal basis of \(\operatorname{span}\{(1,1,0),(0,1,1)\}\) via Gram–Schmidt (first vector normalised; second orthogonalised).

### E. Transfer and review

- **7.15:** Parallelogram check: \(\mathbf{u}=(1,0),\mathbf{v}=(0,1)\): LHS/RHS values.
- **7.16:** \(\dim W^\perp\) for \(W=\operatorname{span}\{(1,1)\}\) in \(\mathbb{R}^3\).
- **7.17:** \(\langle(i\mathbf{u}),\mathbf{v}\rangle=i\langle\mathbf{u},\mathbf{v}\rangle\) (linear-first) — verify with \(\mathbf{u}=(1,0),\mathbf{v}=(1,0)\) in \(\mathbb{C}^1\).
- **7.18:** Bessel: coefficients \(|\langle\mathbf{v},\mathbf{q}_1\rangle|^2+|\langle\mathbf{v},\mathbf{q}_2\rangle|^2\le\|\mathbf{v}\|^2\) for orthonormal pair — verify numeric example \(\mathbf{v}=(1,1,1)\), \(\mathbf{q}_1=e_1,\mathbf{q}_2=e_2\).
- **7.19:** Distance from point to subspace = norm of perpendicular component: \((0,0,5)\) to \(z=0\) plane value.

### F. Optional challenge

- **7.20:** Show \(\|\mathbf{u}+\mathbf{v}\|^2-\|\mathbf{u}\|^2-\|\mathbf{v}\|^2=2\operatorname{Re}\langle\mathbf{u},\mathbf{v}\rangle\) (expand; real case \(2\langle\mathbf{u},\mathbf{v}\rangle\) is §7.1's dot formula). Conclude orthogonality \(\iff\) Pythagoras \(\|\mathbf{u}+\mathbf{v}\|^2=\|\mathbf{u}\|^2+\|\mathbf{v}\|^2\) over \(\mathbb{R}\).



---

# 8. Adjoints, Normal Operators, and Least Squares (Abstract)

**Starting point:** Inner products and projections from Chapter 7.

**Destination:** Define adjoints basis-freely, identify them with conjugate transposes in orthonormal bases, characterise normal/self-adjoint/unitary operators, solve abstract least-squares problems, and preview the spectral theorem's statement.

## Readiness check

- **8.R1:** For \(T(x,y)=(x,0)\) on \(\mathbb{R}^2\) (std inner product), guess \(T^*\): compute \(\langle T\mathbf{v},\mathbf{w}\rangle\) symmetry.
- **8.R2:** Projection of \((1,2,3)\) onto \(z=0\) plane (Chapter 7): formula \((x,y,z)\mapsto(x,y,0)\).
- **8.R3:** Transpose of \(\begin{pmatrix}1&2\\3&4\end{pmatrix}\).

## 8.1 The adjoint

For \(T:V\to V\) on a finite-dimensional inner product space, the **adjoint** \(T^*\) is the unique map with \(\langle T\mathbf{u},\mathbf{v}\rangle=\langle\mathbf{u},T^*\mathbf{v}\rangle\) for all \(\mathbf{u},\mathbf{v}\). Existence/uniqueness (*proved*: fix \(\mathbf{v}\); \(\mathbf{u}\mapsto\langle T\mathbf{u},\mathbf{v}\rangle\) is linear in \(\mathbf{u}\) (linear-first convention), hence a functional, represented by a unique vector \(T^*\mathbf{v}\) with \(\langle\mathbf{u},T^*\mathbf{v}\rangle=\langle T\mathbf{u},\mathbf{v}\rangle\) for all \(\mathbf{u}\) — finite-dimensional Riesz representation via an orthonormal basis \(\{\mathbf{q}_i\}\): expanding \(T^*\mathbf{v}=\sum_i\langle T^*\mathbf{v},\mathbf{q}_i\rangle\mathbf{q}_i\) and using \(\langle\mathbf{q}_i,T^*\mathbf{v}\rangle=\langle T\mathbf{q}_i,\mathbf{v}\rangle\) gives \(\langle T^*\mathbf{v},\mathbf{q}_i\rangle=\overline{\langle T\mathbf{q}_i,\mathbf{v}\rangle}\), so \(T^*\mathbf{v}=\sum_i\overline{\langle T\mathbf{q}_i,\mathbf{v}\rangle}\,\mathbf{q}_i\) — the conjugates are forced by the linear-first convention; uniqueness: if \(S_1,S_2\) both work, \(\langle\mathbf{u},(S_1-S_2)\mathbf{v}\rangle=0\) for all \(\mathbf{u}\) gives \(S_1=S_2\)). In orthonormal bases, \([T^*]=\overline{[T]}^{\mathsf{T}}\) (conjugate transpose; *derived* from the definition by component comparison: \(\langle T e_j,e_i\rangle\) entries). Over \(\mathbb{R}\): transpose.

### Worked example: adjoint of a weighted shift

\(T(x,y)=(y,0)\) on \(\mathbb{R}^2\): \([T]=\begin{pmatrix}0&1\\0&0\end{pmatrix}\), \([T^*]=\begin{pmatrix}0&0\\1&0\end{pmatrix}\), \(T^*(x,y)=(0,x)\). Check: \(\langle T(a,b),(c,d)\rangle=\langle(b,0),(c,d)\rangle=bc\); \(\langle(a,b),T^*(c,d)\rangle=\langle(a,b),(0,c)\rangle=bc\) ✓.

## 8.2 Normal, self-adjoint, unitary

- **Self-adjoint (Hermitian)** \(T=T^*\): real eigenvalues (Chapter 9/11).
- **Normal** \(TT^*=T^*T\): unitarily diagonalisable (spectral theorem, Chapter 11 — the deepest result of this volume, stated with proof status there).
- **Unitary** \(T^*T=I\) (over \(\mathbb{R}\): orthogonal): preserves inner products: \(\langle T\mathbf{u},T\mathbf{v}\rangle=\langle\mathbf{u},\mathbf{v}\rangle\) (*proved* from \(T^*T=I\) by the adjoint identity).

### Worked example: rotation is unitary, shear is not normal

Rotation \(R_{90^\circ}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\): \(R^{\mathsf{T}}R=I\): orthogonal, hence normal (\(RR^{\mathsf{T}}=I\) too). Shear \(S=\begin{pmatrix}1&1\\0&1\end{pmatrix}\): \(S^{\mathsf{T}}S=\begin{pmatrix}1&1\\1&2\end{pmatrix}\ne\begin{pmatrix}2&1\\1&1\end{pmatrix}=SS^{\mathsf{T}}\): not normal.

:::figure adjoint-geometry
Adjoints geometrically: \(T\) projects \((x,y,z)\mapsto(x,y)\) (Chapter 3 example); \(T^*\mathbf{w}=(\mathbf{w},0)\) in \(\mathbb{R}^3\) embeds back into the \(xy\)-plane (the orthogonal complement of \(\ker T\), the \(z\)-axis drawn). \(\langle T\mathbf{v},\mathbf{w}\rangle=\langle\mathbf{v},T^*\mathbf{w}\rangle\) is the statement that the two pictures measure the same component — projection and inclusion are adjoints.
:::

:::figure least-squares-projection
Least squares geometrically (§8.3): \(\mathbf{b}\) in \(\mathbb{R}^4\), its projection \(A\hat{\mathbf{x}}\) onto \(\operatorname{im}A\) (the fitted plane, schematic), and the residual \(\mathbf{b}-A\hat{\mathbf{x}}\) perpendicular to \(\operatorname{im}A\) — the normal equations \(A^*A\hat{\mathbf{x}}=A^*\mathbf{b}\) are this perpendicularity in coordinates. Residual for the worked example: \((0.1,0.2,-0.7,0.4)\), orthogonal to both columns.
:::

## 8.3 Orthogonal projection and least squares

**Best approximation theorem (finite-dim, proved via projection).** \(P_W\mathbf{v}\) is the closest point of \(W\) to \(\mathbf{v}\): \(\|\mathbf{v}-P_W\mathbf{v}\|\le\|\mathbf{v}-\mathbf{w}\|\) for all \(\mathbf{w}\in W\), since \(\mathbf{v}-P_W\mathbf{v}\perp W\) and Pythagoras (Chapter 7, Exercise 7.20) gives \(\|\mathbf{v}-\mathbf{w}\|^2=\|\mathbf{v}-P_W\mathbf{v}\|^2+\|P_W\mathbf{v}-\mathbf{w}\|^2\). Least squares: minimise \(\|A\mathbf{x}-\mathbf{b}\|\): solution characterised by residual \(\perp\operatorname{im}A\), i.e. normal equations \(A^*A\mathbf{x}=A^*\mathbf{b}\) (*derived* from the perpendicularity characterisation; \(A^*A\) invertible iff \(A\) injective — kernel of \(A^*A\) equals kernel of \(A\) (*proved*: \(A^*A\mathbf{x}=\mathbf0\Rightarrow\|A\mathbf{x}\|^2=\langle\mathbf{x},A^*A\mathbf{x}\rangle=0\)). Pseudoinverse/minimum-norm refinements named in references.

### Worked example: least squares line (abstract form)

Fit \(y\approx a+bx\) to \((0,1),(1,2),(2,2),(3,4)\): columns \(\mathbf{1}=(1,1,1,1),\ \mathbf{t}=(0,1,2,3)\) in \(\mathbb{R}^4\); normal equations \(\begin{pmatrix}4&6\\6&14\end{pmatrix}\binom{a}{b}=\binom{9}{18}\): solve \(a=b=0.9\) (same numbers as Volume 9, Ch. 12 — here derived from projection, not elimination folklore). Residual \((0.1,0.2,-0.7,0.4)\) is orthogonal to both columns (check: sum \(0\); \(0\cdot0.1+1\cdot0.2+2(-0.7)+3\cdot0.4=0.2-1.4+1.2=0\) ✓).

Common mistakes: (i) \(T^*\) in non-orthonormal bases \(\ne\) transpose (needs Gram matrices — conjugate transpose only in orthonormal bases); (ii) normal equations solved when \(A^*A\) singular (non-unique minima — pseudoinverse territory); (iii) assuming every operator is normal/diagonalisable (shear above).

### Guided practice

- **8.G1:** \(T^*\) for \(T(x,y,z)=(x,y)\) as \(T:\mathbb{R}^3\to\mathbb{R}^2\) (adjoint \(T^*:\mathbb{R}^2\to\mathbb{R}^3\)).
- **8.G2:** Normal equations for least squares with \(A=\binom{1}{1}\) (2×1), \(\mathbf{b}=(1,3)\): solve \(A^*A x=A^*b\) (std inner products).

## Chapter summary

Adjoints are defined by \(\langle T\mathbf{u},\mathbf{v}\rangle=\langle\mathbf{u},T^*\mathbf{v}\rangle\) (unique; conjugate transpose in orthonormal bases). Self-adjoint/normal/unitary operators form the hierarchy the spectral theorem diagonalises. Projections give best approximations; least squares is projection onto \(\operatorname{im}A\) with normal equations \(A^*A\mathbf{x}=A^*\mathbf{b}\) (derived). Non-orthonormal bases break the naive transpose rule.

## Independent exercises

### A. Fluency

- **8.01:** \([T^*]\) for \([T]=\begin{pmatrix}1&i\\0&2\end{pmatrix}\) (complex, orthonormal std basis).
- **8.02:** Is rotation \(R_{90}\) self-adjoint? Normal? Unitary?
- **8.03:** \(T^*\) for \(T(x,y)=(2x,x+y)\) (real transpose).
- **8.04:** Projection matrix (std basis \(\mathbb{R}^3\)) onto \(z=0\) plane.
- **8.05:** Normal equations for \(A=\begin{pmatrix}1\\1\\1\end{pmatrix}\), b=(1,2,3): \(A^*A\), \(A^*b\), solution (mean).
- **8.06:** \(\|A\mathbf{x}\|^2=\langle\mathbf{x},A^*A\mathbf{x}\rangle\) identity use: if \(A^*A\mathbf{x}=\mathbf0\) then \(A\mathbf{x}=\mathbf0\) (one line).

### B. Understanding

- **8.07:** Why is orthonormality essential for \([T^*]=\overline{[T]}^{\mathsf{T}}\)?
- **8.08:** Prove closest-point characterisation from Pythagoras (one display).
- **8.09:** Why does \(A^*A\) singular \(\iff\) \(A\) non-injective?

### C. Checks and counterexamples

- **8.10:** Claim: "Every matrix is normal." Refute with shear.
- **8.11:** Claim: " \(T^*=T^{-1}\) always (when invertible)." Correct condition?

### D. Applications

- **8.12:** Least squares constant fit: values \(2,4,6\): \(A=\mathbf{1}\), solution mean \(4\) via normal equation.
- **8.13:** Fourier projection: closest trigonometric polynomial \(\operatorname{span}\{\sin t\}\) to \(f(t)=t\) on \([0,2\pi]\) coefficient (Chapter 7 numbers: \(\langle f,\sin\rangle/\|\sin\|^2=-2\pi/\pi=-2\)).
- **8.14:** \(T^*\mathbf{w}\) for projection \(T\) (§8.2 figure): \((\mathbf{w},0)\) — verify adjoint identity on a sample \(\mathbf{v}=(1,2,3),\mathbf{w}=(4,5)\): both sides \(14\)? \(\langle(1,2),(4,5)\rangle=14\); \(\langle(1,2,3),(4,5,0)\rangle=14\) ✓.

### E. Transfer and review

- **8.15:** Self-adjoint check: \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\) (real symmetric): \(A^*=A\)?
- **8.16:** Unitary check: \(U=\tfrac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}\) (Hadamard): \(U^*U=I\)?
- **8.17:** Residual orthogonality: least-squares fit of §8.3 worked example — verify both dot products zero (given there; recompute sum).
- **8.18:** \(TT^*\) vs \(T^*T\) for shift \(T(x,y)=(y,0)\): both matrices, normal?
- **8.19:** Best approximation uniqueness: if \(\mathbf{w}_1,\mathbf{w}_2\) both closest, midpoint strictly closer unless equal (parallelogram/Pythagoras) — state the argument in one line.

### F. Optional challenge

- **8.20:** Normal operators include self-adjoint and unitary as special cases: show \(T\) normal + self-adjoint \(\Rightarrow\) real eigenvalues preview (Chapter 11 proves spectral theorem; here only: if \(T\mathbf{v}=\lambda\mathbf{v}\), \(\mathbf{v}\ne0\), self-adjoint \(\Rightarrow\lambda\in\mathbb{R}\) via \(\lambda\|\mathbf{v}\|^2=\langle T\mathbf{v},\mathbf{v}\rangle=\overline{\lambda}\|\mathbf{v}\|^2\) with convention care).



---

# 9. Eigenvalues, Eigenvectors, and Diagonalisability

**Starting point:** Linear maps from Chapter 3; similarity from Chapter 4.

**Destination:** Define eigenvalues over a field, compute them from characteristic polynomials, characterise diagonalisable maps, and handle real matrices with complex eigenvalues honestly.

## Readiness check

- **9.R1:** Eigenvalues of \(\operatorname{diag}(2,3)\) and eigenvectors \(e_1,e_2\).
- **9.R2:** Determinant of \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\) (expand \(2\times2\)).
- **9.R3:** Characteristic polynomial of \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) over \(\mathbb{R}\): \(\lambda^2+1\); roots in \(\mathbb{C}\)?

## 9.1 Eigenpairs

\(\lambda\in\mathbb{F}\) (or extension field, §9.3) is an **eigenvalue** of \(T:V\to V\) if \(T\mathbf{v}=\lambda\mathbf{v}\) for some \(\mathbf{v}\ne\mathbf0\) (an **eigenvector**). \(\ker(T-\lambda I)\) is the **eigenspace**; its dimension is the **geometric multiplicity**. Eigenvalues are similarity invariants: if \(T\mathbf{v}=\lambda\mathbf{v}\) then in changed basis the matrix \(P[T]P^{-1}\) has same \(\lambda\) (eigenvector coordinates transform by \(P\)) (*derived* in Chapter 4's framework). The characteristic polynomial (Chapter 10) \(p_A(\lambda)=\det(\lambda I-A)\) has eigenvalues as roots (over \(\mathbb{C}\), \(n\) roots counting algebraic multiplicity — fundamental theorem of algebra, *stated*).

### Worked example: a symmetric matrix

\(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\): \(\det(\lambda I-A)=(\lambda-2)^2-1=\lambda^2-4\lambda+3=(\lambda-1)(\lambda-3)\). \(\lambda=1\): \((A-I)\mathbf{v}=\mathbf0\Rightarrow v_1+v_2=0\): eigenvector \((1,-1)\). \(\lambda=3\): \(v_1=v_2\): \((1,1)\). Orthogonal eigenvectors (Chapter 11 explains: symmetric/Hermitian).

## 9.2 Diagonalisability

\(T\) is **diagonalisable** (over \(\mathbb{F}\)) if it has a basis of eigenvectors; then \([T]_{\mathcal{B}}=\operatorname{diag}(\lambda_1,\dots,\lambda_n)\) and \(A=PDP^{-1}\) in matrix terms. Criteria (*proved/sketched* from definitions + dimension counting): eigenvectors for distinct eigenvalues are independent (*proved*: shortest-dependence argument, standard); algebraic multiplicity \(\ge\) geometric; diagonalisable iff sum of geometric multiplicities \(=n\). (The equivalent minimal-polynomial formulation — splits with distinct linear factors — is stated in Chapter 10, where the minimal polynomial is defined.)

### Worked example: not diagonalisable

Shear \(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\): characteristic \((\lambda-1)^2\); eigenspace for \(\lambda=1\): \((A-I)\mathbf{v}=\mathbf0\Rightarrow v_2=0\): only direction \((1,0)\). Geometric \(1<\) algebraic \(2\): not diagonalisable over any field. Chapter 13's Jordan form is the repair (off-diagonal 1s instead of diagonalisation).

:::figure eigenvector-basis
Eigenvectors of §9.1's matrix: \((1,1)\) (eigenvalue 3, stretched ×3) and \((1,-1)\) (eigenvalue 1, unchanged length direction) — perpendicular axes of the ellipse image of the unit circle under \(A\): \(A\) maps the unit circle to an ellipse with semi-axes \(3\) along \((1,1)/\sqrt2\) and \(1\) along \((1,-1)/\sqrt2\). Principal axes are eigenvectors (symmetric case, Chapter 11).
:::

:::figure shear-failure
Shear \(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\) sends the unit circle to the curve \((\cos t+\sin t,\sin t)\), preserving only the horizontal direction \(e_1\) (eigenvector, eigenvalue 1). Every other direction rotates toward horizontal under iteration — one eigendirection cannot form a basis (§9.2): diagonalisation fails, Jordan form (Chapter 13) repairs.
:::

## 9.3 Real matrices, complex eigenvalues

Over \(\mathbb{R}\), rotation \(R_{90}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) has characteristic \(\lambda^2+1\): no real eigenvalues, no real eigenvectors — but complex eigenpairs \(\pm i\) with eigenvectors \((1,\mp i)\) in \(\mathbb{C}^2\). Real canonical forms (2×2 rotation-scaling blocks) handle this (Chapters 13–15 applications; *stated*). Algebraic multiplicity is field-relative the same way (characteristic polynomial over \(\mathbb{R}\) vs \(\mathbb{C}\) has same coefficients; roots may leave \(\mathbb{R}\)).

Common mistakes: (i) \(\mathbf{v}=\mathbf0\) as "eigenvector" (excluded — every \(\lambda\) would qualify); (ii) eigenvalues of \(A+B\) as sums (only for commuting/simultaneously structured cases); (iii) diagonalisable \(\Leftrightarrow\) distinct eigenvalues (sufficient, not necessary: identity has repeated eigenvalue, diagonalisable).

### Guided practice

- **9.G1:** Eigenpairs of \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\): verify \(A(1,1)=3(1,1)\) directly.
- **9.G2:** Is \(I_2\) diagonalisable? Eigenspaces?

## Chapter summary

Eigenpairs are similarity-invariant (derived); characteristic roots count with algebraic multiplicity over \(\mathbb{C}\) (stated FTA). Diagonalisability \(=\) eigenbasis exists \(=\) geometric multiplicities sum to \(n\) (distinct eigenvalues sufficient, not necessary). Real operators may need complexification (rotations). The shear is the canonical non-diagonalisable exhibit.

## Independent exercises

### A. Fluency

- **9.01:** Eigenvalues of \(\operatorname{diag}(1,4)\).
- **9.02:** Eigenvector for \(\lambda=3\) of \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\).
- **9.03:** Characteristic polynomial of \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\).
- **9.04:** Geometric multiplicity of \(\lambda=1\) for shear \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\).
- **9.05:** \(A(1,-1)\) for §9.1 matrix \(A\) (eigenvalue result).
- **9.06:** Eigenvalues of \(2I_3\) (algebraic/geometric).

### B. Understanding

- **9.07:** Why is \(\mathbf0\) excluded as an eigenvector?
- **9.08:** State diagonalisability criterion via geometric multiplicities.
- **9.09:** Why do distinct-eigenvalue eigenvectors prove independence (idea)?

### C. Checks and counterexamples

- **9.10:** Claim: "Repeated eigenvalue \(\Rightarrow\) not diagonalisable." Refute with \(I\).
- **9.11:** Claim: "Rotation \(R_{90}\) has no eigenvalues." Correct field statement?

### D. Applications

- **9.12:** For \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\), expand \(A^n(1,0)\) in the eigenbasis and state the dominant growth rate/direction as \(n\to\infty\).
- **9.13:** Differential system preview (Vol. 10 Ch. 15): eigenvalues of \(\begin{pmatrix}0&1\\-1&0\end{pmatrix}\) (complex \(\pm i\)).
- **9.14:** Eigenspace dimension for \(\lambda=2\) of \(\operatorname{diag}(2,2,3)\): geometric multiplicity.

### E. Transfer and review

- **9.15:** Verify \(A(1,-1)=(1,-1)\) for §9.1 \(A\).
- **9.16:** Triangular matrix eigenvalues = diagonal entries (characteristic of triangular: \(\prod(\lambda-a_{ii})\) — state why from determinant of triangular \(\lambda I-A\)).
- **9.17:** For \(A=\operatorname{diag}(1,1,2)\) (3×3): algebraic/geometric multiplicities of \(\lambda=1\), and diagonalisability verdict.
- **9.18:** Eigenvalues of \(A^{-1}\) are reciprocals (nonzero \(\lambda\)): one-line proof via \(A\mathbf{v}=\lambda\mathbf{v}\Rightarrow\mathbf{v}=\lambda A^{-1}\mathbf{v}\).
- **9.19:** \(A\) and \(A^{\mathsf{T}}\) same eigenvalues (similarity via Chapter 10 characteristic det transpose invariance — state).

### F. Optional challenge

- **9.20:** Show eigenspaces for distinct eigenvalues sum directly: if \(\mathbf{0}=\mathbf{v}_1+\mathbf{v}_2\) with \(\mathbf{v}_i\) in distinct eigenspaces, apply \((T-\lambda_1I)\)... conclude \(\mathbf{v}_2=\mathbf0\) stepwise. (Independence of eigenvector families.)



---

# 10. Characteristic and Minimal Polynomials; Cayley–Hamilton

**Starting point:** Eigenvalues from Chapter 9.

**Destination:** Define characteristic and minimal polynomials, state and verify Cayley–Hamilton on examples (proof status labelled), and use the minimal polynomial to test diagonalisability and invertibility.

## Readiness check

- **10.R1:** Characteristic polynomial of \(\operatorname{diag}(2,3)\): \((\lambda-2)(\lambda-3)\) expanded?
- **10.R2:** Evaluate \(\lambda^2-5\lambda+6\) at \(\lambda=2\).
- **10.R3:** \(A^2\) for \(A=\begin{pmatrix}0&1\\1&0\end{pmatrix}\) (compute \(A^2=I\)?).

## 10.1 Characteristic polynomial

For \(A\) (\(n\times n\) over \(\mathbb{F}\)), \(p_A(\lambda)=\det(\lambda I-A)\) (degree \(n\), monic). Eigenvalues (in \(\mathbb{C}\) / splitting field) are its roots with **algebraic multiplicity** = root multiplicity. Coefficients: \(p_A(\lambda)=\lambda^n-(\operatorname{tr}A)\lambda^{n-1}+\cdots+(-1)^n\det A\) (*stated for \(n\le3\) by expansion; general coefficient = signed sums of principal minors — stated without proof*). Similar matrices share \(p_A\) (*proved*: \(\det(\lambda I-PAP^{-1})=\det(P(\lambda I-A)P^{-1})=\det(\lambda I-A)\) by determinant multiplicativity).

### Worked example: \(2\times2\) formula

\(A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\): \(p_A(\lambda)=(\lambda-a)(\lambda-d)-bc=\lambda^2-(\operatorname{tr}A)\lambda+\det A\). For \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\): \(\lambda^2-4\lambda+3\) (Chapter 9 ✓).

## 10.2 Cayley–Hamilton theorem

**Theorem (Cayley–Hamilton).** *Every square matrix satisfies its own characteristic polynomial: \(p_A(A)=0\).* (*Proof status: stated without proof here. The naive "determinant zero because \(\lambda I-A\) singular at eigenvalues" argument is fallacious (entries are polynomials, not numbers); correct proofs use adjugate matrices or triangularisation over \(\mathbb{C}\) (Schur/Jordan, Chapters 12–13) — see references. We verify extensively on examples, which is evidence, not proof.*)

### Worked example: verification on the swap matrix

\(A=\begin{pmatrix}0&1\\1&0\end{pmatrix}\): \(p_A(\lambda)=\lambda^2-1\). \(A^2=I\), so \(p_A(A)=A^2-I=0\) ✓. Contrast a non-solution polynomial: \(A\) does not satisfy \(\lambda-1\) (\(A-I\ne0\)).

:::figure annihilation-ladder
Annihilation ladder for the shear (§10.3): \(A-I=\begin{pmatrix}0&1\\0&0\end{pmatrix}\ne0\) (first rung fails), \((A-I)^2=0\) (second rung succeeds): minimal polynomial \((\lambda-1)^2\), degree = largest Jordan block (Chapter 13). Each rung is a matrix computation, not a slogan.
:::

## 10.3 Minimal polynomial

The **minimal polynomial** \(m_A\) is the monic polynomial of least degree with \(m_A(A)=0\) (exists: Cayley–Hamilton gives one annihilator; divide). Properties (*stated with proof sketches*): \(m_A\) divides every annihilating polynomial (polynomial division: remainder \(r(A)=0\) with \(\deg r<\deg m_A\) forces \(r=0\) by minimality — *proved here*); \(m_A\) splits with distinct linear factors iff diagonalisable (over the field in question — Chapter 9 criterion translate, *stated*); \(A\) invertible iff \(m_A(0)\ne0\) iff \(\det A\ne0\) (*sketched*: \(m_A(A)=0\) gives \(A\cdot(\text{polynomial in }A)=\pm m_A(0)I\), inverse explicit when \(m_A(0)\ne0\); conversely singular \(A\) has \(\mathbf0\ne\mathbf{v}\) with \(A\mathbf{v}=\mathbf0\), so \(\lambda\) divides... the constant-term argument is standard, labelled sketched).

### Worked example: minimal polynomial of the shear

\(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\): characteristic \((\lambda-1)^2\). \(A-I=\begin{pmatrix}0&1\\0&0\end{pmatrix}\ne0\), \((A-I)^2=0\): minimal polynomial \((\lambda-1)^2\) (repeated factor — matches non-diagonalisability, §10.3 criterion). \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\): distinct eigenvalues \(1,3\): minimal \((\lambda-1)(\lambda-3)=p_A\).

:::figure cayley-hamilton
Cayley–Hamilton as polynomial identities: for the swap matrix \(A=\begin{pmatrix}0&1\\1&0\end{pmatrix}\), the parabola \(p(\lambda)=\lambda^2-1\) (roots \(\pm1\), the eigenvalues) evaluates at the matrix to \(A^2-I=0\). The picture stresses the analogy and its limit: scalar roots \(\lambda\) become eigenvalues; matrix substitution needs the theorem, not bare determinant intuition.
:::

Common mistakes: (i) "proving" Cayley–Hamilton by \(\det(A-A)=0\) (entries \(\lambda\) vs \(A\) confusion); (ii) minimal = characteristic always (shear vs diagonal \(\operatorname{diag}(1,1)\): char \((\lambda-1)^2\), minimal \((\lambda-1)\)); (iii) \(p_A(A)=0\) components sign errors \(\lambda^n-\operatorname{tr}\lambda^{n-1}\).

### Guided practice

- **10.G1:** Verify Cayley–Hamilton for \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\) by computing \(A^2-4A+3I\).
- **10.G2:** Minimal polynomial of \(I_2\) and of \(\operatorname{diag}(1,2)\).

## Chapter summary

Characteristic polynomials package eigenvalues (similarity-invariant, proved). Cayley–Hamilton \(p_A(A)=0\) holds for every matrix (stated; naive proof fallacious — labelled). The minimal polynomial is the least annihilator (divisibility proved by division); distinct linear factors \(\iff\) diagonalisable, nonzero constant term \(\iff\) invertible (sketched/stated).

## Independent exercises

### A. Fluency

- **10.01:** \(p_A\) for \(\begin{pmatrix}1&0\\0&1\end{pmatrix}=I_2\).
- **10.02:** \(p_A( A)\) for swap matrix value (zero matrix — state).
- **10.03:** Minimal polynomial of \(I_2\).
- **10.04:** \(\operatorname{tr},\det\) from \(p_A(\lambda)=\lambda^2-4\lambda+3\).
- **10.05:** Does \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\) satisfy \(\lambda-3\)? (\(A-3I\ne0\) — verdict.)
- **10.06:** Minimal polynomial of \(\operatorname{diag}(1,2)\).

### B. Understanding

- **10.07:** Why is the "plug \(A\) into \(\det(\lambda I-A)=0\)" argument invalid?
- **10.08:** Prove \(m_A\) divides any annihilator (division argument).
- **10.09:** Why does \(m_A(0)\ne0\) give an inverse formula?

### C. Checks and counterexamples

- **10.10:** Claim: "Minimal polynomial always equals characteristic." Refute.
- **10.11:** Claim: " \(p_A(A)=0\) only if \(A\) diagonalisable." Verdict (shear)?

### D. Applications

- **10.12:** Powers via Cayley–Hamilton: \(A=\begin{pmatrix}0&1\\1&0\end{pmatrix}\), \(A^{101}=A\)? (Period 2: \(A^2=I\Rightarrow A^{101}=A\).)
- **10.13:** Inverse by Cayley–Hamilton for \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\): from \(A^2-4A+3I=0\), \(A^{-1}=(4I-A)/3\): verify entry \((1,1)=2/3\)? Formula gives \(A^{-1}=\tfrac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\) ✓ (match adjugate).
- **10.14:** Fibonacci via companion: \(A=\begin{pmatrix}0&1\\1&1\end{pmatrix}\), \(p_A=\lambda^2-\lambda-1\); recurrence \(F_{n+2}=F_{n+1}+F_n\) from \(A^{n+2}=A^{n+1}+A^n\) (state).

### E. Transfer and review

- **10.15:** Verify \(A^2-4A+3I=0\) for \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\) (compute \(A^2=\begin{pmatrix}5&4\\4&5\end{pmatrix}\)).
- **10.16:** Minimal polynomial of rotation \(R_{90}\): \(p=\lambda^2+1\), neither factor vanishes at \(R\) (\(R\ne\pm iI\) over \(\mathbb{R}\) — minimal \(\lambda^2+1\) over \(\mathbb{R}\)).
- **10.17:** \(m_A\mid p_A\) always (Cayley–Hamilton + divisibility).
- **10.18:** Degree bounds: \(\deg m_A\le n\); equality cases (companion matrices — state).
- **10.19:** \(A\) singular \(\Rightarrow m_A(0)=0\): eigenvector \(\mathbf{v}\) with \(A\mathbf{v}=\mathbf0\) in kernel of \(m_A(A)\): \(m_A(0)\mathbf{v}=\mathbf0\) (expand \(m_A(A)\mathbf{v}=m_A(0)\mathbf{v}\) since higher terms have factor \(A\)).

### F. Optional challenge

- **10.20:** Direct proof for \(2\times2\) Cayley–Hamilton: expand \(A^2-(\operatorname{tr}A)A+(\det A)I=0\) entrywise for \(A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\) (four entries; present (1,1) and claim the rest symmetrically — verify all in solution).



---

# 11. The Spectral Theorem: Real Symmetric and Complex Hermitian Operators

**Starting point:** Inner products and adjoints from Chapters 7–8; eigenvalues from Chapter 9.

**Destination:** State the spectral theorem precisely for real symmetric and complex Hermitian operators with proof status, prove the real-eigenvalue and orthogonality lemmas, and apply orthonormal eigenbases including quadratic-form inertia (Chapter 6).

## Readiness check

- **11.R1:** Eigenvectors of \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\) are \((1,1),(1,-1)\): orthogonal? (dot product)
- **11.R2:** Hermitian \(2\times2\) example: \(\begin{pmatrix}2&i\\-i&3\end{pmatrix}\) Hermitian? (\(A^*=A\) check)
- **11.R3:** \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\) symmetric — can it be diagonalised by orthogonal \(Q\)? Guess \(Q\) columns normalised eigenvectors.

## 11.1 Two lemmas (proved)

**Lemma 1 (real eigenvalues).** *Self-adjoint \(T\) (Chapter 8: \(T=T^*\)) over \(\mathbb{C}\) has real eigenvalues.* Proof: \(T\mathbf{v}=\lambda\mathbf{v}\), \(\mathbf{v}\ne0\): \(\lambda\|\mathbf{v}\|^2=\langle T\mathbf{v},\mathbf{v}\rangle=\langle\mathbf{v},T\mathbf{v}\rangle=\overline{\lambda}\|\mathbf{v}\|^2\) (linear-first convention, Chapter 8 Exercise 8.20) \(\Rightarrow\lambda=\bar\lambda\). Over \(\mathbb{R}\), eigenvalues are real automatically; existence needs §11.2.

**Lemma 2 (orthogonal eigenspaces).** *Eigenvectors for distinct eigenvalues of a self-adjoint operator are orthogonal.* Proof: \(\lambda\langle\mathbf{u},\mathbf{v}\rangle=\langle T\mathbf{u},\mathbf{v}\rangle=\langle\mathbf{u},T\mathbf{v}\rangle=\bar\mu\langle\mathbf{u},\mathbf{v}\rangle=\mu\langle\mathbf{u},\mathbf{v}\rangle\) (using Lemma 1, \(\mu\) real), so \((\lambda-\mu)\langle\mathbf{u},\mathbf{v}\rangle=0\Rightarrow\langle\mathbf{u},\mathbf{v}\rangle=0\) for \(\lambda\ne\mu\). ∎ (Both lemmas proved here.)

## 11.2 The spectral theorem

**Theorem (spectral, Hermitian).** *Let \(T\) be self-adjoint on a finite-dimensional complex inner product space. Then \(T\) has an orthonormal basis of eigenvectors; equivalently \(A=U D U^*\) with \(U\) unitary, \(D\) real diagonal.* Parallels: real symmetric \(A=QDQ^{\mathsf{T}}\), \(Q\) orthogonal, \(D\) real diagonal.

(*Proof status: stated without proof of the existence step.* The standard proof: (i) characteristic polynomial has complex root \(\lambda\) (FTA); Lemma 1 makes \(\lambda\) real; (ii) eigenspace is \(T^*\)-invariant complement argument: \(T\) restricts to the orthogonal complement of an eigenspace, induction on dimension. Steps (i)-root-existence uses FTA (stated), (ii) invariance uses self-adjointness (shown by Lemma 2's computation: \(\langle T\mathbf{w},\mathbf{v}\rangle=\langle\mathbf{w},T\mathbf{v}\rangle=\lambda\langle\mathbf{w},\mathbf{v}\rangle=0\) for \(\mathbf{w}\perp\) eigenspace, \(\mathbf{v}\) eigenvector). We label the full induction **sketched**: the displayed invariance computation is the proof's engine, the induction bookkeeping is standard. Real symmetric case: complexify, apply Hermitian theorem, descend (eigenvalues real by Lemma 1; real eigenspaces span — also sketched.)

### Worked example: orthogonal diagonalisation

\(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\): eigenvalues \(3,1\) (§9.1), normalised eigenvectors \(\mathbf{q}_1=(1,1)/\sqrt2,\ \mathbf{q}_2=(1,-1)/\sqrt2\). \(Q=\begin{pmatrix}1/\sqrt2&1/\sqrt2\\1/\sqrt2&-1/\sqrt2\end{pmatrix}\) (columns \(\mathbf{q}_1,\mathbf{q}_2\)), \(Q^{\mathsf{T}}AQ=\operatorname{diag}(3,1)\) (check \((1,1)\): \(\mathbf{q}_1^{\mathsf{T}}A\mathbf{q}_1=3\) since \(A\mathbf{q}_1=3\mathbf{q}_1\) and \(\|\mathbf{q}_1\|=1\)). Inverse \(Q^{-1}=Q^{\mathsf{T}}\) (orthogonal).

:::figure spectral-ellipse
Spectral theorem geometrically (§9.1/11.2 matrix): the ellipse \(A\{\text{unit circle}\}\) has semi-axes \(3\) along \(\mathbf{q}_1=(1,1)/\sqrt2\) and \(1\) along \(\mathbf{q}_2=(1,-1)/\sqrt2\) (eigenvalues = principal stretches). Orthonormal eigenbasis = principal axes; \(Q\) rotates coordinates to these axes, \(D\) scales, \(Q^{\mathsf{T}}\) rotates back is the film of \(A\).
:::

:::figure inertia-signs
Inertia as eigenvalue signs (§11.3): \(\operatorname{diag}(3,1)\) (signature \((2,0)\), positive definite), \(\operatorname{diag}(2,-1)\) (\((1,1)\), indefinite), \(\operatorname{diag}(1,0)\) (\((1,0)\) plus nullity). For symmetric matrices, Sylvester signature (congruence, Chapter 6) equals eigenvalue sign counts (similarity) — the \(Q^{\mathsf{T}}AQ=D\) bridge.
:::

## 11.3 Consequences: inertia, functions of matrices, non-Hermitian warnings

- **Inertia (Chapter 6 link):** signs of eigenvalues of symmetric \(A\) = signature of its quadratic form (congruence \(Q^{\mathsf{T}}AQ=D\) is simultaneously similarity (orthogonal \(Q\)) — the bridge §6.3 promised: \(p\) = # positive eigenvalues.
- **Matrix functions:** \(f(A)=Qf(D)Q^{\mathsf{T}}\) for polynomials (and analytic \(f\) by limits — *stated*): e.g. \(A^2=Q\operatorname{diag}(9,1)Q^{\mathsf{T}}\).
- **Non-Hermitian operators** need not be diagonalisable at all (shear, Chapter 9) nor unitarily diagonalisable even when diagonalisable (normality, Chapter 8, is the exact hypothesis for unitary diagonalisation over \(\mathbb{C}\) — **spectral theorem for normal operators**, *stated without proof here; Hermitian proof above is the self-adjoint special case*).

Common mistakes: (i) orthogonal diagonalisation claimed for non-symmetric diagonalisable matrices; (ii) eigenvectors normalised after \(Q\) built (columns must be unit and mutually orthogonal — distinct eigenvalues give orthogonality by Lemma 2, repeated eigenspaces need Gram–Schmidt inside); (iii) complex Hermitian entries conjugated wrongly (\(A_{ji}=\overline{A_{ij}}\)).

### Guided practice

- **11.G1:** Orthogonally diagonalise \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\) (recompute §11.2).
- **11.G2:** Eigenvalues of Hermitian \(\begin{pmatrix}2&i\\-i&3\end{pmatrix}\)? Characteristic \(\lambda^2-5\lambda+5\) (det: \((2-\lambda)(3-\lambda)-1\)): roots real (discriminant \(25-20=5>0\)) — verify sign pattern.

## Chapter summary

Self-adjoint operators have real eigenvalues with orthogonal eigenspaces (both proved). The spectral theorem gives orthonormal eigenbases \(A=UDU^*\) / \(QDQ^{\mathsf{T}}\) (existence sketched via FTA + invariance induction, labelled). Consequences: inertia counts, matrix functions, and the warning that non-normal operators escape unitary diagonalisation entirely (normal spectral theorem stated).

## Independent exercises

### A. Fluency

- **11.01:** Eigenvalues of \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\) via characteristic.
- **11.02:** \((1,1)\cdot(1,-1)\) orthogonality check.
- **11.03:** Is \(\begin{pmatrix}2&i\\-i&3\end{pmatrix}\) Hermitian? Entry check.
- **11.04:** \(Q^{\mathsf{T}}AQ\) for §11.2 \(Q,A\) (result diag(3,1)).
- **11.05:** Signature of \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\) (eigen signs + / +).
- **11.06:** \(A^2\) eigenvalues for §11.2 \(A\) (squares 9,1).

### B. Understanding

- **11.07:** Reproduce Lemma 1's proof (real eigenvalues) in two lines.
- **11.08:** Why are distinct-eigenvalue eigenspaces orthogonal (Lemma 2 mechanism)?
- **11.09:** Where does the spectral proof use finite-dimensionality/complex FTA?

### C. Checks and counterexamples

- **11.10:** Claim: "Diagonalisable implies orthogonally diagonalisable." Refute (non-symmetric example \(\begin{pmatrix}1&1\\0&2\end{pmatrix}\)? Its transpose differs; orthogonal diagonalisation would force symmetry: \(A=QDQ^{\mathsf{T}}\Rightarrow A^{\mathsf{T}}=A\)) .
- **11.11:** Claim: "Hermitian matrices can have nonreal eigenvalues." Verdict by Lemma 1.

### D. Applications

- **11.12:** Principal component preview: covariance \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\): principal axis \((1,1)\), variance \(3\) (largest eigenvalue) — state.
- **11.13:** Quadratic form \(Q(x,y)=3x^2+2xy+3y^2\) (matrix \(\begin{pmatrix}3&1\\1&3\end{pmatrix}\)): eigenvalues \(4,2\), signature \((2,0)\) positive definite.
- **11.14:** \(A\) symmetric with eigenvalues \(2,2,-1\) (3×3): signature from spectrum.

### E. Transfer and review

- **11.15:** Verify \(Q^{-1}=Q^{\mathsf{T}}\) for §11.2 \(Q\) (multiply).
- **11.16:** \(f(A)=A^2\) via \(Q\operatorname{diag}(9,1)Q^{\mathsf{T}}\): \((1,1)\) entry equals \(5\) (§10 check: \(A^2=\begin{pmatrix}5&4\\4&5\end{pmatrix}\)).
- **11.17:** Repeated eigenvalue eigenspace: \(A=2I_3\): orthonormal eigenbasis any orthonormal basis (Gram–Schmidt inside eigenspace = whole space).
- **11.18:** Normal but not Hermitian example: rotation \(R_{90}\) (complex eigenvalues \(\pm i\), unitary diagonalisation over \(\mathbb{C}\) — stated normal theorem).
- **11.19:** Inertia: \(A=\operatorname{diag}(2,-3,0)\) symmetric: signature \((1,1,1)\) by eigenvalues = by congruence diagonal already.

### F. Optional challenge

- **11.20:** Invariance step: \(T\) self-adjoint, \(W=\ker(T-\lambda I)\) eigenspace. Show \(W^\perp\) is \(T\)-invariant: for \(\mathbf{w}\in W^\perp,\ \mathbf{v}\in W\): \(\langle T\mathbf{w},\mathbf{v}\rangle=\langle\mathbf{w},T\mathbf{v}\rangle=\lambda\langle\mathbf{w},\mathbf{v}\rangle=0\). Conclude restriction \(T|_{W^\perp}\) is self-adjoint on \(W^\perp\) (engine of induction, §11.2).



---

# 12. Invariant Subspaces, Triangularisation, and Schur Form

**Starting point:** Eigenvalues (Chapter 9) and spectral theorem (Chapter 11).

**Destination:** Recognise invariant subspaces, triangularise operators over \(\mathbb{C}\) (Schur), explain why real triangularisation can fail, and read quotient/restriction operators block-diagonally.

## Readiness check

- **12.R1:** Eigenvector \(\mathbf{v}\) of \(A\): is \(\operatorname{span}\{\mathbf{v}\}\) invariant under \(A\)? (One line.)
- **12.R2:** Upper triangular \(2\times2\) matrix eigenvalues (diagonal entries — Chapter 9 Exercise 9.16).
- **12.R3:** Characteristic polynomial of rotation \(R_{90}\) over \(\mathbb{R}\) (no real roots).

## 12.1 Invariant subspaces

Subspace \(W\subseteq V\) is **\(T\)-invariant** if \(T(W)\subseteq W\). Eigenspaces are invariant (*direct*: \(T\mathbf{v}=\lambda\mathbf{v}\in W\)). Kernels/images of polynomials in \(T\) are invariant (*sketched*: \(T\) commutes with its polynomials). Restriction \(T|_W:W\to W\) and induced quotient map \(\bar{T}:V/W\to V/W\) (well-defined by invariance, *direct check*) have block matrix forms in adapted bases: upper block-triangular \(\begin{pmatrix}T|_W & *\\ 0 & \bar{T}\end{pmatrix}\) (basis: \(W\) first) — eigenvalues (over \(\mathbb{C}\)) are union of blocks' eigenvalues (*stated via characteristic polynomial factorisation \(\det(\lambda I-A)=\det(\lambda I-T|_W)\det(\lambda I-\bar{T})\) — determinant of block-triangular, Volume 5*).

### Worked example: eigenspace invariance and quotient

\(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\), \(W=\operatorname{span}\{(1,1)\}\) (eigenvalue 3 eigenspace): \(A(1,1)=(3,3)\in W\) ✓ invariant. Quotient \(V/W\) 1-dimensional with \(\bar{T}\) eigenvalue \(1\) (the other eigenvalue): adapted basis \(\{(1,1),(1,-1)\}\) gives diagonal \(\operatorname{diag}(3,1)\) — block triangular with 1×1 blocks (both eigenspaces complementary here).

:::figure flag-subspaces
An invariant flag \(0\subset W_1\subset W_2\subset V\) (nested subspaces, each \(T\)-invariant): adapted basis vectors chosen one per layer give block-triangular form; 1-dimensional quotients \(W_k/W_{k-1}\) carry the diagonal eigenvalues. Triangularisation (§12.2) is a flag with 1-dim steps; eigenspaces are the special flags ending at a single eigenvalue.
:::

## 12.2 Triangularisation over \(\mathbb{C}\) and Schur form

**Theorem (triangularisation).** *Every operator on a finite-dimensional complex space has a basis in which its matrix is upper triangular.* Induction (sketched): pick an eigenvector \(\mathbf{v}_1\) (FTA gives one from the characteristic polynomial, Chapter 11 §11.2 step (i) without self-adjointness). \(T\) preserves \(\operatorname{span}\{\mathbf{v}_1\}\); the induced quotient operator \(\bar{T}\) on \(V/\operatorname{span}\{\mathbf{v}_1\}\) triangularises by induction (smaller dimension); lifting adapted basis vectors gives a triangularising basis of \(V\) with first vector \(\mathbf{v}_1\). Diagonal entries are eigenvalues with algebraic multiplicities (determinant of triangular \(\lambda I-A\), §9.16).

**Schur form.** *With an inner product, the triangularising basis can be chosen orthonormal:* inductively, take a unit eigenvector \(\mathbf{q}_1\), extend to an orthonormal basis, and apply induction to the **compression** \(P_{\mathbf{q}_1^\perp}T|_{\mathbf{q}_1^\perp}\) (project \(T\) of vectors in \(\mathbf{q}_1^\perp\) back to \(\mathbf{q}_1^\perp\) — an operator there, triangularised unitarily by the inductive hypothesis; assembling bases gives unitary \(U\) with \(U^*TU\) upper triangular, first column \((\lambda,0,\dots,0)^{\mathsf{T}}\) since \(T\mathbf{q}_1=\lambda\mathbf{q}_1\)). (*Proof status: sketched — the compression induction is standard; full details in references.*) Note the compression need not equal a restriction (\(T\) need not preserve \(\mathbf{q}_1^\perp\) for non-normal \(T\)); triangularity survives because only the first column is forced.

:::figure triangularisation
Triangularisation over \(\mathbb{C}\) for a \(3\times3\) operator: adapted basis \(\{\mathbf{v}_1,\mathbf{v}_2,\mathbf{v}_3\}\) with \(\operatorname{span}\{\mathbf{v}_1\}\) invariant (eigenvector), \(\operatorname{span}\{\mathbf{v}_1,\mathbf{v}_2\}\) invariant, giving upper-triangular matrix with eigenvalues \(\lambda_1,\lambda_2,\lambda_3\) on the diagonal. Over \(\mathbb{R}\), rotation \(R_{90}\) admits no such flag (no real eigenvector to start) — real Schur form uses \(2\times2\) rotation blocks instead (stated, §12.3).
:::

### Worked example: triangularising a non-diagonalisable matrix

Shear \(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\) is already upper triangular (eigenvalue \(1,1\) diagonal): triangularisation succeeds where diagonalisation fails (Chapter 9). Flags: \(\operatorname{span}\{e_1\}\) invariant (\(Ae_1=e_1\)), whole space invariant trivially.

## 12.3 Real obstructions and block forms

Over \(\mathbb{R}\), triangularisation iff enough real eigenvectors/flags exist; \(R_{90}\) has none. **Real Schur form (stated):** orthogonal \(Q\) with \(Q^{\mathsf{T}}AQ\) block upper triangular with \(1\times1\) (real eigenvalue) and \(2\times2\) (complex pair, rotation-scaling block \(\begin{pmatrix}a&b\\-b&a\end{pmatrix}\)-type) diagonal blocks. Rational canonical form (Chapter 13) works over any field via companion blocks — no roots needed.

Common mistakes: (i) invariant \(\ne\) eigenspace (flags are chains of invariant subspaces, mostly not eigenspaces); (ii) Schur over \(\mathbb{R}\) claimed triangular for rotations; (iii) block eigenvalues misread (off-diagonal block \(*\) does not affect characteristic polynomial — determinant of block triangular).

### Guided practice

- **12.G1:** Invariant flag for \(\begin{pmatrix}2&1\\0&3\end{pmatrix}\) (eigenvector basis direction for first subspace).
- **12.G2:** Why does \(R_{90}\) on \(\mathbb{R}^2\) have no 1-dim invariant subspace? (Invariant line = eigenline.)

## Chapter summary

Invariant subspaces give restriction/quotient block-triangular forms with characteristic factorisation (stated via determinants). Over \(\mathbb{C}\) every operator triangularises (induction sketched, FTA-fed) and Schur forms exist; over \(\mathbb{R}\) rotations force \(2\times2\) blocks (real Schur stated). Triangularisation is strictly weaker than diagonalisation (shear) — Chapter 13 refines it to Jordan blocks.

## Independent exercises

### A. Fluency

- **12.01:** \(W=\operatorname{span}\{e_1\}\) invariant under \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\)? (\(Ae_1\))
- **12.02:** Diagonal of triangular matrix = eigenvalues (which theorem's determinant)?
- **12.03:** Quotient dimension: \(\dim V=3\), \(\dim W=1\): \(\dim V/W\).
- **12.04:** Eigenspace \(\ker(T-\lambda I)\) invariant: one-line reason.
- **12.05:** \(R_{90}\) 1-dim invariant subspaces over \(\mathbb{R}\): none — state reason (no real eigenvector).
- **12.06:** Block triangular \(2\times2\) blocks eigenvalues union (statement).

### B. Understanding

- **12.07:** Why does triangularisation start with an eigenvector?
- **12.08:** What is the quotient operator \(\bar{T}\) and why well-defined (invariance)?
- **12.09:** Schur vs plain triangularisation: what extra does orthonormality add?

### C. Checks and counterexamples

- **12.10:** Claim: "Every real operator triangularises over \(\mathbb{R}\)." Refute.
- **12.11:** Claim: "Invariant subspace must be an eigenspace." Refute (flag in shear: \(\operatorname{span}\{e_1\}\) is eigenspace here — use 3D example or \(\operatorname{span}\{e_1,e_2\}\) for triangular \(3\times3\) with distinct eigenvalues? Give a \(2\)-dim invariant non-eigenspace in \(\mathbb{R}^3\) diag(1,2,3): \(\operatorname{span}\{e_1,e_2\}\) invariant, not an eigenspace.)

### D. Applications

- **12.12:** Flag for \(\begin{pmatrix}2&1\\0&3\end{pmatrix}\): \(\operatorname{span}\{e_1\}\) invariant? \(Ae_1=(2,0)\) ✓ eigenvector \(\lambda=2\).
- **12.13:** Restriction eigenvalues: diag(1,2,3) on \(\operatorname{span}\{e_1,e_2\}\): \(T|_W=\operatorname{diag}(1,2)\), quotient eigenvalue \(3\) (state block form).
- **12.14:** Companion preview: \(2\times2\) companion of \(\lambda^2-3\lambda+2\) is \(\begin{pmatrix}0&-2\\1&3\end{pmatrix}\) up to transpose convention — characteristic matches (compute briefly in solution).

### E. Transfer and review

- **12.15:** \(\ker T\) invariant under any polynomial in \(T\) (commuting argument).
- **12.16:** Triangularise \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\) over \(\mathbb{R}\) (eigenbasis gives diagonal — stronger).
- **12.17:** Real Schur blocks for \(R_{90}\): single \(2\times2\) block itself (state).
- **12.18:** Characteristic factorisation for adapted basis (block triangular determinant).
- **12.19:** Image \(\operatorname{im}T\) invariant? \(T(\operatorname{im}T)\subseteq\operatorname{im}T\) since \(T(T\mathbf{v})=T(\mathbf{v}')\) with \(\mathbf{v}'=T\mathbf{v}\)... one line: \(T^2\mathbf{v}\in\operatorname{im}T\).

### F. Optional challenge

- **12.20:** Show triangularisable over \(\mathbb{F}\) (char poly splits over \(\mathbb{F}\)) \(\iff\) flag of invariant subspaces with 1-dim quotients: induction both ways sketched (eigenvector exists iff splits...). State the splitting hypothesis precisely.



---

# 13. Jordan Form and Rational Canonical Form (Stated Where Deep)

**Starting point:** Triangularisation from Chapter 12; minimal polynomials from Chapter 10.

**Destination:** Read Jordan blocks and generalised eigenspaces, state the Jordan theorem with proof status, and state rational canonical form as the field-independent alternative.

## Readiness check

- **13.R1:** \((A-I)^2\) for shear \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\) (zero matrix?).
- **13.R2:** Eigenvalue/algebraic multiplicity of shear (characteristic \((\lambda-1)^2\)).
- **13.R3:** Companion matrix characteristic in 12.14 (recall \(\det\) computation).

## 13.1 Generalised eigenspaces and Jordan chains

For eigenvalue \(\lambda\), the **generalised eigenspace** \(G_\lambda=\ker(T-\lambda I)^n\) (stabilises: \(\ker(T-\lambda I)^k=\ker(T-\lambda I)^{k+1}\) for large \(k\) — *stated; ascent argument in references*). \(\dim G_\lambda\) = algebraic multiplicity (*stated*). A **Jordan chain** for \(\lambda\): \(\mathbf{v}_1,\dots,\mathbf{v}_m\) with \((T-\lambda I)\mathbf{v}_1=\mathbf0\), \((T-\lambda I)\mathbf{v}_{i}=\mathbf{v}_{i-1}\) — in chain order matrix is a **Jordan block** \(J_m(\lambda)=\lambda I+N\) with \(N\) having 1s on the superdiagonal.

### Worked example: the shear as one Jordan block

\(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\), \(N=A-I=\begin{pmatrix}0&1\\0&0\end{pmatrix}\). Chain: \(\mathbf{v}_1=e_1\) (\(N\mathbf{v}_1=\mathbf0\)), \(\mathbf{v}_2=e_2\) (\(N\mathbf{v}_2=e_1=\mathbf{v}_1\)). Basis \(\{e_1,e_2\}\) (already standard) gives \(A=J_2(1)\): \(Ae_1=e_1\), \(Ae_2=e_1+e_2\). \(G_1=\mathbb{R}^2\) (algebraic multiplicity 2 ✓), eigenspace \(\operatorname{span}\{e_1\}\) (geometric 1).

:::figure weyr-counting
Weyr counting (Exercise 13.16 principle): for eigenvalue \(\lambda\), \(\dim\ker(T-\lambda I)^k\) grows by the number of blocks of size \(\ge k\) at step \(k\). Staircase drawn for blocks of sizes \(3,1\): increments \(2,1,1\) (two blocks, then one continues) — block sizes recovered from kernel dimensions.
:::

## 13.2 Jordan theorem (stated)

**Theorem (Jordan normal form).** *Over \(\mathbb{C}\) (or any splitting field), every operator is similar to a direct sum of Jordan blocks \(J_{m}(\lambda)\), uniquely up to block order. Block sizes for \(\lambda\) are determined by dimensions \(\dim\ker(T-\lambda I)^k\) (Weyr characteristics — stated).* (*Proof status: stated without proof here. The proof (structure theorem for modules over the PID \(\mathbb{F}[\lambda]\), or inductive chain decomposition) is beyond a first course's scope; we verify the theorem's predictions on examples and use uniqueness as labelled.*) Consequences: diagonalisable iff all blocks size 1 (minimal polynomial squarefree, Chapter 10); \(A^m\) limits/exp via blocks (*stated*).

### Worked example: two blocks, same eigenvalue

\(A=\operatorname{diag}(2,2,3)\)-type vs \(B=J_2(2)\oplus[2]\) in 3D: both have eigenvalue 2 algebraic multiplicity 2, but eigenspace dimensions 2 vs 1 — not similar (similarity preserves \(\dim\ker(A-2I)\)). Jordan form distinguishes what characteristic polynomial cannot.

:::figure jordan-chains
Jordan chains drawn as ladders for blocks of sizes \(3,2,1,1\) at the same eigenvalue \(\lambda\): in each chain \(\mathbf{v}_1,\dots,\mathbf{v}_m\) (left to right), \(N\mathbf{v}_1=\mathbf0\) and \(N\mathbf{v}_i=\mathbf{v}_{i-1}\) for \(i>1\) — so \(N\)-arrows point right-to-left, from \(\mathbf{v}_i\) to \(\mathbf{v}_{i-1}\). Block sizes are the extra data beyond algebraic multiplicity (total dimension of \(G_\lambda\)).
:::

## 13.3 Rational canonical form

Over any field \(\mathbb{F}\) (no splitting needed), \(T\) is similar to a direct sum of **companion matrices** of invariant factors \(d_1\mid d_2\mid\cdots\mid d_k=m_T\) (minimal polynomial; *stated without proof — module structure theorem over \(\mathbb{F}[\lambda]\)*). Characteristic polynomial \(=\prod d_i\). Rational form refines similarity classification over \(\mathbb{Q}\) (where Jordan fails without roots) at the cost of polynomial (not eigenvalue) blocks. Companion matrix of monic \(p(\lambda)=\lambda^n+c_{n-1}\lambda^{n-1}+\cdots+c_0\): shift with last column \((-c_0,\dots,-c_{n-1})^{\mathsf{T}}\) (convention stated; transpose variants similar).

### Worked example: rational form of the shear over \(\mathbb{Q}\)

Shear \(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\): minimal \((\lambda-1)^2\), one block: rational form = companion of \((\lambda-1)^2=\lambda^2-2\lambda+1\): \(\begin{pmatrix}0&-1\\1&2\end{pmatrix}\). Check characteristic: \(\lambda(\lambda-2)+1=\lambda^2-2\lambda+1\) ✓. \(A\) is similar to its companion (itself a single Jordan block over \(\mathbb{C}\) — both theorems see one indecomposable piece).

Common mistakes: (i) Jordan blocks claimed over \(\mathbb{R}\) for rotation (needs \(\mathbb{C}\) or real blocks); (ii) block sizes read from algebraic multiplicity alone; (iii) rational form blocks confused with Jordan blocks (companions are generally full, not bidiagonal).

### Guided practice

- **13.G1:** Jordan form of \(\operatorname{diag}(1,1,2)\) (blocks).
- **13.G2:** Chain for \(J_2(1)\) shear: verify \(N e_2=e_1, N e_1=0\) with \(N=A-I\).

## Chapter summary

Generalised eigenspaces (stabilised kernels, dimensions = algebraic multiplicities, stated) decompose into Jordan chains/blocks over splitting fields (Jordan theorem stated without proof; uniqueness up to order). Diagonalisable = all blocks size 1. Over general fields, rational canonical form (companion blocks of invariant factors) classifies similarity without roots (stated). Block sizes are similarity data invisible to the characteristic polynomial alone.

## Independent exercises

### A. Fluency

- **13.01:** Jordan block \(J_2(3)\) written out (2×2 matrix).
- **13.02:** \((T-3I)\) nilpotency index for \(J_2(3)\): smallest \(k\) with \((J-3I)^k=0\).
- **13.03:** Eigenspace dimension of \(J_2(1)\oplus J_1(1)\) (3×3, eigenvalue 1).
- **13.04:** Companion of \(\lambda^2-3\lambda+2\) (one convention, state it).
- **13.05:** Minimal polynomial from Jordan blocks \(J_2(1)\oplus[2]\): \((\lambda-1)^2(\lambda-2)\)?
- **13.06:** Is \(\operatorname{diag}(1,1,2)\) diagonalisable? Jordan blocks?

### B. Understanding

- **13.07:** What extra data do block sizes carry beyond algebraic multiplicities?
- **13.08:** Why does Jordan need a splitting field? (Rotation obstruction.)
- **13.09:** State rational canonical form's blocks and divisibility chain.

### C. Checks and counterexamples

- **13.10:** Claim: "Same characteristic polynomial \(\Rightarrow\) similar." Refute (Jordan blocks \(J_2(1)\oplus[1]\) vs \(J_3(1)\) in 3D? Both char \((\lambda-1)^3\); eigenspaces dim 2 vs 1).
- **13.11:** Claim: "Jordan form is unique as an ordered list." Correction?

### D. Applications

- **13.12:** \(e^{At}\) via Jordan block \(J_2(\lambda)\): formula \(e^{\lambda t}(I+tN)\) with \(N^2=0\) (compute \((J_2)^k\) pattern in words).
- **13.13:** Powers of shear: \(\begin{pmatrix}1&1\\0&1\end{pmatrix}^n=\begin{pmatrix}1&n\\0&1\end{pmatrix}\) (induction/binomial via \(I+N\), \(N^2=0\)).
- **13.14:** Rational form over \(\mathbb{Q}\) for rotation \(R_{90}\): companion of \(\lambda^2+1\): \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) itself (verify).

### E. Transfer and review

- **13.15:** \(G_\lambda\) dimension for \(\operatorname{diag}(2,2,2)\) eigenvalue 2 (whole space, 3 blocks size1).
- **13.16:** Weyr data: \(\dim\ker(T-\lambda I)=\) #blocks for \(\lambda\); \(\dim\ker(T-\lambda I)^2\) counts blocks size \(\ge2\) + ... state the counting principle (no proof).
- **13.17:** Minimal polynomial exponent = largest block size per eigenvalue.
- **13.18:** Companion characteristic computation for §13.3 worked example (done there; recompute determinant).
- **13.19:** Let \(A=J_2(2)\oplus[2]\) and \(C=\operatorname{diag}(2,2,2)\). Are they similar? Decide via eigenspace dimensions.

### F. Optional challenge

- **13.20:** Real Jordan form for rotation: \(2\times2\) block \(\begin{pmatrix}a&b\\-b&a\end{pmatrix}\) with \(b\ne0\) stands in for complex pair \(a\pm ib\). State the real Jordan theorem (blocks \(J_m(a+ib)\) paired) and why \(\mathbb{R}\) needs it (no real eigenvalues). (Stated; see references.)



---

# 14. Tensor Products, Concretely

**Starting point:** Dual spaces and bilinear forms from Chapters 5–6.

**Destination:** Build tensor products from the universal property (stated), compute with elementary tensors in bases, identify \((V\otimes W)^*\), \(V^*\otimes W^*\), \(\operatorname{End}(V)\cong V\otimes V^*\), and symmetric/exterior squares at the level of bases and dimensions.

## Readiness check

- **14.R1:** Dimension of \(M_2(\mathbb{R})\) (2×2 matrices) as a vector space.
- **14.R2:** Bilinear: \(B(\mathbf{u},\mathbf{v})=u_1v_2\) on \(\mathbb{R}^2\) — matrix?
- **14.R3:** \(\dim M_2(\mathbb{R})=4\). What is \(\dim(M_2\otimes M_2)\) by basis counting (preview of §14.1)?

## 14.1 Construction by universal property

\(V\otimes W\) is a vector space with a bilinear map \(\otimes:V\times W\to V\otimes W\) such that every bilinear \(B:V\times W\to U\) factors uniquely as \(B=\tilde{B}\circ\otimes\) with \(\tilde{B}\) linear (*definition by universal property; existence by generators-and-relations construction — sketched in references*). Consequences: elementary tensors \(\mathbf{v}\otimes\mathbf{w}\) span \(V\otimes W\); relations \((\mathbf{v}+\mathbf{v}')\otimes\mathbf{w}=\mathbf{v}\otimes\mathbf{w}+\mathbf{v}'\otimes\mathbf{w}\), \((a\mathbf{v})\otimes\mathbf{w}=a(\mathbf{v}\otimes\mathbf{w})=\mathbf{v}\otimes(a\mathbf{w})\) hold by bilinearity of the canonical map.

### Worked example: basis of the tensor product

If \(\{\mathbf{e}_i\},\{\mathbf{f}_j\}\) are bases of \(V,W\) (dims \(m,n\)), then \(\{\mathbf{e}_i\otimes\mathbf{f}_j\}\) is a basis of \(V\otimes W\) (*stated; spanning by relations above, independence via bilinear coordinate functionals \(B_{ij}(\mathbf{v},\mathbf{w})=v_iw_j\) — argument sketched*). Hence \(\dim V\otimes W=mn\). For \(V=W=\mathbb{R}^2\): basis \(e_1\otimes e_1,e_1\otimes e_2,e_2\otimes e_1,e_2\otimes e_2\), dimension 4.

:::figure symmetric-exterior
Symmetric vs exterior squares for \(m=2\): \(S^2\) basis \(e_1\odot e_1, e_1\odot e_2, e_2\odot e_2\) (3 elements, diagonal plus upper); \(\wedge^2\) basis \(e_1\wedge e_2\) alone (1 element, strictly upper). Dimensions \(m(m+1)/2=3\) vs \(m(m-1)/2=1\) (§14.2 counts drawn as grids).
:::

## 14.2 Identifications

- \((V\otimes W)^*\cong V^*\otimes W^*\): \((\varphi\otimes\psi)(\mathbf{v}\otimes\mathbf{w})=\varphi(\mathbf{v})\psi(\mathbf{w})\) extends uniquely (bilinearity in \((\varphi,\psi)\)) — dimensions \(mn=mn\) match; isomorphism *stated with the extension argument sketched*.
- \(\operatorname{End}(V)\cong V\otimes V^*\): \(\mathbf{v}\otimes\varphi\) acts as \(\mathbf{u}\mapsto\varphi(\mathbf{u})\mathbf{v}\) (rank-one operators); every operator is a sum of rank-ones (basis expansion — *direct*). Under trace pairing \(\langle S,T\rangle=\operatorname{tr}(ST)\), \(V\otimes V^*\) carries the canonical dual pairing.
- Symmetric square \(S^2V\): span of \(\mathbf{v}\otimes\mathbf{w}+\mathbf{w}\otimes\mathbf{v}\) (symmetric tensors), dim \(m(m+1)/2\) (*basis count stated*: \(e_i\odot e_j\), \(i\le j\)). Exterior square \(\wedge^2V\): span with \(\mathbf{v}\wedge\mathbf{v}=0\), basis \(e_i\wedge e_j\), \(i<j\), dim \(m(m-1)/2\).

### Worked example: a non-elementary tensor

\(T=e_1\otimes e_2+e_2\otimes e_1\) in \(\mathbb{R}^2\otimes\mathbb{R}^2\) is **not** a pure tensor \(\mathbf{v}\otimes\mathbf{w}\): if it were, its coefficient matrix \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\) (in basis \(e_i\otimes e_j\)) would have rank 1 (pure tensors \(\leftrightarrow\) rank-1 coefficient matrices: coefficients \(v_iw_j\) — *derived*), but this matrix is invertible (rank 2). Most tensors are not elementary — the space is genuinely larger than products of vectors.

:::figure tensor-basis
Elementary tensors \(e_i\otimes f_j\) as grid points (basis of \(\mathbb{R}^2\otimes\mathbb{R}^2\)): the four basis tensors at grid positions \((i,j)\). A general tensor is a weighted sum (coefficient matrix); pure tensors are rank-1 coefficient matrices (e.g. all entries from \(v_iw_j\)), while \(e_1\otimes e_2+e_2\otimes e_1\) (off-diagonal 1s) spans the anti-diagonal direction — not pure.
:::

## 14.3 Tensor products of maps

\(S\otimes T:V\otimes W\to V'\otimes W'\) defined on elementary tensors by \((S\otimes T)(\mathbf{v}\otimes\mathbf{w})=S\mathbf{v}\otimes T\mathbf{w}\), extended linearly (well-definedness *stated* — respects relations by bilinearity check sketched). Matrix = Kronecker product in product bases. Determinant/trace: \(\det(S\otimes T)=\det(S)^{\dim W}\det(T)^{\dim V}\) (*stated*; eigenvalues are products \(\lambda_i\mu_j\) — from (14.2) eigenbasis argument, sketched).

Common mistakes: (i) assuming every tensor is \(\mathbf{v}\otimes\mathbf{w}\); (ii) dimension addition instead of multiplication; (iii) \(V\otimes V^*\) confused with \(\operatorname{End}(V)\) without the rank-one map (the identification needs the evaluation pairing, Chapter 5).

### Guided practice

- **14.G1:** Basis/dimension of \(\mathbb{R}^2\otimes\mathbb{R}^3\).
- **14.G2:** Is \(e_1\otimes e_1+e_2\otimes e_2\) pure? Coefficient matrix rank argument.

## Chapter summary

Tensor products are defined by the universal property (stated; existence sketched): elementary tensors focus bilinearity, bases multiply \(\{\mathbf{e}_i\otimes\mathbf{f}_j\}\) (dimension \(mn\)). Key identifications \((V\otimes W)^*\cong V^*\otimes W^*\), \(\operatorname{End}(V)\cong V\otimes V^*\) (rank-ones). Pure tensors are rank-1 coefficient matrices; most tensors are sums. Symmetric/exterior squares have basis counts \(m(m+1)/2\), \(m(m-1)/2\) (stated).

## Independent exercises

### A. Fluency

- **14.01:** \(\dim(\mathbb{R}^2\otimes\mathbb{R}^2)\).
- **14.02:** \(\dim S^2(\mathbb{R}^3)\) (symmetric square, formula \(3\cdot4/2\)).
- **14.03:** \(\dim\wedge^2(\mathbb{R}^3)\) (\(3\cdot2/2\)).
- **14.04:** \((a\mathbf{v})\otimes\mathbf{w}\) equals which two expressions (relations)?
- **14.05:** Coefficient matrix of \(\mathbf{v}\otimes\mathbf{w}\) for \(\mathbf{v}=(1,2),\mathbf{w}=(3,4)\) (entries \(v_iw_j\)).
- **14.06:** Rank-ones span \(\operatorname{End}(\mathbb{R}^2)\): dimension check \(2\cdot2=4=\dim M_2\).

### B. Understanding

- **14.07:** State the universal property in one sentence.
- **14.08:** Why is \(e_1\otimes e_2+e_2\otimes e_1\) not pure (rank argument)?
- **14.09:** How does \(\mathbf{v}\otimes\varphi\) act as an operator \(V\to V\)?

### C. Checks and counterexamples

- **14.10:** Claim: "Every tensor is elementary." Refute.
- **14.11:** Claim: " \(\dim(V\oplus W)=\dim V\dim W\)." Correct (direct sum vs tensor)?

### D. Applications

- **14.12:** \(S\otimes T\) eigenvalues preview for \(S\) eigenvalue 2, \(T\) eigenvalue 3 (product 6 — on tensor eigenvectors).
- **14.13:** Bilinear forms as tensors: \(B\in(V\otimes V)^*\) via §14.2 identification? Dimension \(n^2\) for \(V=\mathbb{R}^n\) (all bilinear, not just symmetric: symmetric dim \(n(n+1)/2\)).
- **14.14:** Density matrices preview: \(M_2(\mathbb{C})\) dimension over \(\mathbb{C}\) (4) via \(V\otimes V^*\) with \(V=\mathbb{C}^2\).

### E. Transfer and review

- **14.15:** Expand \((e_1+e_2)\otimes f_1\) by relations.
- **14.16:** Pure or not: \(e_1\otimes e_1+2e_1\otimes e_2=e_1\otimes(e_1+2e_2)\) pure? (Factor \(e_1\): yes.)
- **14.17:** Trace on \(\operatorname{End}(V)\cong V\otimes V^*\): \(\operatorname{tr}(\mathbf{v}\otimes\varphi)=\varphi(\mathbf{v})\) (state; consistency with rank-one trace).
- **14.18:** \(\wedge^2\mathbb{R}^2\) dimension 1: basis \(e_1\wedge e_2\); \(e_1\wedge e_1=0\) in \(\wedge^2\).
- **14.19:** Dual identification pairing: \((\varphi\otimes\psi)(\mathbf{v}\otimes\mathbf{w})=\varphi(\mathbf{v})\psi(\mathbf{w})\) — verify bilinearity in \((\mathbf{v},\mathbf{w})\) for fixed \((\varphi,\psi)\).

### F. Optional challenge

- **14.20:** Kronecker determinant formula test: \(S=2I_2,\ T=3I_3\): \(S\otimes T=6I_6\), \(\det=6^6\); formula \(\det S^{\dim W}\det T^{\dim V}=(2^2)^3(3^3)^2=4^3\cdot27^2=64\cdot729=46656=6^6\) ✓ verify numerically.



---

# 15. Affine, Euclidean, and Projective Geometry

**Starting point:** Subspaces and affine planes from Chapter 1; linear maps from Chapter 3.

**Destination:** Distinguish affine subspaces from linear ones, coordinatise Euclidean geometry with inner products, construct projective space from lines through the origin, and translate points/lines at infinity correctly.

## Readiness check

- **15.R1:** Is \(\{(x,y):x+y=1\}\) a subspace of \(\mathbb{R}^2\)? (Origin test.)
- **15.R2:** Homogeneous coordinates \((2,2,2)\) in \(\mathbb{R}^3\): affine point in plane \(Z=1\)?
- **15.R3:** Distance in \(\mathbb{R}^2\) between \((0,0)\) and \((3,4)\) (Chapter 7 norm).

## 15.1 Affine spaces and subspaces

An **affine subspace** is a translate \(\mathbf{a}+W\) with \(W\) a linear subspace (direction). Equivalently: nonempty set closed under affine combinations \(\sum t_i\mathbf{x}_i\) with \(\sum t_i=1\). Dimension = \(\dim W\). Points differ by vectors in \(W\). Affine maps \(\mathbf{x}\mapsto A\mathbf{x}+\mathbf{b}\) (\(A\) linear) preserve affine subspaces (*direct check*); translations are affine, not linear (unless \(\mathbf{b}=\mathbf0\)).

### Worked example: affine line vs line through origin

\(L=\{(x,y):x+y=1\}=\mathbf{a}+W\), \(\mathbf{a}=(1,0)\), \(W=\{x+y=0\}=\operatorname{span}\{(1,-1)\}\). Affine combinations: \(t(1,0)+(1-t)(0,1)=(t,1-t)\), sum of coordinates \(t+(1-t)=1\) ✓ stays. Linear combinations escape (\(0\cdot\) gives origin \(\notin L\)). Direction \(W\) is parallel for all translates.

## 15.2 Euclidean geometry

Euclidean space = \(\mathbb{R}^n\) with standard inner product (Chapter 7): distance, angle via \(\cos\theta=\langle\mathbf{u},\mathbf{v}\rangle/(\|\mathbf{u}\|\|\mathbf{v}\|)\), orthogonality. Isometries (Chapter 16) are affine maps preserving distance. Inner product gives affine geometry a metric: the point–line distance formulas of Volume 10 Chapter 1 are Euclidean notions (norm of perpendicular component).

### Worked example: closest point (recap with language)

Distance from \((1,1)\) to line \(x+y=1\) in \(\mathbb{R}^2\): perpendicular component along normal \((1,1)/\sqrt2\): \(((1,1)-(1,0))\cdot(1,1)/2\)... compute directly: foot \((1/2,1/2)\), distance \(\|(1/2,1/2)\|=1/\sqrt2\approx0.71\). Affine line + Euclidean metric = classical geometry.

:::figure affine-projective
Affine plane \(\mathbb{R}^2\) (points \((x,y)\)) embedded in projective plane via \((x,y)\mapsto[x:y:1]\); the two drawn horizontals are the parallel affine lines \(y=1\) and \(y=2\). Their meeting point \([1:0:0]\) on the line at infinity \(Z=0\) cannot be drawn in the affine chart and is declared in the text inside the figure: horizontal direction points \([1:0:0]\) etc. collect directions on \(Z=0\) — projective closure makes parallels meet, at the cost of ideal points.
:::

:::figure homogeneous-chart
Homogeneous chart (§15.3): rays through the origin in \(\mathbb{R}^3\) meet the plane \(Z=1\) at affine points; rays in \(Z=0\) are directions (points at infinity). \([2:2:2]\) and \([1:1:1]\) are the same ray, hence the same projective point \((1,1)\) — scaling is invisible projectively.
:::

## 15.3 Projective space

**Projective space** \(\mathbb{P}^n(\mathbb{F})\) = set of 1-dimensional subspaces (lines through origin) of \(\mathbb{F}^{n+1}\), written in **homogeneous coordinates** \([x_0:\dots:x_n]\) (nonzero vector modulo nonzero scalar multiples). Affine chart \(x_n\ne0\): \([x_0:\dots:x_{n-1}:1]\leftrightarrow (x_0,\dots,x_{n-1})\in\mathbb{F}^n\). Points with \(x_n=0\) are **points at infinity** (directions). Projective transformations come from invertible \((n+1)\times(n+1)\) matrices (linear maps on representatives, well-defined on lines) — they strictly extend affine maps (which fix \(Z=0\) setwise in the \(Z=1\) chart picture... affine maps extended homogeneously preserve the hyperplane at infinity).

### Worked example: parallel lines meet

In \(\mathbb{P}^2\): lines \(y=1\) and \(y=2\) homogenise to \(Y=Z\) and \(Y=2Z\) in \([X:Y:Z]\). Intersection: \(Y=Z\) and \(Y=2Z\Rightarrow Z=0,Y=0\), \(X\) free nonzero: point \([1:0:0]\) — the horizontal direction at infinity. Parallelism becomes incidence: a theorem of the projective plane, invisible affinely.

Common mistakes: (i) affine = linear (origin); (ii) homogeneous coordinates treated as unique (\(\lambda[x:y:z]=[x:y:z]\)); (iii) points at infinity treated as "far away points" (they are directions — \([1:0:0]\) vs \([2:0:0]\) are the same projective point).

### Guided practice

- **15.G1:** Direction of affine line \(\{(t,1-t)\}\) (Chapter 15.1 example): spanning vector of \(W\).
- **15.G2:** Homogeneous coordinates of affine point \((2,3)\) and of direction \((1,0)\) (point at infinity).

## Chapter summary

Affine subspaces are translates of linear ones (affine combinations, \(\sum t_i=1\)); affine maps add a translation. Euclidean structure adds inner-product metric (distance/angle/projection). Projective space quotients \(\mathbb{F}^{n+1}\setminus\{\mathbf0\}\) by scaling: affine chart plus points at infinity (directions); parallels meeting there is the motivating theorem. Three geometries, three invariance groups — Chapter 16 classifies isometries.

## Independent exercises

### A. Fluency

- **15.01:** Direction \(W\) of line \(x+y=1\) (spanning vector).
- **15.02:** Affine point \((2,3)\) homogeneous coordinates.
- **15.03:** \([2:4:4]\) affine point in chart \(Z=1\)?
- **15.04:** Is translation \(\mathbf{x}\mapsto\mathbf{x}+\mathbf{b}\) (\(\mathbf{b}\ne\mathbf0\)) linear? Affine?
- **15.05:** Distance \((0,0)\) to line \(x=1\) in \(\mathbb{R}^2\).
- **15.06:** \([1:0:0]=[\lambda:0:0]\) for \(\lambda\ne0\)? (Same projective point — yes/no.)

### B. Understanding

- **15.07:** Why \(\sum t_i=1\) in affine combinations (origin-independence)?
- **15.08:** What is a point at infinity \([1:0:0]\) geometrically?
- **15.09:** Why do affine maps preserve incidence of parallels (in projective completion, they fix \(Z=0\))?

### C. Checks and counterexamples

- **15.10:** Claim: "Affine subspace is a subspace." Correction (example).
- **15.11:** Claim: "Homogeneous coordinates \([x:y:z]\) are unique." Refute.

### D. Applications

- **15.12:** Line through \((0,1),(1,0)\) as affine subspace: direction + point form.
- **15.13:** Intersection in \(\mathbb{P}^2\): lines \(Y=Z,\ Y=2Z\) meet at \([1:0:0]\) (verify homogeneous equations).
- **15.14:** Angle between lines directions \((1,0),(1,1)\) in Euclidean \(\mathbb{R}^2\): \(\cos\theta=1/\sqrt2\).

### E. Transfer and review

- **15.15:** Affine combination \(0.3(2,0)+0.7(0,2)\) lies on \(x+y=2\)? Compute point.
- **15.16:** Dehomogenise \([3:6:3]\) (chart \(Z=1\)).
- **15.17:** Vertical direction point at infinity in \(\mathbb{P}^2\): \([0:1:0]\).
- **15.18:** Distance formula isometry-invariance preview: translation preserves distances (norm of difference unchanged).
- **15.19:** Plane \(z=1\) in \(\mathbb{R}^3\) affine dimension/direction (\(z=0\) plane).

### F. Optional challenge

- **15.20:** Chart (dehomogenisation) map: \([X:Y:Z]\mapsto[X/Z:Y/Z:1]\), defined for \(Z\ne0\), is the identification of the affine chart \(Z\ne0\) with \(\mathbb{R}^2\) (projection from the origin in \(\mathbb{R}^3\) to the plane \(Z=1\)). Explain why a projective line not contained in \(Z=0\) meets the chart in an affine line, and what happens to its points with \(Z=0\).



---

# 16. Conics, Quadrics, Isometries, and Applications

**Starting point:** Quadratic forms and signature (Chapter 6); affine/projective geometry (Chapter 15).

**Destination:** Classify conics and quadrics by completing squares/signature, classify plane isometries by fixed points/determinant, and assemble SVD/PCA as applications of the spectral theorem.

## Readiness check

- **16.R1:** Complete the square: \(x^2+2x\) as \((x+1)^2-1\)?
- **16.R2:** Matrix \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) (rotation \(90^\circ\)): determinant? Fixed nonzero vectors?
- **16.R3:** Eigenvalues of \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\) (Chapter 9: 1, 3).

## 16.1 Conics by signature and completing squares

A **conic** is \(Q(x,y)+L(x,y)+c=0\) (\(Q\) quadratic homogeneous part). Over \(\mathbb{R}\), completing squares (congruence, Chapter 6) + translation classifies: definite \(Q\) (signature \((2,0)\) or \((0,2)\)): ellipse (or point/empty by constant); indefinite \((1,1)\): hyperbola (or two lines, degenerate); degenerate \(Q\) (rank 1): parabola or pair of lines/empty. Projective closure (Chapter 15) unifies: parabola meets line at infinity in one (double) point, ellipse in none (real), hyperbola in two.

### Worked example: \(x^2+4xy+5y^2=5\)

\(Q=(x+2y)^2+y^2\) (Exercise 6.15): definite. Translate \(u=x+2y\): \(u^2+y^2=5\): circle radius \(\sqrt5\) in \((u,y)\)-coordinates (ellipse in \((x,y)\) — congruence distorts Euclidean shape; signature classifies affine type, metric type needs eigenvalues §16.3).

## 16.2 Quadrics in \(\mathbb{R}^3\)

Similarly \(Q(x,y,z)+L+c=0\) with \(Q\) ternary. Classification needs the signature of \(Q\), its rank, and the sign/value of the constant after completing squares and normalising it to \(+1\), \(-1\), or \(0\) on the right-hand side: e.g. signature \((2,1)\) with right-hand side \(+1\) is a hyperboloid of one sheet, while the same \(Q\) with right-hand side \(-1\) is a hyperboloid of two sheets (multiplication by \(-1\) swaps \((p,q)\) and flips the constant sign, so the pair (signature, constant sign) is the invariant data). Rank \(2\) with indefinite signature gives hyperbolic/elliptic paraboloids or cylinders by the constant; rank \(<3\) gives cylinders/paraboloids ( \(Q\) independent of a direction after rotation — *stated classification via congruence + translation, proof by successive completing squares, sketched*). Volume 10 Chapter 2's quadric pictures are the metric (eigenvalue) refinements of these affine types.

### Worked example: \(x^2+y^2-z^2=1\)

Already diagonal: signature \((2,1)\): hyperboloid of one sheet (Volume 10 §2.3). \(x^2+y^2-z^2=-1\): multiply \(-1\): \(z^2-x^2-y^2=1\): two sheets (signature of \(Q\) still \((2,1)\) — constant side matters: classification needs \((Q\text{-signature}, \text{sign of constant after completion})\); stated).

:::figure conic-types
Conics by quadratic signature (three pictured): ellipse \(x^2/a^2+y^2/b^2=1\) (definite, bounded), hyperbola \(x^2/a^2-y^2/b^2=1\) (indefinite, two branches), parabola \(y=x^2\) (degenerate \(Q=y^2\) rank 1 after completion). The degenerate pair of lines \(x^2-y^2=0\) (indefinite, constant 0) is not pictured. Completing squares moves between these normal forms affinely; Euclidean congruence (rotations) preserves the drawn shapes' angles.
:::

:::figure isometry-types
Plane isometries (§16.3): translation (no fixed points), rotation (one centre), reflection (fixed line), glide reflection (no fixed points, mirror line dashed — \(T(x,y)=(x+1,-y)\) of the worked example). Determinant of the linear part (+1 rotations/translations, −1 reflections/glides) plus fixed-point sets separate the four types.
:::

## 16.3 Isometries of the plane (and space)

An **isometry** preserves distances: \(T(\mathbf{x})=Q\mathbf{x}+\mathbf{b}\) with \(Q\) orthogonal (\(Q^{\mathsf{T}}Q=I\), Chapters 7–8: unitary/orthogonal maps).

**Plane classification (stated with fixed-point proof ideas).** Orientation-preserving (\(\det Q=1\)): rotation (incl. identity) — a nontrivial rotation has exactly one fixed point (solve \((Q-I)\mathbf{x}=-\mathbf{b}\): \(Q-I\) is invertible when the rotation angle is nonzero, since eigenvalue 1 is absent), or translation (no fixed points: corresponds to \(Q=I,\mathbf{b}\ne\mathbf0\)). Orientation-reversing (\(\det Q=-1\)): reflection across a line (fixed line) or glide reflection (reflection + slide along mirror: no fixed points). (*Proof status: stated without proof here beyond the fixed-point equations displayed; classification of orthogonal \(2\times2\) matrices (rotation/reflection forms) makes it a computation — sketched: \(Q\) orthogonal \(2\times2\) is rotation or reflection by columns orthonormal (Volume 5).*) In \(\mathbb{R}^3\) (Chasles): rotation about an axis, translation, screw motion (rotation + translation along the axis), reflection, glide reflection, and rotatory reflection (rotation composed with reflection in a perpendicular plane; orientation-reversing, \(\det Q=-1\), with no fixed points unless it reduces to a reflection) — *stated*.

### Worked example: recognising a glide

\(T(x,y)=(x+1,-y)\): linear part \(\operatorname{diag}(1,-1)\) (reflection across \(x\)-axis) plus translation \((1,0)\) along the mirror: glide reflection. Fixed points: \(x+1=x\) impossible: none. Determinant \(-1\): orientation-reversing ✓ classification by recipe.

## 16.4 Applications: SVD and PCA (spectral consequences)

**Singular value decomposition (stated).** *Any real \(m\times n\) matrix \(A\) factors \(A=U\Sigma V^{\mathsf{T}}\) (\(U,V\) orthogonal, \(\Sigma\) diagonal nonnegative-sorted singular values).* Proof engine: spectral theorem (Chapter 11) applied to \(A^{\mathsf{T}}A\) and \(AA^{\mathsf{T}}\) (*stated without proof here; the eigenbasis assembly is standard, see references*). Singular values are \(\sqrt{\text{eigenvalues of }A^{\mathsf{T}}A}\). **PCA:** covariance \(C=\frac1N X^{\mathsf{T}}X\) symmetric PSD: eigenvectors = principal axes, eigenvalues = variances (Chapter 11 §11.3 inertia: PSD \(\iff\) all eigenvalues \(\ge0\) for symmetric). Least squares (Chapter 8) via SVD: \(\Sigma^+\) pseudoinverse (*named*).

### Worked example: SVD of a diagonal matrix

\(A=\operatorname{diag}(3,-1)\): singular values \(3,1\); \(A=U\Sigma V^{\mathsf{T}}\) with \(\Sigma=\operatorname{diag}(3,1)\), \(U=I\), \(V=\operatorname{diag}(1,-1)\) (flipping sign column): \(U\Sigma V^{\mathsf{T}}=\operatorname{diag}(3,1)\operatorname{diag}(1,-1)=\operatorname{diag}(3,-1)=A\) ✓ (signs absorbed into orthogonal factors — singular values are nonnegative by definition).

Common mistakes: (i) affine vs Euclidean classification conflated (circle \(u^2+y^2=5\) example: affine circle, Euclidean ellipse in xy — metric needs orthogonalising the completing-square change); (ii) isometry = orthogonal linear part forgotten translation freedom; (iii) singular values = eigenvalues of \(A\) (only for normal \(A\) do they coincide up to absolute value).

### Guided practice

- **16.G1:** Classify conic \(x^2-y^2=1\) by signature.
- **16.G2:** Is \(T(x,y)=(-x+2,y)\) an isometry? Type? (Reflection across vertical line \(x=1\) part... linear diag(-1,1), det -1: reflection.)

## Chapter summary

Conics/quadrics classify affinely by quadratic-form signature plus constant after completing squares (method sketched, classification stated with examples): definite/indefinite/degenerate trichotomy, refined metrically by eigenvalues. Plane isometries \(Q\mathbf{x}+\mathbf{b}\) (\(Q\) orthogonal) classify as translations, rotations, reflections, glides by determinant/fixed points (stated). SVD/PCA are spectral-theorem corollaries (stated): \(A^{\mathsf{T}}A\) eigenvectors give principal axes and singular values.

## Independent exercises

### A. Fluency

- **16.01:** Signature of \(Q\) in \(x^2+y^2=4\) (conic type).
- **16.02:** Type of \(x^2-y^2=1\).
- **16.03:** \(\det\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) and isometry type (rotation angle).
- **16.04:** Fixed points of \(T(x,y)=(x+1,y)\) (translation).
- **16.05:** Singular values of \(\operatorname{diag}(3,-1)\) (sorted).
- **16.06:** \(Q=x^2+y^2+z^2\) signature in \(\mathbb{R}^3\).

### B. Understanding

- **16.07:** Why does signature alone not finish conic classification (constant term)?
- **16.08:** How are isometries detected from \((Q,\mathbf{b})\) (det + fixed points)?
- **16.09:** Why are singular values nonnegative (definition via \(A^{\mathsf{T}}A\) eigenvalues)?

### C. Checks and counterexamples

- **16.10:** Claim: " \(x^2+2xy+y^2=1\) is an ellipse." Verdict by completing square \((x+y)^2=1\).
- **16.11:** Claim: "Every orientation-reversing isometry is a reflection." Refute (glide).

### D. Applications

- **16.12:** Ellipsoid \(4x^2+y^2+4z^2=16\) quadric type + axes (Volume 10 recall).
- **16.13:** \(T(x,y)=(y,x)\) isometry type (reflection across \(y=x\): fixed line \(y=x\), det \(-1\)).
- **16.14:** PCA: covariance \(\operatorname{diag}(3,1)\): principal axis \(e_1\), variance \(3\).

### E. Transfer and review

- **16.15:** Complete square \(x^2+2xy+2y^2=2\) classification ((x+y)²+y²=2 ellipse-type).
- **16.16:** Rotation isometry fixed point: \(R_{90}\mathbf{x}+\mathbf{b}\) with \(\mathbf{b}=(1,0)\): solve \((R-I)\mathbf{x}=-\mathbf{b}\) for centre (compute: \(-x-y=-1,\ x-y=0\Rightarrow x=y=1/2\): centre \((1/2,1/2)\)).
- **16.17:** Hyperboloid \(x^2+y^2-z^2=1\) vs \(=-1\): sheet count difference (stated §16.2).
- **16.18:** Parabola as degenerate conic: homogenise \(y=x^2\) and find its point(s) at infinity (\(Z=0\)) and the contact multiplicity — state them.
- **16.19:** Orthogonal \(2\times2\) classification: columns orthonormal \(\Rightarrow\) rotation or reflection form (state).

### F. Optional challenge

- **16.20:** Screw motion preview (\(\mathbb{R}^3\), stated): rotation about \(z\)-axis + translation along axis has no fixed points and is not a pure rotation/translation — identify from \((Q,\mathbf{b})\): \(Q\) rotation about \(z\), \(\mathbf{b}\parallel\) axis nonzero. Why is this not conjugate (affinely) to a rotation? (Fixed-point set empty invariant under conjugacy.)



---

# Quick Reference · Glossary and Symbols

## Spaces, bases, dimension

Vector space axioms (8); subspace test: nonempty + closed under \(a\mathbf{u}+b\mathbf{v}\) (proved). Span = finite combinations = smallest containing subspace. Basis = independent + spanning; coordinates unique. \(\dim\) well-defined finite-dim (Steinitz, sketched). \(k>n\Rightarrow\) dependent; size-\(n\) independent \(\Rightarrow\) basis. \(\mathbb{F}[x]\): infinite-dim, shift injective not surjective.

## Linear maps

\(T(a\mathbf{u}+b\mathbf{v})=aT\mathbf{u}+bT\mathbf{v}\); determined by basis values. \(\ker T,\operatorname{im}T\) subspaces. Rank–nullity: \(\dim\ker+\dim\operatorname{im}=\dim V\) (core sketched). Injective \(\iff\ker=\{\mathbf0\}\) (proved). Matrix \([T]_{\mathcal{B}}^{\mathcal{C}}\): columns = \(\mathcal{C}\)-coords of \(T(\mathbf{b}_j)\).

Change of basis \(P=P_{\mathcal{B}'\leftarrow\mathcal{B}}\): \([\mathbf{v}]_{\mathcal{B}'}=P[\mathbf{v}]_{\mathcal{B}}\). Similarity \([T]_{\mathcal{B}'}=P[T]_{\mathcal{B}}P^{-1}\) (derived). Preserves trace/det/rank/eigenvalues.

## Duals and forms

\(V^*=\) functionals; dual basis \(\mathbf{b}^j(\mathbf{b}_k)=\delta_{jk}\). Finite-dim \(\dim V^*=\dim V\), \(V^{**}\cong V\) canonically (proved/sketched). Dual map \(T^*(\psi)=\psi\circ T\); \([T^*]=[T]^{\mathsf{T}}\) in dual bases (proved by components). Annihilator \(S^\circ\), \(\dim S^\circ=\dim V-\dim\operatorname{span}S\).

Bilinear \(B(\mathbf{u},\mathbf{v})=\mathbf{u}^{\mathsf{T}}A\mathbf{v}\); \(Q(\mathbf{v})=B(\mathbf{v},\mathbf{v})=\mathbf{x}^{\mathsf{T}}A\mathbf{x}\) (\(A\) symmetric, cross terms \(2A_{ij}\)). Polarisation \(B=\tfrac14[Q(\mathbf{u}+\mathbf{v})-Q(\mathbf{u}-\mathbf{v})]\) (char \(\ne2\)). Basis change: congruence \(A\mapsto P^{\mathsf{T}}AP\). Sylvester signature \((p,q,r)\) invariant over \(\mathbb{R}\) (proof sketched).

## Inner products and adjoints

\(\langle\cdot,\cdot\rangle\): conjugate-symmetric, linear first (this book), positive definite. \(\|\mathbf{u}\|=\sqrt{\langle\mathbf{u},\mathbf{u}\rangle}\). Cauchy–Schwarz (proved), parallelogram law (direct). Gram–Schmidt (independence licence). \(V=W\oplus W^\perp\), \(\dim W+\dim W^\perp=\dim V\) (finite-dim). Projection \(P_W\mathbf{v}=\sum\langle\mathbf{v},\mathbf{q}_i\rangle\mathbf{q}_i\).

Adjoint: \(\langle T\mathbf{u},\mathbf{v}\rangle=\langle\mathbf{u},T^*\mathbf{v}\rangle\) (unique). Orthonormal bases: \([T^*]=\overline{[T]}^{\mathsf{T}}\). Self-adjoint \(T=T^*\); normal \(TT^*=T^*T\); unitary \(T^*T=I\). Least squares: residual \(\perp\operatorname{im}A\), \(A^*A\mathbf{x}=A^*\mathbf{b}\); \(A^*A\) singular \(\iff A\) non-injective (proved).

## Eigenvalues and polynomials

\(T\mathbf{v}=\lambda\mathbf{v}\), \(\mathbf{v}\ne\mathbf0\). Characteristic \(p_A(\lambda)=\det(\lambda I-A)\); algebraic multiplicity = root multiplicity over \(\mathbb{C}\) (FTA stated). Geometric multiplicity \(=\dim\ker(T-\lambda I)\). Diagonalisable \(\iff\) eigenbasis \(\iff\) \(\sum\) geom. mult. \(=n\). Distinct-eigenvalue eigenvectors independent (proved).

Cayley–Hamilton \(p_A(A)=0\) for all \(A\) (stated; naive proof fallacious). Minimal polynomial \(m_A\): least annihilator; divides all annihilators (proved by division); \(m_A\mid p_A\). Squarefree \(m_A\) (split) \(\iff\) diagonalisable; \(m_A(0)\ne0\iff\) invertible (sketched/stated).

## Spectral theorem and canonical forms

Self-adjoint: real eigenvalues (proved), orthogonal eigenspaces (proved). Spectral: orthonormal eigenbasis \(A=UDU^*\) / \(QDQ^{\mathsf{T}}\) (existence sketched: FTA + invariant-complement induction). Normal operators unitarily diagonalisable over \(\mathbb{C}\) (stated). Inertia = eigenvalue signs (symmetric).

Triangularisation over \(\mathbb{C}\) via invariant flags (induction sketched); Schur = orthonormal triangularisation (compression induction, sketched). Real Schur: \(2\times2\) blocks for complex pairs (stated).

Jordan form over splitting fields: blocks \(J_m(\lambda)\), unique up to order (stated without proof). Block sizes from \(\dim\ker(T-\lambda I)^k\) (Weyr, stated). Rational form over any field: companions of invariant factors \(d_1\mid\cdots\mid d_k=m_T\) (stated).

## Tensors

\(V\otimes W\) by universal property (stated): bilinear maps factor uniquely. Basis \(\mathbf{e}_i\otimes\mathbf{f}_j\), \(\dim=mn\). Pure tensors = rank-1 coefficient matrices. \((V\otimes W)^*\cong V^*\otimes W^*\); \(\operatorname{End}(V)\cong V\otimes V^*\) via \(\mathbf{v}\otimes\varphi:\mathbf{u}\mapsto\varphi(\mathbf{u})\mathbf{v}\). \(S\otimes T\) on elementary tensors; \(\det(S\otimes T)=\det(S)^{\dim W}\det(T)^{\dim V}\) (stated). \(\dim S^2V=m(m+1)/2\), \(\dim\wedge^2V=m(m-1)/2\) (stated).

## Geometry

Affine subspace \(\mathbf{a}+W\); affine combinations \(\sum t_i=1\). Euclidean: inner-product metric. Projective \(\mathbb{P}^n\): lines in \(\mathbb{F}^{n+1}\), homogeneous \([x_0:\dots:x_n]\), chart \(x_n=1\), infinity \(x_n=0\) = directions. Conics/quadrics: signature + completed constant (classification stated/sketched). Plane isometries \(Q\mathbf{x}+\mathbf{b}\) (\(Q\) orthogonal): translation/rotation/reflection/glide (stated). SVD \(A=U\Sigma V^{\mathsf{T}}\) (stated, via \(A^{\mathsf{T}}A\) spectral); PCA = covariance eigen-decomposition.

## Glossary

- **Invariant subspace:** \(T(W)\subseteq W\).
- **Generalised eigenspace:** \(\ker(T-\lambda I)^n\) (stabilised kernel).
- **Congruence vs similarity:** \(P^{\mathsf{T}}AP\) (forms) vs \(P^{-1}AP\) (maps).
- **Signature:** \((p,q,r)\) counts under congruence.
- **Annihilator:** functionals vanishing on a set.
- **Hyperbolic/non-hyperbolic:** (Vol. 10 linearisation language; here: split vs non-split spectra drive canonical-form availability.)

## Proof-status labels used

- **Proved or sketched:** subspace test, coordinate uniqueness, injective \(\iff\ker=\{\mathbf0\}\), transition/similarity derivations, dual-basis properties finite-dim, polarisation, Cauchy–Schwarz, Gram–Schmidt correctness, projection best-approximation, adjoint uniqueness, \(A^*A\) kernel equality, distinct-eigenvalue independence, minimal-polynomial divisibility, spectral lemmas (real eigenvalues, orthogonality), triangularisation/Schur inductions (sketched cores).
- **Used without full proof:** Steinitz full exchange proof, rank–nullity extension details, Sylvester uniqueness full argument, Cayley–Hamilton general proof, diagonalisability \(\iff\) squarefree minimal (stated), normal spectral theorem, Jordan theorem, rational canonical form, tensor existence/basis independence details, conic/isometry classifications, SVD existence.
- **Numerical/matrix verification:** Cayley–Hamilton on examples, spectral diagonalisations, least-squares residuals — evidence, never proof.


---

# Worked Solutions


---

## Chapter 1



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


---

## Chapter 2



**2.R1** Dependent: \(\boxed{2(1,0)-(2,0)=\mathbf0}\) nontrivial relation.

**2.R2** \(a+b=3,\ a-b=1\Rightarrow\boxed{a=2,b=1}\).

**2.R3** \(a+b=0,\ a-b=1\Rightarrow a=1/2,b=-1/2\): \(\boxed{(1/2,-1/2)_{\mathcal B}}\).

**2.G1** \(a+b=1,\ a-b=0\Rightarrow a=b=1/2\): \(\boxed{(1/2,1/2)}\).

**2.G2** No: dependent ((1,0)+(0,1)−(1,1)=0), so not a basis despite spanning.

**2.01** Dependent: \((2,2)=2(1,1)\).

**2.02** \(\boxed{(5,3)}\) (coefficients of \(e_1,e_2\)).

**2.03** \(\boxed2\).

**2.04** \(\boxed{(1,0)+(0,1)-(1,1)=\mathbf0}\).

**2.05** Yes: standard basis (independent, spans \(\mathbb{R}^3\) trivially).

**2.06** Determinant \(\boxed{-3\ne0}\) (matrix \(\begin{pmatrix}1&2\\2&1\end{pmatrix}\)).

**2.07** Difference of two coordinate expressions is a combination equal to \(\mathbf0\); independence forces every coefficient difference to be \(0\).

**2.08** E.g.: (i) \(k>n\) vectors in \(n\)-dim space are dependent; (ii) an independent set of size \(n\) is a basis (and a spanning set of size \(n\) is a basis).

**2.09** \(x^N\) for large \(N\) cannot be a combination of finitely many polynomials of bounded degree; any finite set has max degree \(D\), and \(x^{D+1}\) is outside its span.

**2.10** \((1,0),(2,0)\) in \(\mathbb{R}^2\): \(n=2\) vectors, dependent, span is a line. Counting needs independence or spanning — size alone is insufficient.

**2.11** \(\{(1,0)\}\) in \(\mathbb{R}^2\) is independent but spans only the \(x\)-axis.

**2.12** \(z=y-x\)? From \(x-y+z=0\): \(z=y-x\); \((x,y,y-x)=x(1,0,-1)+y(0,1,1)\). Basis \(\boxed{\{(1,0,-1),(0,1,1)\}}\), dimension \(\boxed2\).

**2.13** \(a+b=2,\ a-b=2\Rightarrow a=2,b=0\): \(\boxed{(2,0)_{\mathcal B}}\) (indeed \((2,2)=2(1,1)\)).

**2.14** Not closed: \(S(x)=x^2\notin\operatorname{span}\{1,x\}\), so no matrix on that 2-dim space represents \(S\); shift needs the whole \(\mathbb{F}[x]\). (On \(\operatorname{span}\{1,x,x^2\}\) truncated shift would drop \(x^2\) — a different operator.)

**2.15** \((1,0)+(0,1)+(1,1)=(0,0)\) in \(\mathbb{F}_2\) since \(1+1=0\) componentwise: coefficients \((1,1,1)\) nontrivial.

**2.16** Independence: \(a(1,0)+b(1,1)=\mathbf0\Rightarrow b=0\) (2nd coord), \(a=0\). Spanning: \((x,y)=(x-y)(1,0)+y(1,1)\). Basis.

**2.17** \(z=-x-y\): \((x,y,-x-y)=x(1,0,-1)+y(0,1,-1)\): dimension \(\boxed2\).

**2.18** \(\boxed{\mathbf{v}_1+\mathbf{v}_2-\mathbf{v}_3=\mathbf0}\).

**2.19** \(a+bx+cx^2=0\) polynomial \(\Rightarrow\) all coefficients \(0\) (definition of polynomial equality).

**2.20** \(\{(1,1),(0,1)\}\): independence: \(a(1,1)+b(0,1)=\mathbf0\Rightarrow a=0,b=0\). Span: \((x,y)=x(1,1)+(y-x)(0,1)\). Basis — one basis vector exchanged for the independent vector, Steinitz in miniature.


---

## Chapter 3



**3.R1** \(T(e_1)=(2,1)\), \(T(e_2)=(-1,0)\): \(\boxed{\begin{pmatrix}2&-1\\1&0\end{pmatrix}}\) (columns).

**3.R2** \(x=0\) and \(-y=0\): kernel \(\boxed{\{\mathbf0\}}\).

**3.R3** Rank \(=\boxed2\) (nullity 0).

**3.G1** \(\ker=\{\mathbf0\}\) (\(x+y=x-y=0\Rightarrow x=y=0\)); image \(\mathbb{R}^2\) (e.g. \((1,1)=T(1,0)\), \((1,-1)=T(0,1)\)); rank \(\boxed2\), nullity \(0\).

**3.G2** Columns \(D(1)=\mathbf0,D(x)=1,D(x^2)=2x\): first column \(\boxed{\mathbf0}\), matrix as in §3.1.

**3.01** Ker \(=\{(0,y)\}\) dim 1; image \(=\{(x,0)\}\) dim 1; \(1+1=2\).

**3.02** No: \(T(1+1)=4\ne T(1)+T(1)=2\).

**3.03** Rank \(=3-1=\boxed2\).

**3.04** \(\boxed{0,1,2x}\).

**3.05** \(\boxed{\begin{pmatrix}1&3\\2&4\end{pmatrix}}\).

**3.06** No: \(T(\mathbf0)=\mathbf{v}_0\ne\mathbf0\) (linear maps fix \(\mathbf0\)).

**3.07** \(\mathbf{v}=\sum a_i\mathbf{b}_i\Rightarrow T\mathbf{v}=\sum a_iT\mathbf{b}_i\) forced by linearity; prescribed basis values therefore determine \(T\) everywhere (existence: this formula defines a linear map — check by combinations).

**3.08** (\(\Rightarrow\)) \(T\mathbf{v}=\mathbf0=T\mathbf0\Rightarrow\mathbf{v}=\mathbf0\) by injectivity. (\(\Leftarrow\)) \(T\mathbf{u}=T\mathbf{v}\Rightarrow T(\mathbf{u}-\mathbf{v})=\mathbf0\in\ker\Rightarrow\mathbf{u}=\mathbf{v}\).

**3.09** Finite-dim: injective \(\Rightarrow\) nullity 0 \(\Rightarrow\) rank \(=n=\dim V\); if also \(\dim W=n\), image is \(n\)-dim subspace of \(W\), hence \(W\): surjective. Infinite-dim rank–nullity unavailable; shift is the counterexample.

**3.10** \(T((1,0)+(0,1))=T(1,1)=(1,1)\); \(T(1,0)+T(0,1)=(1,0)+(0,1)=(1,1)\) — that pair passes; use \(T((1,0)+(1,0))=T(2,0)=(4,0)\ne(1,0)+(1,0)=(2,0)\). Nonlinear.

**3.11** Need \(\dim V=\dim W\) (and finite): e.g. inclusion \(\mathbb{R}^1\hookrightarrow\mathbb{R}^2\), \(a\mapsto(a,0)\) is injective with trivial kernel but not surjective onto \(\mathbb{R}^2\).

**3.12** \(R(x,y)=(-y,x)\); matrix \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\); kernel \(\{\mathbf0\}\), rank \(\boxed2\) (isomorphism).

**3.13** Linear (evaluation respects sums/scalars pointwise). Nonzero (\(p=1\mapsto1\)): image \(\mathbb{R}\) rank 1, nullity \(3-1=\boxed2\) (e.g. \(1-x,\ x-x^2\)? Basis of kernel: \(x-1,\ x^2-1\) both vanish at 1 — independent, dim ≥2, equality by rank–nullity).

**3.14** \(\operatorname{tr}(aA+bB)=a\operatorname{tr}A+b\operatorname{tr}B\) (diagonal linearity). Kernel dim: \(4-1=3\) (rank–nullity; trace map onto \(\mathbb{R}\) via \(E_{11}\)); basis e.g. \(E_{12},E_{21},E_{11}-E_{22}\).

**3.15** Matrix \(\begin{pmatrix}1&0&1\\0&1&1\\0&0&1\end{pmatrix}\); kernel: \(z=0\), \(x+z=0\), \(y+z=0\Rightarrow x=y=z=0\): nullity 0, rank \(\boxed3\) (invertible triangular).

**3.16** \(T(1,2)=(2,1)\); \(S(2,1)=(3,0)\). Matrices: \([S]=\begin{pmatrix}1&1\\0&0\end{pmatrix}\), \([T]=\begin{pmatrix}0&1\\1&0\end{pmatrix}\); product \([S][T](1,2)^T=[S](2,1)^T=(3,0)^T\). Matches.

**3.17** Fibres \(x+y=c\) are lines direction \((1,-1)=\ker\) direction (kernel: \(x+y=0\)). Translates of kernel, as theory requires.

**3.18** Injective \(\Rightarrow\) nullity 0 \(\Rightarrow\) rank \(=n\); image \(n\)-dim subspace of \(n\)-dim \(W\) is \(W\) (subspace of equal finite dimension equals ambient — basis extension). Bijective.

**3.19** \(T=I\): columns \(T(\mathbf{b}_j)=\mathbf{b}_j\), coordinates in same basis are \(e_j\): identity matrix.

**3.20** Rank–nullity needs a finite basis to extend and count. In \(\mathbb{F}[x]\), \(\ker S=\{\mathbf0\}\) yet \(\operatorname{im}S=\{p:\text{constant term }0\}\ne\mathbb{F}[x]\): injective \(\not\Rightarrow\) surjective. The proof breaks at "extend kernel basis to a finite basis of \(V\)" — no finite basis exists.


---

## Chapter 4



**4.R1** \(\boxed{(2,1)_{\mathcal{B}'}}\).

**4.R2** \(\boxed{\begin{pmatrix}1&1\\1&-1\end{pmatrix}}\) (columns \(\mathbf{b}_1,\mathbf{b}_2\) in std coords).

**4.R3** \(P^2=\boxed{2I}\); hence \(P^{-1}=P/2\).

**4.G1** \(2(1,1)+1(1,-1)=\boxed{(3,1)}\).

**4.G2** \(P_{\mathcal{B}\leftarrow\mathcal{B}'}=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\); product \(P_{\mathcal{B}'\leftarrow\mathcal{B}}P_{\mathcal{B}\leftarrow\mathcal{B}'}=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}1&1\\1&-1\end{pmatrix}=\tfrac12\begin{pmatrix}2&0\\0&2\end{pmatrix}=I\). ✓

**4.01** Columns \((1,1),(1,-1)\): \(\boxed{\begin{pmatrix}1&1\\1&-1\end{pmatrix}}\).

**4.02** \(1(1,1)+3(1,-1)=\boxed{(4,-2)}\).

**4.03** Both trace \(\boxed2\), det \(\boxed1\).

**4.04** \(\boxed{\begin{pmatrix}1&1\\1&-1\end{pmatrix}}\).

**4.05** Convert \(\mathcal{A}\)-coords to \(\mathcal{B}\), then to \(\mathcal{C}\): composition of conversions.

**4.06** In this instance yes (§4.2 exhibits \(P\)), but trace+det alone do not prove similarity in general (see 4.10).

**4.07** \(P[\mathbf{v}]_{\mathcal{B}}\) must equal \([\mathbf{v}]_{\mathcal{B}'}\) for the tested \(\mathbf{v}\) (e.g. a basis vector, where both sides are known by construction); wrong direction \(P^{-1}\) fails the test unless \(P=P^{-1}\) accidentally.

**4.08** With \(P=P_{\mathcal{B}'\leftarrow\mathcal{B}}\): \([\mathbf{v}]_{\mathcal{B}}=P^{-1}[\mathbf{v}]_{\mathcal{B}'}\), so \([T\mathbf{v}]_{\mathcal{B}'}=P[T]_{\mathcal{B}}[\mathbf{v}]_{\mathcal{B}}=P[T]_{\mathcal{B}}P^{-1}[\mathbf{v}]_{\mathcal{B}'}\) for all \(\mathbf{v}\); hence \([T]_{\mathcal{B}'}=P[T]_{\mathcal{B}}P^{-1}\). (Naming the inverse transition \(Q=P^{-1}\) gives the \(Q^{-1}[T]_{\mathcal{B}}Q\) form — same statement.)

**4.09** Determinant, trace, rank (via \(\det/\operatorname{tr}\) of products and invertibility of \(P\)); eigenvalues in Chapter 9 (similarity preserves the characteristic polynomial).

**4.10** False in general: \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\) and \(I\) both have trace 2, det 1, but \(I\) is similar only to itself (similarity preserves the property \(A=I\), or rank of \(A-I\), etc.). Trace+det do not suffice. (For distinct-eigenvalue 2×2 real matrices they do determine the similarity class — the Jordan-block case is the exception.)

**4.11** True: converting \(\mathcal{B}\to\mathcal{B}'\) then back is identity on coordinates for every vector, so the matrices are inverse (uniqueness of matrix of a map, Chapter 3).

**4.12** \(P=P_{\mathcal{B}'\leftarrow\mathcal{B}}\): columns are \(\mathcal{B}'\)-coordinates of \(e_1,e_2\) in \(\mathcal{B}'=\{(1,0),(1,1)\}\): \(e_1=(1,0)_{\mathcal{B}'}\), \(e_2=(-1,1)_{\mathcal{B}'}\) (since \(e_2=-(1,0)+(1,1)\)). So \(P=\begin{pmatrix}1&-1\\0&1\end{pmatrix}\), \(P^{-1}=\begin{pmatrix}1&1\\0&1\end{pmatrix}\). Then \([T]_{\mathcal{B}'}=P[T]_{\text{std}}P^{-1}\): \([T]_{\text{std}}P^{-1}=\begin{pmatrix}2&0\\0&3\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix}=\begin{pmatrix}2&2\\0&3\end{pmatrix}\); \(P\) times that \(=\begin{pmatrix}1&-1\\0&1\end{pmatrix}\begin{pmatrix}2&2\\0&3\end{pmatrix}=\begin{pmatrix}2&-1\\0&3\end{pmatrix}\). Trace \(5\) ✓ (det \(6\) also preserved).

**4.13** \(a+b=1,\ a-b=2\Rightarrow a=3/2,b=-1/2\): \(\boxed{(3/2,-1/2)}\).

**4.14** Columns \(e_2,e_1\) in std: \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\), its own inverse (swap twice = identity).

**4.15** \(P(1,0)^T=\tfrac12(1,1)^T\): \(\mathcal{B}'\)-coords of \(e_1\) are \((1/2,1/2)\) ✓ (§4.1).

**4.16** \(P_{\mathcal{B}\leftarrow\mathcal{B}'}P_{\mathcal{B}'\leftarrow\mathcal{B}}=I\) (and reverse product).

**4.17** \([T]_{\mathcal{B}'}^{\mathcal{C}'}=P_{\mathcal{C}'\leftarrow\mathcal{C}}\,[T]_{\mathcal{B}}^{\mathcal{C}}\,P_{\mathcal{B}'\leftarrow\mathcal{B}}^{-1}\), where \(P_{X'\leftarrow X}\) sends \(X\)-coordinates to \(X'\)-coordinates (§4.2; test on vectors to fix direction).

**4.18** \(\det(P^{-1}AP)=\det(P^{-1})\det A\det P=\det A\) since \(\det(P^{-1})=1/\det P\).

**4.19** Any matrix similar to \(\begin{pmatrix}1&2\\0&1\end{pmatrix}\) (its similarity class: non-diagonal Jordan blocks with eigenvalue 1, 2×2) — not unique; \(P\) must be specified.

**4.20** Let \(Q\) have columns the eigenvectors \((1,1),(1,-1)\) in std coordinates: \(Q=\begin{pmatrix}1&1\\1&-1\end{pmatrix}=P_{\text{std}\leftarrow\mathcal{B}'}\), \(Q^{-1}=\tfrac12 Q\). Then \([A]_{\mathcal{B}'}=Q^{-1}AQ\): \(AQ=\begin{pmatrix}1&-1\\1&1\end{pmatrix}\); \(Q^{-1}AQ=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}1&-1\\1&1\end{pmatrix}=\tfrac12\begin{pmatrix}2&0\\0&-2\end{pmatrix}=\begin{pmatrix}1&0\\0&-1\end{pmatrix}=B\). ✓ (Same formula as §4.2 with \(P=Q^{-1}\).)


---

## Chapter 5



**5.R1** Yes: \(f(a\mathbf{u})=a f(\mathbf{u})\), additive — linear functional \(\boxed{(2,-1)}\) in std dual coords.

**5.R2** \(\boxed{(2,1)}\).

**5.R3** \(x+y=x-y=0\Rightarrow x=y=0\): \(\boxed{\{\mathbf0\}}\).

**5.G1** \(\mathbf{e}^1(x,y)=\boxed{x}\), \(\mathbf{e}^2(x,y)=\boxed{y}\).

**5.G2** \(\varphi(1,1)=a+b=0\): annihilator \(=\{(a,-a)\}\), functionals \(\boxed{a(x-y)}\) (1-dim).

**5.01** \(\boxed3\).

**5.02** \(\mathbf{b}^1(3,1)=(3+1)/2=\boxed2\); \(\mathbf{b}^2(3,1)=(3-1)/2=\boxed1\).

**5.03** \(\boxed3\).

**5.04** No: \(f(2,0)=0\), \(2f(1,0)=0\) passes here; use \((1,1)\): \(f(2,2)=4\ne2f(1,1)=2\). Not linear.

**5.05** \(\boxed{\begin{pmatrix}1&3\\2&4\end{pmatrix}}\).

**5.06** \(\dim\operatorname{span}=2\), so \(\dim S^\circ=3-2=\boxed1\) (functionals \(c\cdot z\)-coordinate).

**5.07** Pointwise sum/scalar multiple of linear maps is linear (check additivity/homogeneity pointwise); zero functional is \(\mathbf0\).

**5.08** An isomorphism \(V\to V^*\) requires choosing a basis (sending \(\mathbf{b}_i\mapsto\mathbf{b}^i\)) or an inner product (Riesz, Chapter 7); neither is canonical data of \(V\) alone. Different bases give different identifications.

**5.09** \(\varphi\) vanishing on \(S\) vanishes on combinations (linearity), and conversely span contains \(S\). So annihilators equal.

**5.10** Perpendicularity needs an inner product on \(V\) (Chapter 7); dual basis is defined by \(\mathbf{b}^j(\mathbf{b}_k)=\delta_{jk}\) alone, no metric. With the standard inner product, dual basis vectors do become the reciprocal/perpendicular ones — extra structure.

**5.11** False infinite-dim: for \(V=\mathbb{F}[x]\), \(V^*\) (algebraic dual) has strictly larger dimension (uncountable vs countable basis — stated cardinality argument; see references). Finite-dim equality is Chapter 5's theorem.

**5.12** \(\varphi(x,y)=ax+by\) vanishes on line \(x+2y=0\) iff \((a,b)\parallel(1,2)\): annihilator spanned by \(\boxed{x+2y}\) as functional.

**5.13** \(\psi(u,v)=au+bv\): \((T^*\psi)(x,y)=a(x+y)+b(x-y)=(a+b)x+(a-b)y\): \(T^*(a,b)=\boxed{(a+b,a-b)}\), matrix \(\begin{pmatrix}1&1\\1&-1\end{pmatrix}\) (= [T] here, symmetric coincidence).

**5.14** \(\operatorname{ev}_{\mathbf{b}_j}(\mathbf{b}^k)=\mathbf{b}^k(\mathbf{b}_j)=\delta_{jk}\) by definition of the dual basis, so \(\{\operatorname{ev}_{\mathbf{b}_j}\}\) satisfies the dual-basis property for \(\{\mathbf{b}^j\}\) in \(V^*\); hence it is a basis of \(V^{**}\) (the double dual), corresponding to \(\{\mathbf{b}_j\}\) under the canonical identification \(V\cong V^{**}\) of §5.2. (Note \(\operatorname{ev}_{\mathbf{v}}\in V^{**}\), not \(V^*\): evaluations at points of \(V\) are functionals on functionals.)

**5.15** \(\mathbf{b}^1(1,1)=(1+1)/2=1\); \(\mathbf{b}^1(1,-1)=(1-1)/2=0\). ✓

**5.16** \(\operatorname{ev}_{(3,1)}(\mathbf{b}^1)=\mathbf{b}^1(3,1)=\boxed2\).

**5.17** \(\psi\in\ker T^*\iff\psi\circ T=0\iff\psi|_{\operatorname{im}T}=0\): \((\operatorname{im}T)^\circ=\ker T^*\). Dimension: \(\dim\ker T^*=\dim W^*-\operatorname{rank}T^* = m-\operatorname{rank}T\), matching \(\dim(\operatorname{im}T)^\circ=m-\dim\operatorname{im}T\).

**5.18** \(\mathbf{e}^3\) (dual to \(x^2\) in monomial basis \(\{1,x,x^2\}\)): \(f(1)=0,f(x)=0,f(x^2)=1\).

**5.19** Restriction \(\rho:V^*\to(\operatorname{span}S)^*\), \(\rho(\varphi)=\varphi|_{\operatorname{span}S}\); \(\ker\rho=\{\varphi:\varphi|_{\operatorname{span}S}=0\}=S^\circ\). (Surjective in finite-dim by basis extension — row/column rank content.)

**5.20** Extend \(\{\mathbf{v}\}\) (independent singleton, \(\mathbf{v}\ne\mathbf0\)) to a basis (finite-dim extension theorem); dual functional to \(\mathbf{v}\) in that basis has value 1 at \(\mathbf{v}\): separates. Infinite-dim: algebraic dual is huge; canonical \(V\to V^{**}\) is injective but not surjective (missing functionals on \(V^*\) not given by evaluation) — statement of non-reflexivity, cardinality proof in references.


---

## Chapter 6



**6.R1** \(\boxed{I_2}\).

**6.R2** \((x+y)^2=x^2+2xy+y^2\) ✓.

**6.R3** Symmetric yes; \(Q=x^2+2xy+y^2=(x+y)^2\) from \(\mathbf{x}^{\mathsf{T}}A\mathbf{x}\).

**6.G1** \(A=\boxed{\begin{pmatrix}1&-2\\-2&3\end{pmatrix}}\) (cross term \(-4xy=2A_{12}xy\)).

**6.G2** \(\boxed{(2,1,0)}\), indefinite.

**6.01** \(A_{12}=B(e_1,e_2)=2\), \(A_{21}=B(e_2,e_1)=1\), diagonals 0: \(\boxed{\begin{pmatrix}0&2\\1&0\end{pmatrix}}\) (not symmetric).

**6.02** \(Q=x^2+y^2\).

**6.03** \((p,q,r)=\boxed{(0,2,0)}\), negative definite.

**6.04** \(B(e_1,e_2)=\tfrac14[Q(1,1)-Q(1,-1)]=\tfrac14[2-2]=\boxed0\).

**6.05** \(Q(2,1)=4+4+1=\boxed9\) (check \((2+1)^2=9\)).

**6.06** Skew: \(B(\mathbf{v},\mathbf{u})=-B(\mathbf{u},\mathbf{v})\); matrix \(\begin{pmatrix}0&1\\-1&0\end{pmatrix}\).

**6.07** Coordinates change \(\mathbf{x}=P\mathbf{x}'\); \(Q=\mathbf{x}^{\mathsf{T}}A\mathbf{x}=\mathbf{x}'^{\mathsf{T}}(P^{\mathsf{T}}AP)\mathbf{x}'\). No inverse appears because forms eat two vectors (Chapter 5 duality), unlike maps.

**6.08** Polarisation divides by 4 (and \(B\) recovery divides by 2 in \(Q(\mathbf{u}+\mathbf{v})-Q\mathbf{u}-Q\mathbf{v}=2B\)): in char 2, \(2=0\) and \(Q\) cannot recover \(B\) (e.g. alternating \(B\) has \(Q\equiv0\) but \(B\ne0\)).

**6.09** \((p,q,r)\): maximal dimensions of positive/negative subspaces and nullity — invariant under congruence (Sylvester, sketched proof §6.3).

**6.10** False: \(Q(1,-1)=0\) with \((1,-1)\ne\mathbf0\): positive semidefinite (degenerate), not definite. Signature \((1,0,1)\).

**6.11** False: congruence preserves signature/rank, not eigenvalues. \( \operatorname{diag}(2,1)\) is congruent to \(I\) (rescale) but eigenvalues \(\{2,1\}\ne\{1,1\}\). (Similarity preserves eigenvalues, Chapter 4/9.)

**6.12** Signature \(\boxed{(1,1,0)}\), indefinite (values both signs: \(Q(1,0)=3>0,\ Q(0,1)=-1<0\)).

**6.13** Hyperbola: indefinite form level set \(Q=1\) (two branches) — the algebraic reason conics classify by signature (Chapter 15/16).

**6.14** \(B(p,q)=p(1)q(1)\): matrix in \(\{1,x\}\): \(B(1,1)=1,B(1,x)=1,B(x,x)=1\): \(\boxed{\begin{pmatrix}1&1\\1&1\end{pmatrix}}\); \(Q(a+bx)=(a+b)^2\) ✓.

**6.15** \(Q=(x+2y)^2+y^2\): both squares positive: signature \(\boxed{(2,0,0)}\), positive definite.

**6.16** \(A=\boxed{\begin{pmatrix}1&1&0\\1&1&0\\0&0&1\end{pmatrix}}\).

**6.17** With \(u=x+y,\ v=y\) (invertible change), \(Q=u^2\): diagonal form \(\operatorname{diag}(1,0)\), so \((p,q,r)=\boxed{(1,0,1)}\).

**6.18** \(P^{\mathsf{T}}\operatorname{diag}(2,-3)P=\operatorname{diag}(2\cdot\tfrac12,\ -3\cdot\tfrac13)=\operatorname{diag}(1,-1)\) ✓ (\(P\) diagonal commutes).

**6.19** Over \(\mathbb{C}\) signs absorb into squares: \(\sqrt{-1}=i\) scaling turns \(-w^2\) into \(+w^2\) under congruence. Classification is rank only (stated §6.3).

**6.20** If \(A^{\mathsf{T}}=-A\), then \((P^{\mathsf{T}}AP)^{\mathsf{T}}=P^{\mathsf{T}}A^{\mathsf{T}}P=-P^{\mathsf{T}}AP\): still skew, diagonal entries \(B(\mathbf{e}_i,\mathbf{e}_i)=0\). Congruent diagonalisation to nonzero diagonal impossible; alternating forms have even rank and admit symplectic bases (stated; not developed in this volume).


---

## Chapter 7



**7.R1** \(3-2=\boxed1\).

**7.R2** \(\boxed5\).

**7.R3** Yes: norms \(1,1\), dot \(0\).

**7.G1** \(\langle(1,i),(i,1)\rangle=1\cdot(-i)+i\cdot1=\boxed0\).

**7.G2** \(\hat{\mathbf{w}}_1=(1,0)\); \(\mathbf{w}_2=(1,1)-1\cdot(1,0)=(0,1)\): orthonormal \(\boxed{\{(1,0),(0,1)\}}\) (already orthogonal after step 1).

**7.01** \(\sqrt{4+1+4}=\boxed3\).

**7.02** \(2+2=\boxed4\).

**7.03** \(\|(1,-1)\|=\boxed{\sqrt2}\).

**7.04** Dot \(=1-1=0\): orthogonal; norms \(\boxed{\sqrt2,\sqrt2}\).

**7.05** \(\langle\mathbf{u},\mathbf{v}\rangle=4\); \(\|\mathbf{u}\|\|\mathbf{v}\|=\sqrt2\cdot2\sqrt2=4\): equality (dependent vectors) ✓.

**7.06** \(\langle(3,4),e_1\rangle e_1=\boxed{(3,0)}\).

**7.07** If \(\sum a_i\mathbf{v}_i=\mathbf0\), take inner product with \(\mathbf{v}_j\): \(a_j\|\mathbf{v}_j\|^2=0\Rightarrow a_j=0\) (norms nonzero).

**7.08** \(\mathbf{w}_j=\mathbf0\) for dependent \(\mathbf{v}_j\) (it lies in the previous span), normalisation divides by \(0\).

**7.09** \(\mathbb{C}^n\) with linear-second convention conjugates every nonzero inner product; formulas (adjoints, projections) flip conjugates. Zero/orthogonality and norms are convention-free; coefficients are not.

**7.10** False: linear-first \(\langle\mathbf{u},\mathbf{v}\rangle=\sum u_i\overline{v_i}\); \(\sum u_iv_i\) (no conjugate) is a different (bilinear, not inner product) expression. §7.1 example: second sum \(=1\cdot i+i\cdot1=2i\ne0\) while inner product is \(0\).

**7.11** Finite-dimensionality (or completeness/closure in Hilbert space): in incomplete infinite-dim inner product spaces \(W\oplus W^\perp\) can be proper. Finite-dim proof via Gram–Schmidt (§7.3).

**7.12** \(\int_0^{2\pi}t\sin t\,dt=[-t\cos t+\sin t]_0^{2\pi}=-2\pi\): coefficient \(\boxed{-2\pi}\) (with \(\|e_1\|^2=\pi\) if normalised basis element \(e_1/\sqrt\pi\) is used, coefficient scales accordingly — state normalisation).

**7.13** \(\boxed{(1,2,0)}\) (drop \(z\)-component; residual \((0,0,3)\perp\) plane).

**7.14** \(\hat{\mathbf{w}}_1=(1,1,0)/\sqrt2\); \(\langle(0,1,1),\hat{\mathbf{w}}_1\rangle=1/\sqrt2\); \(\mathbf{w}_2=(0,1,1)-\tfrac12(1,1,0)=(-\tfrac12,\tfrac12,1)\), \(\|\mathbf{w}_2\|=\sqrt{1/4+1/4+1}=\sqrt{3/2}\); \(\hat{\mathbf{w}}_2=\mathbf{w}_2/\sqrt{3/2}\).

**7.15** LHS \(\|(1,1)\|^2+\|(1,-1)\|^2=2+2=4\); RHS \(2(1)+2(1)=4\) ✓.

**7.16** \(\dim W=1\), ambient 3: \(\dim W^\perp=\boxed2\) (plane \(x+y=0\)).

**7.17** LHS \(\langle i\cdot1,1\rangle=i\); RHS \(i\langle1,1\rangle=i\) ✓ (linear-first).

**7.18** Coeffs \(1,1\): squares sum \(2\le\|\mathbf{v}\|^2=3\) ✓ (Bessel; equality iff \(\mathbf{v}\) in their span).

**7.19** \(\boxed5\) (perpendicular component \((0,0,5)\)).

**7.20** Expand: \(\|\mathbf{u}+\mathbf{v}\|^2=\langle\mathbf{u}+\mathbf{v},\mathbf{u}+\mathbf{v}\rangle=\|\mathbf{u}\|^2+\|\mathbf{v}\|^2+\langle\mathbf{u},\mathbf{v}\rangle+\langle\mathbf{v},\mathbf{u}\rangle\) and conjugate symmetry gives \(2\operatorname{Re}\langle\mathbf{u},\mathbf{v}\rangle\). Over \(\mathbb{R}\) this is \(2\langle\mathbf{u},\mathbf{v}\rangle\), zero iff orthogonal: Pythagoras equivalence.


---

## Chapter 8



**8.R1** \(T^*(c,d)=\boxed{(c,0)}\) pattern (projection/inclusion adjoint pair, §8.2).

**8.R2** \(\boxed{(x,y,0)}\).

**8.R3** \(\boxed{\begin{pmatrix}1&3\\2&4\end{pmatrix}}\).

**8.G1** \(T^*(a,b)=\boxed{(a,b,0)}\).

**8.G2** \(A^*A=2\), \(A^*b=1+3=4\): \(x=\boxed2\) (mean of 1,3).

**8.01** \(\overline{[T]}^{\mathsf{T}}=\boxed{\begin{pmatrix}1&0\\-i&2\end{pmatrix}}\).

**8.02** Rotation: normal ✓, unitary ✓, self-adjoint ✗ (\(R^{\mathsf{T}}=-R\ne R\)).

**8.03** \([T]=\begin{pmatrix}2&0\\1&1\end{pmatrix}\); \([T^*]=\boxed{\begin{pmatrix}2&1\\0&1\end{pmatrix}}\).

**8.04** \(\boxed{\operatorname{diag}(1,1,0)}\).

**8.05** \(A^*A=3\), \(A^*b=6\), \(x=\boxed2\).

**8.06** \(\|A\mathbf{x}\|^2=\langle A\mathbf{x},A\mathbf{x}\rangle=\langle\mathbf{x},A^*A\mathbf{x}\rangle=0\).

**8.07** The transpose computation uses orthonormality \(\langle\mathbf{q}_i,\mathbf{q}_j\rangle=\delta_{ij}\) to extract entries; in a general basis the matrix of \(T^*\) is obtained by solving with the Gram matrix of the basis (details in references), and need not be the transpose. Concrete failure: in the non-orthonormal basis \(\mathcal{B}=\{(1,0),(1,1)\}\) of \(\mathbb{R}^2\) (standard inner product), \(T=\operatorname{diag}(2,3)\) is self-adjoint, so \([T^*]_{\mathcal{B}}=[T]_{\mathcal{B}}=\begin{pmatrix}2&-1\\0&3\end{pmatrix}\) (Exercise 4.12, recomputed from basis images), whereas \([T]_{\mathcal{B}}^{\mathsf{T}}=\begin{pmatrix}2&0\\-1&3\end{pmatrix}\ne[T]_{\mathcal{B}}\).

**8.08** For \(\mathbf{w}\in W\): \(\mathbf{v}-\mathbf{w}=(\mathbf{v}-P_W\mathbf{v})+(P_W\mathbf{v}-\mathbf{w})\), orthogonal summands, Pythagoras: \(\|\mathbf{v}-\mathbf{w}\|^2=\|\mathbf{v}-P_W\mathbf{v}\|^2+\|P_W\mathbf{v}-\mathbf{w}\|^2\ge\|\mathbf{v}-P_W\mathbf{v}\|^2\).

**8.09** (\(\Rightarrow\)) \(A\mathbf{x}=\mathbf0\Rightarrow A^*A\mathbf{x}=\mathbf0\). (\(\Leftarrow\)) 8.06's identity: \(A^*A\mathbf{x}=\mathbf0\Rightarrow A\mathbf{x}=\mathbf0\). So kernels equal; \(A^*A\) singular iff nontrivial kernel iff \(A\) non-injective.

**8.10** Shear \(S=\begin{pmatrix}1&1\\0&1\end{pmatrix}\): \(S^*S=\begin{pmatrix}1&1\\1&2\end{pmatrix}\ne\begin{pmatrix}2&1\\1&1\end{pmatrix}=SS^*\). Not normal.

**8.11** \(T^*=T^{-1}\) iff \(T\) unitary (\(T^*T=I\)). Invertible alone insufficient (shear \(S\) invertible, \(S^{-1}=\begin{pmatrix}1&-1\\0&1\end{pmatrix}\ne S^{\mathsf{T}}\)).

**8.12** \(A^*A=3\), \(A^*b=12\): \(x=\boxed4\).

**8.13** Coefficient \(\langle f,\sin\rangle/\langle\sin,\sin\rangle=-2\pi/\pi=\boxed{-2}\): best approx \(-2\sin t\) in that 1-dim span (Chapter 7 inner product \(-2\pi\)).

**8.14** \(\langle T(1,2,3),(4,5)\rangle=\langle(1,2),(4,5)\rangle=4+10=14\); \(\langle(1,2,3),(4,5,0)\rangle=4+10+0=14\) ✓.

**8.15** Yes: real symmetric \(\Rightarrow A^{\mathsf{T}}=A=A^*\).

**8.16** \(U^*=U\) (real symmetric), \(U^2=\tfrac12\begin{pmatrix}2&0\\0&2\end{pmatrix}=I\): unitary ✓ (also self-adjoint unitary: eigenvalues \(\pm1\), Chapter 11).

**8.17** Residual \((0.1,0.2,-0.7,0.4)\): dot with \(\mathbf1\): \(0.1+0.2-0.7+0.4=0\) ✓; with \(\mathbf{t}=(0,1,2,3)\): \(0.2-1.4+1.2=0\) ✓.

**8.18** \(T=\begin{pmatrix}0&1\\0&0\end{pmatrix}\): \(T^*T=\begin{pmatrix}0&0\\0&1\end{pmatrix}\), \(TT^*=\begin{pmatrix}1&0\\0&0\end{pmatrix}\): unequal — nilpotent shift not normal (also \(T^2=0\)).

**8.19** If \(\mathbf{w}_1\ne\mathbf{w}_2\) both minimise, midpoint \(\mathbf{m}\) has \(\|\mathbf{v}-\mathbf{m}\|^2=\|\mathbf{v}-\mathbf{w}_1\|^2-\tfrac14\|\mathbf{w}_1-\mathbf{w}_2\|^2<\) minimum (parallelogram law) — contradiction; hence unique (also from projection characterisation).

**8.20** \(T=T^*\), \(T\mathbf{v}=\lambda\mathbf{v}\), \(\mathbf{v}\ne0\): \(\lambda\|\mathbf{v}\|^2=\langle\lambda\mathbf{v},\mathbf{v}\rangle=\langle T\mathbf{v},\mathbf{v}\rangle=\langle\mathbf{v},T\mathbf{v}\rangle=\overline{\langle T\mathbf{v},\mathbf{v}\rangle}=\bar\lambda\|\mathbf{v}\|^2\) (linear-first convention: \(\langle\lambda\mathbf{v},\mathbf{v}\rangle=\lambda\|\mathbf{v}\|^2\)). Hence \(\lambda=\bar\lambda\in\mathbb{R}\). (Normal case in Chapter 11.)


---

## Chapter 9



**9.R1** \(\boxed{\lambda=2\ (e_1),\ 3\ (e_2)}\).

**9.R2** \(4-1=\boxed3\).

**9.R3** \(\boxed{\lambda=\pm i\in\mathbb{C}}\), none real.

**9.G1** \(A(1,1)=(3,3)=3(1,1)\) ✓.

**9.G2** Yes (already diagonal); every nonzero \(\mathbf{v}\) is an eigenvector with \(\lambda=1\); eigenspace \(=\mathbb{R}^2\), geometric multiplicity \(2\).

**9.01** \(\boxed{1,4}\).

**9.02** Span of \(\boxed{(1,1)}\).

**9.03** \(\lambda^2-1\) (roots \(\boxed{\pm1}\)).

**9.04** Eigenspace \(\operatorname{span}\{(1,0)\}\): geometric multiplicity \(\boxed1\) (algebraic 2: not diagonalisable).

**9.05** \(A(1,-1)=(1,-1)\): \(\boxed{\lambda=1}\).

**9.06** \(\lambda=2\) algebraic \(3\), geometric \(\boxed3\) (whole space).

**9.07** \(T\mathbf0=\lambda\mathbf0\) holds for every \(\lambda\); excluding \(\mathbf0\) makes eigenvalue a property of the direction/line, not vacuous.

**9.08** Diagonalisable iff eigenspaces for all eigenvalues direct-sum to \(V\) (sum of geometric multiplicities \(=n\), with eigenvalues taken in the field/matrix splitting field).

**9.09** Shortest nontrivial relation \(\sum a_i\mathbf{v}_i=\mathbf0\) across distinct \(\lambda_i\): apply \(T\), subtract \(\lambda_1\times\)relation; shorter relation among remaining vectors contradicts minimality unless all coefficients vanish (standard proof).

**9.10** \(I_2\): eigenvalue \(1\) (algebraic 2) but every vector is an eigenvector: diagonal (identity matrix) — diagonalisable. Repeated \(\ne\) defective.

**9.11** Over \(\mathbb{R}\): no (real) eigenvalues. Over \(\mathbb{C}\): \(\lambda=\pm i\), eigenvectors \((1,\mp i)\). Field must be stated.

**9.12** \(A^n(1,0)=\tfrac12(3^n)(1,1)+\tfrac12(1^n)(1,-1)\) (expand \((1,0)=\tfrac12[(1,1)+(1,-1)]\), apply \(A^n\) eigenwise): dominant growth \(\boxed{3^n}\), direction \((1,1)\). (Coefficient check: \(\tfrac12(3^n+1,\ 3^n-1)\); at \(n=1\): \((2,1)=A(1,0)\) ✓.)

**9.13** Characteristic \(\lambda^2+1\): \(\boxed{\pm i}\) (centre, Vol. 10 §15.1).

**9.14** \(\ker(A-2I)=\operatorname{span}\{e_1,e_2\}\): geometric multiplicity \(\boxed2\) (algebraic also 2).

**9.15** \(A(1,-1)=(2-1,1-2)=(1,-1)\) ✓.

**9.16** \(\lambda I-A\) upper triangular with diagonal \(\lambda-a_{ii}\): determinant \(=\prod(\lambda-a_{ii})\) (triangular determinant product of diagonal — Volume 5). Roots \(a_{ii}\).

**9.17** \(\operatorname{diag}(1,1,2)\): algebraic mult of 1 is 2, eigenspace \(\operatorname{span}\{e_1,e_2\}\) dim 2: diagonalisable with repeated eigenvalue (cf. 9.10).

**9.18** \(A\mathbf{v}=\lambda\mathbf{v}\), \(\lambda\ne0\): \(A^{-1}\mathbf{v}=\lambda^{-1}\mathbf{v}\) (apply \(A^{-1}\), divide by \(\lambda\)). Conversely similarly.

**9.19** \(\det(\lambda I-A^{\mathsf{T}})=\det(\lambda I-A)\) since \(\det M^{\mathsf{T}}=\det M\) (Volume 5). Same characteristic polynomial, hence same eigenvalues with algebraic multiplicities.

**9.20** Suppose \(\mathbf{v}_1+\mathbf{v}_2=\mathbf0\), \(T\mathbf{v}_i=\lambda_i\mathbf{v}_i\), \(\lambda_1\ne\lambda_2\). Apply \(T\): \(\lambda_1\mathbf{v}_1+\lambda_2\mathbf{v}_2=\mathbf0\). Subtract \(\lambda_1(\mathbf{v}_1+\mathbf{v}_2)\): \((\lambda_2-\lambda_1)\mathbf{v}_2=\mathbf0\Rightarrow\mathbf{v}_2=\mathbf0\), then \(\mathbf{v}_1=\mathbf0\). Induction extends to any finite distinct family: eigenspaces independent (direct sum).


---

## Chapter 10



**10.R1** \(\lambda^2-5\lambda+6\).

**10.R2** \(4-10+6=\boxed0\) (2 is a root ✓).

**10.R3** \(A^2=\boxed{I}\).

**10.G1** \(A^2=\begin{pmatrix}5&4\\4&5\end{pmatrix}\); \(A^2-4A+3I=\begin{pmatrix}5-8+3&4-4\\4-4&5-8+3\end{pmatrix}=0\) ✓.

**10.G2** \(I_2\): \(\boxed{\lambda-1}\); \(\operatorname{diag}(1,2)\): \(\boxed{(\lambda-1)(\lambda-2)}\).

**10.01** \((\lambda-1)^2=\boxed{\lambda^2-2\lambda+1}\).

**10.02** \(A^2-I=\boxed0\).

**10.03** \(\boxed{\lambda-1}\) (\(I-I=0\), degree 0 monic \(1\ne0\)).

**10.04** Trace \(4\), det \(\boxed3\) (coefficient pattern §10.1).

**10.05** No: \(A-3I=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}\ne0\).

**10.06** \((\lambda-1)(\lambda-2)=\boxed{\lambda^2-3\lambda+2}\) (distinct linear factors: diagonal — consistent).

**10.07** In \(\det(\lambda I-A)\), \(\lambda\) is a scalar indeterminate; substituting matrix \(A\) entrywise is meaningless. \(\det(A-A)=0\) proves nothing about the polynomial matrix identity. Correct proofs: adjugate/triangularisation (labelled §10.2).

**10.08** Divide annihilator \(q\) by \(m_A\): \(q=m_A s+r\), \(\deg r<\deg m_A\). Evaluate at \(A\): \(0=q(A)=r(A)\). Minimality forces \(r=0\) (nonzero \(r\) could be scaled monic). Hence \(m_A\mid q\).

**10.09** \(m_A(A)=0\Rightarrow A\cdot B=-m_A(0)I\) where \(B\) is the remaining polynomial in \(A\) (factor \(\lambda\) out of \(m_A(\lambda)-m_A(0)\)). If \(m_A(0)\ne0\), \(A^{-1}=-B/m_A(0)\) explicit polynomial in \(A\).

**10.10** \(\operatorname{diag}(1,1)=I_2\): char \((\lambda-1)^2\), minimal \((\lambda-1)\). Also target: §10.2 shear has minimal = char, showing both cases occur.

**10.11** False: shear satisfies \(p_A(A)=(A-I)^2=0\) without diagonalisability (Chapter 9). Cayley–Hamilton is universal.

**10.12** \(A^2=I\Rightarrow A^{100}=I\Rightarrow A^{101}=\boxed{A}\).

**10.13** \((4I-A)/3=\tfrac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\); \((1,1)\) entry \(2/3\) ✓ matches \(\det^{-1}\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\), \(\det=3\).

**10.14** \(p_A(A)=A^2-A-I=0\Rightarrow A^{n+2}=A^{n+1}+A^n\); first row/column entries give Fibonacci recurrence (initial \(A^0=I,A^1=A\) encode \(F_0,F_1\) conventions — state them when using).

**10.15** Computed in 10.G1: \(\boxed0\) matrix. (Repeated as independent exercise with \(A^2\) shown.)

**10.16** Over \(\mathbb{R}\): annihilators of \(R_{90}\): \(R^2+I=0\); no degree-1 real polynomial vanishes (\(R\ne aI\)): minimal \(\boxed{\lambda^2+1}\). Over \(\mathbb{C}\) it splits \((\lambda-i)(\lambda+i)\), distinct factors: diagonalisable over \(\mathbb{C}\) (Chapter 9).

**10.17** \(p_A\) annihilates \(A\) (Cayley–Hamilton); by 10.08/§10.3 divisibility, \(m_A\mid p_A\).

**10.18** \(m_A\mid p_A\) and \(\deg p_A=n\) gives \(\deg m_A\le n\). Equality e.g. companion matrix of \(p\) (its minimal polynomial is \(p\) itself — stated; shift/companion in references).

**10.19** \(A\mathbf{v}=\mathbf0,\ \mathbf{v}\ne0\): \(0=m_A(A)\mathbf{v}=m_A(0)\mathbf{v}+\sum_{k\ge1}c_kA^k\mathbf{v}=m_A(0)\mathbf{v}\) (all \(A^k\mathbf{v}=\mathbf0\) for \(k\ge1\)). Hence \(m_A(0)=0\). Contrapositive gives 10.09's converse direction.

**10.20** \((1,1)\): \((A^2)_{11}-(a+d)a_{11}+(ad-bc)= (a^2+bc)-(a+d)a+ad-bc=0\) ✓. Similarly \((2,2)\): \((bc+d^2)-(a+d)d+ad-bc=0\); \((1,2)\): \((ab+bd)-(a+d)b=0\) (off-diag of \(A^2\): \(ab+bd=b(a+d)\)); \((2,1)\): \(c(a+d)-(a+d)c=0\). All entries zero: \(2\times2\) Cayley–Hamilton proved directly (general \(n\) needs the labelled machinery).


---

## Chapter 11



**11.R1** \(1-1=\boxed0\): orthogonal ✓.

**11.R2** \(A^*=\overline{A}^{\mathsf{T}}=\begin{pmatrix}2&i\\-i&3\end{pmatrix}=A\): \(\boxed{\text{Hermitian yes}}\) (\(A_{12}=i,\ \overline{A_{21}}=\overline{-i}=i=A_{12}\) ✓).

**11.R3** Yes: \(Q\) columns \((1,1)/\sqrt2,(1,-1)/\sqrt2\) (normalised eigenvectors).

**11.G1** \(Q=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}\), \(Q^{\mathsf{T}}AQ=\boxed{\operatorname{diag}(3,1)}\) (order by column choice).

**11.G2** Characteristic \((\lambda-2)(\lambda-3)-1=\lambda^2-5\lambda+5\); roots \((5\pm\sqrt5)/2\approx3.62,1.38\): both positive real ✓ (Hermitian \(\Rightarrow\) real, Lemma 1).

**11.01** \(\lambda^2-4\lambda+3\): \(\boxed{1,3}\).

**11.02** \(1\cdot1+1\cdot(-1)=\boxed0\).

**11.03** Yes Hermitian (§11.R2 check).

**11.04** \(\boxed{\operatorname{diag}(3,1)}\) with \(Q\) ordering \((\mathbf{q}_1,\mathbf{q}_2)\) as §11.2.

**11.05** \((2,0)\): both eigenvalues positive: positive definite (cf. §11.3 inertia).

**11.06** \(\boxed{9,1}\) (eigenvalues of \(A^2\) are squares — via \(Q\)-diagonalisation or eigenbasis: \(A^2\mathbf{q}_i=\lambda_i^2\mathbf{q}_i\)).

**11.07** \(\lambda\|\mathbf{v}\|^2=\langle T\mathbf{v},\mathbf{v}\rangle=\langle\mathbf{v},T\mathbf{v}\rangle=\bar\lambda\|\mathbf{v}\|^2\); divide by \(\|\mathbf{v}\|^2>0\): \(\lambda=\bar\lambda\).

**11.08** \(\lambda\langle\mathbf{u},\mathbf{v}\rangle=\langle T\mathbf{u},\mathbf{v}\rangle=\langle\mathbf{u},T\mathbf{v}\rangle=\mu\langle\mathbf{u},\mathbf{v}\rangle\) (Lemma 1: \(\mu\) real, conjugate drops); \(\lambda\ne\mu\) forces \(\langle\mathbf{u},\mathbf{v}\rangle=0\).

**11.09** Existence of one complex eigenvalue uses FTA for the characteristic polynomial (complex coefficients); induction terminates by finite dimension (restriction to \(W^\perp\) strictly smaller). Real case descends from complexification.

**11.10** False: orthogonal diagonalisation \(A=QDQ^{\mathsf{T}}\) implies \(A^{\mathsf{T}}=Q D^{\mathsf{T}}Q^{\mathsf{T}}=QDQ^{\mathsf{T}}=A\) symmetric. \(\begin{pmatrix}1&1\\0&2\end{pmatrix}\) is diagonalisable (distinct eigenvalues 1,2) but not symmetric, hence not orthogonally diagonalisable.

**11.11** False: Lemma 1 (proved) forces real spectrum for Hermitian/self-adjoint operators.

**11.12** Largest eigenvalue \(3\) along \((1,1)/\sqrt2\): principal component direction \((1,1)\), variance \(3\) (spectral decomposition of covariance — PCA preview; full SVD Chapter 16).

**11.13** Matrix char: \((3-\lambda)^2-1=\lambda^2-6\lambda+8\): roots \(\boxed{4,2}\): signature \((2,0)\), positive definite ✓.

**11.14** \((p,q,r)=(2,1,0)\) (two positive eigenvalues).

**11.15** \(Q^{\mathsf{T}}Q=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}1&1\\1&-1\end{pmatrix}=\tfrac12\begin{pmatrix}2&0\\0&2\end{pmatrix}=I\) ✓.

**11.16** \(Q\operatorname{diag}(9,1)Q^{\mathsf{T}}\) (1,1) entry: \(\tfrac12(9+1)=5\) ✓ matches \(A^2\) from §10.G1.

**11.17** Every vector eigenvector (\(\lambda=2\)): any orthonormal basis (e.g. standard) is an eigenbasis; Gram–Schmidt inside eigenspace \(=\mathbb{R}^3\).

**11.18** \(R^*R=RR^*=I\): \(R_{90}\) is unitary, hence normal, with eigenvalues \(\pm i\) (nonreal: not Hermitian). Unitary diagonalisation over \(\mathbb{C}\) follows from the normal spectral theorem (stated §11.3).

**11.19** \(A=\operatorname{diag}(2,-3,0)\): eigenvalue signs \(+,-,0\), so \((p,q,r)=\boxed{(1,1,1)}\); already diagonal, congruence and spectrum agree (Sylvester).

**11.20** Computation as in §11.2: \(\langle T\mathbf{w},\mathbf{v}\rangle=\langle\mathbf{w},T^*\mathbf{v}\rangle=\langle\mathbf{w},T\mathbf{v}\rangle=\langle\mathbf{w},\lambda\mathbf{v}\rangle=\bar\lambda\langle\mathbf{w},\mathbf{v}\rangle=0\) (linear-first: second slot conjugate-linear; \(\lambda\) real here by Lemma 1). So \(T\mathbf{w}\in W^\perp\): invariant. Restriction self-adjoint: \(\langle T\mathbf{w}_1,\mathbf{w}_2\rangle=\langle\mathbf{w}_1,T\mathbf{w}_2\rangle\) inherited. Induction engine complete (bookkeeping labelled sketched in text).


---

## Chapter 12



**12.R1** Yes: \(A\mathbf{v}=\lambda\mathbf{v}\in\operatorname{span}\{\mathbf{v}\}\).

**12.R2** Diagonal entries \(\boxed{a_{11},a_{22}}\) (triangular determinant).

**12.R3** \(\lambda^2+1\): \(\boxed{\text{no real roots}}\).

**12.G1** \(\operatorname{span}\{e_1\}\): \(Ae_1=2e_1\) invariant; quotient eigenvalue \(3\): already triangular.

**12.G2** 1-dim invariant subspace is spanned by an eigenvector; \(R_{90}\) has no real eigenvector (characteristic \(\lambda^2+1\)). ∎

**12.01** \(Ae_1=(1,0)=e_1\in W\): \(\boxed{\text{invariant}}\).

**12.02** Determinant of triangular \(\lambda I-A\) = product of diagonal \((\lambda-a_{ii})\): roots \(a_{ii}\) with algebraic multiplicities.

**12.03** \(\boxed2\) (quotient dimension = codimension).

**12.04** \(T\mathbf{v}=\lambda\mathbf{v}\in\ker(T-\lambda I)\) for \(\mathbf{v}\) in it.

**12.05** None over \(\mathbb{R}\) (12.G2 reason).

**12.06** Characteristic polynomial factors as product of blocks': eigenvalues = multiset union (block-triangular determinant).

**12.07** The first flag step must be a \(T\)-invariant line; lines invariant \(\iff\) spanned by eigenvectors. FTA (over \(\mathbb{C}\)) supplies one; induction lifts through quotients.

**12.08** \(\bar{T}(\mathbf{v}+W)=T\mathbf{v}+W\): well-defined iff \(\mathbf{v}-\mathbf{v}'\in W\Rightarrow T\mathbf{v}-T\mathbf{v}'\in W\), i.e. \(T(W)\subseteq W\).

**12.09** Schur basis is orthonormal (unitary equivalence \(U^*AU\) triangular); plain triangularisation allows any adapted basis (similarity \(P^{-1}AP\)). Orthonormality is extra structure from the inner product (construction sketched §12.2).

**12.10** \(R_{90}\) on \(\mathbb{R}^2\): no real eigenvector, no invariant flag with 1-dim steps, not triangularisable over \(\mathbb{R}\) (real Schur needs the \(2\times2\) block).

**12.11** False: \(T=\operatorname{diag}(1,2,3)\) on \(\mathbb{R}^3\), \(W=\operatorname{span}\{e_1,e_2\}\) invariant (\(Te_i=\lambda_ie_i\)) but not an eigenspace (eigenvalues 1 and 2 both present). Flags generalise eigenspaces.

**12.12** \(Ae_1=(2,0)\in\operatorname{span}\{e_1\}\) ✓; matrix already upper triangular with eigenvalues \(2,3\).

**12.13** \(T|_W=\operatorname{diag}(1,2)\); quotient \(V/W\) 1-dim with eigenvalue \(3\): block form \(\begin{pmatrix}T|_W&*\\0&3\end{pmatrix}\) in adapted basis (here \(*=0\) since diagonal, but in general \(*\) may be nonzero without affecting spectrum).

**12.14** \(C=\begin{pmatrix}0&-2\\1&3\end{pmatrix}\): \(\det(\lambda I-C)=\lambda(\lambda-3)+2=\lambda^2-3\lambda+2\) ✓. Companion transpose conventions vary; characteristic is the invariant.

**12.15** \(T(\ker p(T))\): if \(p(T)\mathbf{v}=\mathbf0\), then \(p(T)(T\mathbf{v})=T(p(T)\mathbf{v})=\mathbf0\) (polynomials in \(T\) commute) — invariant. Special case \(\ker T\).

**12.16** Eigenbasis \(\{(1,1),(1,-1)\}\) diagonalises (Chapter 9): triangular with off-diagonal \(0\) — stronger than triangularisation, possible since real eigenvalues both present.

**12.17** \(R_{90}\) itself is the \(2\times2\) real Schur block (rotation by \(90^\circ\): \(a=0,b=-1\) form \(\begin{pmatrix}a&b\\-b&a\end{pmatrix}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) ✓).

**12.18** In adapted basis \(A=\begin{pmatrix}B&*\\0&C\end{pmatrix}\): \(\lambda I-A\) block triangular, determinant \(=\det(\lambda I-B)\det(\lambda I-C)\) (block-triangular determinant, Volume 5).

**12.19** For \(\mathbf{w}=T\mathbf{v}\in\operatorname{im}T\): \(T\mathbf{w}=T^2\mathbf{v}=T(T\mathbf{v})\in\operatorname{im}T\) (it is \(T\) of something). Invariant ✓ (similarly \(\ker T\) by 12.15).

**12.20** (\(\Rightarrow\)) Triangular matrix \(\Rightarrow\) flag \(\operatorname{span}\{\text{first }k\text{ basis vectors}\}\) invariant, 1-dim quotients with eigenvalues diagonal entries: characteristic splits over \(\mathbb{F}\). (\(\Leftarrow\)) Flag with 1-dim quotients: adapted basis triangular; quotient eigenvalues in \(\mathbb{F}\) multiply to characteristic (12.18 induction), so characteristic splits. Hypothesis: triangularisable over \(\mathbb{F}\) \(\iff\) \(p_A\) splits over \(\mathbb{F}\) (finite-dim). ∎ (sketched via determinants)


---

## Chapter 13



**13.R1** \((A-I)^2=\begin{pmatrix}0&1\\0&0\end{pmatrix}^2=\boxed0\).

**13.R2** Char \((\lambda-1)^2\): algebraic multiplicity \(\boxed2\).

**13.R3** \(\boxed{\lambda^2-3\lambda+2}\) (12.14 determinant).

**13.G1** Blocks \(\boxed{[1],[1],[2]}\) (diagonal: three size-1 blocks).

**13.G2** \(N e_2=e_1,\ N e_1=\mathbf0\) by \(N=\begin{pmatrix}0&1\\0&0\end{pmatrix}\) ✓ chain of length 2.

**13.01** \(\boxed{\begin{pmatrix}3&1\\0&3\end{pmatrix}}\).

**13.02** \(k=\boxed2\) (\(N\ne0,\ N^2=0\) for \(J_2\)): nilpotency index = block size.

**13.03** Each block contributes one eigenvector direction: \(\boxed2\) (geometric multiplicity = #blocks).

**13.04** Companion (shift convention §13.3): \(\boxed{\begin{pmatrix}0&-2\\1&3\end{pmatrix}}\).

**13.05** Largest block per eigenvalue: \((\lambda-1)^2\) from \(J_2(1)\), times \((\lambda-2)\): \(\boxed{(\lambda-1)^2(\lambda-2)}\) (minimal = product over eigenvalues of \((\lambda-\lambda_i)^{\text{max block size}}\) — stated consequence of Jordan form).

**13.06** Yes (already diagonal); blocks \(\boxed{[1],[1],[2]}\).

**13.07** The partition of algebraic multiplicity into block sizes (equivalently \(\dim\ker(T-\lambda I)^k\) data): distinguishes \(J_2\oplus J_1\) from \(J_3\) etc., invisible to characteristic polynomial.

**13.08** Jordan blocks need eigenvalues in the field; rotation over \(\mathbb{R}\) has none (char \(\lambda^2+1\) irreducible). Splitting field (\(\mathbb{C}\)) supplies them; real form pairs conjugate blocks (13.20).

**13.09** Direct sum of companion matrices of invariant factors \(d_1\mid\cdots\mid d_k=m_T\) (each divides the next), \(k\) blocks, product = characteristic polynomial. (Stated §13.3.)

**13.10** False: \(J_2(1)\oplus[1]\) and \(J_3(1)\) both char \((\lambda-1)^3\), but \(\dim\ker(A-I)\) is 2 vs 1 — similarity invariant. Characteristic alone insufficient.

**13.11** Unique up to permutation of blocks (order irrelevant); the multiset of blocks is canonical (Jordan theorem statement §13.2).

**13.12** \(J=\lambda I+N,\ N^2=0\), commuting: \(e^{Jt}=e^{\lambda t}e^{Nt}=e^{\lambda t}(I+tN)=\boxed{e^{\lambda t}\begin{pmatrix}1&t\\0&1\end{pmatrix}}\) (for block \([λ]\) with superdiagonal 1). General blocks: finite series \(e^{\lambda t}(I+tN+\cdots+t^{m-1}N^{m-1}/(m-1)!)\).

**13.13** \((I+N)^n=I+nN\) (binomial, \(N^2=0\) kills higher terms): \(\boxed{\begin{pmatrix}1&n\\0&1\end{pmatrix}}\) (induction also works).

**13.14** Companion of \(\lambda^2+1\): \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}=R_{90}\) itself ✓ single rational block (minimal = characteristic \(\lambda^2+1\) over \(\mathbb{Q}\)).

**13.15** \(G_2=\mathbb{R}^3\): dim \(\boxed3\), three size-1 blocks.

**13.16** #blocks for \(\lambda\) \(=\dim\ker(T-\lambda I)\); #blocks of size \(\ge k\) \(=\dim\ker(T-\lambda I)^k-\dim\ker(T-\lambda I)^{k-1}\) (Weyr counting, stated). Block sizes recovered from successive differences.

**13.17** Max block size for \(\lambda\) = exponent of \((\lambda-\lambda_i)\) in minimal polynomial (from 13.05 pattern / Jordan theorem consequence, stated).

**13.18** \(\det\begin{pmatrix}\lambda&1\\-1&\lambda-2\end{pmatrix}=\lambda(\lambda-2)+1=\lambda^2-2\lambda+1\) ✓ companion char = polynomial.

**13.19** Not similar: eigenspace dimensions \(2\) (\(J_2(2)\oplus[2]\): one eigenvector per block) vs \(3\) for \(I\)-multiple \(2I_3\)-form \(\operatorname{diag}(2,2,2)\). Similarity preserves \(\dim\ker(T-2I)\).

**13.20** Real Jordan theorem (stated): over \(\mathbb{R}\), blocks are \(J_m(a)\) (real eigenvalue) and real \(2m\times2m\) blocks for complex pairs \(a\pm ib\) built from \(\begin{pmatrix}a&b\\-b&a\end{pmatrix}\) with superdiagonal identity blocks coupling them. Rotation \(R_{90}\) is one \(2\times2\) real block (\(a=0,b=1\) pattern). Proof via complex Jordan + conjugation pairing (references).


---

## Chapter 14



**14.R1** \(\boxed4\).

**14.R2** Row vector \((0,1)\) times column-ish: \(B(\mathbf{u},\mathbf{v})=\mathbf{u}^{\mathsf{T}}\begin{pmatrix}0&1\\0&0\end{pmatrix}\mathbf{v}\) (only \(A_{12}=1\)).

**14.R3** \(\dim M_2\otimes M_2=4\cdot4=\boxed{16}\) (basis count \(16\) matrix-unit tensors).

**14.G1** Basis \(e_i\otimes f_j\): \(\boxed6\).

**14.G2** Coefficient matrix \(\begin{pmatrix}1&0\\0&1\end{pmatrix}=I\): rank 2, not rank-1: \(\boxed{\text{not pure}}\).

**14.01** \(\boxed4\).

**14.02** \(\boxed6\).

**14.03** \(\boxed3\).

**14.04** \((a\mathbf{v})\otimes\mathbf{w}=a(\mathbf{v}\otimes\mathbf{w})=\mathbf{v}\otimes(a\mathbf{w})\).

**14.05** \(\begin{pmatrix}3&4\\6&8\end{pmatrix}\) (\(v_iw_j\): \(1\cdot3,1\cdot4;2\cdot3,2\cdot4\)).

**14.06** \(\dim V\otimes V^*=2\cdot2=4=\dim\operatorname{End}(\mathbb{R}^2)\); rank-ones \(E_{ij}=\mathbf{e}_i\otimes\mathbf{e}^j\) basis (matrix units).

**14.07** Bilinear maps \(V\times W\to U\) correspond bijectively to linear maps \(V\otimes W\to U\) (via canonical \(\otimes\)).

**14.08** Coeff matrix \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\) has determinant \(-1\ne0\), rank 2; pure tensors have coeff matrix \(v_iw_j\) (outer product, rank \(\le1\)). Contradiction.

**14.09** \((\mathbf{v}\otimes\varphi)(\mathbf{u})=\varphi(\mathbf{u})\mathbf{v}\): rank \(\le1\) operator with image in \(\operatorname{span}\{\mathbf{v}\}\), kernel \(\supseteq\ker\varphi\).

**14.10** \(e_1\otimes e_2+e_2\otimes e_1\) (14.08): sums needed in general.

**14.11** Direct sum adds dimensions: \(\dim(V\oplus W)=m+n\). Tensor multiplies: \(mn\). (Confusing them: \(2+2=4=2\cdot2\) coincides for \(\mathbb{R}^2,\mathbb{R}^2\) — test \(\mathbb{R}^2,\mathbb{R}^3\): \(5\ne6\).)

**14.12** \((S\otimes T)(\mathbf{v}\otimes\mathbf{w})=2\mathbf{v}\otimes3\mathbf{w}=6(\mathbf{v}\otimes\mathbf{w})\): eigenvalue \(\boxed6\) (products \(\lambda_i\mu_j\) in general).

**14.13** All bilinear forms: \((V\otimes V)^*\) dim \(=n^2\); symmetric subspace dim \(n(n+1)/2\) (basis \(e_i\odot e_j\) count, §14.2).

**14.14** \(\dim_{\mathbb{C}}\mathbb{C}^2\otimes(\mathbb{C}^2)^*=2\cdot2=\boxed4\) (matches \(M_2(\mathbb{C})\) over \(\mathbb{C}\)).

**14.15** \(\boxed{e_1\otimes f_1+e_2\otimes f_1}\) (additivity relation).

**14.16** Yes pure: \(e_1\otimes(e_1+2e_2)\); coeff matrix \(\begin{pmatrix}1&2\\0&0\end{pmatrix}\) rank 1 ✓.

**14.17** For rank-one \(T=\mathbf{v}\otimes\varphi\), \((\mathbf{v}\otimes\varphi)(\mathbf{u})=\varphi(\mathbf{u})\mathbf{v}\): \(\operatorname{tr}T=\varphi(\mathbf{v})\). Basis check: with basis \(\{\mathbf{e}_i\}\) and dual basis \(\{\mathbf{e}^i\}\), the \(i\)-th diagonal entry of \(T\) is \(\mathbf{e}^i(T\mathbf{e}_i)=\varphi(\mathbf{e}_i)\mathbf{e}^i(\mathbf{v})\); summing, \(\operatorname{tr}T=\sum_i\varphi(\mathbf{e}_i)\mathbf{e}^i(\mathbf{v})=\varphi\!\left(\sum_i\mathbf{e}^i(\mathbf{v})\mathbf{e}_i\right)=\varphi(\mathbf{v})\), since \(\sum_i\mathbf{e}^i(\mathbf{v})\mathbf{e}_i\) is the basis expansion of \(\mathbf{v}\). Consistent: \(E_{ii}=\mathbf{e}_i\otimes\mathbf{e}^i\) has trace \(1=\mathbf{e}^i(\mathbf{e}_i)\).

**14.18** \(\dim\wedge^2\mathbb{R}^2=2\cdot1/2=\boxed1\), basis \(\{e_1\wedge e_2\}\); alternating relation kills \(e_i\wedge e_i\).

**14.19** \((\varphi\otimes\psi)((a\mathbf{v}+a'\mathbf{v}')\otimes\mathbf{w})=a\varphi(\mathbf{v})\psi(\mathbf{w})+a'\varphi(\mathbf{v}')\psi(\mathbf{w})\): linear in first tensor factor; similarly second. Bilinear ✓ (hence extends to \(V\otimes W\) by universal property, §14.2).

**14.20** LHS \(\det(6I_6)=6^6=46656\); formula \(( \det(2I_2))^3(\det(3I_3))^2=(4)^3(27)^2=64\cdot729=46656\) ✓ (stated formula verified on scalars).


---

## Chapter 15



**15.R1** No: \(\mathbf0\notin\) set (\(0+0\ne1\)).

**15.R2** \((2/2,2/2)=\boxed{(1,1)}\) in \(\mathbb{R}^2\).

**15.R3** \(\boxed5\).

**15.G1** \(\boxed{(1,-1)}\) (differences \((t,1-t)-(0,1)=(t,-t)\)).

**15.G2** Affine: \(\boxed{[2:3:1]}\); direction \((1,0)\): \(\boxed{[1:0:0]}\).

**15.01** \(\boxed{\operatorname{span}\{(1,-1)\}}\).

**15.02** \(\boxed{[2:3:1]}\).

**15.03** Scale by \(1/4\): \([1/2:1:1]\): affine \(\boxed{(1/2,1)}\).

**15.04** Affine yes; linear no (\(T(\mathbf0)=\mathbf{b}\ne\mathbf0\) unless \(\mathbf{b}=\mathbf0\)).

**15.05** \(\boxed1\) (perpendicular distance to vertical line).

**15.06** Yes: scalar multiples represent one projective point.

**15.07** Coefficients summing to 1 make the combination origin-independent: replacing origin \(\mathbf{a}\to\mathbf{a}+\mathbf{w}\) leaves \(\sum t_i\mathbf{x}_i\) shifted by \(\mathbf{w}\) exactly when \(\sum t_i=1\) (otherwise origin-dependent scaling). Affine geometry has points but no distinguished origin.

**15.08** The horizontal direction: equivalence class of vectors \((t,0,0)\), \(t\ne0\) — ideal point where horizontal parallels meet (15.13).

**15.09** Homogeneous extension of affine map has last row \((0,\dots,0,1)\): it preserves hyperplane \(Z=0\) setwise, hence incidence among infinity points; parallels (meeting on \(Z=0\)) stay parallel.

**15.10** False: \(x+y=1\) line is affine, not linear (no origin). Subspaces are exactly affine subspaces with \(\mathbf0\) in them.

**15.11** \([1:2:3]=[2:4:6]\) (scale by 2): homogeneous coordinates unique only up to nonzero scalar.

**15.12** Direction \((1,-1)\), point \((0,1)\): \(\{(0,1)+t(1,-1)\}=\{(t,1-t)\}\) ✓.

**15.13** \(Y=Z,\ Y=2Z\Rightarrow Z=0\Rightarrow Y=0\); \(X=1\) representative: \(\boxed{[1:0:0]}\) ✓ common point.

**15.14** Dot \(=1\), norms \(1,\sqrt2\): \(\cos\theta=1/\sqrt2\), \(\boxed{\theta=45^\circ}\).

**15.15** \(0.3(2,0)+0.7(0,2)=(0.6,1.4)\); sum \(2.0\) ✓ on line (affine combination, coeffs sum to 1).

**15.16** Divide by 3: \([1:2:1]\): affine \(\boxed{(1,2)}\).

**15.17** \([0:1:0]\) (class of \((0,t,0)\)): vertical direction.

**15.18** \(\|(\mathbf{x}+\mathbf{b})-(\mathbf{y}+\mathbf{b})\|=\|\mathbf{x}-\mathbf{y}\|\): translation is an isometry (Chapter 16).

**15.19** Affine plane dimension 2, direction \(W=\{(x,y,0)\}\) (\(z=0\) plane).

**15.20** A projective line is \(aX+bY+cZ=0\) in homogeneous coordinates. On the chart \(Z\ne0\), writing \(x=X/Z,\ y=Y/Z\) gives the affine line \(ax+by+c=0\) (if \((a,b)\ne(0,0)\); the line \(Z=0\) itself has no chart points). The map is projection from the origin in \(\mathbb{R}^3\) to \(Z=1\): each ray meets \(Z=1\) at most once. Points of the line with \(Z=0\) (at most one unless the line is \(Z=0\)) are points at infinity — directions, invisible in the chart: the affine line loses that one ideal point. Projective transformations preserve lines because linear equations in representatives stay linear under invertible linear substitution.


---

## Chapter 16



**16.R1** \(\boxed{(x+1)^2-1}\).

**16.R2** \(\det=1\); no nonzero fixed vectors (\(R\mathbf{v}=\mathbf{v}\Rightarrow\mathbf{v}=\mathbf0\) for \(90^\circ\) rotation: \(( -y,x)=(x,y)\Rightarrow x=y=0\)).

**16.R3** \(\boxed{3,1}\).

**16.G1** \(Q=x^2-y^2\) signature \((1,1)\): \(\boxed{\text{hyperbola (indefinite)}}\).

**16.G2** Linear part \(\operatorname{diag}(-1,1)\) orthogonal, det \(-1\): \(\boxed{\text{reflection across }x=1}\) (fixed line \(x=1\): \(-1+2=1\) ✓).

**16.01** \((2,0)\) definite: \(\boxed{\text{ellipse (circle radius 2)}}\).

**16.02** \((1,1)\): \(\boxed{\text{hyperbola}}\).

**16.03** \(\det=1\): rotation by \(\boxed{90^\circ}\).

**16.04** None: \(x+1=x\) impossible: \(\boxed{\text{translation, no fixed points}}\).

**16.05** \(\boxed{3,1}\) (sorted descending, §16.4 worked example).

**16.06** \(\boxed{(3,0)}\) positive definite.

**16.07** Constant after completion decides empty/point/degenerate vs genuine curve and sheet counts: \(Q=1\) vs \(Q=-1\) vs \(Q=0\) with same signature give different real loci (§16.2 hyperboloids).

**16.08** \(\det Q\): orientation; fixed points solve \((Q-I)\mathbf{x}+\mathbf{b}=\mathbf0\): none/one point/line distinguishes translation/glide, rotation, reflection (plane list §16.3).

**16.09** Singular values defined as \(\sqrt{\lambda_i(A^{\mathsf{T}}A)}\); \(A^{\mathsf{T}}A\) symmetric PSD (eigenvalues \(\ge0\) by \(\mathbf{v}^{\mathsf{T}}A^{\mathsf{T}}A\mathbf{v}=\|A\mathbf{v}\|^2\ge0\) + spectral theorem): square roots real nonnegative.

**16.10** False: \((x+y)^2=1\) is two parallel lines \(x+y=\pm1\) (degenerate rank-1 \(Q\)), not ellipse. Signature \((1,0,1)\) + constant.

**16.11** False: glide \(T(x,y)=(x+1,-y)\) (§16.3): orientation-reversing, no fixed points, not a reflection.

**16.12** Divide 16: \(x^2/4+y^2/16+z^2/4=1\): ellipsoid semi-axes \(\boxed{2,4,2}\) (Volume 10 §2.3).

**16.13** Reflection across line \(y=x\): fixed points \((t,t)\), \(\det\begin{pmatrix}0&1\\1&0\end{pmatrix}=-1\).

**16.14** Principal axis \(e_1\) (largest eigenvalue 3): variance \(\boxed3\) along \(x\); second axis \(e_2\) variance 1.

**16.15** \((x+y)^2+y^2=2\): definite \(Q\) (signature (2,0)), ellipse-type (affine circle in \((u,y)\) coords).

**16.16** \(R_{90}(x,y)=(-y,x)\); \((-y+1,x)=(x,y)\Rightarrow -y+1=x,\ x=y\): \(x=y=1/2\): centre \(\boxed{(1/2,1/2)}\) (rotation centre, unique fixed point).

**16.17** \(=1\): one sheet (connected waist); \(=-1\): two sheets (separated by gap at \(z=0\) — traces empty for \(|z|<1\)). Same \(Q\) signature, constant sign decides (§16.2).

**16.18** Parabola \(y=x^2\): homogenise with \(x=X/Z,\ y=Y/Z\) to get \(YZ=X^2\) in \([X:Y:Z]\). At infinity \(Z=0\): \(X^2=0\Rightarrow X=0\), giving the single point \([0:1:0]\) (vertical direction), with double contact — the parabola is tangent to the line at infinity there (stated).

**16.19** Orthonormal columns \(\mathbf{q}_1,\mathbf{q}_2\) in \(\mathbb{R}^2\): \(\mathbf{q}_2=\pm\) rotate90\((\mathbf{q}_1)\): \(+\) gives rotation matrix (\(\det1\)), \(-\) gives reflection (\(\det-1\)) — \(2\times2\) orthogonal classification (Volume 5 computation).

**16.20** Screw: \(Q\) = rotation about \(z\) (eigenvalue 1 along axis), \(\mathbf{b}=c\hat{\mathbf{z}}\), \(c\ne0\): fixed point needs \((Q-I)\mathbf{x}=-\mathbf{b}\): \(z\)-component \(0=-c\) impossible: no fixed points. Conjugacy (change of coordinates) preserves existence of fixed points (bijection transports fixed sets), so screw \(\not\sim\) rotation (which has fixed axis) nor translation (\(Q=I\) differs: conjugacy preserves linear part conjugacy class). Stated Chasles classification §16.3.
