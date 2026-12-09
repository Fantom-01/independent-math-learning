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

<!-- SOLUTIONS -->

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
