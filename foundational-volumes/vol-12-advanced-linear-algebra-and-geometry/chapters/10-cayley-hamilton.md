# 10. Characteristic and Minimal Polynomials; Cayley–Hamilton

**Starting point:** Eigenvalues from Chapter 9.

**Destination:** Define characteristic and minimal polynomials, state and verify Cayley–Hamilton on examples (proof status labelled), and use the minimal polynomial to test diagonalisability and invertibility.

## Readiness check

- **10.R1:** Characteristic polynomial of \(\operatorname{diag}(2,3)\): \((\lambda-2)(\lambda-3)\) expanded?
- **10.R2:** Evaluate \(\lambda^2-5\lambda+6\) at \(\lambda=2\).
- **10.R3:** \(A^2\) for \(A=\begin{pmatrix}0&1\\1&0\end{pmatrix}\) (compute \(A^2=I\)?).

## 10.1 Characteristic polynomial

For \(A\) (\(n\times n\) over \(\mathbb{F}\)), \(p_A(\lambda)=\det(\lambda I-A)\) (degree \(n\), monic). Eigenvalues (in \(\mathbb{C}\) / splitting field) are its roots with **algebraic multiplicity** = root multiplicity. Coefficients: \(p_A(\lambda)=\lambda^n-(\operatorname{tr}A)\lambda^{n-1}+\cdots+(-1)^n\det A\) (*stated for \(n\le3\) by expansion; general coefficient = signed sums of principal minors — stated without proof*). Similar matrices share \(p_A\) (*proved*: \(\det(\lambda I-PAP^{-1})=\det(P(\lambda I-A)P^{-1})=\det(\lambda I-A)\) by determinant multiplicativity).

### Worked example: \(2\times2\) formula

\(A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\): \(p_A(\lambda)=(\lambda-a)(\lambda-d)-bc=\lambda^2-(\operatorname{tr}A)\lambda+\det A\). For \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\): \(\lambda^2-4\lambda+3\) (Chapter 9 ✓).

## 10.2 Cayley–Hamilton theorem

**Theorem (Cayley–Hamilton).** *Every square matrix satisfies its own characteristic polynomial: \(p_A(A)=0\).* (*Proof status: stated without proof here. The naive "determinant zero because \(\lambda I-A\) singular at eigenvalues" argument is fallacious (entries are polynomials, not numbers); correct proofs use adjugate matrices or triangularisation over \(\mathbb{C}\) (Schur/Jordan, Chapters 12–13) — see references. We verify extensively on examples, which is evidence, not proof.*)

### Worked example: verification on the swap matrix

\(A=\begin{pmatrix}0&1\\1&0\end{pmatrix}\): \(p_A(\lambda)=\lambda^2-1\). \(A^2=I\), so \(p_A(A)=A^2-I=0\) ✓. Contrast a non-solution polynomial: \(A\) does not satisfy \(\lambda-1\) (\(A-I\ne0\)).

:::figure annihilation-ladder
Annihilation ladder for the shear (§10.3): \(A-I=\begin{pmatrix}0&1\\0&0\end{pmatrix}\ne0\) (first rung fails), \((A-I)^2=0\) (second rung succeeds): minimal polynomial \((\lambda-1)^2\), degree = largest Jordan block (Chapter 13). Each rung is a matrix computation, not a slogan.
:::

## 10.3 Minimal polynomial

The **minimal polynomial** \(m_A\) is the monic polynomial of least degree with \(m_A(A)=0\) (exists: Cayley–Hamilton gives one annihilator; divide). Properties (*stated with proof sketches*): \(m_A\) divides every annihilating polynomial (polynomial division: remainder \(r(A)=0\) with \(\deg r<\deg m_A\) forces \(r=0\) by minimality — *proved here*); \(m_A\) splits with distinct linear factors iff diagonalisable (over the field in question — Chapter 9 criterion translate, *stated*); \(A\) invertible iff \(m_A(0)\ne0\) iff \(\det A\ne0\) (*sketched*: \(m_A(A)=0\) gives \(A\cdot(\text{polynomial in }A)=\pm m_A(0)I\), inverse explicit when \(m_A(0)\ne0\); conversely singular \(A\) has \(\mathbf0\ne\mathbf{v}\) with \(A\mathbf{v}=\mathbf0\), so \(\lambda\) divides... the constant-term argument is standard, labelled sketched).

### Worked example: minimal polynomial of the shear

\(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\): characteristic \((\lambda-1)^2\). \(A-I=\begin{pmatrix}0&1\\0&0\end{pmatrix}\ne0\), \((A-I)^2=0\): minimal polynomial \((\lambda-1)^2\) (repeated factor — matches non-diagonalisability, §10.3 criterion). \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\): distinct eigenvalues \(1,3\): minimal \((\lambda-1)(\lambda-3)=p_A\).

