# 16. Reliability: Verification, Validation, and Professional Practice

**Starting point:** All methods of Chapters 1–15, each with its assumptions and failure modes.

**Destination:** Decide whether to trust a computation: verify the code, validate the model, scale the problem, and report with reproducibility.

## Readiness check

- **16.R1:** Distinguish "solving the equations right" from "solving the right equations" (verification vs validation).
- **16.R2:** A residual is \(10^{-12}\) but \(\kappa=10^{9}\). Bound the relative error.
- **16.R3:** Name one test problem with a known exact answer for quadrature.

## 16.1 Verification and validation

**Verification** asks whether the computation correctly solves the mathematical problem as posed ("solving the equations right"). **Validation** asks whether the equations represent reality ("solving the right equations"). Conflating them hides two independent failure modes: a verified solver for a wrong model produces precise nonsense; a validated model with a buggy solver produces lucky noise.

Verification tools:

- **Known-answer tests:** problems with exact solutions (integrate \(e^x\), solve \(\operatorname{diag}(1,1000)x=b\), root \(\sqrt2\)).
- **Manufactured solutions:** invent an exact solution \(u^\ast\), derive the forcing/data it implies, and check the code reproduces \(u^\ast\). This tests every term of the implementation.
- **Convergence studies:** refine \(h\) and confirm the observed order matches theory (Chapters 7–9). A wrong order is the loudest possible bug alarm — it fired in this book's own Chapter 8 draft exercises and is checked by the accompanying QC suite.
- **Invariants:** residuals, conservation laws, orthogonality (Chapter 12), bracketing (Chapters 3–4).

Validation tools are empirical: compare predictions against held-out measurements, quantify input uncertainty propagation (Chapter 1 conditioning), and state the model's domain of applicability. Extrapolation beyond validated range is speculation (Chapter 6), however verified the code.

:::figure verification-pipeline
Verification (does the code solve these equations?) precedes validation (are these the right equations?). Known-answer tests, manufactured solutions, and order studies attack the code; held-out data attack the model. Both gates must pass.

:::

## 16.2 Scaling, units, and stability

