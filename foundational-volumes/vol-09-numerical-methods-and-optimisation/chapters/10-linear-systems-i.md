# 10. Linear Systems I: Elimination, Pivoting, and Conditioning

**Starting point:** Matrices, determinants, and Gaussian elimination from Volume 5.

**Destination:** Solve \(Ax=b\) by elimination with partial pivoting and LU factorisation, count operations, and separate residual from error via conditioning.

## Readiness check

- **10.R1:** Solve \(x+y=5,\ x-y=1\).
- **10.R2:** What is \(\|A\|_\infty\) (maximum absolute row sum) for \(A=\begin{pmatrix}1&2\\3&4\end{pmatrix}\)?
- **10.R3:** Compute \(\det\begin{pmatrix}1&1\\1&1+\varepsilon\end{pmatrix}\).

## 10.1 Gaussian elimination

Elimination uses row operations (which preserve the solution set) to reach upper-triangular form \(Ux=Pb\) (with row interchanges recorded in \(P\)), then back substitution reads off \(x\). For \(n\) unknowns the operation count is \(\sum_{k}O((n-k)^2)=O(n^3)\); precisely, about \(n^3/3\) multiplications for the elimination phase plus \(n^2\) for the triangular solve. Cubic growth is why matrix factorisation (below) is separated from solving: factor once at \(O(n^3)\), then each additional right-hand side costs \(O(n^2)\).

### Worked example: a \(3\times3\) system

\[
\begin{cases}
x+y+z=6\\
2x-y+z=3\\
x+2y-z=2
\end{cases}
\qquad\Longrightarrow\qquad x=1,\ y=2,\ z=3,
\]

as substitution confirms: \(1+2+3=6\); \(2-2+3=3\); \(1+4-3=2\).

## 10.2 Pivoting: small multipliers, please

Elimination divides by the pivot \(a_{kk}\). If the pivot is tiny, multipliers explode and rounding destroys the result — even when the system itself is harmless.

### Worked example: the \(\varepsilon\) system

\[
10^{-20}x+y=1,\qquad x+y=2\qquad(\text{exact solution }x\approx1,\ y\approx1).
\]

Without pivoting, the multiplier is \(1/10^{-20}=10^{20}\); subtracting \(10^{20}\) times the first row from the second gives \((1-10^{20})y=2-10^{20}\), i.e. \(y=1\) after rounding \(10^{20}-1=10^{20}\) in floating point — and back substitution then gives \(x=(1-y)/10^{-20}=0\). Catastrophic. With **partial pivoting** (swap the largest-magnitude entry in the column into the pivot position), the multiplier is \(10^{-20}\) and the answer is correct to full precision. Partial pivoting is not optional polish; it is the algorithm.

:::figure pivot-magnitudes
In column \(1\) the entries are \(10^{-20}\) and \(1\). Partial pivoting selects \(1\) as pivot, keeping multipliers bounded by \(1\) in magnitude. Without the swap, the elimination multiplier is \(10^{20}\) and the second row's information is rounded away.

:::

## 10.3 LU factorisation

Recording the multipliers used (with row swaps) gives \(PA=LU\), where \(L\) is unit lower-triangular and \(U\) upper-triangular. The factorisation is the expensive part; solving \(Ly=Pb\) then \(Ux=y\) is cheap. The worked \(3\times3\) system factors (with partial pivoting the diagonal pivots of \(U\) are \(2, \tfrac52, \tfrac75\)) — the *existence* theorem is what matters here: \(PA=LU\) always exists with partial pivoting (stated without proof), and for symmetric positive definite \(A\) no pivoting is needed and \(L\) is Cholesky's factor (Chapter 11).

## 10.4 Residual versus error, and conditioning

For a computed \(\hat x\), the **residual** is \(r=b-A\hat x\) (small residual = the equations are nearly satisfied *as computed*). The **error** is \(\hat x-x\). They are linked by \(A(\hat x-x)=-r\), whence, in any consistent norm,

\[
\frac{\|\hat x-x\|}{\|x\|}\le\kappa(A)\,\frac{\|r\|}{\|b\|},
\qquad \kappa(A)=\|A\|\,\|A^{-1}\|.
\]

**Condition number** \(\kappa(A)\ge1\) measures problem sensitivity: data perturbations of relative size \(\delta\) can move the solution by \(\kappa\delta\) relatively. \(\kappa=1\) for orthogonal/scalar systems; \(\kappa\approx748\) (\(\infty\)-norm) for the \(3\times3\) Hilbert matrix — already mediocre digits; \(\kappa\approx4\times10^{8}\) for \(\begin{pmatrix}1&1\\1&1+10^{-8}\end{pmatrix}\) — double precision promises at most about eight digits, and a solver printing sixteen is inventing them.

