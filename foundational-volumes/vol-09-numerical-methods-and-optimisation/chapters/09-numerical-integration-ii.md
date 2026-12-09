# 9. Numerical Integration II: Gauss, Adaptive, Singular, and Monte Carlo

**Starting point:** Newton–Cotes rules and their error orders from Chapter 8.

**Destination:** Explain Gaussian quadrature, adaptive refinement, singular integrands, and Monte Carlo integration with its \(1/\sqrt{N}\) error scaling.

## Readiness check

- **9.R1:** Where are the roots of \(x^2-1/3\)? (You will need them.)
- **9.R2:** State the Central Limit Theorem's scaling for a sample mean.
- **9.R3:** Evaluate \(\int_0^1 x^{-1/2}\,dx\).

## 9.1 Gaussian quadrature: optimal nodes

Newton–Cotes fixes nodes first, then solves for weights. Gaussian quadrature chooses *both*: \(n\) nodes and weights so that the rule is exact for polynomials of degree \(2n-1\) — twice as many conditions as free parameters, because the nodes are placed at the roots of orthogonal polynomials. On \([-1,1]\), the 2-point rule uses nodes \(\pm1/\sqrt3\) and weights \(1,1\); the 3-point rule uses \(0,\pm\sqrt{3/5}\) with weights \(8/9,5/9,5/9\). Transport to \([a,b]\) by an affine map.

### Worked example: \(\int_0^1 e^xdx\) by 2- and 3-point Gauss

Exact: \(e-1\approx1.718282\). Two-point (nodes \(0.5\pm1/(2\sqrt3)\approx0.2113,0.7887\), weights \(0.5\)): \(\approx1.717896\), error \(-3.9\times10^{-4}\). Three-point: \(\approx1.718281\), error \(\approx-8\times10^{-7}\). Three evaluations beat Chapter 8's four-panel Simpson value materially, because exactness for degree \(5\) captures more of \(e^x\). Composite Gauss (apply the rule panelwise) retains high order and handles less smooth integrands.

:::figure gauss-nodes
Gaussian nodes cluster toward the middle of their panel for \(n=2,3\) (shown on \([0,1]\)), where they exactly integrate degree \(3\) and \(5\) polynomials respectively. Freedom in node placement buys two extra degrees of exactness per node.

:::

## 9.2 Adaptive quadrature

