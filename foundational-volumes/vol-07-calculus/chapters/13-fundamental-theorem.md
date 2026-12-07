# 13. The Fundamental Theorem of Calculus

**Starting point:** Riemann sums from Chapter 12 and derivative rules from Chapters 5–9.

**Destination:** Evaluate definite integrals using antiderivatives, differentiate accumulation functions, and interpret the theorem as a link between change and total change.

## Readiness check

- **13.R1:** Find a function whose derivative is \(x^2\).
- **13.R2:** Differentiate \(x^3/3\).
- **13.R3:** Evaluate \(2^3/3\).

## 13.1 Antiderivatives

A function \(F\) is an **antiderivative** of \(f\) on an interval if

\[
F'(x)=f(x)
\]

for every \(x\) in the interval. Antiderivatives are not unique: if \(F\) is one, then \(F+C\) is another for any constant \(C\). Conversely, two antiderivatives on an interval differ by a constant, because their difference has derivative zero.

For example, \(x^3/3\), \(x^3/3+5\), and \(x^3/3-2\) are all antiderivatives of \(x^2\). We write the indefinite integral

\[
\int x^2\,dx=\frac{x^3}{3}+C.
\]

The \(+C\) records the family of antiderivatives. Omitting it in an indefinite integral loses information; in a definite integral, the constant cancels.

## 13.2 The Fundamental Theorem, evaluation part

**Fundamental Theorem of Calculus (FTC), part 2.** If \(f\) is continuous on \([a,b]\) and \(F\) is any antiderivative of \(f\) on \([a,b]\), then

\[
\int_a^b f(x)\,dx=F(b)-F(a).
\]

The notation \(\left.F(x)\right|_a^b\) means \(F(b)-F(a)\).

This theorem is remarkable: a limit of sums over an interval is computed from values of an antiderivative at the endpoints. The proof combines the mean value theorem with the accumulation function, and we outline it below rather than reproducing a full real-analysis argument.

### Worked example: a polynomial

\[
\int_0^2 x^2\,dx
=\left[\frac{x^3}{3}\right]_0^2
=\frac83-0=\frac83.
\]

Check with a Riemann sum: on \([0,2]\), \(\Delta x=2/n\) and the right endpoints are \(2i/n\). The right sum is

\[
\sum_{i=1}^n\left(\frac{2i}{n}\right)^2\frac2n
=\frac{8}{n^3}\sum_{i=1}^n i^2
=\frac{8(n+1)(2n+1)}{6n^2}
\to\frac{16}{6}=\frac83.
\]

The sigma computation and the antiderivative agree. A mistaken factor of \(2\) in the width or endpoint would show up as a different limit.

## 13.3 The Fundamental Theorem, accumulation part

Define the accumulation function

\[
A(x)=\int_a^x f(t)\,dt.
\]

If \(f\) is continuous, then

\[
A'(x)=f(x).
\]

The rate at which accumulated area grows is the current height of the function. Increasing the upper limit by a small amount \(h\) adds approximately a rectangle of height \(f(x)\) and width \(h\). Dividing by \(h\) and taking the limit gives \(f(x)\).

:::figure accumulation-area
The accumulation function \(A(x)\) measures signed area from \(a\) to \(x\). Its derivative is the height \(f(x)\) of the curve at the moving endpoint.
:::

### Worked example: differentiating an accumulation function

\[
\frac{d}{dx}\int_0^x \sqrt{1+t^2}\,dt=\sqrt{1+x^2}.
\]

If the upper limit is a function \(u(x)\), the chain rule gives

\[
\frac{d}{dx}\int_a^{u(x)}f(t)\,dt=f(u(x))u'(x).
\]

For example,

\[
\frac{d}{dx}\int_0^{x^2}\sin t\,dt=\sin(x^2)\cdot2x.
\]

If the variable is in the lower limit, reverse the limits:

\[
\frac{d}{dx}\int_x^1 f(t)\,dt=-f(x).
\]

## 13.4 Net change

The FTC says that the integral of a rate of change is the net change:

\[
\int_a^b F'(t)\,dt=F(b)-F(a).
\]

