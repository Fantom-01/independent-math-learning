# 13. First-Order ODEs: Separable, Linear, and Qualitative Analysis

**Starting point:** Derivatives and integrals from Volume 7; direction fields previewed here.

**Destination:** Solve separable and linear first-order equations with integrating factors, read direction fields and equilibria qualitatively, and state existence–uniqueness hypotheses with the standard non-uniqueness exhibit.

## Readiness check

- **13.R1:** Integrate \(\int dx/x\) and \(\int e^x dx\).
- **13.R2:** Solve \(y'=2y\) by inspection (exponential family).
- **13.R3:** Differentiate \(e^{-2t}\) and \(1/(1+t)\).

## 13.1 What an ODE asks

A first-order ODE \(y'=F(t,y)\) asks for functions whose slope at each \(t\) equals the prescribed value. An **initial value problem (IVP)** adds \(y(t_0)=y_0\). Direction fields plot slope segments \(F(t,y)\) on a grid; solutions are curves following the field. Qualitative reading — equilibria (\(F=0\)), sign of \(F\) above/below them, stability — often answers modelling questions without any formula.

**Existence–uniqueness (labelled).** *If \(F\) and \(F_y\) are continuous near \((t_0,y_0)\), the IVP has a unique local solution* (*stated without proof here — Picard iteration; see references; Volume 11/14 develop the analysis*). The continuity hypotheses matter: \(y'=3y^{2/3}\), \(y(0)=0\) has solutions \(y=0\) and \(y=t^3\) (and glued hybrids): non-uniqueness exactly where \(F_y\) blows up. Always ask which branch an initial condition/construction selects.

### Worked example: equilibria and stability for \(y'=y(1-y)\)

Equilibria \(y=0,1\). Sign chart: for \(0<y<1\), \(F=y(1-y)>0\) (solutions rise toward \(1\)); for \(y>1\), \(F<0\) (fall toward \(1\)); for \(y<0\), \(F=y(1-y)<0\) — e.g. \(y=-1\) gives \(F=-2\) — so solutions below \(0\) fall further down, away from \(0\). Hence \(0\) is unstable (above it solutions move up away, below it down away), while \(1\) attracts from both sides. Sign chart decides; the explicit solution \(y=1/(1+Ce^{-t})\) (separable, §13.2) confirms for \(y_0>0\).

:::figure decay-equilibrium
Direction field of \(y'=-2y+4\) (the §13.2 worked equation): slope segments are horizontal on the equilibrium line \(y=2\); above it slopes are negative (solutions fall toward \(2\)), below it positive (solutions rise toward \(2\)). The drawn solutions \(y(0)=10\) (\(y=2+8e^{-2t}\)) and \(y(0)=0\) converge to \(2\) from opposite sides.
:::

## 13.2 Separable equations

\(y'=g(t)h(y)\): divide by \(h(y)\) (losing equilibria where \(h=0\) — record them separately!), integrate both sides. Lost solutions are the classic boundary case: dividing by \(y\) in \(y'=y\) loses \(y\equiv0\), which must be listed by hand.

### Worked example: exponential decay with production

\(y'=-2y+4\), \(y(0)=10\). Separable/linear: equilibrium \(y=2\); set \(u=y-2\), \(u'=-2u\), \(u=8e^{-2t}\); \(y=2+8e^{-2t}\). Long-term: \(2\) (production balances decay). Check \(y(0)=10\), \(y'=-16e^{-2t}\cdot... = -2(y-2)\) correct.

## 13.3 Linear equations and integrating factors

\(y'+p(t)y=q(t)\). Multiply by \(\mu(t)=e^{\int p\,dt}\): \((\mu y)'=\mu q\) (*derived here* by the product rule; any antiderivative works since \(\mu\) up to constant factor). Integrate: \(y=\mu^{-1}\bigl(\int\mu q\,dt+C\bigr)\). Domain warning: \(p,q\) continuous on an interval \(I\); choose \(I\) containing \(t_0\) where they are continuous — across a discontinuity of \(p\) (e.g. \(p=1/t\) at \(0\)) solutions on each side need not glue.

### Worked example: a forced linear equation

\(y'+y=e^t\), \(y(0)=0\). \(\mu=e^t\); \((ye^t)'=e^{2t}\); \(ye^t=e^{2t}/2+C\); \(y(0)=0\Rightarrow C=-1/2\); \(y=\tfrac12(e^t-e^{-t})=\sinh t\). Check: \(y'=\cosh t\) and \(y'+y=\cosh t+\sinh t=e^t\). Correct.

:::figure direction-field-logistic
Direction field of \(y'=y(1-y)\) with solution curves from \(y_0=-0.5,0.5,2\). Slopes vanish on \(y=0\) and \(y=1\) (equilibrium lines, drawn solid). Solutions below \(0\) fall; between \(0\) and \(1\) rise to \(1\); above \(1\) fall to \(1\): the sign chart of the worked example, drawn.
:::

Common mistakes: (i) dividing away equilibrium solutions; (ii) integrating factor with \(\int p\) missing a branch (e.g. \(p=1/t\) gives \(\mu=|t|\) — use \(\mu=t\) on \(t>0\), \(|t|\) sign care on \(t<0\)); (iii) asserting uniqueness where \(F_y\) fails.

### Guided practice

- **13.G1:** Solve \(y'=y^2\), \(y(0)=1\) (separable; state interval).
- **13.G2:** Solve \(y'-2y=3t\) by integrating factor (particular \(at+b\) guess acceptable, then verify).

## Chapter summary

First-order ODEs are slope prescriptions. Separable equations divide (recording lost equilibria); linear equations \(y'+py=q\) are solved by \(\mu=e^{\int p}\) (derived). Direction fields and sign charts give stability information formulas may hide. Existence–uniqueness needs continuity of \(F\) and \(F_y\) (labelled counterexample \(y'=3y^{2/3}\)).

## Independent exercises

### A. Fluency

- **13.01:** Equilibria of \(y'=y^2-y\).
- **13.02:** Solve \(y'=2ty\), \(y(0)=3\).
- **13.03:** Give the integrating factor \(\mu(t)\) (\(t>0\)) for \(y'+(2/t)y=q(t)\).
- **13.04:** Solve \(y'=-y\), \(y(0)=5\).
- **13.05:** Lost solution when dividing in \(y'=3y\).
- **13.06:** Direction sign: \(y'=t-y\) at \((0,5)\) (slope value).

### B. Understanding

- **13.07:** Why must equilibria with \(h(y)=0\) be recorded separately in separable solution?
- **13.08:** What does \(F_y\) continuity buy in uniqueness, in the \(3y^{2/3}\) example?
- **13.09:** Why do direction fields show non-intersecting solution curves under uniqueness hypotheses?

### C. Checks and counterexamples

- **13.10:** Claim: " \(y'=3y^{2/3}\), \(y(0)=0\) has only \(y=t^3\)." Refute.
- **13.11:** Claim: "The IVP \(y'=1/(1+t^2)\), \(y(0)=0\) has no solution because slopes vary." Verdict?

### D. Applications

- **13.12:** Drug decay with infusion: \(y'=-0.5y+10\), \(y(0)=0\): equilibrium and \(y(t)\) formula.
- **13.13:** Cooling: \(T'=-0.1(T-20)\), \(T(0)=80\): \(T(t)\).
- **13.14:** Population logistic \(P'=2P(1-P/100)\): equilibria and stability by sign chart.

### E. Transfer and review

- **13.15:** Solve \(y'+2y=4\), \(y(0)=0\) (answer \(2-2e^{-2t}\)).
- **13.16:** Solve the separable equation \(y'=-y/(1+t)\) with \(y(0)=2\) (domain \(t>-1\)).
- **13.17:** Solve \(y'+y=\sin t\) with \(y(0)=0\) via the integrating factor (evaluate \(\int e^t\sin t\,dt\) by parts).
- **13.18:** Show \(y=t^3\) and \(y=0\) both satisfy \(y'=3y^{2/3}\) (\(y^{2/3}=(y^{1/3})^2\) real cube root).
- **13.19:** Break-even analysis: \(y'=y(1-y)\) sign chart on \((-\infty,0),(0,1),(1,\infty)\).

### F. Optional challenge

- **13.20:** Glue solutions of \(y'=3y^{2/3}\), \(y(0)=0\): \(y=0\) for \(t\le c\), \(y=(t-c)^3\) for \(t\ge c\) (any \(c\ge0\)) — verify \(C^1\) at \(c\) (derivative \(0\) both sides) and state why uniqueness fails.

<!-- SOLUTIONS -->

**13.R1** \(\ln|t|+C\) (\(t\ne0\)), \(e^t+C\).

**13.R2** \(y=Ce^{2t}\).

**13.R3** \(-2e^{-2t}\); \(-1/(1+t)^2\).

**13.G1** \(-1/y=t+C\); \(y(0)=1\Rightarrow C=-1\); \(y=\boxed{1/(1-t)}\) on \(t<1\) (blows up at \(t=1\): interval of existence matters).

**13.G2** \(\mu=e^{-2t}\); \((\!ye^{-2t}\!)'=3te^{-2t}\); particular \(y_p=-\tfrac32t-\tfrac34\) (verify: \(y_p'-2y_p=(-\tfrac32)-2(-\tfrac32t-\tfrac34)=3t\)). General \(y=Ce^{2t}-\tfrac32t-\tfrac34\).

**13.01** \(y^2-y=y(y-1)=0\): \(\boxed{y=0,1}\).

**13.02** \(\ln|y|=t^2+C\); \(y=\boxed{3e^{t^2}}\).

**13.03** \(\mu=e^{\int 2/t\,dt}=\boxed{t^2}\) (\(t>0\)).

**13.04** \(y=\boxed{5e^{-t}}\).

**13.05** Dividing by \(y\) loses \(y\equiv\boxed0\) unless it is recorded; here it is the \(C=0\) member of \(Ce^{3t}\), so no solution is actually lost — contrast \(y'=y^2\), where \(y\equiv0\) is not in the family \(y=1/(C-t)\) and must be added by hand.

**13.06** Slope \(0-5=\boxed{-5}\).

**13.07** Dividing by \(h(y)\) assumes \(h(y)\ne0\) along the solution; constant solutions \(y\equiv y_*\) with \(h(y_*)=0\) satisfy the ODE but are invisible after division (unless they appear as limits of the family).

**13.08** \(F_y=2y^{-1/3}\) blows up at \(y=0\), so the uniqueness theorem's hypothesis fails exactly at the initial point — permitting the extra branches through \((0,0)\).

**13.09** Two solution curves through one point would violate uniqueness (both would be solutions of the same IVP); with \(F,F_y\) continuous the direction field's integral curves cannot cross.

**13.10** \(y\equiv0\) also satisfies it (\(0=0\)) with \(y(0)=0\); also glued hybrids (13.20). The claim misses non-uniqueness.

**13.11** False alarm: solution exists, \(y=\arctan t\) ( \(y'=1/(1+t^2)\), \(y(0)=0\)). Varying slopes are normal; uniqueness hypotheses hold ( \(F\) independent of \(y\)).

**13.12** Equilibrium \(y=20\); \(y=20-20e^{-0.5t}\) ( \(y(0)=0\) ).

**13.13** \(T-20=60e^{-0.1t}\); \(T=\boxed{20+60e^{-0.1t}}\).

**13.14** Equilibria \(0\) (unstable) and \(100\) (stable): sign: \(P'=2P(1-P/100)>0\) for \(0<P<100\), \(<0\) for \(P>100\).

**13.15** \(\mu=e^{2t}\); \(y=2-2e^{-2t}\) (\(y(0)=0\)). \(\boxed{2-2e^{-2t}}\).

**13.16** \(\ln|y|=-\ln|1+t|+C\); \(y=2/(1+t)\) (\(t>-1\)). \(\boxed{y=2/(1+t)}\).

**13.17** \(\mu=e^t\); \((ye^t)'=e^t\sin t\); \(\int e^t\sin t\,dt=\tfrac12e^t(\sin t-\cos t)\); \(y=\tfrac12(\sin t-\cos t)+Ce^{-t}\); with \(y(0)=0\): \(0=\tfrac12(0-1)+C\), so \(C=1/2\) and \(\boxed{y=\tfrac12(\sin t-\cos t+e^{-t})}\). Check: \(y'+y=\tfrac12(\cos t+\sin t-e^{-t})+\tfrac12(\sin t-\cos t+e^{-t})=\sin t\).

**13.18** \(y=t^3\): LHS \(3t^2\); RHS \(3(t^3)^{2/3}=3t^2\) (real cube root squared). \(y=0\): \(0=0\).

**13.19** \(F=y(1-y)\): \((-\infty,0)\): \((-)(+)=-\) (falling, away from \(0\)); \((0,1)\): \(+\) (rising to \(1\)); \((1,\infty)\): \(-\) (falling to \(1\)). Hence \(0\) unstable, \(1\) stable (from both sides in \(y>0\) region).

**13.20** At \(t=c\): left value/slope \(0,0\); right \((t-c)^3\) value \(0\), derivative \(3(t-c)^2=0\). \(C^1\) glue satisfies ODE on each piece and at \(c\) (both one-sided derivatives \(0=F(c,0)\)). Continuum of solutions through \((0,0)\) for all \(c\ge0\) (plus \(y=0\) forever): uniqueness fails because \(F_y\) is singular at \(y=0\).
