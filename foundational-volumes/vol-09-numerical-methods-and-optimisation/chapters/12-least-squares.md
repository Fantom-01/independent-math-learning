# 12. Least Squares and Data Fitting

**Starting point:** Linear systems (Chapters 10–11), interpolation (Chapters 5–6).

**Destination:** Fit models to overdetermined data by least squares, compute via normal equations or QR, and recognise conditioning and overfitting traps.

## Readiness check

- **12.R1:** For \(A=\begin{pmatrix}1\\1\end{pmatrix}\), compute \(A^TA\) and \(A^Tb\) symbolically (the normal equations \(A^TAx=A^Tb\) in miniature).
- **12.R2:** Minimise \((x-1)^2+(x-3)^2\) over \(x\).
- **12.R3:** What does orthogonal mean: \(\langle u,v\rangle=0\) expands to what for vectors?

## 12.1 Overdetermined systems have no exact solution

Data rarely satisfy a model exactly: often there are more equations than unknowns (\(m>n\)), and \(Ax=b\) is inconsistent. **Least squares** chooses \(x\) minimising \(\|Ax-b\|_2^2\): the closest point in the column space of \(A\) to \(b\). Geometrically, the residual \(b-Ax\) is orthogonal to every column of \(A\):

\[
A^T(Ax-b)=0\qquad\Longleftrightarrow\qquad A^TAx=A^Tb\quad\text{(normal equations).}
\]

If \(A\) has full column rank, \(A^TA\) is symmetric positive definite and the minimiser is unique (stated without proof; follows from the projection geometry). Normal equations are \(n\times n\) — small — but squaring \(A\) squares the condition number: \(\kappa(A^TA)=\kappa(A)^2\). Solving them by elimination can therefore square your error. QR factorisation avoids the squaring: with \(A=QR\) ( \(Q\) orthogonal columns, \(R\) upper triangular), least squares reduces to \(Rx=Q^Tb\), solved by back substitution. Prefer QR (or SVD) in production; use normal equations here for transparency on small, well-conditioned problems.

### Worked example: fitting a line

Data \((0,1),(1,2),(2,2),(3,4)\); model \(y=a+bx\), so \(A=\begin{pmatrix}1&0\\1&1\\1&2\\1&3\end{pmatrix}\), \(b=(1,2,2,4)^T\).

\[
A^TA=\begin{pmatrix}4&6\\6&14\end{pmatrix},\qquad A^Tb=\begin{pmatrix}9\\18\end{pmatrix}.
\]

Solving: determinant \(4\cdot14-36=20\); \(a=(14\cdot9-6\cdot18)/20=(126-108)/20=0.9\); \(b=(4\cdot18-6\cdot9)/20=(72-54)/20=0.9\). Fit: \(y=0.9+0.9x\). Residuals: \(1-0.9=0.1\); \(2-1.8=0.2\); \(2-2.7=-0.7\); \(4-3.6=0.4\). Sum of squares \(0.01+0.04+0.49+0.16=0.70\). Orthogonality check: residuals dotted with columns: with \(\mathbf1\): \(0.1+0.2-0.7+0.4=0\) ✓.

:::figure least-squares-line
The least-squares line balances residuals so no model direction can reduce the sum of squares: the residual vector is orthogonal to the column space. Vertical gaps are the residuals; their squares sum to \(0.70\) here.

:::

## 12.2 Polynomial fitting and overfitting

Fitting degree \(d\) to \(m\) points by least squares still interpolates the trend best in the \(L^2\) sense, but high degree on wide intervals reproduces Chapter 5's Vandermonde ill-conditioning (columns \(1,x,x^2,\dots\) become nearly parallel), and the fit chases noise: **overfitting**. Symptoms: tiny residuals at data points, wild oscillation between them, and disastrous extrapolation. Defences: keep degree low, centre and scale \(x\) (or use orthogonal polynomial/Chebyshev bases), hold out validation data, and prefer splines (Chapter 6) for local behaviour. Degree is a modelling choice with a bias–variance trade-off, not a dial to maximise.

