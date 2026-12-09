# 6. Optimisation: Critical Points, the Hessian Test, and Lagrange Multipliers

**Starting point:** Gradient and level sets from Chapter 5; one-variable optimisation from Volume 7 Chapter 11.

**Destination:** Find and classify critical points with the second-derivative (Hessian) test, handle boundary extrema on closed domains, and solve equality-constrained problems with Lagrange multipliers under stated hypotheses.

## Readiness check

- **6.R1:** For \(f(x)=x^2-4x\), find \(f'(x)\), the critical point, and classify it (Volume 7).
- **6.R2:** Solve \(\nabla f=\mathbf0\) for \(f(x,y)=x^2+y^2\) (system \(2x=0,\ 2y=0\)).
- **6.R3:** Find the maximum of \(f=x+y\) on the segment from \((0,0)\) to \((1,1)\) and say where it occurs (endpoint phenomenon).

## 6.1 Critical points and the first-order condition

At an interior local extremum of a differentiable \(f\), \(\nabla f=\mathbf{0}\) (Fermat's theorem in several variables; *proved* by restricting to lines through the point and applying the one-variable theorem — a proof sketch by reduction). Points with \(\nabla f=\mathbf{0}\) are **critical points**. The condition is necessary, not sufficient: saddles also satisfy it. On a closed bounded domain a continuous \(f\) attains max/min (extreme value theorem, Volume 11 treats it fully; *stated without proof here with hypothesis "closed and bounded"*), and the extremum is at a critical point **or on the boundary** — forgetting the boundary is the most common optimisation error in practice.

### Worked example: critical points of a cubic surface

Let \(f(x,y)=x^3+y^3-3xy\). \(f_x=3x^2-3y=0\Rightarrow y=x^2\); \(f_y=3y^2-3x=0\Rightarrow x=y^2\). Substituting: \(x=x^4\), so \(x=0\) or \(x^3=1\), \(x=1\) (real). Critical points \((0,0)\) and \((1,1)\), with \(f=-2\) at \((1,1)\). Classification needs §6.2.

## 6.2 The Hessian test

Let \(D=f_{xx}f_{yy}-f_{xy}^2\) at a critical point (assuming second partials continuous nearby so Clairaut applies).

- \(D>0,\ f_{xx}>0\): strict local minimum. \(D>0,\ f_{xx}<0\): strict local maximum.
- \(D<0\): saddle point (neither extremum).
- \(D=0\): inconclusive — higher-order terms decide; no test conclusion may be drawn.

(*Proof status: stated without proof here — proof via Taylor expansion to second order with \(C^2\) remainder (Volume 7 Taylor, several variables); see references. The \(D=0\) warnings are part of the theorem.*)

### Worked example: classifying the two points above

\(f_{xx}=6x,\ f_{yy}=6y,\ f_{xy}=-3\). At \((0,0)\): \(D=0-9=-9<0\): saddle. Indeed \(f(t,0)=t^3\) changes sign. At \((1,1)\): \(D=36-9=27>0,\ f_{xx}=6>0\): strict local minimum, value \(-2\). Note \(f\) is unbounded below globally (e.g. \(x\to-\infty,y=0\)), so this is local only; global statements need the boundary/coercivity discussion of §6.1.

:::figure hessian-classification
Three quadratic models \(q(x,y)=\tfrac12(f_{xx}x^2+2f_{xy}xy+f_{yy}y^2)\) near a critical point. Left: \(D>0,f_{xx}>0\) (bowl, minimum). Centre: \(D<0\) (saddle, rises one way, falls the other — here \(x^2-y^2\)). Right: \(D>0,f_{xx}<0\) (dome, maximum). The case \(D=0\) is deliberately not pictured as a bowl: e.g. \(y^2\) (a trough, neither strict min in the plane sense of an isolated point nor saddle) shows why the test is silent there.
:::

Boundary exhibit for \(D=0\): \(f=x^4+y^4\) at \((0,0)\) is a strict minimum with \(D=0\); \(f=x^4-y^4\) is neither extremum with \(D=0\); \(f=x^2\) has a non-strict minimum \(0\) along the entire \(y\)-axis, also with \(D=0\) at \((0,0)\). Three different behaviours, one test outcome: silence required.

:::figure lagrange-tangent
Minimising \(f=x^2+y^2\) subject to \(x+y=1\) (§6.3 worked example): level circles of \(f\) touch the constraint line first at \((1/2,1/2)\), where \(\nabla f=(1,1)\) is parallel to the constraint normal \(\nabla g=(1,1)\) (\(\lambda=1\)). The smallest touching circle has radius \(\sqrt{1/2}\approx0.71\); larger circles cross the line in two points.
:::

## 6.3 Equality constraints: Lagrange multipliers

Problem: extremise \(f\) subject to \(g(x,y)=c\). At a constrained extremum where \(\nabla g\ne\mathbf{0}\) (the constraint qualification), \(\nabla f=\lambda\nabla g\) for some \(\lambda\) (*proof status: stated without proof here; proof idea — tangent direction \(\mathbf{v}\perp\nabla g\) must satisfy \(\nabla f\cdot\mathbf{v}=0\) for all such \(\mathbf{v}\), where \(\nabla g\ne0\) guarantees a spanning tangent space; the "all \(\mathbf{v}\)" step needs the implicit function theorem, §5.3*). Solve \(\nabla f=\lambda\nabla g,\ g=c\) simultaneously, then compare candidate values, including any points where \(\nabla g=\mathbf{0}\) on the constraint (excluded points must be checked separately — e.g. cusps of the constraint curve).

### Worked example: closest point on a line

Minimise \(f=x^2+y^2\) subject to \(x+y=1\). \(\nabla f=(2x,2y)\), \(\nabla g=(1,1)\). \(2x=\lambda,\ 2y=\lambda\Rightarrow x=y\); with \(x+y=1\): \((1/2,1/2)\), distance \(1/\sqrt2\). Geometrically the radius to the foot of the perpendicular is normal to the line — the picture the algebra encodes.

Common mistakes: (i) reporting Lagrange candidates without checking constraint qualification points; (ii) claiming a constrained local max is global without compactness (the constraint set \(x+y=1\) is unbounded; here \(f\to\infty\) at both ends, which must be argued, not assumed); (iii) sign/scaling slips: \(\lambda\) absorbs scaling of \(g\).

### Guided practice

- **6.G1:** Classify the critical point of \(f=x^2+2y^2\) at \((0,0)\) by the Hessian test (preview of §6.2).
- **6.G2:** Maximise \(f=xy\) subject to \(x+y=10,\ x,y\ge0\) by Lagrange, then state the boundary check.

## Chapter summary

Interior extrema of differentiable functions have \(\nabla f=\mathbf{0}\); the Hessian determinant \(D\) classifies nondegenerate cases and is silent at \(D=0\). Global extrema on closed bounded sets also live on the boundary. Equality-constrained extrema satisfy \(\nabla f=\lambda\nabla g\) where \(\nabla g\ne\mathbf{0}\), with qualification failures checked separately and global claims requiring compactness or growth arguments.

## Independent exercises

### A. Fluency

- **6.01:** Critical points of \(f=x^2+y^2\).
- **6.02:** \(D\) and \(f_{xx}\) for \(f=x^2-y^2\) at \((0,0)\); classification.
- **6.03:** Lagrange: extremise \(x^2+y^2\) subject to \(x+y=1\) (value and point).
- **6.04:** Hessian test data for \(f=-x^2-y^2\) at \((0,0)\).
- **6.05:** Critical points of \(f=xy\) (solve \(\nabla f=\mathbf{0}\)).
- **6.06:** \(D\) for \(f=x^4+y^4\) at \((0,0)\) and the correct conclusion.

### B. Understanding

- **6.07:** Why must boundary points be checked for extrema on a closed disk?
- **6.08:** What does \(D=0\) forbid you to conclude? Give two functions with \(D=0\) at a critical point but different behaviour there.
- **6.09:** What goes wrong with Lagrange's equations at a point where \(\nabla g=\mathbf{0}\) on the constraint?

### C. Checks and counterexamples

- **6.10:** Claim: " \(\nabla f=\mathbf{0}\) implies local extremum." Refute.
- **6.11:** Claim: "Lagrange condition \(\nabla f=\lambda\nabla g\) is also sufficient for a (global) maximum." Refute or qualify.

### D. Applications

- **6.12:** Farmer with \(40\) m fencing, three sides against a wall (rectangle \(x\) by \(y\), wall along the \(4\)th side): maximise area \(xy\) subject to \(2y+x=40\) by Lagrange/reduction, state dimensions.
- **6.13:** Closest point on \(2x+y=4\) to origin (Lagrange).
- **6.14:** On the closed disk \(x^2+y^2\le1\), maximise \(f=x+y\): candidates interior + boundary value.

### E. Transfer and review

- **6.15:** Classify \((0,0)\) for \(f=x^3+y^3-3xy\) (recompute \(D\)).
- **6.16:** Extremise \(f=xy\) on \(x^2+y^2=1\) by Lagrange (all sign combinations).
- **6.17:** Show that for \(f=x^2+y^4\) at \((0,0)\): the point is critical with \(D=0\), yet it is a strict local minimum. Why does this not contradict the Hessian test?
- **6.18:** Minimise \(f=x^2+2y^2\) subject to \(x+y=3\) (Lagrange).
- **6.19:** A critical point has \(D>0,f_{xx}>0\). State the conclusion and name the missing hypothesis in the chapter's labelled theorem.

### F. Optional challenge

- **6.20:** Constraint curve \(g(x,y)=(x^2+y^2-1)^3-x^2y^3=0\) has singular points where \(\nabla g=\mathbf{0}\) on it; explain why a constrained extremum of a generic \(f\) could hide there, escaping Lagrange's equations, and what computational habit catches it.

<!-- SOLUTIONS -->

**6.R1** \(f'=2x-4=0\) at \(x=2\); \(f''=2>0\): local (global) minimum, value \(\boxed{-4}\).

**6.R2** \(\boxed{(0,0)}\) is the unique solution.

**6.R3** \(f=x+y\) increases along the segment (\(f(t,t)=2t\)); maximum \(\boxed{2}\) at the endpoint \((1,1)\) — extrema need not be interior critical points, hence §6.1's boundary warning.

**6.G1** \(f_x=2x,f_y=4y\): critical \((0,0)\). \(f_{xx}=2,f_{yy}=4,f_{xy}=0\); \(D=8>0\), \(f_{xx}>0\): strict local (indeed global) minimum.

**6.G2** \(y=\lambda,\ x=\lambda\Rightarrow x=y=5\), \(f=25\). Boundary \(x=0\) or \(y=0\) gives \(f=0\); maximum \(\boxed{25}\) at \((5,5)\).

**6.01** \(f_x=2x=0,\ f_y=2y=0\): \(\boxed{(0,0)}\) only.

**6.02** \(f_{xx}=2,f_{yy}=-2,f_{xy}=0\); \(D=-4<0\): saddle.

**6.03** \((1/2,1/2)\), value \(\boxed{1/2}\) (minimum; global because \(f\to\infty\) along the line at both ends — \(x^2+(1-x)^2\) is a quadratic opening upward).

**6.04** \(f_{xx}=-2<0\), \(D=4>0\): strict local maximum.

**6.05** \(f_x=y=0,\ f_y=x=0\): \(\boxed{(0,0)}\) (saddle: \(D=-1\)).

**6.06** \(f_{xx}=12x^2=0,\ f_{yy}=0,\ f_{xy}=0\) at \(0\); \(D=0\): test inconclusive. Directly \(x^4+y^4\ge0\) with equality only at \(0\): strict minimum anyway.

**6.07** Extreme value theorem guarantees the global extremum is attained somewhere in the closed disk; if not interior-critical, it lies on the boundary circle, which needs its own (one-variable or Lagrange-on-circle) analysis.

**6.08** \(D=0\) forbids any classification from the test: \(x^4+y^4\) (strict minimum at \(0\)) and \(x^4-y^4\) (neither maximum nor minimum at \(0\), since \(f(t,0)=t^4>0\) but \(f(0,t)=-t^4<0\)) both have \(D=0\) there.

**6.09** The tangent-space argument collapses (\(\nabla g=\mathbf{0}\) gives no normal/tangent splitting); the constraint set may have a cusp/corner there, and an extremum can occur at such a point without satisfying \(\nabla f=\lambda\nabla g\) for any \(\lambda\). Those points must be tested directly.

**6.10** \(f=x^2-y^2\) at \((0,0)\): \(\nabla f=\mathbf0\), but \(f>0\) along \(x\)-axis and \(f<0\) along \(y\)-axis arbitrarily near: saddle, no extremum.

**6.11** False as stated: Lagrange points are merely candidates (necessary under qualification); e.g. \(f=xy\) on \(x^2+y^2=1\) (§6.16) satisfies the condition at minima and maxima alike. Global conclusion needs comparison of all candidates plus behaviour at infinity/boundary, or compactness + full candidate list.

**6.12** Area \(A=xy\), wall side \(x=40-2y\): \(A=40y-2y^2\), max at \(y=10\), \(x=20\): \(\boxed{20\text{ m}\times10\text{ m}}\), area \(200\ \text{m}^2\). (Lagrange gives the same: \(\nabla(xy)=\lambda\nabla(x+2y)\) \(\Rightarrow y=\lambda,\ x=2\lambda\).)

**6.13** \(2x=\lambda\cdot2\Rightarrow x=\lambda\); \(2y=\lambda\Rightarrow y=\lambda/2\); constraint \(2\lambda+\lambda/2=4\Rightarrow\lambda=8/5\): point \(\boxed{(8/5,4/5)}\), distance \(\sqrt{(64+16)/25}=4/\sqrt5\approx1.79\).

**6.14** Interior: \(\nabla f=(1,1)\ne0\), none. Boundary \(x=\cos\theta,y=\sin\theta\): \(f=\cos\theta+\sin\theta=\sqrt2\sin(\theta+\pi/4)\le\sqrt2\), max \(\sqrt2\) at \((1/\sqrt2,1/\sqrt2)\). Global max \(\boxed{\sqrt2}\).

**6.15** \(D=f_{xx}f_{yy}-f_{xy}^2=0\cdot0-9=-9<0\) (see §6.2): saddle at \((0,0)\).

**6.16** \(\nabla f=(y,x)=\lambda(2x,2y)\): \(y=2\lambda x,\ x=2\lambda y\Rightarrow x=4\lambda^2x\). Cases: \(\lambda=\pm1/2\) gives \(y=\pm x\) combos; \(x=0\) or \(y=0\) forces the other \(0\), off-constraint. Points: \((1/\sqrt2,1/\sqrt2)\): \(f=1/2\) (max); \((-1/\sqrt2,-1/\sqrt2)\): \(f=1/2\); \((1/\sqrt2,-1/\sqrt2)\): \(f=-1/2\) (min); \((-1/\sqrt2,1/\sqrt2)\): \(f=-1/2\). Max value \(\boxed{1/2}\), min \(\boxed{-1/2}\).

**6.17** \(f_x=2x,f_y=4y^3\): unique critical point \((0,0)\). \(f_{xx}=2,\ f_{yy}=12y^2=0,\ f_{xy}=0\) there, so \(D=0\): test inconclusive. Directly, \(x^2+y^4>0=f(0,0)\) for \((x,y)\ne(0,0)\): a strict local (indeed global) minimum. No contradiction — the theorem makes no claim at \(D=0\); higher-order terms (\(y^4\)) decide here.

**6.18** \(2x=\lambda,\ 4y=\lambda\Rightarrow x=2y\); \(x+y=3\Rightarrow y=1,x=2\): \(\boxed{(2,1)}\), value \(4+2=6\) (minimum, since \(f\to\infty\) along the line).

**6.19** Strict local minimum. Missing hypothesis as labelled: \(C^2\) (continuous second partials) near the point, plus criticality \(\nabla f=\mathbf0\).

**6.20** At singular constraint points the linearised tangent space is undefined/too large; Lagrange derivations assume \(\nabla g\ne0\) so the level set is a smooth curve with a well-defined tangent line. Habit: always list points of the constraint set where \(\nabla g=\mathbf0\) (solve \(g=c,\ \nabla g=\mathbf0\)), evaluate \(f\) there, and include them in the candidate comparison; likewise check boundary/infinity behaviour.

