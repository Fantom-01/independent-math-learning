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

<!-- SOLUTIONS -->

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
