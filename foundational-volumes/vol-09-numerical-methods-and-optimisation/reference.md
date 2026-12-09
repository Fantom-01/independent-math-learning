# Quick Reference · Glossary and Symbols

## Errors and floating point

\[
\text{abs err}=|\hat x-x|,\qquad \text{rel err}=\frac{|\hat x-x|}{|x|},\qquad
\varepsilon=2^{-52}\approx2.22\times10^{-16}.
\]

Rounding to 53 binary digits: relative error \(\le2^{-53}\). Cancellation: absolute errors of operands survive subtraction. Relative condition number \(\kappa_f=|xf'/f|\).

## Convergence

Linear: \(e_{k+1}\approx\rho e_k\), \(0<\rho<1\). Order \(p\): \(e_{k+1}\approx Ce_k^p\). Bisection: rate \(1/2\). Contraction \(\|g'\|\le L<1\): \(|x_k-x^\ast|\le\frac{L^k}{1-L}|x_1-x_0|\), a-posteriori \(\le\frac{L}{1-L}|x_k-x_{k-1}|\).

## Roots

Newton: \(x_{k+1}=x_k-f/f'\), \(e_{k+1}\approx\frac{f''(x^\ast)}{2f'(x^\ast)}e_k^2\) (simple root, local). Multiplicity \(m\): rate \((m-1)/m\). Secant order \(\varphi\approx1.618\) (stated). Bracket width certifies error; residual certifies only through \(|f'|\).

## Interpolation

Lagrange: \(p=\sum y_i\ell_i\). Newton: divided differences \(f[x_0,\dots,x_k]\). Error: \(\frac{f^{(n+1)}(\xi)}{(n+1)!}\prod(x-x_i)\). Piecewise linear: \(O(h^2)\), bound \(\frac{h^2}{8}\max|f''|\). Cubic spline: \(C^2\), clamped \(O(h^4)\) (stated). Chebyshev nodes on \([-1,1]\). Extrapolation: uncontrolled.

## Differentiation

Forward: \(O(h)\). Central: \(\frac{f(x+h)-f(x-h)}{2h}=f'+\frac{h^2}{6}f'''+O(h^4)\). Roundoff \(\sim\varepsilon/h\); optimal \(h\sim\varepsilon^{1/3}\), best \(\sim\varepsilon^{2/3}\) (central). Second difference: \(f''+\frac{h^2}{12}f^{(4)}\), roundoff \(\sim\varepsilon/h^2\). Richardson: \((4D(h/2)-D(h))/3\).

## Integration

Trapezoid/midpoint \(O(h^2)\): \(|E_T|\le\frac{K_2(b-a)^3}{12n^2}\), \(|E_M|\le\frac{K_2(b-a)^3}{24n^2}\). Simpson \(O(h^4)\), exact for cubics: \(|E_S|\le\frac{K_4(b-a)^5}{180n^4}\). Panelwise \(S=(2M+T)/3\) (\(M\): panel midpoint, \(T\): single-panel trapezoid). Gauss \(n\)-point: degree \(2n-1\); 2-point on \([-1,1]\): \(\pm1/\sqrt3\), weights \(1\). Monte Carlo: error \(\sigma/\sqrt N\) (standard error), dimension-free.

## Linear systems

Elimination \(O(n^3)\); \(LU\) solve \(O(n^2)\) per right-hand side. Residual \(r=b-A\hat x\); \(\frac{\|\hat x-x\|}{\|x\|}\le\kappa(A)\frac{\|r\|}{\|b\|}\), \(\kappa=\|A\|\|A^{-1}\|\ge1\). Partial pivoting: multipliers \(\le1\). Jacobi/Gauss–Seidel converge if strictly diagonally dominant (stated); GS converges for SPD (stated). CG (SPD): \(\le n\) exact steps (stated), Krylov minimisation.

## Least squares

Normal equations \(A^TAx=A^Tb\); \(\kappa(A^TA)=\kappa(A)^2\) — prefer QR: \(Rx=Q^Tb\). Residual orthogonal to \(\operatorname{col}(A)\). Overfitting: degree vs noise. Huber loss: robust (named).

## Eigenvalues

Power iteration rate \(|\lambda_2/\lambda_1|\). Rayleigh quotient \(\rho=v^TAv/v^Tv\) (symmetric: squared accuracy, stated). Inverse iteration targets nearest \(\sigma\). RQI cubic (symmetric, stated). QR: \(A_{k+1}=RQ\) similarity reduction (stated).

## Optimisation

Gradient descent on quadratics: \(\alpha<2/M\); \(\alpha^\ast=2/(m+M)\). Armijo sufficient decrease. Newton: \(x-H^{-1}\nabla f\). BFGS secant: \(B_{k+1}s_k=y_k\) (stated properties). Convex \(\Rightarrow\) local = global; first-order sufficient (labelled). KKT (necessary under qualification, labelled; sufficient under convexity, labelled): feasibility, stationarity, \(\mu_i\ge0\), \(\mu_ig_i=0\). Penalty: conditioning \(\sim\rho\). LP: optima at vertices (stated); duality certificates (stated).

## Glossary

- **Truncation error:** from replacing an infinite process by finitely many steps.
- **Rounding error:** from storing numbers in finite precision.
- **Condition number:** sensitivity of the answer to data perturbations.
- **Residual:** \(b-A\hat x\) (or \(f(\hat x)\)); equation satisfaction, not accuracy.
- **Backward stability:** computed answer exactly solves a nearby problem.
- **Order of convergence:** exponent \(p\) in \(e_{k+1}\approx Ce_k^p\).
- **Contraction:** Lipschitz constant \(<1\); errors shrink geometrically.
- **Overfitting:** fitting noise; training error falls, true error rises.
- **Verification:** code solves the posed equations correctly.
- **Validation:** posed equations represent the real system.

## Proof-status labels used

- **Proved or sketched:** an argument appears in the chapter (e.g. Newton error recursion via Taylor; a-posteriori contraction bound).
- **Used without full proof:** a standard theorem with hypotheses stated (IVT/MVT applications; CG termination; KKT necessity under qualification; spline order \(O(h^4)\); QR algorithm properties; BFGS properties; LP vertex theorem).
- **Numerical check:** a finite computation exhibits behaviour (orders from tables, failure exhibits); it does not prove a general claim.
- **Model assumption:** a formula or choice (penalty growth, extrapolation, loss function) whose validity is empirical.