### Worked example: small residual, large error

Let \(A=\begin{pmatrix}1&1\\1&1+10^{-8}\end{pmatrix}\), \(b=(2,\ 2+10^{-8})\), exact \(x=(1,1)\). The perturbed \(\hat x=(1+10^{-4},\,1-10^{-4})\) has residual \(r=b-A\hat x\): first component \(2-2=0\) exactly; second \((2+10^{-8})-\bigl[(1)(1+10^{-4})+(1+10^{-8})(1-10^{-4})\bigr]=10^{-8}-(10^{-8}-10^{-12})=10^{-12}\) — residual \(\sim10^{-12}\) while the error is \(10^{-4}\). Residual smallness certifies accuracy only through \(\kappa\).

:::figure condition-ellipse
A matrix with large condition number maps the unit circle to a thin ellipse: directions along the long axis are amplified, along the short axis barely moved. Inverting it amplifies errors along the short axis enormously — that amplification is \(\kappa\).

:::

## 10.5 Growth, stability, and honesty

Elimination with partial pivoting is **backward stable** (stated without proof): the computed \(\hat x\) exactly solves a slightly perturbed system \(A+\delta A\). Practical consequence: the forward error is governed by conditioning, not by cumulative blunders, *except* in rare growth-factor pathologies. Complete pivoting and iterative refinement are refinements beyond this book's scope (named, not developed). What is in scope: always pivot, always compute the residual, and never quote more digits than \(\kappa\) allows.

### Guided practice

- **10.G1:** Solve \(2x+y=5,\ x+3y=10\) by elimination.
- **10.G2:** Compute \(\kappa_\infty\) for \(A=\operatorname{diag}(1,1000)\).

## Chapter summary

Elimination with partial pivoting is \(O(n^3)\); LU separates factorisation from cheap solves. Residual and error are different quantities joined by the condition number \(\kappa(A)=\|A\|\|A^{-1}\|\): small residual guarantees small error only when \(\kappa\) is modest. Pivoting is mandatory; digit claims must respect \(\kappa\).

## Independent exercises

### A. Fluency

- **10.01:** Solve \(x+2y=7,\ 3x-y=2\).
- **10.02:** \(\|A\|_\infty\) for \(\begin{pmatrix}2&-1\\1&3\end{pmatrix}\).
- **10.03:** Operation count order for dense elimination in \(n\).
- **10.04:** With an \(LU\) factorisation stored, cost of one extra right-hand side: order?
- **10.05:** In the \(\varepsilon\) system, why does partial pivoting swap rows?
- **10.06:** Residual definition for computed \(\hat x\).

### B. Understanding

- **10.07:** Distinguish residual from error, with the inequality that joins them.
- **10.08:** Why can \(\kappa(A)<1\) never happen (for consistent norms)?
- **10.09:** Explain backward stability in one sentence, and its consequence.

### C. Error analysis

- **10.10:** A solver returns residual \(10^{-14}\) and claims \(14\) correct digits, but \(\kappa(A)=10^{10}\). Correct the claim.
- **10.11:** Elimination without pivoting on the \(\varepsilon\) system returns \(x=0\). Diagnose the step that destroyed information.

### D. Applications

- **10.12:** A \(10^{6}\)-unknown sparse system is posed. Why is dense elimination the wrong tool even though \(O(n^3)\) is "only" cubic? (Order-of-magnitude answer.)
- **10.13:** Many right-hand sides share one \(A\). Which structure exploits this, and what does it save?
- **10.14:** Hilbert's \(3\times3\) matrix has \(\kappa_\infty\approx748\). Data accurate to \(10^{-16}\): how many digits can the solution carry?

### E. Transfer and review

- **10.15:** Verify \((1,2,3)\) solves the Section 10.1 system and compute its residual.
- **10.16:** Compute \(\kappa_\infty\) of \(\begin{pmatrix}1&1\\1&1+10^{-8}\end{pmatrix}\) approximately (entries of \(A^{-1}\) are \(\sim10^{8}\)).
- **10.17:** Show the multiplier with partial pivoting is at most \(1\) in magnitude.
- **10.18:** Why does row scaling not change the exact solution but can change pivoting? (One or two sentences.)
- **10.19:** A computed solution has relative residual \(10^{-15}\) and \(\kappa=10^{6}\). Bound the relative error.

