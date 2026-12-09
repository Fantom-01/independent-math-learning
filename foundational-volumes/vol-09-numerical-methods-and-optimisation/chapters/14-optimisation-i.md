# 14. Optimisation I: Unconstrained Methods

**Starting point:** Derivatives, extrema, and conditioning from Volumes 7 and Chapter 1; linear algebra from Volume 5.

**Destination:** Minimise smooth functions by gradient descent with line search, understand step-size limits from curvature, and state what Newton and quasi-Newton methods add.

## Readiness check

- **14.R1:** Find critical points of \(f(x)=x^2-4x\).
- **14.R2:** State the second-derivative test at a critical point.
- **14.R3:** For \(f(x,y)=x^2+10y^2\), compute \(\nabla f\).

## 14.1 Convexity versus unimodality

A function is **convex** if the region above its graph is convex, equivalently (for smooth \(f\)) \(\nabla^2 f\succeq0\) everywhere. Convexity is strong medicine: every local minimum is global, and first-order conditions are sufficient. **Unimodality** along a search direction is weaker: one minimum along the line, possibly among many local minima globally. Algorithms that "follow the valley" assume unimodality along their path; optimisers that promise global minima need convexity (or exhaustive search). Confusing the two — reporting a local minimum as *the* optimum — is the standard professional error in this chapter's territory.

## 14.2 Gradient descent and step size

Steepest descent iterates \(x_{k+1}=x_k-\alpha_k\nabla f(x_k)\). For a quadratic with Hessian eigenvalues in \([m,M]\) (\(0<m\le M\)), fixed step \(\alpha\) converges iff \(\alpha<2/M\), with worst-case rate \(\max(|1-\alpha m|,|1-\alpha M|)\); the optimal fixed step \(\alpha^\ast=2/(m+M)\) balances the ends. Ill-conditioning (\(M/m\) large — a narrow valley) forces either tiny steps (crawling across the valley) or zigzag (bouncing across it). Both symptoms are curvature, not coding errors.

### Worked example: \(f(x,y)=x^2+10y^2\)

Here \(\nabla f=(2x,20y)\), Hessian \(\operatorname{diag}(2,20)\), \(M=20\). Step \(\alpha=0.09\) from \((1,1)\): \(x\)-factor \(1-0.18=0.82\), \(y\)-factor \(1-1.8=-0.8\) (the \(y\) component flips sign each step — zigzag). Step \(\alpha=0.11>2/M=0.1\): \(y\)-factor \(-1.2\), divergence. Step \(\alpha=0.04\): factors \(0.92\) and \(0.2\): the valley floor is reached quickly but progress along \(x\) crawls at rate \(0.92\). There is no good fixed step when \(M/m=10\); rescaling variables (preconditioning) fixes what step tuning cannot.

:::figure gradient-descent-contours
Steepest descent on \(x^2+10y^2\) with an aggressive step zigzags across the narrow valley: the gradient points mostly across the valley, not along it. Elliptical contours are the geometry of ill-conditioning (\(M/m=10\) here).

:::

## 14.3 Line search

Instead of fixing \(\alpha\), choose it along the direction \(p_k=-\nabla f(x_k)\) by minimising \(\phi(\alpha)=f(x_k+\alpha p_k)\) — unimodality along the line makes this a 1-D problem (bracketing expansions, golden section, or interpolation). Practical codes accept a step satisfying **sufficient decrease** (Armijo): \(f(x_k+\alpha p_k)\le f(x_k)+c\alpha\nabla f(x_k)^Tp_k\) with small \(c\) (e.g. \(10^{-4}\)), backtracking \(\alpha\) until it holds. Any step-size rule must also respect curvature (Wolfe conditions in sophisticated codes; sketched only).