:::figure cayley-hamilton
Cayley–Hamilton as polynomial identities: for the swap matrix \(A=\begin{pmatrix}0&1\\1&0\end{pmatrix}\), the parabola \(p(\lambda)=\lambda^2-1\) (roots \(\pm1\), the eigenvalues) evaluates at the matrix to \(A^2-I=0\). The picture stresses the analogy and its limit: scalar roots \(\lambda\) become eigenvalues; matrix substitution needs the theorem, not bare determinant intuition.
:::

Common mistakes: (i) "proving" Cayley–Hamilton by \(\det(A-A)=0\) (entries \(\lambda\) vs \(A\) confusion); (ii) minimal = characteristic always (shear vs diagonal \(\operatorname{diag}(1,1)\): char \((\lambda-1)^2\), minimal \((\lambda-1)\)); (iii) \(p_A(A)=0\) components sign errors \(\lambda^n-\operatorname{tr}\lambda^{n-1}\).

### Guided practice

- **10.G1:** Verify Cayley–Hamilton for \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\) by computing \(A^2-4A+3I\).
- **10.G2:** Minimal polynomial of \(I_2\) and of \(\operatorname{diag}(1,2)\).

## Chapter summary

Characteristic polynomials package eigenvalues (similarity-invariant, proved). Cayley–Hamilton \(p_A(A)=0\) holds for every matrix (stated; naive proof fallacious — labelled). The minimal polynomial is the least annihilator (divisibility proved by division); distinct linear factors \(\iff\) diagonalisable, nonzero constant term \(\iff\) invertible (sketched/stated).

## Independent exercises

### A. Fluency

- **10.01:** \(p_A\) for \(\begin{pmatrix}1&0\\0&1\end{pmatrix}=I_2\).
- **10.02:** \(p_A( A)\) for swap matrix value (zero matrix — state).
- **10.03:** Minimal polynomial of \(I_2\).
- **10.04:** \(\operatorname{tr},\det\) from \(p_A(\lambda)=\lambda^2-4\lambda+3\).
- **10.05:** Does \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\) satisfy \(\lambda-3\)? (\(A-3I\ne0\) — verdict.)
- **10.06:** Minimal polynomial of \(\operatorname{diag}(1,2)\).

### B. Understanding

- **10.07:** Why is the "plug \(A\) into \(\det(\lambda I-A)=0\)" argument invalid?
- **10.08:** Prove \(m_A\) divides any annihilator (division argument).
- **10.09:** Why does \(m_A(0)\ne0\) give an inverse formula?

### C. Checks and counterexamples

- **10.10:** Claim: "Minimal polynomial always equals characteristic." Refute.
- **10.11:** Claim: " \(p_A(A)=0\) only if \(A\) diagonalisable." Verdict (shear)?

### D. Applications

- **10.12:** Powers via Cayley–Hamilton: \(A=\begin{pmatrix}0&1\\1&0\end{pmatrix}\), \(A^{101}=A\)? (Period 2: \(A^2=I\Rightarrow A^{101}=A\).)
- **10.13:** Inverse by Cayley–Hamilton for \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\): from \(A^2-4A+3I=0\), \(A^{-1}=(4I-A)/3\): verify entry \((1,1)=2/3\)? Formula gives \(A^{-1}=\tfrac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\) ✓ (match adjugate).
- **10.14:** Fibonacci via companion: \(A=\begin{pmatrix}0&1\\1&1\end{pmatrix}\), \(p_A=\lambda^2-\lambda-1\); recurrence \(F_{n+2}=F_{n+1}+F_n\) from \(A^{n+2}=A^{n+1}+A^n\) (state).

### E. Transfer and review

- **10.15:** Verify \(A^2-4A+3I=0\) for \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\) (compute \(A^2=\begin{pmatrix}5&4\\4&5\end{pmatrix}\)).
- **10.16:** Minimal polynomial of rotation \(R_{90}\): \(p=\lambda^2+1\), neither factor vanishes at \(R\) (\(R\ne\pm iI\) over \(\mathbb{R}\) — minimal \(\lambda^2+1\) over \(\mathbb{R}\)).
- **10.17:** \(m_A\mid p_A\) always (Cayley–Hamilton + divisibility).
- **10.18:** Degree bounds: \(\deg m_A\le n\); equality cases (companion matrices — state).
- **10.19:** \(A\) singular \(\Rightarrow m_A(0)=0\): eigenvector \(\mathbf{v}\) with \(A\mathbf{v}=\mathbf0\) in kernel of \(m_A(A)\): \(m_A(0)\mathbf{v}=\mathbf0\) (expand \(m_A(A)\mathbf{v}=m_A(0)\mathbf{v}\) since higher terms have factor \(A\)).

### F. Optional challenge

- **10.20:** Direct proof for \(2\times2\) Cayley–Hamilton: expand \(A^2-(\operatorname{tr}A)A+(\det A)I=0\) entrywise for \(A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\) (four entries; present (1,1) and claim the rest symmetrically — verify all in solution).

<!-- SOLUTIONS -->

**10.R1** \(\lambda^2-5\lambda+6\).

**10.R2** \(4-10+6=\boxed0\) (2 is a root ✓).