### F. Optional challenge

- **10.20:** For \(A=\operatorname{diag}(1,10^{-6})\), compute \(\kappa_2=\kappa_\infty\) and interpret: what does it do to solution components?

<!-- SOLUTIONS -->

**10.R1** Adding: \(2x=6\); \(\boxed{x=3,\ y=2}\).

**10.R2** Row sums \(3,7\): \(\boxed{7}\).

**10.R3** \(\det=\boxed{\varepsilon}\) (nonsingular but ill-conditioned, §10.4).

**10.G1** Eliminate: second\(-\tfrac12\)first: \((3-\tfrac12)y=10-\tfrac52\), \(y=3\); then \(x=(5-3)/2=\boxed{1}\). Solution \(\boxed{(1,3)}\).

**10.G2** \(\|A\|_\infty=1000\), \(\|A^{-1}\|_\infty=1\), \(\kappa=\boxed{1000}\).

**10.01** From the first equation \(x=7-2y\); substitute: \(3(7-2y)-y=2\Rightarrow21-7y=2\Rightarrow y=19/7\), \(x=7-38/7=11/7\). \(\boxed{x=11/7,\ y=19/7}\) (check: \(11/7+38/7=7\), \(33/7-19/7=2\)).

**10.02** Row sums \(3,4\): \(\boxed{4}\).

**10.03** \(\boxed{O(n^3)}\) (about \(n^3/3\) multiplications for elimination).

**10.04** \(\boxed{O(n^2)}\) per solve (two triangular solves).

**10.05** Column entries \(10^{-20}\) (row 1) and \(1\) (row 2): partial pivoting brings the \(1\) to the pivot, keeping the multiplier \(\le1\).

**10.06** \(r=b-A\hat x\).

**10.07** Residual measures equation satisfaction; error measures distance to the true solution. \(\|\hat x-x\|/\|x\|\le\kappa(A)\|r\|/\|b\|\).

**10.08** \(\kappa=\|A\|\|A^{-1}\|\ge\|AA^{-1}\|=\|I\|=1\) by submultiplicativity.

**10.09** The computed solution exactly satisfies a nearby system; hence forward error is governed by conditioning \(\kappa\), not by accumulated algorithmic blunders.

**10.10** Relative error can be as large as \(\kappa\times10^{-14}=10^{-4}\): at most about \(\boxed{4}\) reliable digits are guaranteed by that residual.

**10.11** The multiplier \(10^{20}\) step: forming \(1-10^{20}\) rounds to \(-10^{20}\), erasing the second row's distinguishing information; back substitution then forces \(x=0\).

**10.12** \(n=10^{6}\) gives \(n^{3}=10^{18}\) operations and \(n^{2}=10^{12}\) stored entries (about \(8\) TB in doubles) — both absurd. Dense methods assume \(n\) in the low thousands at most; sparse/iterative methods (Chapter 11) exploit structure.

**10.13** \(LU\) (or \(PA=LU\)) factorisation: factor once \(O(n^3)\), solve each right-hand side in \(O(n^2)\).

**10.14** Relative error up to \(\kappa\cdot10^{-16}\approx7.5\times10^{-14}\): about \(\boxed{13}\) digits survive (of sixteen).

**10.15** Substitution: \(6,3,2\) matched, so residual \(\boxed{0}\) (exact solution).

**10.16** \(A^{-1}=\frac1{10^{-8}}\begin{pmatrix}1+10^{-8}&-1\\-1&1\end{pmatrix}\), \(\|A^{-1}\|_\infty\approx2\times10^{8}\), \(\|A\|_\infty\approx2\): \(\kappa\approx\boxed{4\times10^{8}}\).

**10.17** Partial pivoting chooses the largest column entry as pivot, so every multiplier \(|a_{ik}/a_{kk}|\le1\).

**10.18** Scaling a row scales both sides of that equation, leaving solutions unchanged. But pivot selection compares magnitudes across rows, so scaling changes which entry is "largest" — hence scaled pivoting strategies exist.

**10.19** Relative error \(\le\kappa\cdot10^{-15}=\boxed{10^{-9}}\).

**10.20** \(\|A\|=1\), \(\|A^{-1}\|=10^{6}\), \(\kappa=\boxed{10^{6}}\). The second component of \(b\) is amplified \(10^{6}\)-fold into \(x_2=b_2/10^{-6}\): data noise \(10^{-16}\) in \(b_2\) becomes \(10^{-10}\) in \(x_2\).
