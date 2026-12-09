# 14. Second-Order Linear ODEs with Constant Coefficients

**Starting point:** First-order linear equations from Chapter 13; quadratics and exponentials/trigonometric functions from Volume 7.

**Destination:** Solve \(y''+ay'+by=f(t)\) by the characteristic equation in all three root cases, handle resonance, and apply initial conditions correctly.

## Readiness check

- **14.R1:** Solve \(m^2+3m+2=0\) (factor).
- **14.R2:** Differentiate \(e^{2t}\sin t\) twice (product rule).
- **14.R3:** Recall \(\frac{d^2}{dt^2}e^{mt}=m^2e^{mt}\) for constant \(m\).

## 14.1 Homogeneous equations: the characteristic equation

For \(y''+ay'+by=0\) (homogeneous), try \(y=e^{mt}\): \(m^2+am+b=0\) (**characteristic equation**). Cases:

- **Distinct real roots** \(m_1\ne m_2\): \(y=C_1e^{m_1t}+C_2e^{m_2t}\).
- **Repeated root** \(m\): \(y=(C_1+C_2t)e^{mt}\) (the \(te^{mt}\) term is essential; *derived* by differentiating in \(m\) / reduction of order — sketched in most texts; here: verify directly that \(te^{mt}\) solves when \(m\) is a double root: substitution gives \((2m+a)te^{mt}\), and the coefficient vanishes because a double root satisfies \(2m+a=0\), shown in the worked example).
- **Complex conjugate roots** \(\alpha\pm i\beta\) (\(\beta>0\)): \(y=e^{\alpha t}(C_1\cos\beta t+C_2\sin\beta t)\).

The general solution is a 2-dimensional space (*stated*: solution space dimension = order for linear equations with continuous coefficients — Wronskian theory; see references). Two independent solutions + constants fixed by \(y(0),y'(0)\).


### Worked example: repeated root

\(y''-4y'+4y=0\): \(m^2-4m+4=(m-2)^2\): \(y=(C_1+C_2t)e^{2t}\). Verify \(te^{2t}\): \(y'=e^{2t}+2te^{2t}\), \(y''=4e^{2t}+4te^{2t}\); \(y''-4y'+4y=(4+4t)e^{2t}-4(1+2t)e^{2t}+4te^{2t}=0\). The \(2m+a=2\cdot2-4=0\) cancellation is the double-root condition at work.

### Worked example: damped oscillation

\(y''+2y'+5y=0\): \(m=-1\pm2i\): \(y=e^{-t}(C_1\cos2t+C_2\sin2t)\). With \(y(0)=1,\ y'(0)=0\): \(C_1=1\); \(y'(0)=-C_1+2C_2=0\Rightarrow C_2=1/2\). Solution \(y=e^{-t}(\cos2t+\tfrac12\sin2t)\), decaying oscillation, period \(\pi\).

:::figure second-order-cases
Solution curves for the three characteristic cases with \(y(0)=1,y'(0)=0\): distinct real roots \((-1,-2)\): \(y=2e^{-t}-e^{-2t}\), monotone decay with zero initial slope (no oscillation); repeated root \(-1\): \(y=(1+t)e^{-t}\), also monotone decay from a flat start, but slower; complex \(-1\pm2i\): decaying oscillation crossing zero. Same initial data, qualitatively different futures — the root type is the classification.
:::

:::figure resonance-growth
Resonant response of \(y''+y=\sin t\) with zero initial data: \(y=\sin t-\tfrac t2\cos t\) (so \(C_1=0,\ C_2=1\)). The envelope grows like \(t/2\) (dashed): bounded forcing, unbounded response — resonance with numbers, over \(0\le t\le4\pi\).
:::

## 14.2 Particular solutions and resonance

For \(y''+ay'+by=f(t)\) with \(f\) built from polynomials, exponentials, sines/cosines: undetermined coefficients — guess the form of \(f\) (with \(t\)-multiplication by the multiplicity if \(f\)'s exponential rate is a characteristic root: **resonance**). Resonance produces secular growth (\(t\)-multiplied responses) even for bounded forcing. General solution \(=\) homogeneous \(+\) particular (*linearity, direct verification*).

### Worked example: resonance

\(y''+y=\sin t\). Characteristic \(m=\pm i\); forcing \(e^{it}\) resonates. Particular \(y_p=-\tfrac t2\cos t\) (try \(At\cos t+Bt\sin t\), solve: \(A=-1/2,B=0\)). General: \(y=C_1\cos t+C_2\sin t-\tfrac t2\cos t\). Amplitude grows linearly in \(t\) despite bounded forcing — the physical resonance warning, with numbers.

## 14.3 Initial values and verification

Always verify by substitution at the end (both ODE and initial conditions). Intervals: constant-coefficient linear equations with continuous forcing have global solutions (*stated; linear theory*) unless forcing itself blows up. Nonlinear \(y''=F(t,y,y')\) is beyond this chapter.

Common mistakes: (i) omitting \(te^{mt}\) for repeated roots; (ii) resonance without the extra \(t\); (iii) omitting the \(y'(0)\) equation when solving for constants; (iv) sign errors in complex-root real forms.

### Guided practice

- **14.G1:** Solve \(y''-3y'+2y=0\), \(y(0)=0,y'(0)=3\) (roots \(1,2\)).
- **14.G2:** Particular solution of \(y''+y=3\) (constant forcing).

## Chapter summary

Constant-coefficient second-order linear ODEs reduce to a quadratic: distinct real, repeated (\(te^{mt}\)), or complex (\(\alpha\pm i\beta\), damped oscillations). Forcing is handled by undetermined coefficients with resonance multiplicity. Two constants from two initial conditions; verify by substitution.

## Independent exercises

### A. Fluency

- **14.01:** Roots for \(m^2-5m+6=0\).
- **14.02:** General solution \(y''-5y'+6y=0\).
- **14.03:** Repeated-root general solution for \(y''+6y'+9y=0\).
- **14.04:** Complex case \(y''+4y'+13y=0\) general solution (roots \(-2\pm3i\)).
- **14.05:** \(y(0)\) for \(y=e^{-t}(C_1\cos2t+C_2\sin2t)\).
- **14.06:** Particular for \(y''+y=0\) forcing zero — homogeneous reminder: is \(y_p=0\) valid? (Yes, trivially.)

### B. Understanding

- **14.07:** Why does a repeated root need \(te^{mt}\) (dimension counting)?
- **14.08:** What is resonance, physically and algebraically?
- **14.09:** Why do two initial conditions determine a second-order solution (under linear theory)?

### C. Checks and counterexamples

- **14.10:** Claim: "Repeated root \(m\): \(y=C_1e^{mt}+C_2e^{mt}\) suffices." Refute by dimension/verification.
- **14.11:** Claim: "For \(y''+y=\sin t\), \(y_p=A\sin t\) works." Test by substitution.

### D. Applications

- **14.12:** Spring \(y''+4y=0\), \(y(0)=1,y'(0)=0\): solution and period.
- **14.13:** RC-circuit analogue \(y''+3y'+2y=0\) with forcing \(y_p\) for constant input \(6\): particular constant.
- **14.14:** Damped oscillator \(y''+0.4y'+y=0\): damping regime (under/critical/over) by roots.

### E. Transfer and review

- **14.15:** Solve \(y''+2y'+y=0\), \(y(0)=2,y'(0)=0\) (repeated \(-1\)).
- **14.16:** \(y''-2y'+10y=0\), \(y(0)=1,y'(0)=0\) (roots \(1\pm3i\): growing oscillation).
- **14.17:** Particular for \(y''+4y=8\cos2t\) (resonance: \(t\sin2t\) term; guess \(At\sin2t\), find \(A\)).
- **14.18:** Verify \(y=(C_1+C_2t)e^{2t}\) solves §14.1 worked equation for arbitrary constants (linearity + check \(te^{2t}\)).
- **14.19:** IVP \(y''+y=0\), \(y(0)=0,y'(0)=2\): solution.

### F. Optional challenge

- **14.20:** Beats: \(y''+y=\cos((1+\varepsilon)t)\) off-resonance amplitude \(\sim1/(2\varepsilon)\) — state qualitatively (without full derivation) how small detuning \(\varepsilon\to0\) recovers linear-in-\(t\) resonant growth on \(t\ll1/\varepsilon\). (Extension: variation of parameters in references.)

<!-- SOLUTIONS -->

**14.R1** \((m+1)(m+2)=0\): \(\boxed{m=-1,-2}\).

**14.R2** \((e^{2t}\sin t)''=e^{2t}(3\sin t+4\cos t)\) — compute: first derivative \(e^{2t}(2\sin t+\cos t)\); second \(e^{2t}(4\sin t+2\cos t+2\cos t-\sin t)=e^{2t}(3\sin t+4\cos t)\).

**14.R3** \((e^{mt})''=m^2e^{mt}\).

**14.G1** \(y=C_1e^t+C_2e^{2t}\); \(y(0)=C_1+C_2=0\); \(y'(0)=C_1+2C_2=3\Rightarrow C_2=3,C_1=-3\): \(\boxed{y=3e^{2t}-3e^t}\).

**14.G2** Constant particular \(\boxed{y_p=3}\) (\(0+3=3\)).

**14.01** \(\boxed{m=2,3}\).

**14.02** \(\boxed{y=C_1e^{2t}+C_2e^{3t}}\).

**14.03** \(m=-3\) repeated: \(\boxed{y=(C_1+C_2t)e^{-3t}}\).

**14.04** \(\boxed{y=e^{-2t}(C_1\cos3t+C_2\sin3t)}\).

**14.05** \(y(0)=\boxed{C_1}\).

**14.06** Yes: \(y_p\equiv0\) always solves the nonhomogeneous equation when \(f\equiv0\) — that is the homogeneous solution itself; "particular" adds nothing for zero forcing.

**14.07** \(e^{mt}\) alone is one function; the solution space is 2-dimensional. With only \(C_1e^{mt}\) the IVP \(y(0)=0,y'(0)=1\) would force \(C_1=0\) and slope \(0\), contradiction. \(te^{mt}\) supplies the missing direction (verified in §14.1).

**14.08** Forcing whose exponential rate matches a characteristic root: the naive particular fails (it solves the homogeneous equation), the true particular needs a \(t\) factor, giving amplitude growing linearly (secular) — a driven oscillator at its natural frequency.

**14.09** The solution space is 2-dimensional (two free constants); \(y(t_0),y'(t_0)\) give two equations, determining them uniquely when the coefficient matrix (the basis evaluated with derivatives) is invertible — for distinct basis solutions it is (Wronskian nonzero, stated).

**14.10** \(C_1e^{mt}+C_2e^{mt}=(C_1+C_2)e^{mt}\) is a 1-parameter family; \(y(0)=0,y'(0)=1\) at \(m\) repeated (e.g. \(y''-4y'+4y=0\), \(m=2\)) needs \(te^{2t}\); the claimed family cannot meet both conditions.

**14.11** \(y_p=A\sin t\): \(y_p''+y_p=0\ne\sin t\) for any \(A\) (sin is homogeneous solution). Resonance needs \(t\cos\)-type terms (§14.2 gives \(-\tfrac t2\cos t\) for sin forcing).

**14.12** \(y=C_1\cos2t+C_2\sin2t\); ICs: \(C_1=1,C_2=0\): \(\boxed{y=\cos2t}\), period \(\boxed\pi\).

**14.13** Constant \(y_p=c\): \(2c=6\Rightarrow\boxed{c=3}\).

**14.14** Roots \(m=-0.2\pm i\sqrt{1-0.04}\): complex with negative real part: \(\boxed{\text{underdamped}}\) (oscillatory decay).

**14.15** \(y=(C_1+C_2t)e^{-t}\); \(y(0)=C_1=2\); \(y'(0)=-C_1+C_2=0\Rightarrow C_2=2\): \(\boxed{y=(2+2t)e^{-t}}\).

**14.16** \(y=e^{t}(C_1\cos3t+C_2\sin3t)\); \(C_1=1\); \(y'(0)=C_1+3C_2=0\Rightarrow C_2=-1/3\): \(\boxed{y=e^t(\cos3t-\tfrac13\sin3t)}\), growing oscillation.

**14.17** Resonant guess \(y_p=At\sin2t\): \(y_p'=A\sin2t+2At\cos2t\); \(y_p''=4A\cos2t-4At\sin2t\); hence \(y_p''+4y_p=4A\cos2t\). Matching \(8\cos2t\) gives \(A=2\): \(\boxed{y_p=2t\sin2t}\).

**14.18** \(te^{2t}\) verified in §14.1; \(e^{2t}\) solves directly (\(m=2\) root); linear combinations solve by linearity (substitute \(C_1,C_2\) terms, factor).

**14.19** \(y=C_1\cos t+C_2\sin t\); \(C_1=0,C_2=2\): \(\boxed{y=2\sin t}\).

**14.20** For forcing \(\cos((1+\varepsilon)t)\) with \(\varepsilon\ne0\), a particular solution is \(A\cos((1+\varepsilon)t)\) with \(A=1/(1-(1+\varepsilon)^2)\approx-1/(2\varepsilon)\); imposing \(y(0)=y'(0)=0\) adds \(-A\cos t\), giving \(y=A[\cos((1+\varepsilon)t)-\cos t]\), a beat of amplitude \(\sim1/(2\varepsilon)\) and period \(\sim2\pi/\varepsilon\). At fixed \(t\), as \(\varepsilon\to0\): \(\cos((1+\varepsilon)t)-\cos t\approx-\varepsilon t\sin t\), so \(y\approx(-1/(2\varepsilon))(-\varepsilon t\sin t)=(t/2)\sin t\) — exactly the resonant response to \(\cos t\) forcing with zero initial data (check: \(y=(t/2)\sin t\) gives \(y''+y=\cos t\)). Thus small detuning recovers linear-in-\(t\) resonant growth on times \(t\ll1/\varepsilon\). (Qualitative statement; full derivation via undetermined coefficients with complex exponentials in references.)
