# 11. Linear Systems II: Iterative Methods and Conjugate Gradient

**Starting point:** Elimination, LU, residuals, and conditioning from Chapter 10.

**Destination:** Solve large systems by stationary iteration (Jacobi, Gauss–Seidel), state convergence guarantees, and explain the conjugate gradient idea for symmetric positive definite systems.

## Readiness check

- **11.R1:** Solve \(4x+y=6,\ x+3y=7\).
- **11.R2:** What does diagonally dominant mean for a \(2\times2\) matrix \(\begin{pmatrix}a&b\\c&d\end{pmatrix}\)?
- **11.R3:** Compute the spectral radius (largest absolute eigenvalue) of \(\begin{pmatrix}0&0.5\\0.5&0\end{pmatrix}\).

## 11.1 Why iterate?

Chapter 10 eliminates densely: \(O(n^3)\) work, \(O(n^2)\) storage. For sparse systems from discretised PDEs, \(n\) can be \(10^{6}\) with only a handful of nonzeros per row. Iterative methods use only matrix–vector products with the stored sparse matrix, cost \(O(\text{nonzeros})\) per step, and converge to the solution rather than reaching it in finitely many steps. The bargain: cheap steps, convergence to be monitored (residuals again).

Write \(A=M-N\) and iterate \(Mx_{k+1}=Nx_k+b\). Diagonal splitting gives **Jacobi** (\(M=D\), diagonals of \(A\); all components updated simultaneously from the previous iterate) and **Gauss–Seidel** (\(M\) includes the strict lower triangle; newest values used immediately). Error propagates as \(e_{k+1}=T e_k\) with iteration matrix \(T=M^{-1}N\); convergence for every start is equivalent to spectral radius \(\rho(T)<1\) (theorem stated without proof).

### Worked example: Jacobi vs Gauss–Seidel

For \(4x+y=6,\ x+3y=7\) (solution \((1,2)\)) from \((0,0)\):

| Step | Jacobi | Gauss–Seidel |
|---|---|---|
| 1 | \((1.5,\ 2.3333)\) | \((1.5,\ 1.8333)\) |
| 2 | \((0.9167,\ 1.8333)\) | \((1.0417,\ 1.9861)\) |
| 3 | \((1.0417,\ 2.0278)\) | \((1.0035,\ 1.9988)\) |
| 4 | \((0.9931,\ 1.9861)\) | \((1.0003,\ 1.9999)\) |

Gauss–Seidel, reusing fresh values, converges roughly twice as fast here. (For symmetric positive definite \(A\), Gauss–Seidel always converges — theorem stated without proof; Jacobi can fail even then.)

:::figure jacobi-contraction
Jacobi iterates spiral toward \((1,2)\). Each update solves row by row for one variable holding the others at their previous values. The spiral tightens because the iteration matrix contracts (spectral radius \(<1\)).

:::

## 11.2 Convergence guarantees

**Theorem (stated without proof).** If \(A\) is strictly diagonally dominant (\(|a_{ii}|>\sum_{j\ne i}|a_{ij}|\) for all \(i\)), then Jacobi and Gauss–Seidel both converge, from any start. For symmetric positive definite \(A\), Gauss–Seidel converges. These cover most discretised elliptic problems, which is why iteration is a practical method and not a hope.

Failure is easy to manufacture: \(A=\begin{pmatrix}1&2\\2&1\end{pmatrix}\) gives Jacobi matrix \(\begin{pmatrix}0&-2\\-2&0\end{pmatrix}\) with \(\rho=2>1\); iterates diverge in alternating fashion. Checking dominance (cheap) before iterating is the professional habit.

```python
def gauss_seidel(A, b, x, tol=1e-10, max_iter=10000):
    n = len(b)
    for _ in range(max_iter):
        for i in range(n):
            s = b[i] - sum(A[i][j] * x[j] for j in range(n) if j != i)
            x[i] = s / A[i][i]
        if residual_norm(A, b, x) < tol:
            return x, True
    return x, False
```

## 11.3 Conjugate gradient: the idea

