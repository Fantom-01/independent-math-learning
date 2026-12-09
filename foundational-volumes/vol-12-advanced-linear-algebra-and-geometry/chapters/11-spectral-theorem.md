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

<!-- SOLUTIONS -->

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
