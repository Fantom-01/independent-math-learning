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

<!-- SOLUTIONS -->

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