:::figure overfitting-curves
Low-degree fits smooth noisy data; a high-degree interpolant through the same points matches every point and oscillates wildly between them. Zero residual at the data is a warning sign here, not a success.

:::

## 12.3 Robust alternatives (sketch)

Least squares' squared loss lets outliers dominate: one bad point drags the fit. **Robust regression** replaces squares by a loss growing more slowly (**Huber** loss is quadratic near zero, linear in the tails — named, not developed) and solves by iteratively reweighted least squares (IRLS). The trade: statistical efficiency under clean Gaussian noise for resistance to contamination. Always plot residuals; a single enormous residual is information about the data, not just the fit.

```python
def fit_line(xs, ys):
    n = len(xs)
    sx = sum(xs); sy = sum(ys)
    sxx = sum(x*x for x in xs); sxy = sum(x*y for x, y in zip(xs, ys))
    b = (n*sxy - sx*sy) / (n*sxx - sx*sx)
    a = (sy - b*sx) / n
    return a, b
```

### Guided practice

- **12.G1:** Fit \(y=a+bx\) to \((0,0),(1,1),(2,1)\) by normal equations.
- **12.G2:** For the Section 12.1 fit, verify orthogonality of residuals to the \(x\)-column.

## Chapter summary

Least squares projects \(b\) onto \(\operatorname{col}(A)\); the normal equations encode orthogonality but square the condition number, so QR is preferred in practice. Polynomial degree trades bias for variance and ill-conditioning; overfitting shows as perfect fits that oscillate. Robust losses resist outliers. Plot residuals, always.

## Independent exercises

### A. Fluency

- **12.01:** For \(A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}\), compute \(A^TA\).
- **12.02:** Minimise \((y_1-a)^2+(y_2-a)^2\) over \(a\) (constant fit).
- **12.03:** State the normal equations.
- **12.04:** Why is \(\kappa(A^TA)=\kappa(A)^2\) a practical problem?
- **12.05:** Residual vector for the constant fit in 12.02 when \(y=(2,4)\).
- **12.06:** What does \(QR\) give that normal equations do not?

### B. Understanding

- **12.07:** Explain least squares geometrically (projection).
- **12.08:** Why does squaring the condition number hurt more for large \(\kappa\)?
- **12.09:** Define overfitting for polynomial regression.

### C. Error analysis

- **12.10:** A learner fits degree \(12\) to \(13\) noisy points and reports near-zero residuals as success. Diagnose.
- **12.11:** A learner solves normal equations for a Vandermonde system with \(\kappa(A)=10^{9}\) and trusts \(16\) digits. Correct the digit budget.

### D. Applications

- **12.12:** Calibration: measured \((1,2.1),(2,3.9),(3,6.2)\) fit by \(y=bx\) (through origin). Find \(b\) by least squares.
- **12.13:** A sensor has one wild outlier among \(100\) points. Least squares vs Huber: expected behaviour?
- **12.14:** A degree-3 and a degree-9 polynomial both fit training data; the degree-9 has lower training error. Which do you trust for prediction, and what extra data settles it?

### E. Transfer and review

- **12.15:** Verify \(A^T(b-Ax)=0\) for the Section 12.1 fit in the second component.
- **12.16:** Show the constant-fit solution is the mean: minimise \(\sum(y_i-a)^2\).
- **12.17:** Centre \(x\) before fitting a quadratic: what ill-conditioning does centring remove?
- **12.18:** If \(A\) loses column rank, what happens to the normal equations and the minimiser?
- **12.19:** Compute residuals' sum of squares for 12.G1's fit.

### F. Optional challenge

- **12.20:** From \(A=QR\), derive \(Rx=Q^Tb\) for the least-squares solution. (Minimise \(\|QRx-b\|=\|Rx-Q^Tb\|\) using orthogonality; the component of \(b\) outside \(\operatorname{col}(Q)\) is constant.)

<!-- SOLUTIONS -->

**12.R1** \(A^TA=\boxed{2}\) (scalar), \(A^Tb=b_1+b_2\).

**12.R2** Derivative \(2(x-1)+2(x-3)=0\): \(x=\boxed{2}\) (mean).

