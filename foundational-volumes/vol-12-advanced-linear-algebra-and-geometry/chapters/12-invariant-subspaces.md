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

<!-- SOLUTIONS -->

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
