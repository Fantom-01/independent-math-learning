# 6. Limits, Continuity, Analyticity, Cauchy–Riemann

**Starting point:** \(\mathbb{C}\) as plane (Chs. 1–5); real partial derivatives (Vol. 7).

**Destination:** Define complex limit/derivative, prove Cauchy–Riemann equivalence under stated regularity, and separate differentiability at a point from analyticity.

## Readiness check

- **6.R1:** Complex limit \(f(z)\to L\) as \(z\to a\): \(\varepsilon\)-\(\delta\) with \(|z-a|,|f(z)-L|\).
- **6.R2:** Derivative \(f'(a)=\lim_{h\to0}[f(a+h)-f(a)]/h\), \(h\in\mathbb{C}\).
- **6.R3:** \(f(z)=\bar z\) differentiable anywhere? (Guess via \(h\) real vs imag quotients.)

## 6.1 Limits and complex differentiability

Topology/metric \(|z-a|\) from Ch. 1 Vol. 13 pattern: \(f\) continuous at \(a\) iff \(\varepsilon\)-\(\delta\); sequences \(z_n\to a\iff f(z_n)\to f(a)\) in metric \(\mathbb{C}\) (**stated** metric sequential criterion Vol. 13). \(f\) **(complex) differentiable at \(a\)** if limit of difference quotient exists (all complex \(h\to0\) directions). **Analytic (holomorphic) on open \(\Omega\)** if differentiable at every point of \(\Omega\). Theorem (deep, Ch. 8): differentiable on open \(\Rightarrow\) analytic power-series behaviour — differentiability at isolated points weaker (example \(z^2\sin(1/z)\)-flavour complex analogue **named**: differentiable at \(0\) defined... \(f(z)=z^2\sin(1/z),f(0)=0\) differentiable at \(0\) with derivative \(0\) by \(|f/h|\le|h|\), not analytic at \(0\) (essential singularity Ch. 11 preview) — **stated example**, computations elementary here).

### Worked example: \(\bar z\) nowhere differentiable (proved)

Quotient along real \(h=t\): \([\overline{a+t}-\bar a]/t=1\). Along imaginary \(h=it\): \([\overline{a+it}-\bar a]/(it)=(-it)/(it)=-1\). Limits differ \(\Rightarrow\) no derivative at any \(a\). **Proved** two-direction test — basic necessary-condition tool.

## 6.2 Cauchy–Riemann equations (proved equivalence, hypotheses explicit)

Write \(f=u+iv\), \(u,v\) real functions of \((x,y)\). **Theorem.** If \(u,v\) have continuous partial derivatives in a neighbourhood ( \(C^1\) hypothesis), then \(f\) complex-differentiable \(\iff\) CR hold throughout:

\[
u_x=v_y,\qquad u_y=-v_x.
\]
*Proof sketch (\(\Rightarrow\)):* restrict \(h\) real/imaginary gives \(f'(a)=u_x+iv_x=u_y?\) computations: real direction quotient \(\to u_x+iv_x\); imaginary \(h=it\): quotient \(\to (u_y+iv_y)/i=v_y-iu_y\) (since \(\Delta f\approx t(u_y+iv_y)\) divided by \(it\)); equality of the two direction limits is exactly CR. (\(\Leftarrow\)) \(C^1\) + CR \(\Rightarrow\) increment \(f(a+h)-f(a)=f'(a)h+o(|h|)\) via real differentiability \(o(|h|)\) estimates (Vol. 7/11 multivariable flavour — **sketched**, \(o\) bookkeeping flagged; \(C^1\) essential for this direction's proof here). Without \(C^1\), CR + differentiability of \(u,v\) at point \(\Rightarrow\) \(f\) differentiable at point (Looman–Menchoff flavour **stated without proof** — flagged, not used).

:::figure conformal-z2
\(f(z)=z^2\): square grid (left) maps to parabolic curves (right, computed \((a^2-b^2,2ab)\)). Angles preserved where \(f'=2z\ne0\) (conformal preview Ch. 14): grid orthogonality survives in picture — CR equivalent to angle preservation regularity **stated** Ch. 14.

:::

## 6.3 Standard analytic functions

Polynomials, \(e^z,\sin,\cos\) entire (**proved** series differentiation termwise inside radius — Vol. 11 Ch. 16 stated termwise rules applied, flagged dependency). \(\operatorname{Log}z\) analytic on slit plane with derivative \(1/z\) (**proved** CR: \(u=\ln r,v=\theta\) partials \(u_x=x/r^2,v_y=x/r^2\) etc. — computation sketch flagged). \(1/z\) analytic on \(\mathbb{C}\setminus0\).

### Boundary cases and a second worked example

**Second worked example (CR failure located precisely).** \(f(z)=z\bar z=|z|^2\): \(u=x^2+y^2\), \(v=0\). CR: \(u_x=2x\stackrel{?}{=}v_y=0\) and \(u_y=2y\stackrel{?}{=}-v_x=0\): both hold only at \((0,0)\). Direct quotient at \(0\): \(|h|^2/h=\bar h\to0\), so \(f'(0)=0\) exists (6.G2). At \(a\ne0\): real-direction quotient \(\to2a_x\)-type vs imaginary-direction \(\to\) different values (CR failure predicts). Moral: CR at a point (here true only at \(0\)) matches differentiability at that point in this example, but the **proved** theorem requires \(C^1\) in a neighbourhood — pointwise CR without regularity is **not** sufficient in general (Looman–Menchoff **stated** needs \(u,v\) differentiable at point).

**Boundary cases.** (i) \(f\) constant: \(u_x=u_y=v_x=v_y=0\), CR holds, \(f'=0\) conformal fails (Ch. 14). (ii) \(f(z)=z\): \(u=x,v=y\), CR \(1=1,\ 0=0\) ✓. (iii) \(f(z)=\bar z\): \(u=x,v=-y\): \(u_x=1\ne-1=v_y\) everywhere (worked example). (iv) Differentiable at \(0\) only (\(|z|^2\), \(z^2\sin(1/z)\) flavour) \(\ne\) analytic at \(0\) (needs neighbourhood) — Ch. 8 upgrades neighbourhood differentiability to power series.

### Guided practice

- **6.G1:** CR test for \(f(z)=z^2\): \(u=x^2-y^2,\ v=2xy\); \(u_x=2x=v_y\), \(u_y=-2y=-v_x\) ✓ everywhere.
- **6.G2:** \(f(z)=|z|^2=x^2+y^2\) (real-valued): \(v\equiv0\); CR requires \(u_x=0,u_y=0\) everywhere — false except \(0\): differentiable only at \(0\) with \(f'(0)=0\) (direct quotient \(|h|^2/h=\bar h\to0\)). Point-differentiable ≠ analytic illustration.

## Chapter summary

Complex derivative demands all directions. CR (with \(C^1\)) characterises differentiability. \(\bar z\) fails everywhere (proved). Analyticity on open sets is far stronger (Ch. 8 power series) — isolated-point differentiability does not give analyticity.

## Independent exercises

### A. Fluency

- **6.01:** Derivative of \(z^3\) at \(a\) from definition: \(3a^2\) (factor \(h\), limit).
- **6.02:** \(f(z)=e^z\) derivative \(e^a\) (**stated** series termwise; or limit \([e^h-1]/h\to1\) standard — flag).
- **6.03:** \(f(z)=1/z\) at \(z=2\): derivative \(-1/4\) via quotient algebra.
- **6.04:** Continuity of \(z^2\) at \(1+i\) sequential.
- **6.05:** \(f(z)=\operatorname{Re}z\): differentiable anywhere? CR: \(u=x,v=0\): \(u_x=1\ne0=v_y\) nowhere. (Also two-direction quotients \(1\) vs \(0\).)
- **6.06:** \(f(z)=z\bar z\) derivative at \(0\) only (6.G2 restate for \(|z|^2\)).

### B. Understanding

- **6.07:** Prove \((\Rightarrow)\) CR direction via real/imaginary \(h\) (§6.2).
- **6.08:** Why \(C^1\) in \((\Leftarrow)\) proof here ( \(o(|h|)\) real differentiability estimates) and what stronger theorem is **stated** (Looman–Menchoff).
- **6.09:** Differentiable at point vs analytic on neighbourhood: \(z^2\sin(1/z)\) example status (**stated** essential singularity Ch. 11).

### C. Error analysis

- **6.10:** Student tests only real \(h\) directions for differentiability. Refute \(\bar z\) (real quotient \(1\), imag \(-1\)).
- **6.11:** Student: CR at a point alone \(\Rightarrow\) differentiable there without any regularity. Correct: need \(C^1\) neighbourhood (proved version) or differentiability of \(u,v\) at point (**stated** stronger theorem).

### D. Applications

- **6.12:** CR for \(e^z\): \(u=e^x\cos y,v=e^x\sin y\); \(u_x=e^x\cos y=v_y\); \(u_y=-e^x\sin y=-v_x\) ✓.
- **6.13:** Harmonic conjugates flavour: \(u=x^2-y^2\) conjugate \(v=2xy+C\) (CR determines \(v\) up to constant on convex domains — **stated**; formula here direct).
- **6.14:** \(f(z)=\sin z\) analytic everywhere (series/power **stated** termwise Vol. 11 rules).

### E. Transfer and review

- **6.15:** Algebra rules: \((f+g)',(fg)',(f/g)'\) complex analogues of real rules (quotient-limit algebra Vol. 11 Ch. 4 — **stated** same proofs with complex limits).
- **6.16:** Chain rule complex (**stated**; \(o(h)\) care Vol. 11 Ch. 10 carries over).
- **6.17:** \(|\,f'\,|\) and angle (conformal preview): multiplication by \(f'(a)\) rotates/scales infinitesimally (Ch. 14 **stated** interpretation).
- **6.18:** \(f\) analytic \(\Rightarrow\) \(u,v\) harmonic (\(\Delta u=\Delta v=0\)): \(C^1\)+CR twice-differentiable case — need \(f\) twice differentiable (**stated** Ch. 8 smoothness gives it; here **stated** implication under \(C^2\) hypothesis).

### F. Optional challenge

- **6.19:** Liouville for \(|z|^2\)-type: real-valued analytic \(\Rightarrow\) constant (CR: \(v\equiv0\Rightarrow u_x=u_y=0\)). Prove under \(C^1\) hypothesis.
- **6.20:** Show \(f(z)=\operatorname{Im}z\) is differentiable nowhere (compute its difference quotients along \(h=t\) real and \(h=it\) imaginary at a general point \(a\); also verify via CR).

<!-- SOLUTIONS -->

**6.R1** §6.1.

**6.R2** §6.1.

**6.R3** Nowhere (worked example).

**6.G1** CR verified.

**6.G2** Only at \(0\), derivative \(0\).

**6.01** \([(a+h)^3-a^3]/h=3a^2+3ah+h^2\to3a^2\).

**6.02** \([e^{a+h}-e^a]/h=e^a[e^h-1]/h\); limit \([e^h-1]/h\to1\) from series \(1+h+\cdots\) (**sketched/stated** termwise dependency flagged).

**6.03** \([1/(2+h)-1/2]/h=-1/[2(2+h)]\to-1/4\).

**6.04** \(|z_n^2-(1+i)^2|=|z_n-(1+i)||z_n+(1+i)|\to0\) (bounded second factor eventually).

**6.05** Nowhere (CR/quotients as stated).

**6.06** 6.G2.

**6.07** §6.2 computations: real \(h\): \(u_x+iv_x\); imag \(h=it\): quotient \(\to v_y-iu_y\); equality equivalent CR (real/imag parts).

**6.08** \(C^1\) gives uniform \(o(|h|)\) for \(u,v\) jointly (**sketched**); Looman–Menchoff **stated without proof**.

**6.09** \(z^2\sin(1/z)\) differentiable at \(0\) (quotient \(\le|h|\)) but no neighbourhood power series (essential singularity Ch. 11 **stated** classification) — point vs neighbourhood distinction.

**6.10** \(\bar z\) refutation.

**6.11** Correct hypotheses as stated.

**6.12** CR verified computations.

**6.13** \(v_y=u_x=2x\Rightarrow v=2xy+g(y)\); \(v_x=2y=-u_y=2y\) gives \(g'=0\) on interval \(\Rightarrow C\). (**Proved** on rectangle/convex domain; general domain **stated**.)

**6.14** Series entire (Ch. 5 radius \(\infty\) + Vol. 11 termwise differentiation **stated** rules) \(\Rightarrow\) analytic.

**6.15** Limit algebra with complex sequences (metric sequential criterion **stated** Vol. 13).

**6.16** Chain rule **stated** (\(o(h)\) proof pattern Vol. 11).

**6.17** Infinitesimal multiplication interpretation **stated** Ch. 14 preview.

**6.18** Harmonic conclusion **stated** under \(C^2\)/analytic smoothness (Ch. 8).

**6.19** \(v\equiv0\): CR \(u_x=v_y=0,\ u_y=-v_x=0\) \(\Rightarrow u\) constant on connected open (real MVT Vol. 11 pattern) \(\Rightarrow f\) constant. **Proved under \(C^1\).**

**6.20** Nowhere as computed.