For symmetric positive definite \(A\), CG minimises the quadratic \(\phi(x)=\tfrac12x^TAx-b^Tx\) (whose minimiser solves \(Ax=b\)) over expanding **Krylov subspaces** \(\mathcal{K}_k=\operatorname{span}\{r_0,Ar_0,\dots,A^{k-1}r_0\}\), choosing conjugate ( \(A\)-orthogonal) search directions so no direction repeats work. In exact arithmetic CG terminates in at most \(n\) steps with the exact solution (theorem stated without proof); in practice it converges far sooner, at a rate governed by \(\kappa(A)\) (bound stated in references, not proved here). Finite-precision CG can lose conjugacy, so practical implementations restart or monitor the residual honestly. Preconditioning (Chapter 16 mentions) reshapes \(A\) to reduce \(\kappa\) before iterating.

:::figure cg-subspaces
Each CG step minimises over a Krylov subspace one dimension larger than the last. The nested-subspace picture is the whole idea: optimal correction within everything the residual history can express.

:::

### Guided practice

- **11.G1:** One Jacobi step for the Section 11.1 system from \((1,1)\).
- **11.G2:** Is \(\begin{pmatrix}1&2\\2&1\end{pmatrix}\) diagonally dominant? What follows?

## Chapter summary

Splitting methods turn \(Ax=b\) into a fixed-point iteration; convergence is spectral-radius \(<1\), guaranteed by strict diagonal dominance (both methods) or symmetry plus positive definiteness (Gauss–Seidel). CG minimises the associated quadratic over Krylov subspaces with conjugate directions, terminating in \(\le n\) exact steps (stated). Cheap sparse steps and honest residual monitoring are the practical virtues.

## Independent exercises

### A. Fluency

- **11.01:** One Gauss–Seidel step from \((0,0)\) for \(4x+y=6,\ x+3y=7\).
- **11.02:** Define strictly diagonally dominant.
- **11.03:** Jacobi update formula for row \(i\).
- **11.04:** Spectral radius of \(\begin{pmatrix}0&-2\\-2&0\end{pmatrix}\).
- **11.05:** What matrix class does CG require?
- **11.06:** Cost per Jacobi sweep in nonzeros.

### B. Understanding

- **11.07:** Why is Gauss–Seidel often faster than Jacobi? (One sentence.)
- **11.08:** Why does \(\rho(T)<1\) govern convergence for every start?
- **11.09:** What does CG minimise, and why does that solve \(Ax=b\)?

### C. Error analysis

- **11.10:** A learner iterates Jacobi on \(\begin{pmatrix}1&2\\2&1\end{pmatrix}\) for \(10^{5}\) steps and reports divergence as a bug. Diagnose.
- **11.11:** A learner stops Gauss–Seidel at step size \(<10^{-12}\) on an ill-conditioned system and claims \(12\) digits. Correct.

### D. Applications

- **11.12:** A heat-equation discretisation (\(n=10^{6}\), five nonzeros per row) is proposed for direct elimination. Estimate dense memory and contrast with iteration storage.
- **11.13:** Structural mechanics gives SPD \(A\). Which of {Jacobi, Gauss–Seidel, CG} are safe choices, and why?
- **11.14:** A refinement loop needs repeated solves with the same \(A\) but changing \(b\). Iterative vs LU: trade-off?

### E. Transfer and review

- **11.15:** Compute the Jacobi iteration matrix for \(\begin{pmatrix}4&1\\1&3\end{pmatrix}\) and its spectral radius.
- **11.16:** Show one Gauss–Seidel step from \((0,0)\) on Section 11.1's system equals the table's first row step 1.
- **11.17:** In exact arithmetic, why does CG need at most \(n\) steps? (Use conjugate directions.)
- **11.18:** Diagonal dominance of \(\begin{pmatrix}4&1\\1&3\end{pmatrix}\): check both rows.
- **11.19:** Why can finite-precision CG exceed \(n\) steps usefully, and what must still be monitored?

### F. Optional challenge

- **11.20:** For SPD \(2\times2\) with eigenvalues \(1\) and \(100\) (\(\kappa=100\)), explain qualitatively why CG's convergence is driven by \(\kappa\), referencing the \((\sqrt\kappa-1)/(\sqrt\kappa+1)\) rate factor (stated without proof).

<!-- SOLUTIONS -->

**11.R1** Multiply first by \(3\), subtract second \(\times1\) appropriately: \(11x=11\); \(\boxed{x=1,\ y=2}\).

