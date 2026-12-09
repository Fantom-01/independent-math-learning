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
