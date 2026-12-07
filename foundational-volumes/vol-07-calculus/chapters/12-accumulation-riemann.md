# 12. Accumulation and Riemann Sums

**Starting point:** Functions, areas, and sigma notation from Volumes 2–3.

**Destination:** Approximate accumulated change by finite sums, distinguish signed area from geometric area, and understand the definite integral as a limit of Riemann sums.

## Readiness check

- **12.R1:** Compute \(1+2+3+4\).
- **12.R2:** Compute \(1^2+2^2+3^2\).
- **12.R3:** For \([0,2]\) divided into \(4\) equal parts, find \(\Delta x\).

## 12.1 Accumulation adds small contributions

If a car travels at a constant speed of \(60\) km/h for \(2\) hours, the distance is \(120\) km: rate times time. If the speed varies, we can imagine dividing time into short intervals, approximating the speed on each interval, multiplying by the interval length, and adding.

This is **accumulation**. The same idea gives total water from a varying flow, total cost from a marginal cost, and area under a curve. The mathematical object is the definite integral.

A graph of \(f(x)\) above the \(x\)-axis has geometric area between the graph and the axis. Below the axis, the "area" in the integral is counted as negative. The integral computes **signed area**, not always ordinary geometric area.

## 12.2 Sigma notation

The sum \(a_1+a_2+\cdots+a_n\) is written

\[
\sum_{i=1}^n a_i.
\]

The index \(i\) is a dummy variable; \(\sum_{i=1}^n i^2\) and \(\sum_{k=1}^n k^2\) mean the same thing. Useful formulas include

\[
\sum_{i=1}^n 1=n,\qquad
\sum_{i=1}^n i=\frac{n(n+1)}2,\qquad
\sum_{i=1}^n i^2=\frac{n(n+1)(2n+1)}6.
\]

These are algebraic identities, valid for every positive integer \(n\). They let us evaluate Riemann sums exactly before taking a limit.

## 12.3 Partitions and Riemann sums

Divide \([a,b]\) into \(n\) subintervals of equal width

\[
\Delta x=\frac{b-a}{n}.
\]

The grid points are \(x_i=a+i\Delta x\). On each subinterval \([x_{i-1},x_i]\), choose a sample point \(x_i^*\). The **Riemann sum** is

\[
\sum_{i=1}^n f(x_i^*)\Delta x.
\]

Common choices are:

- **left endpoints:** \(x_i^*=x_{i-1}\);
- **right endpoints:** \(x_i^*=x_i\);
- **midpoints:** \(x_i^*=(x_{i-1}+x_i)/2\).

Each choice gives a different approximation in general. For an increasing function, left sums underestimate and right sums overestimate the signed area. For a decreasing function, the inequalities reverse.

:::figure riemann-rectangles
Rectangles approximate the region under a curve. Refining the partition uses narrower rectangles and usually improves the approximation, but a finite sum is still an approximation.
:::

### Worked example: a right sum

For \(f(x)=x^2\) on \([0,1]\) with \(n=4\), \(\Delta x=1/4\) and the right endpoints are \(1/4,1/2,3/4,1\). The right sum is

\[
\frac14\left(\frac1{16}+\frac14+\frac9{16}+1\right)
=\frac14\cdot\frac{30}{16}
=\frac{15}{32}=0.46875.
\]

The exact integral will be \(1/3\approx0.3333\), so this right sum is an overestimate, as expected for an increasing function.

## 12.4 The definite integral as a limit

If the Riemann sums approach a number \(I\) as the partition is refined, independently of the sample choices, then \(f\) is **integrable** on \([a,b]\), and

\[
\int_a^b f(x)\,dx=I.
\]

The notation \(\int\) is an elongated S for sum; \(dx\) indicates the variable of integration and the limiting width. The definite integral is a number, not a function.

**Integrability theorem (used).** If \(f\) is continuous on \([a,b]\), then \(f\) is integrable there. More general conditions exist, but continuity is enough for this book's elementary functions.

The definition requires a limit over refinements, not just one large \(n\). Computing a few sums for increasing \(n\) is evidence, not a proof of the limit. For polynomials, sigma formulas can prove the limit exactly.

### Worked example: a limit of right sums

For \(f(x)=x\) on \([0,1]\), the right sum with \(n\) equal parts is

\[
\sum_{i=1}^n \frac{i}{n}\cdot\frac1n
=\frac1{n^2}\sum_{i=1}^n i
=\frac1{n^2}\cdot\frac{n(n+1)}2
=\frac{n+1}{2n}.
\]

As \(n\to\infty\), this tends to \(1/2\). Therefore

\[
\int_0^1 x\,dx=\frac12.
\]

The cancellation is exact for every \(n\); the limit is then a limit of a simple rational expression.

