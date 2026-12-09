# 15. Systems of ODEs and Phase Portraits

**Starting point:** Second-order equations (Chapter 14, convertible to systems) and linear algebra from Volume 5.

**Destination:** Convert higher-order equations to first-order systems, solve constant-coefficient linear systems by eigendecomposition, and classify planar equilibria from eigenvalues with the trace–determinant picture.

## Readiness check

- **15.R1:** Eigenvalues of \(\begin{pmatrix}2&0\\0&3\end{pmatrix}\) (diagonal matrix).
- **15.R2:** Write \(y''=F(y,y')\) as a system with \(x_1=y,\ x_2=y'\).
- **15.R3:** Solve \(x'=2x\) (one-variable linear ODE).

## 15.1 From order to system

Any \(y''=F(t,y,y')\) becomes \(\mathbf{x}'=\mathbf{f}(t,\mathbf{x})\) with \(\mathbf{x}=(y,y')\): \(x_1'=x_2,\ x_2'=F(t,x_1,x_2)\). Existence–uniqueness applies componentwise under continuity of \(\mathbf{f}\) and its Jacobian (*stated, as Chapter 13*). The **phase portrait** in the plane (for autonomous 2D systems) draws trajectory arrows; equilibria are points with \(\mathbf{f}=\mathbf0\). Trajectories of an autonomous system with uniqueness cannot cross (they would violate uniqueness at the crossing point).

### Worked example: pendulum linearised? (harmonic oscillator)

\(y''+y=0\) as system: \(x_1'=x_2,\ x_2'=-x_1\). Matrix \(A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\), eigenvalues \(\pm i\): trajectories are circles \(x_1^2+x_2^2=\text{const}\) (check: derivative \(2x_1x_2+2x_2(-x_1)=0\)). At \((1,0)\), \(\mathbf{x}'=(0,-1)\) points down, toward the \((0,-1)\) region: the circles are traversed clockwise. Phase portrait: concentric circles, clockwise, centre at the origin — a centre for the linear system (neutrally stable: nearby circles stay nearby but do not approach).

## 15.2 Linear systems \(\mathbf{x}'=A\mathbf{x}\)

If \(A\) has eigenpairs \((\lambda_j,\mathbf{v}_j)\) (Volume 12 develops the theory; here we use \(2\times2\) real/complex cases), then \(\mathbf{x}(t)=\sum c_j e^{\lambda_j t}\mathbf{v}_j\) solves the system (*verified by differentiation: \(A\mathbf{v}=\lambda\mathbf{v}\)*). Real forms for complex pairs: with \(\lambda=\alpha\pm i\beta\), eigenvectors \(\mathbf{p}\pm i\mathbf{q}\), real solutions \(e^{\alpha t}(\cos\beta t\,\mathbf{p}-\sin\beta t\,\mathbf{q})\) etc. Repeated eigenvalue with one eigenvector: generalised term \(t e^{\lambda t}\mathbf{v}\) appears (analogue of Chapter 14).

Constant-coefficient linear systems with continuous \(A(t)\) have global unique solutions (*stated*).

:::figure phase-portraits
Three planar phase portraits (eigenvalues): (a) saddle: \(\lambda=2,-1\) — axes repelling/attracting, hyperbolas; (b) stable node: \(\lambda=-1,-2\) — trajectories \(y=Cx^2\) into the origin, tangent there to the slow (\(x\)-axis) direction, with the \(y\)-axis as the fast trajectory; (c) unstable spiral: \(\lambda=1\pm i\) — outward spirals. The fourth case, (d) centre \(\lambda=\pm i\) (closed circles), is Figure 15.2 (left) and §15.1. The trace \(\tau=\lambda_1+\lambda_2\) and determinant \(\Delta=\lambda_1\lambda_2\) separate the cases (§15.3).
:::

### Worked example: a saddle system solved

\(\mathbf{x}'=A\mathbf{x}\), \(A=\begin{pmatrix}2&0\\0&-1\end{pmatrix}\): \(x=C_1e^{2t},\ y=C_2e^{-t}\). Initial \((1,1)\): \(\mathbf{x}=(e^{2t},e^{-t})\). Trajectories: \(y=1/x^{1/2}\) hyperbolas in \((x,y)\) ( \(x>0\) branch). Origin: saddle (unstable: \(x\)-direction escapes).

:::figure centre-vs-spiral
Left: a true centre (linear oscillator): closed circular trajectories, radius constant. Right: the nonlinear system of exercise 15.20, whose linearisation is also a centre, drawn by integrating \(\dot r=r^3,\ \dot\theta=1\) from \(r_0=0.45\): trajectories spiral outward and leave the window. Identical linearisations, opposite conclusions — the non-hyperbolic warning of §15.3.
:::

## 15.3 Classification by trace and determinant

For real \(2\times2\) \(A\), \(\tau=\operatorname{tr}A\), \(\Delta=\det A\):

- \(\Delta<0\): saddle (real eigenvalues opposite signs).
- \(\Delta>0,\ \tau^2-4\Delta>0\): node (stable if \(\tau<0\), unstable if \(\tau>0\)).
- \(\Delta>0,\ \tau^2-4\Delta<0\): spiral (stable if \(\tau<0\), unstable if \(\tau>0\); centre if \(\tau=0\) — purely imaginary pair).
- \(\Delta>0,\ \tau^2-4\Delta=0\): degenerate node (repeated eigenvalue; star or improper node depending on eigenvectors — *stated*).

(*Proof status: stated without proof here — derived from the eigenvalue formula \(\lambda=(\tau\pm\sqrt{\tau^2-4\Delta})/2\) and the solution forms of §15.2; the derivation is sketched by the formula, the eigenvector completeness is Volume 12.*) Nonlinear systems: linearisation (Jacobian at equilibrium) predicts behaviour for hyperbolic equilibria (eigenvalues off the imaginary axis) — *Hartman–Grobman, stated without proof*; centres are the non-hyperbolic exception where linearisation can mislead (e.g. \(x'=-y+x(x^2+y^2)\)-type spirals vs centres with identical linear parts — exercise 15.20 touches the warning).

Common mistakes: (i) classifying from \(\tau\) alone; (ii) treating centres as stable (they are neutral for the linear system; nonlinear perturbations decide); (iii) crossing trajectories in sketches (uniqueness forbids).

### Guided practice

- **15.G1:** Classify origin for \(A=\begin{pmatrix}-1&0\\0&-2\end{pmatrix}\) and solve with \(\mathbf{x}(0)=(1,1)\).
- **15.G2:** Convert \(y''+3y'+2y=0\) to a system and write its matrix exponential-type solution form via eigenvalues \(-1,-2\).

## Chapter summary

Second-order equations are planar systems in disguise. Linear systems \(\mathbf{x}'=A\mathbf{x}\) solve by eigen-decomposition (Volume 12); real \(2\times2\) portraits — saddle, node, spiral, centre — are read from \(\tau,\Delta\). Nonlinear classification via linearisation needs hyperbolicity (labelled Hartman–Grobman); centres warn that linear pictures can lie nonlinearly.

## Independent exercises

### A. Fluency

- **15.01:** System for \(y''+y=0\) (matrix).
- **15.02:** Eigenvalues of \(A=\begin{pmatrix}0&2\\-2&0\end{pmatrix}\) (pure imaginary?).
- **15.03:** \(\tau,\Delta\) for \(A=\begin{pmatrix}1&2\\3&4\end{pmatrix}\); \(\Delta\) sign and consequence.
- **15.04:** Solution \(\mathbf{x}'=\operatorname{diag}(-1,-2)\mathbf{x}\), \(\mathbf{x}(0)=(3,4)\).
- **15.05:** Equilibrium of \(\mathbf{x}'=(y-x,\ x-y)\) (solve linear equations).
- **15.06:** Trace/determinant type for \(\tau=-2,\Delta=5\).

### B. Understanding

- **15.07:** Why do phase trajectories not cross (autonomous, uniqueness)?
- **15.08:** Distinguish node vs spiral by \(\tau^2-4\Delta\) sign.
- **15.09:** What is a centre, and why "neutrally stable"?

### C. Checks and counterexamples

- **15.10:** Claim: " \(\tau<0\) implies stable spiral/node (no saddle)." Missing?
- **15.11:** Claim: "If linearisation is a centre, the nonlinear equilibrium is a centre." Counterexample idea?

### D. Applications

- **15.12:** Predator–prey linearised at coexistence: matrix \(\begin{pmatrix}0&1\\-1&0\end{pmatrix}\)-type: portrait type.
- **15.13:** Damped spring system \(x_1'=x_2,\ x_2'=-x_1-0.4x_2\): classification via \(\tau,\Delta\).
- **15.14:** Epidemic linear model \(\mathbf{x}'=A\mathbf{x}\) with \(A\) triangular eigenvalues \(-0.1,-0.3\): long-term behaviour.

### E. Transfer and review

- **15.15:** Solve \(\mathbf{x}'=\begin{pmatrix}2&0\\0&-1\end{pmatrix}\mathbf{x}\), \(\mathbf{x}(0)=(1,2)\).
- **15.16:** \(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\) (repeated \(1\), one eigenvector): general solution form (include \(t\mathbf{v}\) term).
- **15.17:** Spiral \(A=\begin{pmatrix}-1&2\\-2&-1\end{pmatrix}\): eigenvalues, \(\tau,\Delta\), classification.
- **15.18:** Convert \(y''=ty\) to first-order system form (no closed form required).
- **15.19:** Node \(A=\operatorname{diag}(-3,-3)\): portrait (star node) and solution.

### F. Optional challenge

- **15.20:** Nonlinear system \(x'=-y+x(x^2+y^2)\), \(y'=x+y(x^2+y^2)\) at the origin: show the linearisation is a centre, but compute \(\frac{d}{dt}(x^2+y^2)\) to prove solutions spiral outward (unstable), despite the centre linearisation.

<!-- SOLUTIONS -->

**15.R1** \(\boxed{2,3}\).

**15.R2** \(x_1'=x_2,\ x_2'=F(t,x_1,x_2)\).

**15.R3** \(x=Ce^{2t}\).

**15.G1** Eigenvalues \(-1,-2\): stable node. \(\mathbf{x}=(e^{-t},e^{-2t})\).

**15.G2** \(x_1'=x_2,\ x_2'=-3x_2-2x_1\); \(y=C_1e^{-t}+C_2e^{-2t}\) (eigenvalues \(-1,-2\) of companion matrix).

**15.01** \(\mathbf{x}'=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\mathbf{x}\).

**15.02** \(\lambda^2+4=0\): \(\boxed{\lambda=\pm2i}\), centre.

**15.03** \(\tau=5\), \(\Delta=4-6=-2<0\): \(\boxed{\text{saddle}}\).

**15.04** \(\boxed{(3e^{-t},4e^{-2t})}\).

**15.05** \(y-x=0,\ x-y=0\Rightarrow\) line \(x=y\) of equilibria (non-isolated; classification theorems need isolated equilibria — flag).

**15.06** \(\Delta>0,\ \tau^2-4\Delta=4-20<0,\ \tau<0\): \(\boxed{\text{stable spiral}}\).

**15.07** If two trajectories met at a point with same time-direction they'd be two solutions of the same IVP (uniqueness gives one); autonomous trajectories through a point are unique curves.

**15.08** \(\tau^2-4\Delta>0\): real eigenvalues (node/saddle by \(\Delta\)); \(<0\): complex pair (spiral/centre). The discriminant separates monotonic approach from rotation.

**15.09** Closed periodic orbits around the equilibrium (purely imaginary eigenvalues, \(\tau=0,\Delta>0\) in linear case). Neutral: distance neither grows nor shrinks to first order; nonlinear terms decide stability.

**15.10** \(\Delta\) sign missing: \(\tau<0,\Delta<0\) is a saddle (one positive eigenvalue) — still unstable. Need \(\Delta>0\) for node/spiral stability.

**15.11** 15.20's system: linearisation centre, but \(\frac{d}{dt}r^2=2r^4>0\) for \((x,y)\ne(0,0)\) (computed in 15.20), so \(r\) strictly increases along every nonzero trajectory — unstable spiral, not a centre. Linearisation at non-hyperbolic points does not determine the portrait (Hartman–Grobman excludes this case).

**15.12** Centre (closed orbits in linearised predator–prey): \(\tau=0,\Delta=1>0\), eigenvalues \(\pm i\). Nonlinear Lotka–Volterra also has closed orbits (separate conserved quantity — not proved here).

**15.13** \(\tau=-0.4,\Delta=1\): \(\tau^2-4\Delta<0\): stable spiral (underdamped, cf. 14.14).

**15.14** Both eigenvalues negative: \(\mathbf{x}(t)\to\mathbf0\) exponentially: \(\boxed{\text{stable node, decay to zero}}\).

**15.15** \(\boxed{(e^{2t},\,2e^{-t})}\).

**15.16** \(\lambda=1\) repeated, eigenvector \((1,0)\); generalised \((t,1)\)-type: \(\mathbf{x}=e^{t}\bigl[C_1(1,0)+C_2\bigl((1,0)t+(0,1)\bigr)\bigr]=\boxed{e^t(C_1+C_2t,\;C_2)}\) with eigenvector \((1,0)\) and generalised vector \((0,1)\) satisfying \((A-I)(0,1)=(1,0)\).

**15.17** \(\tau=-2,\Delta=1+4=5\); \(\lambda=-1\pm2i\): \(\boxed{\text{stable spiral}}\).

**15.18** \(x_1=y,\ x_2=y'\): \(x_1'=x_2,\ x_2'=tx_1\). (Airy-type; no elementary closed form needed — system form only.)

**15.19** Every direction eigenvalue \(-3\): \(\mathbf{x}=e^{-3t}\mathbf{x}(0)\): star node, straight-line trajectories into origin.

**15.20** Linearisation (drop cubic terms): \(x'=-y,\ y'=x\), matrix \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\), eigenvalues \(\pm i\): a centre. But with \(r^2=x^2+y^2\): \(\frac{d}{dt}r^2=2xx'+2yy'=2x(-y+xr^2)+2y(x+yr^2)=2r^2(x^2+y^2)=2r^4>0\) for \((x,y)\ne(0,0)\). So \(r\) strictly increases along every nonzero trajectory: the origin is an unstable spiral (source), not a centre. Linearisation at a non-hyperbolic equilibrium (purely imaginary eigenvalues) does not determine stability — Hartman–Grobman excludes this case.