**10.R3** \(A^2=\boxed{I}\).

**10.G1** \(A^2=\begin{pmatrix}5&4\\4&5\end{pmatrix}\); \(A^2-4A+3I=\begin{pmatrix}5-8+3&4-4\\4-4&5-8+3\end{pmatrix}=0\) ✓.

**10.G2** \(I_2\): \(\boxed{\lambda-1}\); \(\operatorname{diag}(1,2)\): \(\boxed{(\lambda-1)(\lambda-2)}\).

**10.01** \((\lambda-1)^2=\boxed{\lambda^2-2\lambda+1}\).

**10.02** \(A^2-I=\boxed0\).

**10.03** \(\boxed{\lambda-1}\) (\(I-I=0\), degree 0 monic \(1\ne0\)).

**10.04** Trace \(4\), det \(\boxed3\) (coefficient pattern §10.1).

**10.05** No: \(A-3I=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}\ne0\).

**10.06** \((\lambda-1)(\lambda-2)=\boxed{\lambda^2-3\lambda+2}\) (distinct linear factors: diagonal — consistent).

**10.07** In \(\det(\lambda I-A)\), \(\lambda\) is a scalar indeterminate; substituting matrix \(A\) entrywise is meaningless. \(\det(A-A)=0\) proves nothing about the polynomial matrix identity. Correct proofs: adjugate/triangularisation (labelled §10.2).

**10.08** Divide annihilator \(q\) by \(m_A\): \(q=m_A s+r\), \(\deg r<\deg m_A\). Evaluate at \(A\): \(0=q(A)=r(A)\). Minimality forces \(r=0\) (nonzero \(r\) could be scaled monic). Hence \(m_A\mid q\).

**10.09** \(m_A(A)=0\Rightarrow A\cdot B=-m_A(0)I\) where \(B\) is the remaining polynomial in \(A\) (factor \(\lambda\) out of \(m_A(\lambda)-m_A(0)\)). If \(m_A(0)\ne0\), \(A^{-1}=-B/m_A(0)\) explicit polynomial in \(A\).

**10.10** \(\operatorname{diag}(1,1)=I_2\): char \((\lambda-1)^2\), minimal \((\lambda-1)\). Also target: §10.2 shear has minimal = char, showing both cases occur.

**10.11** False: shear satisfies \(p_A(A)=(A-I)^2=0\) without diagonalisability (Chapter 9). Cayley–Hamilton is universal.

**10.12** \(A^2=I\Rightarrow A^{100}=I\Rightarrow A^{101}=\boxed{A}\).

**10.13** \((4I-A)/3=\tfrac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\); \((1,1)\) entry \(2/3\) ✓ matches \(\det^{-1}\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\), \(\det=3\).

**10.14** \(p_A(A)=A^2-A-I=0\Rightarrow A^{n+2}=A^{n+1}+A^n\); first row/column entries give Fibonacci recurrence (initial \(A^0=I,A^1=A\) encode \(F_0,F_1\) conventions — state them when using).

**10.15** Computed in 10.G1: \(\boxed0\) matrix. (Repeated as independent exercise with \(A^2\) shown.)

**10.16** Over \(\mathbb{R}\): annihilators of \(R_{90}\): \(R^2+I=0\); no degree-1 real polynomial vanishes (\(R\ne aI\)): minimal \(\boxed{\lambda^2+1}\). Over \(\mathbb{C}\) it splits \((\lambda-i)(\lambda+i)\), distinct factors: diagonalisable over \(\mathbb{C}\) (Chapter 9).

**10.17** \(p_A\) annihilates \(A\) (Cayley–Hamilton); by 10.08/§10.3 divisibility, \(m_A\mid p_A\).

**10.18** \(m_A\mid p_A\) and \(\deg p_A=n\) gives \(\deg m_A\le n\). Equality e.g. companion matrix of \(p\) (its minimal polynomial is \(p\) itself — stated; shift/companion in references).

**10.19** \(A\mathbf{v}=\mathbf0,\ \mathbf{v}\ne0\): \(0=m_A(A)\mathbf{v}=m_A(0)\mathbf{v}+\sum_{k\ge1}c_kA^k\mathbf{v}=m_A(0)\mathbf{v}\) (all \(A^k\mathbf{v}=\mathbf0\) for \(k\ge1\)). Hence \(m_A(0)=0\). Contrapositive gives 10.09's converse direction.

**10.20** \((1,1)\): \((A^2)_{11}-(a+d)a_{11}+(ad-bc)= (a^2+bc)-(a+d)a+ad-bc=0\) ✓. Similarly \((2,2)\): \((bc+d^2)-(a+d)d+ad-bc=0\); \((1,2)\): \((ab+bd)-(a+d)b=0\) (off-diag of \(A^2\): \(ab+bd=b(a+d)\)); \((2,1)\): \(c(a+d)-(a+d)c=0\). All entries zero: \(2\times2\) Cayley–Hamilton proved directly (general \(n\) needs the labelled machinery).