## 12.5 Properties and units

For integrable functions and constants \(c\),

\[
\int_a^b c f=c\int_a^b f,\qquad
\int_a^b(f+g)=\int_a^b f+\int_a^b g,
\]

and

\[
\int_a^b f=\int_a^c f+\int_c^b f.
\]

Also,

\[
\int_a^a f=0,\qquad
\int_a^b f=-\int_b^a f.
\]

If \(f\ge0\), the integral is nonnegative. If \(f\le g\), then \(\int f\le\int g\). These properties follow from the corresponding facts about finite sums and limits.

Units multiply: if \(f(t)\) is a rate in litres per minute and \(t\) is in minutes, the integral is in litres. If \(f(x)\) is a height in metres and \(x\) is a length in metres, the integral has units of square metres.

## 12.6 Signed area versus geometric area

For \(f(x)=x\) on \([-1,1]\), the region below the axis on \([-1,0]\) has geometric area \(1/2\), and the region above on \([0,1]\) has area \(1/2\). The signed integral is

\[
\int_{-1}^1 x\,dx=0.
\]

The geometric area between the graph and the axis is \(1\), obtained by integrating \(|x|\) or by adding the two positive areas. A zero integral does not mean "no region"; it means the positive and negative contributions cancel.

For a rate, a negative contribution can mean motion in the opposite direction or outflow rather than inflow. The sign carries meaning and should not be discarded without interpreting the model.

## 12.7 Tables and numerical estimates

In applications, a function may be known only at sampled times. A table can supply a Riemann sum. For example, if velocity is measured every second, a left or right sum estimates distance. The estimate's accuracy depends on how rapidly the velocity changes and on the sampling interval.

A table cannot establish the exact integral. It gives a finite approximation with an unknown error unless additional information (such as a derivative bound) is available. Chapter 15 quantifies some of these errors.

### Guided practice

- **12.G1:** Compute the right Riemann sum for \(f(x)=x\) on \([0,2]\) with \(n=2\).
- **12.G2:** Compute the right Riemann sum for \(f(x)=x^2\) on \([0,1]\) with \(n=2\).

## Chapter summary

A Riemann sum approximates accumulated change by adding \(f(x_i^*)\Delta x\). The definite integral is the limit over refined partitions. Continuous functions are integrable. Integrals are linear, additive over intervals, and signed. Units are the product of output and input units. Finite sums and tables are approximations, not proofs of exact values.

## Independent exercises

### A. Fluency

- **12.01:** Compute \(\sum_{i=1}^5 i\).
- **12.02:** Compute \(\sum_{i=1}^4(2i+1)\).
- **12.03:** Compute the right Riemann sum for \(f(x)=x\) on \([0,1]\) with \(n=4\).
- **12.04:** Compute the left Riemann sum for \(f(x)=x\) on \([0,1]\) with \(n=4\).
- **12.05:** Compute the right Riemann sum for \(f(x)=x^2\) on \([0,2]\) with \(n=2\).
- **12.06:** Compute the midpoint Riemann sum for \(f(x)=x\) on \([0,2]\) with \(n=2\).

### B. Understanding

- **12.07:** Compute the signed area \(\int_{-1}^1 x\,dx\).
- **12.08:** Compute the geometric area between \(y=x\) and the \(x\)-axis on \([-1,1]\).
- **12.09:** A rate \(v(t)\) is in m/s and \(t\) in seconds. What are the units of \(\int_a^b v(t)\,dt\)?

### C. Error analysis

- **12.10:** A learner says a Riemann sum with \(n=1000\) equals the integral. Explain why this is not exact in general.
- **12.11:** A learner computes a negative integral and says the area is negative, so "there is no area." Correct the interpretation.

### D. Applications

- **12.12:** A velocity is \(v(t)=2t\) m/s. Find the displacement on \([0,3]\), and compare it with the right sum using \(n=3\).
- **12.13:** A velocity is \(v(t)=t-1\) m/s. Find the displacement and the total distance travelled on \([0,2]\).
- **12.14:** Water flows at \(r(t)=3+t\) L/min. Estimate the total volume on \([0,4]\) with a right sum using \(n=4\), and compare with the exact value.

### E. Transfer and review

- **12.15:** For an increasing function, does a left sum overestimate or underestimate the integral? Explain.
- **12.16:** Show that the right sum for \(f(x)=x\) on \([0,1]\) with \(n\) parts equals \((n+1)/(2n)\), and find its limit.
- **12.17:** Use \(\sum i^2=n(n+1)(2n+1)/6\) to find the limit of the right sum for \(x^2\) on \([0,1]\).
- **12.18:** A velocity table gives \(v(0)=0\), \(v(1)=2\), \(v(2)=5\), \(v(3)=9\), \(v(4)=14\). Estimate distance on \([0,4]\) with the midpoint rule using \(n=2\).
- **12.19:** Why does checking many finite Riemann sums not prove that a function is integrable?

