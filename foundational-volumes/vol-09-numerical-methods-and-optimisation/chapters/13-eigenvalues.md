# 13. Eigenvalues: Power, Inverse, Rayleigh, and QR

**Starting point:** Matrices and eigenpairs from Volume 5; linear solves from Chapters 10–11.

**Destination:** Extract dominant eigenpairs by power iteration, targeted eigenpairs by inverse iteration, improve estimates by the Rayleigh quotient, and state what the QR algorithm adds.

## Readiness check

- **13.R1:** Find eigenvalues of \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\).
- **13.R2:** Normalise the vector \((3,4)\).
- **13.R3:** If \(Av=\lambda v\) and \(\|v\|=1\), what is \(v^TAv\)?

## 13.1 Power iteration

Repeatedly apply \(A\) and renormalise: \(v_{k+1}=Av_k/\|Av_k\|\). Expanding the start in eigenvectors, components along \(\lambda_1\) grow relative to others by \(|\lambda_2/\lambda_1|\) per step (for the dominant eigenvalue in magnitude, with \(|\lambda_1|>|\lambda_2|\ge\cdots\)). Convergence is linear with rate \(|\lambda_2/\lambda_1|\): a clustered spectrum crawls. The Rayleigh quotient \(\rho(v)=v^TAv/v^Tv\) (for symmetric \(A\)) estimates \(\lambda_1\) with accuracy squared (error \(O(|v_k-v_1|^2)\), stated without proof) — free extra digits.

### Worked example: \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\)

Eigenvalues \(3\) (vector \((1,1)/\sqrt2\)) and \(1\). From \(v_0=(1,0)\):

\[
v_1=\tfrac{(2,1)}{\sqrt5}\approx(0.894,0.447),\quad
v_2\approx(0.781,0.625),\quad
v_3\approx(0.733,0.680),\quad\ldots\to(0.707,0.707).
\]

The error shrinks by about \(1/3=|\lambda_2/\lambda_1|\) per step, exactly as predicted. Rayleigh quotients converge faster still.

:::figure power-iteration-vectors
Power iterates rotate vectors toward the dominant eigenvector \((1,1)/\sqrt2\). Normalisation each step keeps lengths at \(1\); only direction matters. The angle closes geometrically at rate \(|\lambda_2/\lambda_1|=1/3\).

:::

## 13.2 Inverse iteration and shifts

Apply power iteration to \(A^{-1}\) (whose dominant eigenvalue is \(1/\lambda_{\min}\)): each step solves \(Aw=v_k\) instead of multiplying. With a **shift**, \((A-\sigma I)^{-1}\) targets the eigenvalue nearest \(\sigma\), converging at rate \(|\lambda-\sigma|/|\lambda_2-\sigma|\) — arbitrarily fast as \(\sigma\) approaches a target eigenvalue. If \(\sigma\) is *exactly* an eigenvalue, the shifted matrix is singular and the iteration breaks gloriously: the solve explodes along the eigenvector, which is the answer. In practice \(\sigma\) is a good approximation and one or two solves suffice. Cost: one factorisation of \(A-\sigma I\) (Chapter 10), reused for every step.

## 13.3 Rayleigh quotient iteration

Combining shift with the current Rayleigh quotient — shift, solve, update \(\rho\), repeat — gives cubic convergence for symmetric matrices (stated without proof): errors cube each step. It is the eigenvalue analogue of Newton's method, and shares Newton's locality: start reasonably close.

:::figure rayleigh-quotient
Rayleigh-quotient estimates converge with squared (power) or cubed (shifted) accuracy relative to the vector error. The eigenvalue estimate is markedly better than the vector that produced it — a free lunch worth taking.

:::

## 13.4 The QR algorithm (idea)