**Scaling:** physical variables with wildly different magnitudes (\(x\sim10^{6}\), \(y\sim10^{-6}\)) wreck pivoting choices, stopping tests, and conditioning \(\kappa\). Non-dimensionalise or rescale variables to \(O(1)\) before computing; use tolerances mixing absolute and relative parts (Chapter 2). **Units:** carry them through every formula — a step size \(h\) in metres and a tolerance in seconds cannot be compared, and unit mismatches are a classic silent bug. **Stability:** distinguish *algorithmic* stability (backward stability, Chapter 10; CG's finite-precision drift, Chapter 11) from *physical* stability (does the modelled system amplify perturbations?). An unstable physical problem needs accurate data more than a clever algorithm.

### Worked example: a scaling repair

Solve \(\operatorname{diag}(10^{6},10^{-6})x=(10^{6},10^{-6})\): exact \(x=(1,1)\). Unscaled, residuals \(\|r\|_\infty<10^{-9}\) look converged while the second component could be off by \(10^{-3}\). Rescale the second equation by \(10^{6}\): \(\operatorname{diag}(10^{6},1)\), residuals now comparable across components, and relative tests meaningful. Same mathematics, honest arithmetic.

## 16.3 The method-choice table

| Problem | First choice | Watch out for |
|---|---|---|
| Root, bracket known | Bisection/hybrid | Discontinuity; even multiplicity |
| Root, derivative cheap | Newton safeguarded | Small \(f'\); cycles; multiple roots |
| Smooth integral | Simpson/Gauss composite | Singularities; roundoff floor |
| High-dim integral | Monte Carlo | Variance; error bars |
| Dense linear system | LU + partial pivoting | \(\kappa\); digit budget |
| Sparse/iterative | GS/CG (SPD) | \(\rho(T)\); preconditioning |
| Data fit | Least squares (QR) | Overfit; outliers; \(\kappa^2\) |
| Eigen dominant | Power/Rayleigh | Gap ratio near 1 (slow) |
| Smooth minimisation | BFGS / Newton | Local vs global; convexity |
| Constrained | KKT-aware solver/interior point | Penalty conditioning |

## 16.4 Reproducibility and reporting

A publishable numerical result records: the mathematical problem (including units and scaling), the method and its parameters (tolerance, step rule, max iterations), test evidence (known-answer and order checks), the error statement (bound or estimate, and which), and the software environment (versions, seeds for Monte Carlo). Randomised methods must fix and report seeds; parallel reductions must note that summation order can move last digits (Chapter 1). If a result cannot be recomputed from the record, it has not been reported — it has been asserted.

:::figure manufactured-solution
Manufactured-solution testing: choose the answer first, compute the data it implies, run the code, and compare. Every term of the discretisation is exercised, and the observed convergence order is the verdict.

:::

### Guided practice

- **16.G1:** From a residual \(10^{-12}\) with \(\kappa=10^{9}\), bound relative error. (Same pattern as 16.R2 — state the rule.)
- **16.G2:** Choose a method + one verification test for: integral of a peaked smooth function on \([0,1]\) to \(10^{-10}\).

## Chapter summary

Verify (known answers, manufactured solutions, order studies, invariants) and validate (held-out data, applicability domain) are separate gates. Scale variables and carry units; separate algorithmic from physical stability. Report problem, method, parameters, tests, error statement, and environment. When in doubt, the table above is the synthesis of this book — and its "watch out for" column is the part to read twice.

## Independent exercises

### A. Fluency

- **16.01:** Define verification in one sentence.
- **16.02:** Define validation in one sentence.
- **16.03:** Residual \(10^{-13}\), \(\kappa=10^{7}\): relative error bound?
- **16.04:** Why non-dimensionalise before solving?
- **16.05:** Name two verification tools.
- **16.06:** What must a Monte Carlo report include beyond the estimate?

### B. Understanding

- **16.07:** Why can a verified code still produce wrong physics?
- **16.08:** Why does a wrong observed convergence order indicate a bug (or broken assumption)?
- **16.09:** Distinguish algorithmic from physical stability with an example each.

### C. Error analysis

- **16.10:** A team reports \(16\) digits for every output of an ill-conditioned (\(\kappa=10^{12}\)) solve. Correct the reporting.
- **16.11:** A convergence study shows order \(1\) where theory promises \(2\), on a smooth problem. List the suspects in order.

### D. Applications

- **16.12:** Design a manufactured-solution test for a trapezoid integrator: pick \(u^\ast\), compute the exact integral, state the check.
- **16.13:** A climate model's grid refinement changes the answer by \(5\%\) each halving at order \(2\). Estimate the error at the finest grid.
- **16.14:** Choose a solver for a \(10^{5}\)-unknown SPD sparse system and justify via the table.

### E. Transfer and review

- **16.15:** Apply the Section 16.3 table: root of \(\cos x=x\) with bracket \([0,1]\) known — method and watch-out?
- **16.16:** A result is reproducible bit-for-bit on one machine but changes in the fourth digit on another. Which chapter's lesson explains this, and what does it imply about reported digits?
- **16.17:** Write the six-item reproducibility record for a Monte Carlo integral.
- **16.18:** Scaling repair: rewrite \(\operatorname{diag}(10^{6},10^{-6})x=b\) so both rows are \(O(1)\), and state the new \(\kappa_\infty\).
- **16.19:** When is it professional to refuse to report a number? Give two situations.

### F. Optional challenge

- **16.20:** A solver passes all known-answer tests but its manufactured-solution order is \(1\) instead of \(2\) on a sub-test. Argue why it must not be trusted for production accuracy claims, referencing Sections 16.1–16.2.

<!-- SOLUTIONS -->

**16.R1** Verification: solving the equations right. Validation: solving the right equations (model matches reality).

**16.R2** Relative error \(\le\kappa\times10^{-12}=\boxed{10^{-3}}\): three digits, not twelve.

**16.R3** e.g. \(\int_0^1e^xdx=e-1\), or \(\int_0^2x^2dx=8/3\).

**16.G1** \(\boxed{10^{-3}}\) by the same rule (error \(\le\kappa\cdot\)relative residual).

**16.G2** Composite Simpson/Gauss with refinement study: verify observed order \(4\) (or Gauss exactness order) against a known-answer integral (\(e^x\)) at the same tolerance, then report error estimate from the last refinement difference.

**16.01** Verification confirms the code correctly solves the mathematical problem as posed.

**16.02** Validation confirms the mathematical problem adequately represents the real system.

**16.03** \(\le10^{7}\cdot10^{-13}=\boxed{10^{-6}}\).

**16.04** To make tolerances, pivoting, and residuals comparable across components; unscaled problems hide componentwise errors behind large-magnitude rows.

**16.05** Any two of: known-answer tests; manufactured solutions; convergence-order studies; invariant/residual checks.

**16.06** The standard error (error bar), sample size/distribution, and seed — the estimate alone overclaims precision.

**16.07** Verification says nothing about the model: a perfectly verified solver of the wrong equations yields precise, wrong predictions (validation failure).

**16.08** Observed order below theory means either the code is wrong or the smoothness/hypothesis assumptions fail where the method is applied; both must be resolved before trusting digits.

**16.09** Algorithmic: backward stability of pivoted elimination (Chapter 10). Physical: a chaotic/unstable ODE amplifies data perturbations regardless of algorithm (Chapter 1 conditioning).

**16.10** With \(\kappa=10^{12}\), double precision certifies at most about \(\boxed{4}\) significant digits. Report \(4\) digits with an error statement, not \(16\) printed digits.

**16.11** Suspects: (1) code bug (e.g. wrong weights/indexing); (2) boundary/singularity assumption broken; (3) error measured against a wrong exact value; (4) roundoff floor reached (refining into noise). Check in that order — bug first is cheapest to exclude via known-answer tests.

**16.12** Pick \(u^\ast(x)=e^x\) on \([0,1]\): exact integral \(e-1\). Run trapezoid at \(n=10,20,40\); require errors \(\to0\) with ratio \(\approx4\) per doubling (order \(2\)). Any other pattern fails the test.

**16.13** Order \(2\): error at finest grid \(\approx\) change from previous refinement \(\times\frac{1}{2^2-1}=\frac{5\%}{3}\approx\boxed{1.7\%}\) (Richardson estimate).

**16.14** CG (SPD, sparse): \(O(\text{nnz})\) per step, no dense \(O(n^3)\); monitor residuals; precondition if \(\kappa\) is large. Gauss–Seidel also converges for SPD but typically slower.

**16.15** Safeguarded Newton/secant inside the bracket, or bisection fallback: watch discontinuous derivatives (here smooth, so Newton from \(0.5\) is safe; bracket certifies throughout).

**16.16** Chapter 1 (rounding/summation order) plus conditioning: if \(\kappa\) is large enough that \(10^{-16}\) perturbations move the fourth digit, cross-machine differences at that level are expected — report at most three reliable digits with an uncertainty statement.

**16.17** Problem \(+\), integrand/data; method (sampling distribution, \(N\)); seed and RNG; estimator formula; standard error; verification evidence (known-answer test at same \(N\) scaling). Any six-item record covering these is acceptable.

**16.18** Multiply row 2 by \(10^{6}\): \(\operatorname{diag}(10^{6},1)\); \(\kappa_\infty=10^{6}\) still (scaling *rows* of a diagonal system does not change \(\kappa\) — it changes residual comparability; to reduce \(\kappa\) rescale *variables*, e.g. \(y=10^{6}x_2\)). Honest statement: row scaling fixes the stopping test, variable scaling fixes \(\kappa\).

**16.19** (i) Conditioning makes the requested accuracy unattainable from the data (report the attainable digits instead, or refuse the precision claim). (ii) Extrapolation beyond validated range with no physical bound (Chapter 6). Reporting a number in either case misleads.

**16.20** Known-answer tests can pass on smooth/low-order cases while a sub-test's wrong order proves a term is discretised incorrectly (verification failure) or applied outside its assumptions. Production accuracy claims rest on the promised order; without it, error estimates (Richardson, tolerance allocation) are unfounded. Fix the bug or the assumption first — scaling (16.2) and hypothesis checks (16.1) distinguish the two.