### F. Optional challenge

- **12.20:** Show that the right Riemann sum for a constant \(f(x)=c\) on \([a,b]\) equals \(c(b-a)\) for every \(n\).

<!-- SOLUTIONS -->

**12.R1** \(10\).

**12.R2** \(1+4+9=\boxed{14}\).

**12.R3** \((2-0)/4=\boxed{0.5}\).

**12.G1** \(\Delta x=1\). Right endpoints \(1,2\). Sum \(1(1)+1(2)=\boxed{3}\). The exact integral is \(2\).

**12.G2** \(\Delta x=0.5\), right endpoints \(0.5,1\). Sum \(0.5(0.25+1)=\boxed{0.625}\).

**12.01** \(5(6)/2=\boxed{15}\).

**12.02** \(2(1+2+3+4)+4=20+4=\boxed{24}\).

**12.03** \(\Delta x=1/4\), right endpoints \(1/4,1/2,3/4,1\). Sum \((1/4)(0.25+0.5+0.75+1)=(1/4)(2.5)=\boxed{0.625}\).

**12.04** Left endpoints \(0,1/4,1/2,3/4\). Sum \((1/4)(0+0.25+0.5+0.75)=\boxed{0.375}\).

**12.05** \(\Delta x=1\), right endpoints \(1,2\). Sum \(1(1)+1(4)=\boxed{5}\).

**12.06** Midpoints \(0.5,1.5\). Sum \(1(0.5)+1(1.5)=\boxed{2}\).

**12.07** The positive and negative triangles have equal magnitudes, so \(\boxed{0}\).

**12.08** The region consists of two triangles of area \(1/2\), so the geometric area is \(\boxed{1}\).

**12.09** \((\text{m/s})(\text{s})=\boxed{\text{metres}}\).

**12.10** A Riemann sum is a finite approximation. The integral is the limit as the partition is refined; for most functions, any finite \(n\) leaves a nonzero error. The error may be small, but it is not automatically zero.

**12.11** A negative integral means the signed contribution is negative, typically because the graph lies below the axis. Geometric area is nonnegative; it is obtained by integrating the absolute value or by adding positive regions. Negative signed area does not mean "no area."

**12.12** \(\int_0^3 2t\,dt=9\) m. Right sum with \(n=3\): \(\Delta t=1\), endpoints \(1,2,3\), values \(2,4,6\), sum \(1(2+4+6)=\boxed{12}\), an overestimate because \(2t\) is increasing.

**12.13** \(\int_0^2(t-1)\,dt=[t^2/2-t]_0^2=2-2=0\). Displacement is \(0\). Distance is \(\int_0^2|t-1|\,dt\): two triangles of area \(1/2\), total \(\boxed{1\text{ m}}\).

**12.14** Right endpoints \(1,2,3,4\), values \(4,5,6,7\), sum \(1(4+5+6+7)=22\) L. Exact \(\int_0^4(3+t)\,dt=12+8=20\) L. The right sum overestimates by \(2\) L.

**12.15** For an increasing function, the left endpoint value is the smallest on each subinterval, so the left rectangle lies below the curve. The left sum \(\boxed{\text{underestimates}}\) the integral. The right sum overestimates.

**12.16** \(\Delta x=1/n\), right endpoints \(i/n\). Sum:

\[
\sum_{i=1}^n\frac{i}{n}\cdot\frac1n
=\frac1{n^2}\frac{n(n+1)}2=\frac{n+1}{2n}.
\]

The limit is \(\boxed{1/2}\).

**12.17** Right sum:

\[
\sum_{i=1}^n\left(\frac{i}{n}\right)^2\frac1n
=\frac1{n^3}\frac{n(n+1)(2n+1)}6
=\frac{(n+1)(2n+1)}{6n^2}.
\]

As \(n\to\infty\), this tends to \(2/6=\boxed{1/3}\).

**12.18** On \([0,4]\) with \(n=2\), \(\Delta t=2\), midpoints \(1\) and \(3\). Estimate \(2v(1)+2v(3)=2(2)+2(9)=\boxed{22}\).

**12.19** Finitely many sums test finitely many partitions and sample choices. Integrability requires a limit that works for all sufficiently fine partitions, independent of sample points. Many numerical checks can suggest a value but cannot establish the universal statement. A theorem, such as continuity implying integrability, supplies the proof.

**12.20** For any \(n\), every rectangle has height \(c\) and width \(\Delta x=(b-a)/n\). The sum is

\[
\sum_{i=1}^n c\Delta x=n c\frac{b-a}{n}=c(b-a).
\]

This is independent of \(n\) and of the sample points.