Power iteration finds one eigenpair; computing *all* eigenvalues needs a unitary reduction. The **QR algorithm** repeatedly factorises \(A_k=QR\) and sets \(A_{k+1}=RQ=Q^TA_kQ\) (similarity), driving \(A_k\) toward Schur (upper-triangular/quasi-triangular) form whose diagonal reveals the eigenvalues. Raw QR converges slowly and breaks on equal-magnitude pairs; production codes add shifts (usually implicit, via Hessenberg reduction) — the Francis double-shift QR step. We state the existence of this machinery without proof: this book's readers should know that `numpy.linalg.eig` (or equivalent) rests on it, and that symmetric problems use the simpler tridiagonalisation variant. Eigenvalue *conditioning* also matters: non-normal matrices can have wildly sensitive eigenvalues even when \(\kappa\) for solves is fine — a stability fact stated here, proved nowhere in this volume.

### Guided practice

- **13.G1:** One power step for \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\) from \(v_0=(0,1)\), normalised.
- **13.G2:** Compute the Rayleigh quotient of \(v=(1,1)/\sqrt2\) for this \(A\).

## Chapter summary

Power iteration extracts the dominant eigenpair at linear rate \(|\lambda_2/\lambda_1|\); inverse iteration with shifts targets any eigenvalue; the Rayleigh quotient sharpens estimates for free, and iterated shifts converge cubically (symmetric case, stated). The QR algorithm computes full spectra via similarity reductions to triangular form, with shifts doing the practical work (stated without proof). Eigenvalue sensitivity is its own conditioning story.

## Independent exercises

### A. Fluency

- **13.01:** Eigenvalues of \(\begin{pmatrix}3&0\\0&-1\end{pmatrix}\).
- **13.02:** One power step from \((1,0)\) for \(\operatorname{diag}(4,1)\), normalised.
- **13.03:** Rayleigh quotient definition (general \(v\ne0\)).
- **13.04:** Rate of power iteration in terms of eigenvalues.
- **13.05:** What does \((A-\sigma I)^{-1}\) power iteration target?
- **13.06:** Why normalise each power step?

### B. Understanding

- **13.07:** Why does power iteration fail (or stall) when \(|\lambda_1|=|\lambda_2|\) with opposite signs?
- **13.08:** Explain why inverse iteration converges fast near a shift.
- **13.09:** In what sense is Rayleigh quotient iteration like Newton?

### C. Error analysis

- **13.10:** A learner runs power iteration \(10\) steps on a matrix with \(|\lambda_2/\lambda_1|=0.99\) and claims convergence. Diagnose.
- **13.11:** A learner reports an eigenvalue to \(16\) digits from a non-normal matrix whose eigenvalues move \(10^{6}\) under \(10^{-16}\) perturbations. Correct the claim.

### D. Applications

- **13.12:** A vibration mode shape is the dominant eigenvector of a stiffness matrix. Which iteration finds it, and why is the sign irrelevant?
- **13.13:** PCA's first component is a dominant eigenvector of a covariance matrix. Rate depends on what?
- **13.14:** PageRank is a dominant eigenvector problem. Power iteration is used despite slow-ish rates — why acceptable?

### E. Transfer and review

- **13.15:** For \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\), show \(v=(1,1)\) is an eigenvector and give \(\lambda\).
- **13.16:** Rayleigh quotient of \(v_0=(1,0)\) for this \(A\): value, and distance to \(\lambda_1=3\).
- **13.17:** If \(\sigma=\lambda_2\) exactly, what happens in inverse iteration, and why is that useful?
- **13.18:** State the QR iteration \(A_{k+1}=RQ\) and why similarity preserves eigenvalues.
- **13.19:** Power iteration from a start orthogonal to \(v_1\): what happens in exact arithmetic? In floating point?

### F. Optional challenge

- **13.20:** Show that for symmetric \(A\) and unit \(v\), \(|v^TAv-\lambda_1|\le C\|v-v_1\|^2\) to second order, by expanding \(v=\sum c_i v_i\) with \(\sum c_i^2=1\). (Sketch-level proof acceptable.)

<!-- SOLUTIONS -->

**13.R1** \(\boxed{3}\) and \(\boxed{1}\), eigenvectors \((1,1)\), \((1,-1)\) directions.

**13.R2** \((3,4)/5=\boxed{(0.6,0.8)}\).

**13.R3** \(\boxed{\lambda}\).

**13.G1** \(Av_0=(1,2)\); normalised \(\boxed{(1,2)/\sqrt5\approx(0.447,0.894)}\).

