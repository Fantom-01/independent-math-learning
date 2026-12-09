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

<!-- SOLUTIONS -->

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
