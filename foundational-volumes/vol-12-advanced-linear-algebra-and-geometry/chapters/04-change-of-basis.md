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

<!-- SOLUTIONS -->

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