**13.G2** \(\rho=v^TAv=2\cdot\tfrac12+2\cdot\tfrac12+2\cdot\tfrac12+2\cdot\tfrac12\) — cleaner: \(Av=(3,3)/\sqrt2\), \(v^TAv=\tfrac{3+3}{2}=\boxed{3}\) exactly.

**13.01** Eigenvalues of \(\operatorname{diag}(3,-1)\) are \(\boxed{3,\ -1}\).

**13.02** \(A(1,0)=(4,0)\), normalised \(\boxed{(1,0)}\) (already the eigenvector).

**13.03** \(\rho(v)=\boxed{v^TAv/v^Tv}\).

**13.04** Rate \(\boxed{|\lambda_2/\lambda_1|}\) per step for the vector; the Rayleigh quotient converges with the square of that error (symmetric case).

**13.05** The eigenvalue \(\boxed{\text{nearest }\sigma}\), whose reciprocal dominates \(A-\sigma I\) inverted.

**13.06** To prevent overflow/underflow: components grow like \(|\lambda_1|^k\); only direction carries information.

**13.07** With \(\lambda_2=-\lambda_1\), iterates oscillate between the two eigendirections' combination without settling; no single dominant direction exists for the normalised sequence.

**13.08** Eigenvalues of \((A-\sigma I)^{-1}\) are \(1/(\lambda_i-\sigma)\); the target's reciprocal magnitude dwarfs the rest when \(\sigma\) is near \(\lambda\), so the ratio governing convergence is tiny.

**13.09** Both update a shift/estimate from the current approximation so errors improve superlinearly (Newton: quadratic; RQI symmetric: cubic, stated), and both are local methods needing a decent start.

**13.10** Rate \(0.99\) needs \(\approx\log(10^{-6})/\log(0.99)\approx1374\) steps for six digits. Ten steps leave error \(\approx0.9\) of the start. Slow ratio, not a bug.

**13.11** Eigenvalue conditioning caps attainable digits: sensitivity \(10^{6}\) turns \(10^{-16}\) data noise into \(10^{-10}\) eigenvalue error. At most about ten digits are meaningful regardless of the algorithm.

**13.12** Power iteration (dominant mode often wanted for fundamental vibration). Sign is irrelevant because \(v\) and \(-v\) describe the same mode shape.

**13.13** On the gap ratio \(|\lambda_2/\lambda_1|\) of the covariance spectrum: a dominant first component (large explained-variance share) converges fast.

**13.14** The matrix is (essentially) stochastic with dominant eigenvalue \(1\) and a usable gap; each step is a cheap sparse product, and moderate accuracy suffices for ranking.

**13.15** \(A(1,1)=(3,3)=3(1,1)\): \(\boxed{\lambda=3}\).

**13.16** \(\rho(v_0)=2\) (since \(v_0^TAv_0=2\)); distance to \(3\) is \(\boxed{1}\) — poor, because \(v_0\) is far from \((1,1)/\sqrt2\) (angle \(45^\circ\)).

**13.17** \(A-\sigma I\) is singular; the solve blows up along the eigenvector for \(\lambda_2\) (in floating point, huge in that direction). Normalising the result recovers the eigenvector — failure converted to method.

**13.18** \(A_k=Q_kR_k\), \(A_{k+1}=R_kQ_k=Q_k^TA_kQ_k\); similarity preserves eigenvalues (and Jordan structure). Iterates approach quasi-triangular Schur form.

**13.19** Exact arithmetic: the \(v_1\) component stays \(0\), so iteration converges to \(v_2\) instead. Floating point: rounding injects a \(v_1\) component \(\sim\varepsilon\), which then grows by \(|\lambda_1/\lambda_2|\) per step and eventually takes over.

**13.20** Expand \(v=\sum c_iv_i\) orthonormal eigenbasis, \(\sum c_i^2=1\). \(\rho=\sum\lambda_i c_i^2=\lambda_1-\sum_{i\ge2}(\lambda_1-\lambda_i)c_i^2\). The deviation is a weighted sum of \(c_i^2\ (i\ge2)\), i.e. \(O(\|v-c_1v_1\|^2)\): second order. ∎ (Sketch.)
