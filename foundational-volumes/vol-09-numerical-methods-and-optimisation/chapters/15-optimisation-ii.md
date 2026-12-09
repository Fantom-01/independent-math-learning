# 15. Optimisation II: Constraints, KKT, Penalties, and Linear Programming

**Starting point:** Unconstrained optimisation, convexity, and Lagrange multipliers (Volume 7 preview; developed here).

**Destination:** Handle equality and inequality constraints: Lagrange conditions, KKT conditions with their logical status labelled, penalty methods, and the linear programming picture.

## Readiness check

- **15.R1:** Form the Lagrangian for minimising \(f(x,y)\) subject to \(g(x,y)=0\).
- **15.R2:** Minimise \(x^2+y^2\) subject to \(x+y=4\) (guess by symmetry, then verify).
- **15.R3:** What is a feasible point?

## 15.1 Equality constraints: Lagrange multipliers

To minimise \(f\) subject to \(h(x)=0\), form \(\mathcal{L}=f+\lambda h\). Necessary condition (at a regular local optimum, \(\nabla h\ne0\)): \(\nabla f+\lambda\nabla h=0\) and \(h=0\). The multiplier \(\lambda\) measures the marginal cost of tightening the constraint: \(\lambda\approx df^\ast/d(\text{constraint level})\) (sensitivity interpretation, stated).

### Worked example: closest point on a line

Minimise \(x^2+y^2\) subject to \(x+y=4\). \(\mathcal{L}=x^2+y^2+\lambda(x+y-4)\): \(2x+\lambda=0\), \(2y+\lambda=0\), so \(x=y=2\), value \(8\). Convex problem: this stationary point is the global minimum (sufficiency under convexity, Section 15.2).

:::figure constrained-tangent
At the constrained optimum the objective's contours touch the constraint line tangentially: \(\nabla f\) is parallel to \(\nabla h\). Any feasible move along the line increases \(f\) to second order (convex case).

:::

## 15.2 Inequality constraints and KKT conditions

Add \(g_i(x)\le0\). The **Karush–Kuhn–Tucker conditions** for a local minimum (necessary, under a constraint qualification — labelled, hypotheses in references):

1. Feasibility: \(h=0\), \(g_i\le0\).
2. Stationarity: \(\nabla f+\sum\lambda_i\nabla g_i+\sum\mu_j\nabla h_j=0\).
3. Dual feasibility: \(\mu_i\ge0\) for inequalities.
4. Complementary slackness: \(\mu_i g_i(x)=0\) for each inequality (a constraint is either active or its multiplier is zero).