If \(F\) is position and \(F'\) is velocity, the integral of velocity is displacement, not necessarily total distance. If velocity changes sign, displacement counts forward and backward motion with opposite signs. Total distance integrates \(|v(t)|\).

For a flow rate \(r(t)\), the integral is the net volume added. If \(r\) can be negative, the model must specify whether negative flow means outflow or reverse motion.

:::figure ftc-net-change
Positive and negative contributions are counted with signs in the integral. The total signed accumulation equals the net change in an antiderivative.
:::

## 13.5 Average value

The average value of a continuous function on \([a,b]\) is

\[
\frac{1}{b-a}\int_a^b f(x)\,dx.
\]

For \(f(x)=x^2\) on \([0,3]\),

\[
\frac13\int_0^3 x^2\,dx
=\frac13\cdot\frac{27}{3}=3.
\]

The average value is a height: a constant function at that height would have the same integral over the interval. It is not necessarily a value actually attained, although the Mean Value Theorem for integrals guarantees attainment for continuous functions.

## 13.6 Conditions and pitfalls

The evaluation theorem requires continuity on the closed interval and an antiderivative valid there. Applying it across a singularity can produce nonsense. For example,

\[
\int_0^1\frac1x\,dx
\]

is not an ordinary integral: \(1/x\) is unbounded near \(0\). Writing \(\ln1-\ln0\) is invalid because \(\ln0\) is not defined. This is an improper integral, treated in Chapter 15.

The variable of integration is a dummy variable:

\[
\int_a^b f(x)\,dx=\int_a^b f(t)\,dt.
\]

Changing the letter does not change the number. Do not confuse the dummy variable with the upper limit \(x\) in an accumulation function.

## 13.7 Why the theorem matters

Before the FTC, computing an integral required summing and taking a limit. The theorem replaces that with antidifferentiation, provided we can find an antiderivative. Differentiation and integration become inverse processes in a precise sense:

\[
\frac{d}{dx}\int_a^x f(t)\,dt=f(x),
\qquad
\int_a^b F'(x)\,dx=F(b)-F(a).
\]

The first says: accumulate, then differentiate, and recover the integrand. The second says: differentiate, then integrate, and recover the net change. Constants and lower limits account for the differences.

### Guided practice

- **13.G1:** Evaluate \(\int_1^3 2x\,dx\).
- **13.G2:** Differentiate \(\int_0^x(t^2+1)\,dt\).

## Chapter summary

An antiderivative reverses differentiation, up to a constant. The FTC evaluates definite integrals as endpoint differences of an antiderivative, and differentiates accumulation functions to recover the integrand. Integrals of rates give net change; total distance or total outflow may require absolute values or separate handling. The theorem requires continuity and valid antiderivatives on the interval.

## Independent exercises

### A. Fluency

- **13.01:** Evaluate \(\int_0^1 x\,dx\).
- **13.02:** Evaluate \(\int_0^2 x^2\,dx\).
- **13.03:** Evaluate \(\int_1^2 \frac1x\,dx\).
- **13.04:** Evaluate \(\int_0^\pi \sin x\,dx\).
- **13.05:** Evaluate \(\int_0^1 e^x\,dx\).
- **13.06:** Evaluate \(\int_1^4 \sqrt{x}\,dx\).

### B. Understanding

- **13.07:** Evaluate \(\int_0^2(3x^2-2x)\,dx\).
- **13.08:** Differentiate \(\int_1^x \frac1t\,dt\).
- **13.09:** Differentiate \(\int_0^{x^2}\sin t\,dt\).

### C. Error analysis

- **13.10:** A learner writes \(\int fg=\int f\int g\). Disprove this with \(f(x)=g(x)=x\) on \([0,1]\).
- **13.11:** A learner evaluates \(\int_0^1 1/x\,dx=\ln1-\ln0\). Explain why the FTC does not apply.

### D. Applications

- **13.12:** A velocity is \(v(t)=3t^2\) m/s. Find the displacement on \([0,2]\).
- **13.13:** Find the average value of \(x^2\) on \([0,3]\).
- **13.14:** Find the signed integral and the geometric area for \(f(x)=x^3\) on \([-1,1]\).

### E. Transfer and review

- **13.15:** A flow rate is \(r(t)=2+t\) L/min. Find the total volume on \([0,3]\).
- **13.16:** Differentiate \(\int_x^1\sqrt{1+t^2}\,dt\).
- **13.17:** Evaluate \(\int_{-2}^2(x^3+1)\,dx\).
- **13.18:** A marginal cost is \(C'(x)=2x+3\) dollars per unit and fixed cost is \(100\). Find \(C(4)\).
- **13.19:** Explain why the FTC fails for the sign function on \([-1,1]\), whose derivative is zero except at \(0\).

### F. Optional challenge

- **13.20:** Outline a proof that \(\dfrac{d}{dx}\int_a^x f(t)\,dt=f(x)\) for continuous \(f\).

<!-- SOLUTIONS -->

**13.R1** \(x^3/3\) (plus any constant).

**13.R2** \(\boxed{x^2}\).

**13.R3** \(\boxed{8/3}\).

**13.G1** \(\left[x^2\right]_1^3=9-1=\boxed{8}\).

**13.G2** By the FTC accumulation part, the derivative is \(\boxed{x^2+1}\).

**13.01** \(\left[x^2/2\right]_0^1=\boxed{1/2}\).

**13.02** \(\left[x^3/3\right]_0^2=\boxed{8/3}\).

**13.03** \(\left[\ln x\right]_1^2=\boxed{\ln2}\).

**13.04** \(\left[-\cos x\right]_0^\pi=-(-1)-(-1)=2\). \(\boxed{2}\).

**13.05** \(\left[e^x\right]_0^1=\boxed{e-1}\).

**13.06** \(\left[\tfrac23x^{3/2}\right]_1^4=\tfrac23(8-1)=\boxed{14/3}\).

**13.07** \(\left[x^3-x^2\right]_0^2=8-4=\boxed{4}\).

**13.08** \(\boxed{1/x}\), \(x>0\).

**13.09** Chain rule with upper limit \(x^2\): \(\boxed{2x\sin(x^2)}\).

**13.10** The left side is \(\int_0^1 x^2\,dx=1/3\). The right side is \(\left(\int_0^1 x\,dx\right)^2=(1/2)^2=1/4\). Since \(1/3\ne1/4\), the claimed product rule is false.

**13.11** \(1/x\) is unbounded as \(x\to0^+\), so it is not continuous on \([0,1]\) and has no finite antiderivative at \(0\). The FTC's hypotheses fail. The improper integral diverges; it is not equal to a real number.

**13.12** \(\int_0^2 3t^2\,dt=[t^3]_0^2=\boxed{8\text{ m}}\).

**13.13** \(\frac13\int_0^3 x^2\,dx=\frac13\cdot\frac{27}{3}=\boxed{3}\).

**13.14** Signed integral: \(\int_{-1}^1 x^3\,dx=0\) by odd symmetry. Geometric area: \(2\int_0^1 x^3\,dx=2(1/4)=\boxed{1/2}\).

**13.15** \(\int_0^3(2+t)\,dt=6+\frac92=\boxed{10.5\text{ L}}\).

**13.16** Reverse limits: \(\frac{d}{dx}\left[-\int_1^x\sqrt{1+t^2}\,dt\right]=\boxed{-\sqrt{1+x^2}}\).

**13.17** \(\int_{-2}^2 x^3\,dx=0\) by odd symmetry, and \(\int_{-2}^2 1\,dx=4\). Total \(\boxed{4}\).

**13.18** \(C(4)=100+\int_0^4(2x+3)\,dx=100+[x^2+3x]_0^4=100+16+12=\boxed{128}\).

**13.19** The sign function jumps at \(0\), so it is not continuous there and has no derivative at \(0\). Its derivative is \(0\) elsewhere, and the integral of that derivative over \([-1,1]\) is \(0\), while the net change \(\operatorname{sgn}(1)-\operatorname{sgn}(-1)=2\). The FTC requires continuity (or a suitable generalization); the missing jump contribution breaks the endpoint identity.

**13.20** For \(h\ne0\),

\[
\frac{A(x+h)-A(x)}{h}
=\frac1h\int_x^{x+h}f(t)\,dt.
\]

For continuous \(f\), the values of \(f\) on the small interval stay close to \(f(x)\). The mean value theorem for integrals (or an epsilon argument) gives some \(c_h\) between \(x\) and \(x+h\) with the quotient equal to \(f(c_h)\). As \(h\to0\), \(c_h\to x\), and continuity gives \(f(c_h)\to f(x)\). Hence \(A'(x)=f(x)\). This outline uses the mean value theorem for integrals and continuity; a full proof tracks the epsilon estimates carefully.
