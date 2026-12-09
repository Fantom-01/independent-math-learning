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