**Sufficiency (labelled):** for convex \(f\) and convex constraints, KKT is also sufficient for a global minimum (stated without proof). Without convexity, KKT remains necessary (under qualification) but points can satisfy KKT and be maxima or saddles — the constrained analogue of \(f'=0\) at an inflection. Necessary versus sufficient is not pedantry here; it is the difference between a certificate and a hope.

### Worked example: a bound that bites

Minimise \((x-2)^2+(y-2)^2\) subject to \(x+y\le1\). Unconstrained minimiser \((2,2)\) is infeasible, so the constraint is active: minimise on \(x+y=1\). By symmetry \(x=y=0.5\), value \(2(1.5^2)=4.5\). KKT: \(\nabla f=(2x-4,2y-4)=(-3,-3)\); \(g=x+y-1\), \(\nabla g=(1,1)\); stationarity \(-3+\mu=0\Rightarrow\mu=3\ge0\) ✓; complementary slackness \(\mu g=0\) since \(g=0\) ✓. Convex problem ⇒ global minimum (labelled sufficiency).

## 15.3 Penalty and projection ideas

**Penalty method:** replace constraints by a growing penalty and solve unconstrained problems: minimise \(f(x)+\rho\sum\max(0,g_i(x))^2\) (and \(\rho h(x)^2\) for equalities) for increasing \(\rho\). The penalised minimiser approaches feasibility as \(\rho\to\infty\), but the penalised Hessian's conditioning degrades like \(\rho\) (Chapter 1 strikes again). Worked 1-D: minimise \(x^2\) subject to \(x\ge1\). With penalty \(\rho\max(0,1-x)^2\), for \(x<1\) the minimiser solves \(2x-2\rho(1-x)=0\), i.e. \(x=\rho/(1+\rho)\): \(\rho=1\Rightarrow0.5\); \(\rho=9\Rightarrow0.9\); \(\rho=99\Rightarrow0.99\). Convergence to the constrained optimum \(x=1\) is real but slow in \(\rho\), and \(\rho=10^{8}\) would wreck conditioning. Modern interior-point methods (named only) handle this better.

**Projection methods** (idea): take an unconstrained step, then project back onto the feasible set (e.g. clamp violated bounds). Simple and effective for bound constraints (projected gradient); general nonlinear constraints need more machinery (named).

:::figure penalty-contours
Penalised objectives (contours) have minimisers approaching the feasible boundary as \(\rho\) grows, from outside. Conditioning worsens in proportion to \(\rho\): the contours elongate exactly as in gradient descent's narrow valley.

:::

## 15.4 Linear programming: optima at corners

If \(f\) and constraints are linear, the feasible set is a convex polytope and the optimum (if it exists) is attained at a vertex — the **fundamental theorem of LP** (stated without proof). The simplex method walks vertices along edges with improving objective values; each pivot is Gaussian elimination on a small basis system (Chapter 10). LP duality gives optimality certificates: a dual-feasible point whose dual objective matches the primal value proves optimality (stated).

### Worked example

Maximise \(3x+2y\) subject to \(x+y\le4\), \(x+2y\le5\), \(x,y\ge0\). Vertices of the feasible polygon: \((0,0)\to0\); \((4,0)\to12\); \((3,1)\to11\) (intersection of the two lines); \((0,2.5)\to5\). Maximum \(\boxed{12}\) at \((4,0)\). Note the second constraint is slack at the optimum — complementary slackness in action (its LP-dual variable is \(0\)).

### Guided practice

- **15.G1:** Lagrange conditions for minimising \(x^2+y^2\) subject to \(x+y=4\); confirm \((2,2)\).
- **15.G2:** Penalty minimiser for \(\min x^2\) s.t. \(x\ge1\) with \(\rho=3\). (Use \(x=\rho/(1+\rho)\).)

## Chapter summary

Lagrange multipliers characterise equality-constrained optima; KKT adds sign and complementary-slackness conditions for inequalities. Necessity holds generally (under qualification, labelled); sufficiency needs convexity (labelled). Penalty methods trade constraint handling for conditioning; projections handle simple sets. LP optima sit at vertices, certified by duality. State the logical status of every optimality claim.

## Independent exercises

### A. Fluency

- **15.01:** Lagrangian for \(\min f\) s.t. \(h=0\).
- **15.02:** KKT condition list (four items).
- **15.03:** Penalty minimiser for \(\min x^2\) s.t. \(x\ge1\), \(\rho=24\): \(x=\rho/(1+\rho)=\)?
- **15.04:** Feasible set of the Section 15.4 LP: is \((2,2)\) feasible? \((5,0)\)?
- **15.05:** What is an active constraint?
- **15.06:** State LP's vertex optimality (one sentence).

### B. Understanding

- **15.07:** Why is KKT only necessary in general? Give the intuition.
- **15.08:** What does \(\mu_ig_i=0\) mean operationally?
- **15.09:** Why does penalisation hurt conditioning as \(\rho\) grows?

### C. Error analysis

- **15.10:** A learner finds a KKT point of a nonconvex problem and declares a global minimum. Correct the logic.
- **15.11:** A learner uses penalty \(\rho=10^{10}\) and gets garbage from the unconstrained solver. Diagnose.

### D. Applications

- **15.12:** A budget constraint \(x+y\le100\) (costs in thousands) with utility \(xy\) to maximise: solve by Lagrange/KKT logic for the interior optimum.
- **15.13:** Portfolio: minimise variance \(x^2+y^2\) subject to return \(x+2y=3\). Solve.
- **15.14:** Diet problem flavour: minimise cost \(2x+3y\) s.t. \(x+y\ge4\), \(x\le3\), \(x,y\ge0\). Find the LP optimum by vertices.

### E. Transfer and review

- **15.15:** Verify KKT for Section 15.2's worked example (all four conditions).
- **15.16:** For the penalty example, show \(x_\rho=\rho/(1+\rho)\to1\) as \(\rho\to\infty\), and feasibility gap \(1-x_\rho=1/(1+\rho)\).
- **15.17:** In the Section 15.4 LP, why is the constraint \(x+2y\le5\) inactive at the optimum, and what does LP duality say its shadow price is?
- **15.18:** Projection for bound constraints: define the projection onto \([0,1]^2\) and one gradient step with it (conceptual).
- **15.19:** Equality-only KKT reduces to Lagrange conditions: explain which KKT items simplify.

### F. Optional challenge

- **15.20:** Maximise \(xy\) subject to \(x+y\le10\), \(x,y\ge0\) via KKT: write \(g=x+y-10\le0\), set up stationarity, and find the optimum \((5,5)\) with \(\mu\).

<!-- SOLUTIONS -->

**15.R1** \(\mathcal{L}=f+\lambda h\) (sign convention varies; zero of \(\nabla\mathcal{L}\) is what matters).

**15.R2** By symmetry \(x=y=2\); value \(\boxed{8}\).

**15.R3** A point satisfying all constraints.

**15.G1** \(2x+\lambda=0,\ 2y+\lambda=0,\ x+y=4\Rightarrow x=y=\boxed{2}\).

**15.G2** \(x=3/4=\boxed{0.75}\).

**15.01** \(\boxed{\mathcal{L}=f+\lambda h}\).

**15.02** Feasibility; stationarity; dual feasibility (\(\mu_i\ge0\)); complementary slackness (\(\mu_ig_i=0\)).

**15.03** \(x=24/25=\boxed{0.96}\).

**15.04** \((2,2)\): \(2+2=4\le4\) ✓, \(2+4=6>5\) ✗ — infeasible. \((5,0)\): \(5>4\) ✗ — infeasible.

**15.05** A constraint holding with equality at the point (\(g_i(x)=0\) or \(h(x)=0\)).

**15.06** A linear objective over a polytope attains its optimum at a vertex (if bounded) — stated without proof.

**15.07** Stationarity is a first-order (tangential) condition; without convexity, higher-order behaviour along the feasible surface can make the point a maximum or saddle, as with \(f'=0\) unconstrained.

**15.08** Each inequality is either active (\(g_i=0\), multiplier may be positive) or inactive (\(g_i<0\), multiplier forced to \(0\)): inactive constraints exert no force at the optimum.

**15.09** The penalty Hessian adds \(\rho\)-scaled curvature normal to the boundary while tangential curvature stays \(O(1)\): condition number \(\sim\rho\), and Chapter 14's step limits / Chapter 10's digit loss follow.

**15.10** KKT without convexity is necessary, not sufficient. The point is a candidate; global optimality needs convexity (labelled sufficiency) or a global argument (e.g. enumeration/bounds).

**15.11** \(\rho=10^{10}\) makes the penalised problem condition \(\sim10^{10}\): the inner solver loses \(\sim10\) digits and stalls/garbages. Penalty conditioning is the failure, and raising \(\rho\) worsens it.

**15.12** Maximise \(xy\) with \(x+y=100\) active (utility increasing in both): by symmetry/Lagrange \(y=x=50\), value \(\boxed{2500}\); the multiplier \(\lambda\approx y=50\) confirms the constraint bites (sign conventions for maximisation vary; the active constraint and symmetric split are the content).

**15.13** \(\mathcal{L}=x^2+y^2+\lambda(x+2y-3)\): stationarity gives \(2x+\lambda=0\) and \(2y+2\lambda=0\), so \(x=-\lambda/2\) and \(y=-\lambda\). The constraint \(x+2y=3\) becomes \(-\lambda/2-2\lambda=3\), i.e. \(-5\lambda/2=3\), so \(\lambda=-6/5\), \(x=3/5\), \(y=6/5\). Check: \(3/5+12/5=15/5=3\) ✓. Optimum \(\boxed{(0.6,1.2)}\), value \(0.36+1.44=1.8\).

**15.14** Vertices: \((0,4)\to12\); \((3,1)\to9\); \((3,0)\) infeasible (\(3<4\)); \((0,4)\) and intersection of \(x+y=4\) with \(x=3\): \((3,1)\) cost \(6+3=9\). Minimum \(\boxed{9}\) at \((3,1)\).

**15.15** Feasibility: \(0.5+0.5=1\le1\) ✓. Stationarity: \((-3,-3)+\mu(1,1)=0\Rightarrow\mu=3\). Dual: \(\mu=3\ge0\) ✓. Slackness: \(\mu g=3\cdot0=0\) ✓.

**15.16** \(1-x_\rho=1/(1+\rho)\to0\); infeasibility shrinks like \(1/\rho\) while conditioning grows like \(\rho\) (§15.3).

**15.17** At \((4,0)\): \(x+2y=4<5\), inactive. By LP duality/complementary slackness its dual variable (shadow price) is \(\boxed{0}\): relaxing it would not improve the optimum.

**15.18** Projection clamps each coordinate to \([0,1]\): \(P(z)=(\min(\max(z_1,0),1),\min(\max(z_2,0),1))\). A projected-gradient step is \(x_{k+1}=P(x_k-\alpha\nabla f(x_k))\): step, then clamp back to feasibility.

**15.19** Feasibility is \(h=0\); dual feasibility and slackness are vacuous (no inequalities); stationarity is exactly Lagrange's condition. KKT ⊃ Lagrange.

**15.20** \(\mathcal{L}=xy-\mu(x+y-10)\) for maximisation written as minimisation of \(-xy\): stationarity \(y=\mu\), \(x=\mu\) (with sign convention \(\mu\ge0\) for the equivalent minimisation); active constraint \(x+y=10\Rightarrow x=y=5\), \(\mu=5\ge0\) ✓; value \(\boxed{25}\).
