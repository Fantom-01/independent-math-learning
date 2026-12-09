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

<!-- SOLUTIONS -->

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