:::figure line-search-line
Along the search direction the objective is a 1-D function \(\phi(\alpha)\). The Armijo condition demands the new value beat the linear prediction \(\phi(0)+\alpha\phi'(0)\) by a fraction — sufficient decrease, checked before accepting the step.

:::

## 14.4 Newton and quasi-Newton

Newton's method for optimisation uses \(x_{k+1}=x_k-H_k^{-1}\nabla f(x_k)\) with true Hessian \(H_k=\nabla^2 f(x_k)\). On quadratics it converges in one step from anywhere; near a minimiser with positive-definite Hessian it converges quadratically (same Taylor mechanism as Chapter 4, stated). Away from there \(H_k\) may be indefinite, and the Newton direction can point uphill — damped/modified Newton fixes this by construction.

**Quasi-Newton (BFGS idea):** maintain an approximation \(B_k\approx H_k\) updated by rank-one corrections so the secant equation \(B_{k+1}s_k=y_k\) holds (\(s_k\) the step, \(y_k\) the gradient change). BFGS builds Hessian information from gradient differences alone, preserving symmetry and positive definiteness under a Wolfe line search (properties stated without proof). Superlinear convergence near the solution is the payoff; the cost is \(O(n^2)\) memory/update per step, limiting dense BFGS to moderate \(n\) (limited-memory L-BFGS stores only recent updates — named, not developed).

```python
def gradient_descent(f, grad, x, alpha=0.04, tol=1e-10, max_iter=10000):
    for _ in range(max_iter):
        g = grad(x)
        if max(abs(gi) for gi in g) < tol:
            return x, True
        x = [xi - alpha*gi for xi, gi in zip(x, g)]
    return x, False
```

For the worked quadratic with \(\alpha=0.04\), this converges linearly; the stopping test is on \(\|\nabla f\|_\infty\), which (convexity aside) certifies stationarity, and Chapter 1's conditioning converts it to distance — carefully.

### Guided practice

- **14.G1:** One gradient step on \(f=x^2+10y^2\) from \((1,1)\) with \(\alpha=0.04\).
- **14.G2:** Newton step for \(f(x)=x^4-2x^2\) at \(x=1.5\) (careful: state the direction).

## Chapter summary

Convexity upgrades local optima to global and first-order conditions to sufficiency; unimodality is only about search lines. Gradient descent's step is capped by \(2/M\): narrow valleys force zigzag or crawl. Line search buys adaptivity with sufficient-decrease tests. Newton uses curvature directly; BFGS builds it from gradients. Every method here is local unless convexity says otherwise.

## Independent exercises

### A. Fluency

- **14.01:** Gradient of \(f(x,y)=x^2+y^2-2x\).
- **14.02:** Hessian eigenvalues of \(\operatorname{diag}(2,20)\) problem: \(m,M\)?
- **14.03:** State the gradient-descent update.
- **14.04:** Condition for fixed-step convergence on a quadratic, in \(\alpha,M\).
- **14.05:** What is a line search?
- **14.06:** Newton optimisation update formula.

### B. Understanding

- **14.07:** Convex versus unimodal: give a function that is unimodal near a local min but not convex globally.
- **14.08:** Why do elliptical contours cause zigzag?
- **14.09:** What does the Armijo condition guarantee that plain decrease does not?

### C. Error analysis

- **14.10:** A learner reports a local minimum of \(f(x)=x^4-2x^2+1\) found from \(x_0=2\) as the global minimum value. Correct with values.
- **14.11:** A learner uses \(\alpha=0.11\) on \(x^2+10y^2\) and blames the code for divergence. Diagnose.

### D. Applications

- **14.12:** Fit-by-optimisation: minimising squared residuals over parameters is convex when the model is linear in parameters. True or false, justify in one line.
- **14.13:** A Rosenbrock-type banana valley has \(M/m\) enormous. Predict gradient descent's behaviour and the remedy class.
- **14.14:** Machine-learning training uses minibatch gradient descent with fixed \(\alpha\). Name the two failure modes from curvature alone.

### E. Transfer and review

- **14.15:** For \(f=x^2+10y^2\), \(\alpha=0.09\), compute two iterates from \((1,1)\).
- **14.16:** Show Newton's method solves a quadratic in one step: \(f=\tfrac12x^THx+c^Tx\) (1-D case \(H>0\)).
- **14.17:** State the BFGS secant equation and what \(s_k,y_k\) are.
- **14.18:** Why does indefinite Hessian break plain Newton for minimisation?
- **14.19:** Optimal fixed step \(\alpha^\ast=2/(m+M)\): evaluate for \(m=2,M=20\) and the worst factor.

### F. Optional challenge

- **14.20:** For strictly convex \(f\) with \(L\)-Lipschitz gradient, gradient descent with \(\alpha=1/L\) satisfies \(f(x_k)-f^\ast=O(1/k)\) (stated). Explain why this is slower than the linear rate of well-conditioned quadratics.

<!-- SOLUTIONS -->

**14.R1** \(f'=2x-4=0\): \(\boxed{x=2}\).

**14.R2** \(f''>0\Rightarrow\) local min; \(f''<0\Rightarrow\) local max; \(=0\) inconclusive.

**14.R3** \(\nabla f=\boxed{(2x,20y)}\).

**14.G1** \(x=1-0.04(2)=\boxed{0.92}\); \(y=1-0.04(20)=\boxed{0.2}\).

**14.G2** \(f'=4x^3-4x\), \(f''=12x^2-4\). At \(1.5\): \(f'=13.5-6=7.5\); \(f''=27-4=23\). Step: \(x_1=1.5-7.5/23\approx\boxed{1.174}\), toward the minimiser at \(1\).

**14.01** \(\nabla f=\boxed{(2x-2,\ 2y)}\).

**14.02** \(m=\boxed{2}\), \(M=\boxed{20}\); \(\kappa=10\).

**14.03** \(x_{k+1}=x_k-\alpha\nabla f(x_k)\).

**14.04** \(\boxed{\alpha<2/M}\).

**14.05** Choosing the step length \(\alpha_k\) along a search direction \(p_k\) by (approximately) minimising \(f\) on that line, subject to sufficient-decrease tests.

**14.06** \(x_{k+1}=x_k-H_k^{-1}\nabla f(x_k)\), \(H_k=\nabla^2f(x_k)\).

**14.07** \(f(x)=x^4-2x^2\): a well with local minima at \(\pm1\) (unimodal in each well) but two global minima and nonconvex between them. (Any double-well works.)

**14.08** The gradient is dominated by the steep (short-axis) direction, so steps overshoot across the valley while barely advancing along it; each crossing flips the dominant component.

**14.09** Plain decrease can accept vanishingly small steps with negligible progress; Armijo demands decrease proportional to the predicted linear decrease, giving a quantifiable progress guarantee per step.

**14.10** From \(x_0=2\) descent finds the well at \(x=1\): \(f(1)=0\) — that value happens to be global here, but the *reasoning* is invalid: from \(x_0=-2\) the same algorithm finds \(x=-1\) with the same value by symmetry, while for a tilted double well the found minimum need not be global. Local methods certify local minima only (unless convexity is proved).

**14.11** \(\alpha=0.11>2/M=0.1\): the \(y\)-factor is \(1-0.11\cdot20=-1.2\), magnitude \(>1\): divergence is the theory working, not a bug.

**14.12** True: \(\|Ax-b\|^2\) has Hessian \(2A^TA\succeq0\) (Chapter 12), so the fit problem is convex.

**14.13** Zigzag/crawl: tiny permissible steps along the valley floor, alternating overshoot across it. Remedies: Newton/quasi-Newton curvature, or at least preconditioning/rescaling.

**14.14** Steps too large diverge across sharp directions; steps small enough for sharp directions crawl along flat ones. (Plus stochastic noise effects, beyond curvature.)

**14.15** Step 1: \((1-0.09\cdot2,\ 1-0.09\cdot20)=(0.82,\ -0.8)\). Step 2: \(x=0.82(1-0.18)=0.6724\); \(y=-0.8(1-1.8)=0.64\). Iterates \(\boxed{(0.82,-0.8)}\), \(\boxed{(0.6724,0.64)}\): alternating sign in \(y\).

**14.16** 1-D: \(f'(x)=Hx+c\), \(f''(x)=H\). Newton: \(x_{new}=x-f'(x)/f''(x)=x-(Hx+c)/H=-c/H\), the minimiser (\(f'=0\)), in one step from any \(x\). ∎

**14.17** \(\boxed{B_{k+1}s_k=y_k}\) with \(s_k=x_{k+1}-x_k\), \(y_k=\nabla f(x_{k+1})-\nabla f(x_k)\): the updated Hessian approximation must reproduce the observed gradient change along the step.

**14.18** The Newton direction \(-H^{-1}\nabla f\) need not be a descent direction if \(H\) is indefinite (it can point toward a saddle/maximum), and \(H^{-1}\nabla f\) mis-scales flat directions. Modified Newton alters \(H\) to positive-definiteness.

**14.19** \(\alpha^\ast=2/22=1/11\approx\boxed{0.0909}\); worst factor \(\max(|1-\alpha m|,|1-\alpha M|)=|1-2/11|=|1-20/11|=9/11\approx\boxed{0.82}\).

**14.20** \(O(1/k)\) is sublinear: the constant-step linear rate needs strong convexity (\(m>0\)) in addition to smoothness; with only convexity the guarantee degrades to \(1/k\) (better steps/acceleration improve this — named, not developed).
