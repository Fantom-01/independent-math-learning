# 16. Numerical Solution of ODEs and Modelling Synthesis

**Starting point:** ODE theory from Chapters 13–15; floating-point/error ideas from Volume 9 Chapter 1.

**Destination:** Implement Euler and Runge–Kutta steps by hand, estimate their errors by step-halving, state stability limits for stiff/decaying modes, and assemble the whole volume into modelling workflows (growth, oscillators, flows).

## Readiness check

- **16.R1:** One Euler step for \(y'=-y\), \(y_0=1\), \(h=0.1\): \(y_1\).
- **16.R2:** Taylor: \(e^{-0.1}\approx0.9048\) (recall), compare with 16.R1.
- **16.R3:** Arithmetic: \((1-0.1)^2=0.81\).

## 16.1 Euler's method and global error

Euler: \(y_{n+1}=y_n+hF(t_n,y_n)\). Local truncation error \(O(h^2)\) per step (Taylor: \(y(t+h)=y+hy'+\tfrac{h^2}2y''+\cdots\), Euler keeps \(hy'\)); global error \(O(h)\) over a fixed interval (*stated without proof here — error accumulation via Lipschitz constant; Volume 9 treats the numerical-analysis framework. Proof status labelled.*). For \(y'=\lambda y\) with \(\lambda<0\), Euler factor \(1+h\lambda\) must satisfy \(|1+h\lambda|\le1\) for non-growing numerical solutions: **stability limit** \(h\le2/|\lambda|\). Violating it produces growing oscillations that are pure numerical artifacts (worked example).

### Worked example: Euler vs exact decay

\(y'=-y\), \(y_0=1\), \(h=0.5\) to \(t=1\): Euler: \(1\to0.5\to0.25\). Exact: \(e^{-1}\approx0.368\). Error \(0.118\). Halve \(h=0.25\): factor \(0.75\) four times: \(0.75^4=0.316\); error \(0.052\). Ratio \(\approx2.3\) for halving — consistent with first order (error \(\propto h\)). Step-halving is the practical error estimator: difference between \(h\) and \(h/2\) results estimates the finer error (here \(|0.316-0.25|=0.066\), same order as true error \(0.052\) — an estimate, not a certificate).

:::figure euler-stability
Euler iterates for \(y'=-y\) with \(h=0.5\) (factor \(0.5\), monotone decay: \(0.25\) at \(t=1\) vs exact \(e^{-1}\approx0.37\)) and \(h=2.5\) (factor \(-1.5\): iterates \(1,-1.5,2.25\) at their true times \(t=0,2.5,5\), drawn connected, oscillate with growing magnitude — stability limit \(h\le2\) violated). The exact curve \(e^{-t}\) decays monotonically; the \(h=2.5\) sawtooth is entirely numerical error.
:::

:::figure rk4-steps
Exact decay \(e^{-t}\) (solid) with Euler steps \(h=0.5\) (squares: \(1,0.5,0.25\) at \(t=0,0.5,1\)) and RK4 steps \(h=0.5\) (circles: \(1\) and \(0.60677\) at \(t=0.5\), continuing near the exact curve). One RK4 step at \(h=0.5\) errs by \(2.4\times10^{-4}\); one Euler step errs by \(0.107\) (§16.2). Step size alone does not compare methods — order does.
:::

## 16.2 Runge–Kutta (RK4) and higher order

RK4 samples the slope four times per step (weights \(1,2,2,1\) over \(h/6\)) and has local error \(O(h^5)\), global \(O(h^4)\) (*stated without proof; Taylor matching in Volume 9's spirit*). For \(y'=\lambda y\), RK4's stability function is the truncated exponential \(1+z+z^2/2+z^3/6+z^4/24\), \(z=h\lambda\), stable (magnitude \(\le1\)) for \(z\in[-2.78,0]\) on the negative real axis approximately (*stated*). Higher order does not remove stability limits; stiff problems (widely separated decay rates) need implicit methods (named here, treated in references).

### Worked example: one RK4 step

\(y'=-y\), \(y_0=1\), \(h=0.5\): \(k_1=-1\); \(k_2=-(1-0.25)=-0.75\); \(k_3=-(1-0.1875)=-0.8125\); \(k_4=-(1-0.40625)=-0.59375\). \(y_1=1+\tfrac{0.5}6(-1-1.5-1.625-0.59375)=1-0.39323=0.60677\). Exact \(e^{-0.5}=0.60653\). Error \(2.4\times10^{-4}\) in one step — vs Euler's \(|0.5-0.6065|=0.107\). Order matters enormously at fixed \(h\).

## 16.3 Modelling synthesis

The volume's arc in one workflow: (1) state variables and units; (2) write balance/rate laws as ODEs (Chapters 13–15); (3) check equilibria/stability qualitatively; (4) solve analytically where possible, numerically otherwise with step-halving error control (this chapter); (5) validate against data/limits (conservation: e.g. divergence-free flow \(\nabla\cdot\mathbf{u}=0\), Chapter 11, for incompressible models; energy for oscillators). A model whose numerical solution changes qualitatively under step-halving is not yet a result.

### Worked example: SIR-lite (two-species sketch)

Prey–predator \(x'=x(1-y),\ y'=y(x-1)\) type (Lotka–Volterra form, coefficients \(1\) for computation): equilibrium \((1,1)\), linearisation centre (Chapter 15). Numerically: Euler with large \(h\) drifts outward spuriously (energy growth artifact); RK4 with small \(h\) stays on near-closed orbits. Lesson: centres are numerically fragile — step-halving is mandatory before claiming periodicity. (Exact closed orbits need a conserved quantity proof, not numerics.)

Common mistakes: (i) trusting one \(h\) without halving; (ii) stability-limit violations read as physics; (iii) global error claims from local order alone; (iv) modelling without units/equilibria checks (Chapters 13–15 first, numerics second).

### Guided practice

- **16.G1:** Euler \(h=0.25\) two steps for \(y'=-y\), \(y_0=1\); exact \(e^{-0.5}\) comparison.
- **16.G2:** Stability limit for Euler on \(y'=-10y\).

## Chapter summary

Euler (global \(O(h)\), stability \(h|\lambda|\le2\) for decay) and RK4 (global \(O(h^4)\), stability \(z\gtrsim-2.78\)) turn ODEs into arithmetic; step-halving estimates error, stability limits forbid artefacts. Modelling closes the loop: balance laws \(\to\) equilibria/stability \(\to\) analytic or numerical solution \(\to\) validation. Finite computations evidence behaviour; they do not prove it (the volume's refrain since Chapter 1).

## Independent exercises

### A. Fluency

- **16.01:** Euler step \(y'=-2y\), \(y_0=3\), \(h=0.1\): \(y_1\).
- **16.02:** Stability limit \(h\) for Euler on \(y'=-10y\).
- **16.03:** Global order of Euler and RK4 (state).
- **16.04:** Exact \(e^{-1}\) to 3 decimals.
- **16.05:** RK4 factor for \(y'=\lambda y\), \(h=1,\lambda=-1\): \(k\)-sum formula value (use §16.2 polynomial at \(z=-1\)).
- **16.06:** Error \(|0.25-0.368|\) for §16.1 Euler \(h=0.5\) at \(t=1\).

### B. Understanding

- **16.07:** Why does local \(O(h^2)\) become global \(O(h)\) for Euler?
- **16.08:** What is a stability limit, and what artifact signals its violation?
- **16.09:** Why step-halve instead of trusting a single run?

### C. Checks and counterexamples

- **16.10:** Claim: "RK4 has no stability limit because it is fourth order." Refute.
- **16.11:** Claim: "Euler with \(h=2.5\) on \(y'=-y\) shows solutions oscillate." Diagnose.

### D. Applications

- **16.12:** Population \(P'=0.5P\), Euler \(h=0.2\), \(P_0=100\): \(P_1,P_2\) and exact comparison at \(t=0.4\).
- **16.13:** Cooling \(T'=-0.1(T-20)\) Euler \(h=1\), \(T_0=80\): \(T_1\).
- **16.14:** Oscillator system Euler \(h=0.5\) on \(x'=y,y'=-x\) from \((1,0)\): two steps, norm growth artifact? Compute.

### E. Transfer and review

- **16.15:** Euler \(h=0.5\) vs \(h=0.25\) errors at \(t=1\) for \(y'=-y\) (values \(0.25,0.316\); exact \(0.368\)): observed ratio and order inference.
- **16.16:** RK4 one step \(h=0.5\) for \(y'=-y\) gave \(0.60677\): error vs \(e^{-0.5}\).
- **16.17:** Modelling checklist: list five steps from §16.3 in order.
- **16.18:** Divergence-free check: \(\mathbf{u}=(x,-y)\)? \(\nabla\cdot=0\)? Compute and state incompressibility verdict.
- **16.19:** Stiff example name: \(y'=-1000y+\ldots\) why explicit RK struggles (stability \(h\lesssim0.0028\)).

### F. Optional challenge

- **16.20:** Richardson extrapolation for Euler: improved estimate \((2y_{h/2}-y_h)\) (first-order cancellation). Apply to §16.1: \((2\cdot0.316-0.25)=0.383\) vs exact \(0.368\): error \(0.015\). State assumption (smooth error expansion) and limit (stability unchanged).

<!-- SOLUTIONS -->

**16.R1** \(y_1=1+0.1(-1)=\boxed{0.9}\).

**16.R2** Euler \(0.9\) vs exact \(\approx0.9048\): error \(\approx0.0048\) (local \(O(h^2)=0.01\) scale).

**16.R3** \(\boxed{0.81}\).

**16.G1** \(1\to0.75\to0.5625\); exact \(e^{-0.5}\approx0.6065\); error \(\approx0.044\).

**16.G2** \(h\le2/10=\boxed{0.2}\).

**16.01** \(y_1=3+0.1(-6)=\boxed{2.4}\).

**16.02** \(\boxed{h\le0.2}\).

**16.03** Euler global \(\boxed{O(h)}\); RK4 global \(\boxed{O(h^4)}\) (stated, §16.1–16.2).

**16.04** \(\boxed{0.368}\).

**16.05** Polynomial at \(z=-1\): \(1+z+z^2/2+z^3/6+z^4/24=1-1+0.5-1/6+1/24=0.375\). RK4 amplification \(\boxed{0.375}\) per step \(h=1\) (exact \(e^{-1}=0.368\), close).

**16.06** \(\boxed{0.118}\) (\(0.368-0.25\)).

**16.07** \(O(1/h)\) steps each contributing local \(O(h^2)\) errors (propagated with Lipschitz control): total \(O(h)\). The stated accumulation is the labelled theorem of §16.1.

**16.08** Max step for numerical stability of a decaying mode (\(|1+h\lambda|\le1\) Euler). Violation: growing oscillations alternating in sign — artifact, not solution behaviour (exact \(e^{\lambda t}\) decays monotonically for real \(\lambda<0\)).

**16.09** One run gives no error information; comparing \(h\) vs \(h/2\) estimates the error by the observed order and detects stability/artefact problems before modelling conclusions are drawn.

**16.10** RK4 amplification \(R(z)=1+z+z^2/2+z^3/6+z^4/24\) exceeds \(1\) in magnitude for \(z<-2.78\) (real): e.g. \(z=-10\): \(R(-10)=1-10+50-1000/6+10000/24=291\). Fourth order improves accuracy inside the stability region, not its existence. (Stated polynomial; direct substitution refutes the claim.)

**16.11** Factor \(1-2.5=-1.5\): iterates \(1,-1.5,2.25,\dots\) grow in magnitude with alternating sign. Exact solution \(e^{-t}\) does neither: pure stability-limit artifact (\(h>2\)).

**16.12** \(P_1=100+0.2\cdot50=110\); \(P_2=110+0.2\cdot55=121\). Exact \(100e^{0.2}=122.14\) at \(t=0.4\)? \(e^{0.5\cdot0.4}=e^{0.2}\approx1.2214\): \(122.14\). Euler error \(\approx1.14\).

**16.13** \(T_1=80+1\cdot(-0.1\cdot60)=\boxed{74}\).

**16.14** \((1,0)\to(1,-0.5)\to(0.75,-1.0)\)? Step: \(\mathbf{x}_1=(1+0.5\cdot0,\ 0+0.5\cdot(-1))=(1,-0.5)\); \(\mathbf{x}_2=(1+0.5(-0.5),\ -0.5+0.5(-1))=(0.75,-1.0)\). Norms: \(1\to\sqrt{1.25}\approx1.118\to1.25\): growing — Euler energy artifact on a centre (exact flow preserves radius \(1\)). Step-halving/RK4 needed.

**16.15** Errors: \(h{=}0.5: 0.118\); \(h{=}0.25: 0.052\). Ratio \(2.27\approx2\): consistent with order \(1\) (error halves with \(h\)). (Finite-computation evidence, not a proof of order — labelled theorem in §16.1.)

**16.16** \(|0.60677-0.60653|\approx\boxed{2.4\times10^{-4}}\).

**16.17** (1) variables/units; (2) rate/balance ODEs; (3) equilibria & stability; (4) analytic/numerical solution with step-halving; (5) validation (conservation, data, limits).

**16.18** \(\nabla\cdot(x,-y)=1-1=\boxed0\): divergence-free (incompressible-model compatible on domains where the field is \(C^1\) — everywhere here).

**16.19** Decay rate \(|\lambda|=1000\): RK4 stability needs \(h\lesssim2.78/1000\approx0.0028\) regardless of accuracy needs — thousands of forced steps: stiffness. Implicit methods (named) remove the stability barrier.

**16.20** With smooth global error \(y_h=y_{exact}+Ch+O(h^2)\): \(2y_{h/2}-y_h=y_{exact}+O(h^2)\) (the \(Ch\) terms cancel). Numbers: \(2(0.3164)-0.25=0.3828\); error \(|0.3828-0.3679|=0.0149\), better than both raw Eulers. Assumption: asymptotic error expansion (smooth \(F\), step in stability region); extrapolation does not fix instability.