**12.R3** \(\sum u_iv_i=0\).

**12.G1** \(A^TA=\begin{pmatrix}3&3\\3&5\end{pmatrix}\), \(A^Tb=(2,3)^T\). Determinant \(15-9=6\): \(a=(5\cdot2-3\cdot3)/6=1/6\); \(b=(3\cdot3-3\cdot2)/6=1/2\). Fit \(y=\boxed{1/6+x/2}\).

**12.G2** \(x\)-column \((0,1,2,3)\) dotted with residuals \((0.1,0.2,-0.7,0.4)\): \(0+0.2-1.4+1.2=\boxed{0}\) ✓.

**12.01** \(A^TA=\begin{pmatrix}3&3\\3&5\end{pmatrix}\).

**12.02** \(a=(y_1+y_2)/2\) (the mean).

**12.03** \(\boxed{A^TAx=A^Tb}\).

**12.04** Solving normal equations loses digits relative to \(A\): effective conditioning is squared, so \(\kappa=10^{8}\) becomes \(10^{16}\) — no digits survive in double precision.

**12.05** Mean \(3\); residuals \(\boxed{(-1,1)}\) (data minus fit).

**12.06** A triangular solve with condition number \(\kappa(A)\), not \(\kappa(A)^2\); plus orthogonal \(Q\) is backward stable.

**12.07** \(Ax\) ranges over \(\operatorname{col}(A)\); the minimiser is the projection of \(b\) onto that subspace, characterised by residual \(\perp\operatorname{col}(A)\).

**12.08** Digit loss is \(\log_{10}\kappa\): squaring doubles the digits lost. \(\kappa=10^{4}\) costs \(4\) digits directly but \(8\) via normal equations.

**12.09** Fitting noise features that do not generalise: training residual falls while test error rises, with oscillation between data points.

**12.10** Degree \(12\) through \(13\) points nearly interpolates: residuals \(\approx0\) by construction, but the polynomial oscillates between points (Runge-type) and amplifies noise. Zero training residual is overfitting, not accuracy.

**12.11** Normal equations face \(\kappa^2=10^{18}\): in double precision essentially no digits are certified. Use QR/SVD on a Chebyshev basis instead.

**12.12** Minimise \(\sum(y_i-bx_i)^2\): \(b=\sum x_iy_i/\sum x_i^2=(2.1+7.8+18.6)/(1+4+9)=28.5/14\approx\boxed{2.036}\).

**12.13** Least squares chases the outlier (squared loss); Huber downweights it (linear tail loss). The robust fit stays near the bulk.

**12.14** Trust the lower-degree fit unless held-out data say otherwise; training error always favours higher degree. Validation data (points not used in fitting) settle it.

**12.15** Second component: \(x\)-column \((0,1,2,3)\) dot residuals \((0.1,0.2,-0.7,0.4)\) \(=0.2-1.4+1.2=0\) ✓ (same computation as 12.G2).

**12.16** \(\frac{d}{da}\sum(y_i-a)^2=-2\sum(y_i-a)=0\Rightarrow a=\bar y\). ∎

**12.17** Powers of uncentred \(x\) are highly correlated (\(x\approx x^2\) behaviour over a positive range), making Vandermonde columns nearly parallel; centring (and scaling) decorrelates them and cuts \(\kappa\).

**12.18** \(A^TA\) becomes singular: infinitely many minimisers (or none unique). Minimum-norm solutions need SVD/pseudoinverse machinery (named).

**12.19** Fit \(1/6+x/2\): predictions \(1/6,2/3,7/6\); residuals \(-1/6,1/3,-1/6\); squares sum \(=1/36+1/9+1/36=\boxed{1/6}\).

**12.20** \(\|Ax-b\|^2=\|QRx-b\|^2=\|Rx-Q^Tb\|^2+\|b\|^2-\|Q^Tb\|^2\) (Pythagoras, \(Q\) orthogonal). The last terms are constant in \(x\), so minimise \(\|Rx-Q^Tb\|\): \(Rx=Q^Tb\), upper-triangular solve. ∎