**11.R2** \(|a|>|b|\) and \(|d|>|c|\) (strict).

**11.R3** Eigenvalues \(\pm0.5\); \(\rho=\boxed{0.5}\).

**11.G1** \(x=(6-1)/4=1.25\); \(y=(7-1)/3=2\) (Jacobi uses old \(x\) in the second): \(\boxed{(1.25,\ 2)}\).

**11.G2** No: \(|1|<|2|\) in both rows. Jacobi/Gauss–Seidel convergence is not guaranteed; indeed Jacobi diverges (\(T\) has \(\rho=2\)).

**11.01** \(x=6/4=1.5\); then \(y=(7-1.5)/3=\boxed{1.8333}\). Iterate \((1.5,1.8333)\).

**11.02** \(|a_{ii}|>\sum_{j\ne i}|a_{ij}|\) for every row \(i\).

**11.03** \(x_i^{(k+1)}=\bigl(b_i-\sum_{j\ne i}a_{ij}x_j^{(k)}\bigr)/a_{ii}\).

**11.04** Eigenvalues \(\pm2\); \(\rho=\boxed{2}\).

**11.05** \(\boxed{\text{Symmetric positive definite}}\).

**11.06** \(O(\text{nnz})\) — one pass over stored nonzeros per sweep.

**11.07** It reuses the newest components within the same sweep, roughly halving the effective iteration count (for SPD systems GS converges about twice as fast as Jacobi).

**11.08** \(e_k=T^k e_0\); \(T^k\to0\) for all \(e_0\) iff \(\rho(T)<1\) (stated theorem).

**11.09** CG minimises \(\phi(x)=\tfrac12x^TAx-b^Tx\) over Krylov subspaces; \(\nabla\phi=Ax-b\), so the minimiser solves \(Ax=b\).

**11.10** Not a bug: Jacobi's iteration matrix has \(\rho=2>1\) for this \(A\); errors double each sweep in alternating fashion. The matrix is not diagonally dominant; use direct or another method.

**11.11** Small steps under slow/ill-conditioned convergence do not certify small error (Chapter 2: error \(\approx\) step \(\times\rho/(1-\rho)\), and conditioning converts residuals to errors). Monitor the residual and \(\kappa\).

**11.12** Dense storage \(n^2=10^{12}\) doubles \(\approx8\) TB — impossible. Iteration stores only nonzeros (\(5\times10^{6}\) numbers) plus vectors.

**11.13** Gauss–Seidel (converges for SPD, theorem) and CG (designed for SPD). Jacobi is not guaranteed for SPD in general.

**11.14** LU: pay \(O(n^3)\) once, then \(O(n^2)\) per solve with a certificate (triangular solves). Iteration: cheap warm starts from the previous solution often make each re-solve fast, but each needs residual monitoring.

**11.15** \(T_J=-D^{-1}(L+U)=\begin{pmatrix}0&-1/4\\-1/3&0\end{pmatrix}\); eigenvalues \(\pm\sqrt{1/12}\approx\pm0.289\); \(\rho\approx\boxed{0.289<1}\): converges.

**11.16** First row: \(x=6/4=1.5\). Second uses new \(x\): \(y=(7-1.5)/3=1.8333\). Matches §11.1 table ✓.

**11.17** Conjugate directions are \(A\)-orthogonal, hence linearly independent; there are at most \(n\) of them, and minimising along each once reaches the global minimiser of \(\phi\) (exact statement without proof).

**11.18** Row 1: \(4>1\) ✓. Row 2: \(3>1\) ✓. Strictly diagonally dominant ⇒ both splittings converge.

**11.19** Rounding destroys exact conjugacy/orthogonality, so extra steps keep improving the iterate; the residual norm must still be monitored (and a backward-stable stopping test used) — termination in \(\le n\) steps is an exact-arithmetic statement.

**11.20** CG's error bound has per-step factor \(\approx(\sqrt\kappa-1)/(\sqrt\kappa+1)\): for \(\kappa=100\), factor \(9/11\approx0.82\), so error decays but slowly; larger \(\kappa\) pushes the factor toward \(1\). (Bound stated without proof; the practical moral: precondition.) ∎