Uniform panels waste work where \(f\) is calm and starve where it is wild. Adaptive quadrature integrates a panel by two rules (or a rule on the panel and on its two halves), compares them — their difference estimates the error (Richardson, Chapter 8) — and recursively subdivides panels that fail the tolerance, allocating a share of the tolerance to each. The result concentrates panels near singularities and kinks automatically. Commercial libraries implement exactly this (adaptive Simpson, QUADPACK's QAGS for singularities). The certificate is weaker than a derivative bound: it is an *estimate*, validated by the subdivision agreeing with itself, not a proof. For production work, cross-check with a second method.

## 9.3 Singular integrands

If \(f\) blows up at an endpoint but is integrable — \(\int_0^1x^{-1/2}dx=2\) — Newton–Cotes rules cannot even evaluate: trapezoid needs \(f(0)=\infty\). Remedies:

- **Substitution:** \(u=\sqrt{x}\) turns \(\int_0^1x^{-1/2}dx\) into \(\int_0^1 2\,du=2\), removing the singularity.
- **Midpoint/open rules:** avoid endpoints; for \(\sqrt{x}\) on \([0,1]\) trapezoid errors decay only like \(n^{-3/2}\) (observed order \(\approx1.5\), not \(2\)), because \(f''\) blows up at \(0\).
- **Gauss rules:** interior nodes never sample the endpoint, and composite Gauss handles endpoint singularities far better than Newton–Cotes, though order still degrades.

Simpson with \(n=2\) for \(\int_0^1\sqrt{x}\,dx\) gives \(0.6381\) against \(2/3\): error \(-0.0286\), far worse than its smooth-function promise. Singularities are Chapter 8's hypothesis failures made concrete.

## 9.4 Monte Carlo integration

For \(\int_a^b f\) with \(f\ge0\) (or after shifting), sample uniform points \(U_i\in[a,b]\) and average:

\[
\hat I=\frac{b-a}{N}\sum_{i=1}^N f(U_i),\qquad
\mathbb{E}[\hat I]=I,\qquad
\operatorname{sd}(\hat I)=\frac{(b-a)\,\sigma_f}{\sqrt N},
\]

where \(\sigma_f\) is the standard deviation of \(f(U)\). Error scales as \(1/\sqrt N\): halving the error costs four times the samples, and two extra digits cost \(10^{4}\) times. In dimensions \(1\)–\(3\), deterministic quadrature crushes Monte Carlo; in dimension \(50\), Monte Carlo is often the only option, because grid methods need \(n^{50}\) points. Monte Carlo error is statistical: report an estimate *plus* a standard error, never a bare number.

### Worked example: \(\int_0^1 e^{-x^2}dx\), \(N=10\)

Samples \(0.13,0.71,0.42,0.97,0.05,0.58,0.23,0.84,0.36,0.66\) give function values averaging \(\hat I\approx0.7495\) with sample standard deviation \(\approx0.213\), so standard error \(\approx0.213/\sqrt{10}\approx0.067\). Exact value \(0.7468\): the estimate is well within one standard error, and the standard error itself correctly warns that two digits are all \(N=10\) can support.

:::figure monte-carlo-points
Uniform points in the unit square; the fraction under \(y=e^{-x^2}\) estimates the integral. Deterministic quadrature would place these points on a grid — superior in low dimension. In high dimension grids are impossible and random points are not.

:::

### Guided practice

- **9.G1:** Apply 2-point Gauss on \([0,1]\) to \(f(x)=x^3\); verify exactness.
- **9.G2:** With \(\sigma_f=0.2\) on \([0,1]\), how many samples give standard error below \(10^{-3}\)?

## Chapter summary

Gauss quadrature spends its freedom on node placement and doubles the degree of exactness. Adaptive quadrature allocates panels where the error estimate demands them; its certificate is an estimate. Endpoint singularities defeat Newton–Cotes (evaluate at \(\infty\)) and degrade every order; substitution or interior-node rules are the remedies. Monte Carlo trades the \(h^{-d}\) curse of dimensionality for \(N^{-1/2}\) error with an honest statistical error bar.

## Independent exercises

### A. Fluency

- **9.01:** State the 2-point Gauss nodes and weights on \([-1,1]\).
- **9.02:** Degree of exactness of the \(n\)-point Gauss rule.
- **9.03:** Monte Carlo: \(N\) quadruples. Error factor?
- **9.04:** Substitute \(u=\sqrt{x}\) in \(\int_0^1x^{-1/2}dx\) and evaluate.
- **9.05:** Why can't composite trapezoid start at \(x=0\) for \(\int_0^1x^{-1/2}dx\)?
- **9.06:** Adaptive quadrature: what two quantities are compared on each panel?

### B. Understanding

- **9.07:** Why do Gauss nodes sit inside the interval and never at endpoints?
- **9.08:** When does Monte Carlo beat grid quadrature? Give the dimensional reason.
- **9.09:** Why is an adaptive error estimate not a proof?

### C. Error analysis

- **9.10:** A learner reports a Monte Carlo integral from \(N=100\) to eight digits with no error bar. Correct the reporting.
- **9.11:** A learner applies Simpson (closed rule) to \(\int_0^1x^{-1/2}dx\). Diagnose two distinct failures.

### D. Applications

- **9.12:** 3-point Gauss on \([0,1]\) for \(\int_0^1e^xdx\): nodes \(0.5,\ 0.5\pm0.5\sqrt{3/5}\), weights \(\frac{5}{18},\frac{8}{18},\frac{5}{18}\). Compute the estimate and compare with \(e-1\).
- **9.13:** Expected value pricing in finance uses Monte Carlo in high dimensions. State the error behaviour and one variance-reduction idea (name only).
- **9.14:** A \(10\)-dimensional integral by product trapezoid with \(20\) points per axis needs how many evaluations? Contrast with Monte Carlo for \(10^{-3}\) accuracy.

### E. Transfer and review

- **9.15:** Transport the 2-point Gauss rule from \([-1,1]\) to \([a,b]\): give nodes and weights.
- **9.16:** For \(\int_0^1\sqrt{x}dx=2/3\), trapezoid errors at \(n=4,16,64\) are \(-0.0234,-0.00309,-0.000396\). Estimate the observed order.
- **9.17:** A Monte Carlo estimate has standard error \(\sigma/\sqrt N\). How must \(N\) change to cut the error by \(10\)?
- **9.18:** Why does substitution fix \(x^{-1/2}\) but a kink like \(|x|\) needs panel splitting instead?
- **9.19:** Composite Gauss with \(n=3\) per panel on \(m\) panels: total evaluations and degree of exactness per panel?

### F. Optional challenge

- **9.20:** Show the 2-point Gauss rule on \([-1,1]\) integrates \(x^3\) exactly: compute both sides.

<!-- SOLUTIONS -->

**9.R1** \(x=\pm1/\sqrt3=\boxed{\pm0.5774}\) (roots of \(3x^2-1\)).

**9.R2** Sample mean error scales as \(\sigma/\sqrt N\): the average of \(N\) samples concentrates with standard deviation \(\boxed{\sigma/\sqrt N}\).

**9.R3** \([2\sqrt{x}]_0^1=\boxed{2}\).

**9.G1** Nodes \(0.5\pm1/(2\sqrt3)\), weights \(0.5\): values \(\approx0.2113^3+0.7887^3\) times \(0.5\) each: \(0.5(0.00943+0.4906)=\boxed{0.25}\), exact (\(\int_0^1x^3=1/4\); degree \(3\le2\cdot2-1\)).

**9.G2** Need \(\sigma/\sqrt N<10^{-3}\): \(\sqrt N>200\), \(\boxed{N>40000}\).

**9.01** Nodes \(\boxed{\pm1/\sqrt3}\), weights \(\boxed{1,1}\).

**9.02** Degree \(\boxed{2n-1}\).

**9.03** Error divides by \(\boxed{2}\) (\(1/\sqrt{4N}=\tfrac12/\sqrt N\)).

**9.04** \(x=u^2\), \(dx=2u\,du\), \(x^{-1/2}dx=2\,du\): integral \(=\int_0^1 2\,du=\boxed{2}\).

**9.05** Trapezoid is a closed rule needing \(f(0)=+\infty\), undefined. The integrand cannot be evaluated at the endpoint.

**9.06** The coarse-panel estimate and the refined (two-half-panel) estimate; their difference estimates the error (Richardson).

**9.07** Nodes are roots of orthogonal polynomials, which lie strictly inside the interval. Bonus: endpoint singularities are never sampled.

**9.08** In high dimension \(d\): grids cost \(n^{d}\) evaluations for fixed accuracy, while Monte Carlo error \(N^{-1/2}\) is dimension-independent (for bounded variance).

**9.09** The comparison of two quadrature estimates on sampled points can miss features between samples (a narrow spike) and assumes the observed difference bounds the true error; it is strong evidence, not a theorem.

**9.10** Report \(\hat I\pm\) standard error (e.g. \(\hat I\pm1.96\,\sigma/\sqrt N\) for an approximate \(95\%\) interval). Eight bare digits claim precision \(N=100\) cannot supply.

**9.11** (i) \(f(0)\) is undefined — Simpson cannot start. (ii) Even with an open variant, \(f^{(4)}\) blows up at \(0\), so fourth-order convergence fails.

**9.12** Nodes \(0.5-0.3873=0.1127\), \(0.5\), \(0.8873\); values \(e^{0.1127}\approx1.1193\), \(e^{0.5}\approx1.6487\), \(e^{0.8873}\approx2.4286\). Estimate \(\approx\tfrac{5}{18}(1.1193)+\tfrac{8}{18}(1.6487)+\tfrac{5}{18}(2.4286)\approx\boxed{1.71828}\), matching \(e-1\) to about \(10^{-6}\).

**9.13** Error \(\sim N^{-1/2}\) regardless of dimension (for finite variance). Variance reduction: control variates / antithetic variates / importance sampling (names only).

**9.14** \(20^{10}\approx1.02\times10^{13}\) evaluations — impossible. Monte Carlo for \(10^{-3}\) needs \(N\sim(\sigma/10^{-3})^2\), typically \(10^{6}\)–\(10^{8}\): feasible.

**9.15** Nodes \(\frac{a+b}{2}\pm\frac{b-a}{2\sqrt3}\), weights \(\boxed{(b-a)/2}\) each.

**9.16** From \(n=4\) to \(16\) (factor \(4\)): error ratio \(0.0234/0.00309\approx7.6\), order \(\log_4 7.6\approx1.46\). From \(16\) to \(64\): ratio \(\approx7.8\), order \(\approx1.48\). Observed order \(\approx\boxed{1.5}\), not \(2\): endpoint singularity degrades trapezoid exactly as theory warns.

**9.17** \(N\) must multiply by \(\boxed{100}\) (error \(\propto N^{-1/2}\)).

**9.18** Substitution removes the blow-up by flattening it; a kink \(|x|\) is finite but nonsmooth — splitting the panel at the kink restores smooth-panel assumptions on each side.

**9.19** \(\boxed{3m}\) evaluations; exact for degree \(\le5\) on each panel.

**9.20** Gauss: \(1\cdot(-1/\sqrt3)^3+1\cdot(1/\sqrt3)^3=0\). Exact: \([x^4/4]_{-1}^1=0\). Equal ✓ (odd integrand, degree \(3=2\cdot2-1\)).
