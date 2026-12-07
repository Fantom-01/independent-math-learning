# 3. Continuity and the Intermediate Value Idea

**Starting point:** Limits from Chapter 2 and solving equations from Volume 2.

**Destination:** Test continuity, classify discontinuities, and use the intermediate and extreme value theorems with their hypotheses clearly stated.

## Readiness check

- **3.R1:** Evaluate \(f(x)=x^2\) at \(x=2\).
- **3.R2:** Evaluate \(|x|\) at \(x=0\).
- **3.R3:** Solve \(x^3=8\).

## 3.1 Continuity at a point

A function \(f\) is **continuous at** \(a\) when three conditions hold:

1. \(f(a)\) is defined;
2. \(\lim_{x\to a}f(x)\) exists;
3. \(\lim_{x\to a}f(x)=f(a)\).

The third condition joins the approach to the actual value. A function can have a limit at \(a\) and still be discontinuous there if the value is missing or different. Continuity is a local property: it concerns one input and its neighbours.

A function is continuous on an interval when it is continuous at every interior point and has the appropriate one-sided continuity at included endpoints. Polynomials are continuous everywhere. Rational functions are continuous wherever their denominators are nonzero.

:::figure continuity-types
Three ways continuity can fail: a removable hole, a jump with unequal one-sided limits, and an infinite break. The first can be repaired by defining one value; the other two cannot be repaired by changing a single point.
:::

## 3.2 One-sided continuity and endpoints

At the left endpoint \(a\) of a closed interval, only inputs \(x>a\) are available, so continuity means

\[
\lim_{x\to a^+}f(x)=f(a).
\]

At the right endpoint \(b\), continuity means

\[
\lim_{x\to b^-}f(x)=f(b).
\]

For a piecewise function, test the join from both sides. If the two one-sided limits agree with the defined value, the function is continuous there.

### Worked example: repairing a hole

\[
f(x)=\frac{x^2-1}{x-1}\quad(x\ne1).
\]

For \(x\ne1\), \(f(x)=x+1\), so \(\lim_{x\to1}f(x)=2\). The original function is undefined at \(1\), hence discontinuous there. If we define \(f(1)=2\), the new function is continuous at \(1\). This is a **removable discontinuity**.

By contrast, a jump such as \(f(x)=0\) for \(x<0\) and \(f(x)=1\) for \(x\ge0\) cannot be made continuous by changing only the value at \(0\). The left and right limits are already different.

## 3.3 Combinations of continuous functions

Sums, differences, products, and quotients of continuous functions are continuous wherever the quotient denominator is nonzero. Compositions are continuous when the inner function's output stays in the domain of the outer function and both pieces are continuous.

For example, \(\sqrt{x^2-1}\) is continuous on its domain \((-\infty,-1]\cup[1,\infty)\). It is not defined between \(-1\) and \(1\), so continuity there is not a question. The domain is part of the statement.

A function built from familiar continuous pieces can fail only at a join, a denominator zero, or a point outside a root's domain. Checking those places is usually enough for elementary functions.

## 3.4 The Intermediate Value Theorem

**Intermediate Value Theorem (IVT).** If \(f\) is continuous on the closed interval \([a,b]\), and \(N\) is any number between \(f(a)\) and \(f(b)\), then there is at least one \(c\in[a,b]\) with \(f(c)=N\).

In particular, if \(f(a)\) and \(f(b)\) have opposite signs, then \(f\) has a zero in \((a,b)\). The theorem guarantees existence. It does not say how many zeros there are, and it does not produce the exact location.

:::figure ivt-bisection
A continuous graph that is negative at one endpoint and positive at the other must cross the axis. Bisection traps a crossing inside progressively shorter intervals.
:::

### Worked example: a cubic root

Let \(f(x)=x^3-x-1\). Then \(f(1)=-1<0\) and \(f(2)=5>0\). Since \(f\) is a polynomial, it is continuous on \([1,2]\). The IVT gives a root in \((1,2)\).

Bisection narrows the interval. The midpoint is \(1.5\), and \(f(1.5)=3.375-1.5-1=0.875>0\). The sign change is now on \([1,1.5]\). Next midpoint \(1.25\): \(f(1.25)\approx-0.297<0\), so the root lies in \([1.25,1.5]\). Next midpoint \(1.375\): \(f(1.375)\approx0.225>0\), so the root lies in \([1.25,1.375]\).

Each step halves the interval width. After \(n\) steps the width is \((b-a)/2^n\), so the location is known to that accuracy. This is a genuine numerical method, but its correctness rests on the IVT and on exact sign evaluations, not on a plot.

## 3.5 Uniqueness needs more than the IVT

The IVT guarantees at least one root. To prove there is exactly one, show that the function cannot turn back. For \(f(x)=x^3+x-1\), if \(x_2>x_1\), then

\[
x_2^3>x_1^3
\quad\text{and}\quad
x_2>x_1,
\]

so \(f(x_2)>f(x_1)\). The function is strictly increasing, hence takes any value at most once. Since \(f(0)=-1\) and \(f(1)=1\), the IVT gives one root and monotonicity gives uniqueness.

This argument uses only algebra, not calculus. Later, the derivative will provide a general monotonicity test. The logic is the same: existence from a continuity theorem, uniqueness from a structural property.

## 3.6 The Extreme Value Theorem

**Extreme Value Theorem (EVT).** If \(f\) is continuous on a closed bounded interval \([a,b]\), then \(f\) attains a maximum and a minimum somewhere on \([a,b]\).

Both hypotheses matter. On the open interval \((0,1)\), the continuous function \(f(x)=x\) has no maximum and no minimum. On the unbounded interval \([0,\infty)\), \(f(x)=x\) has no maximum. The function \(1/x\) on \((0,1]\) is continuous but unbounded.

The EVT is an existence theorem. It does not say where the extrema occur; Chapter 10 supplies a method for finding candidates. We label it here because it is used later without a full proof.

## 3.7 Continuity is not differentiability

Continuity permits corners and vertical tangents. The function \(|x|\) is continuous at \(0\), but its graph has a corner; there is no single tangent slope there. Continuity is a weaker condition than having a derivative. Chapter 4 makes this precise.

### Guided practice

- **3.G1:** Is \(f(x)=\dfrac{x^2-1}{x-1}\) continuous at \(x=1\)? If not, can it be repaired?
- **3.G2:** Use the IVT to show that \(x^3-x-1=0\) has a root in \([1,2]\).

## Chapter summary

Continuity at \(a\) requires the value, the limit, and their equality. Piecewise joins and domain boundaries are the usual places to check. The IVT converts a sign change into a root when continuity holds; the EVT guarantees extrema on closed bounded intervals. Both theorems have hypotheses that cannot be omitted. Existence does not imply uniqueness or provide an exact location.

## Independent exercises

### A. Fluency

- **3.01:** Explain why \(f(x)=3x^2-2x+1\) is continuous everywhere.
- **3.02:** State where \(f(x)=1/(x-3)\) is continuous.
- **3.03:** The function \(f(x)=(x^2-4)/(x-2)\) is undefined at \(2\). What value would make it continuous there?
- **3.04:** Find \(a\) so that \(f(x)=x+1\) for \(x<1\) and \(f(x)=ax+3\) for \(x\ge1\) is continuous at \(1\).
- **3.05:** Give an example of a jump discontinuity and state the one-sided limits.
- **3.06:** Give an example of an infinite discontinuity and identify the asymptote.

### B. Understanding

- **3.07:** Why does the IVT require continuity? Give a discontinuous counterexample with values of opposite sign but no zero.
- **3.08:** Does a continuous function with a zero always change sign at that zero? Explain, using \(f(x)=x^2\).
- **3.09:** Explain why the EVT fails for \(f(x)=1/x\) on \((0,1]\).

### C. Error analysis

- **3.10:** A learner concludes that a continuous function with \(f(1)<0<f(2)\) has exactly one root in \((1,2)\). What is wrong?
- **3.11:** A learner sees \(f(-1)<0\) and \(f(1)>0\) and concludes there is a zero, without checking continuity. Give a counterexample.

### D. Applications

- **3.12:** Show that \(x^2=2\) has a solution in \([1,2]\).
- **3.13:** Show that \(\cos x=x\) has a solution in \([0,1]\).
- **3.14:** Starting from \([1,2]\), perform three bisection steps for \(x^3-x-1=0\) and state the final interval.

### E. Transfer and review

- **3.15:** Show that \(x^3+x-1=0\) has exactly one real root.
- **3.16:** Is \(f(x)=x^2\) for \(x\le2\) and \(f(x)=4x-4\) for \(x>2\) continuous at \(2\)? Justify.
- **3.17:** For \(f(x)=x^2\) on \([0,3]\), find \(c\) with \(f(c)=4\) as guaranteed by the IVT.
- **3.18:** A continuous function has \(f(0)=-2\) and \(f(1)=3\). Must it have a zero in \((0,1)\)? Can its location be determined from this information alone?
- **3.19:** Determine the domain and continuity intervals of \(\sqrt{x^2-1}\).

### F. Optional challenge

- **3.20:** Prove that \(f(x)=x^3+2x-1\) has exactly one real root.

<!-- SOLUTIONS -->

**3.R1** \(f(2)=2^2=\boxed{4}\).

**3.R2** \(|0|=\boxed{0}\).

**3.R3** The real cube root is \(\boxed{2}\), since \(2^3=8\).

**3.G1** The limit is \(2\), but \(f(1)\) is undefined. It is \(\boxed{\text{not continuous}}\) at \(1\). Defining \(f(1)=2\) removes the hole and makes it continuous; this is a removable discontinuity.

**3.G2** \(f(1)=1-1-1=-1<0\) and \(f(2)=8-2-1=5>0\). The polynomial is continuous on \([1,2]\), so the IVT gives a root in \((1,2)\).

**3.01** It is a polynomial, and polynomials are built from constants and the identity by addition and multiplication, operations that preserve continuity. Equivalently, direct substitution gives the function value at every real input.

**3.02** The denominator is nonzero except at \(3\). The function is continuous on \(\boxed{\mathbb R\setminus\{3\}}\), with a vertical asymptote at \(x=3\).

**3.03** Factor: \(f(x)=x+2\) for \(x\ne2\), so the limit is \(4\). Defining \(\boxed{f(2)=4}\) makes the function continuous at \(2\).

**3.04** Left limit: \(1+1=2\). Right value: \(a(1)+3=a+3\). Set \(a+3=2\), so \(\boxed{a=-1}\). Then both sides equal \(2\), matching the defined value.

**3.05** For example, \(f(x)=0\) for \(x<0\) and \(f(x)=1\) for \(x\ge0\). At \(0\), the left limit is \(0\) and the right limit is \(1\); the two-sided limit does not exist.

**3.06** \(f(x)=1/x\) at \(x=0\): as \(x\to0^+\), \(f\to+\infty\), and as \(x\to0^-\), \(f\to-\infty\). The vertical asymptote is \(\boxed{x=0}\).

**3.07** Without continuity, the graph can jump over the target. Let \(f(x)=-1\) for \(x<0\) and \(f(x)=1\) for \(x\ge0\). Then \(f(-1)<0<f(1)\), but \(f\) never equals \(0\). The IVT's continuity hypothesis rules out such a jump.

**3.08** No. \(f(x)=x^2\) has a zero at \(0\), but \(f(x)\ge0\) on both sides; it touches the axis without changing sign. A sign change is sufficient for a zero when continuity holds, but not necessary.

**3.09** On \((0,1]\), \(1/x\) is continuous but unbounded: as \(x\to0^+\), it grows without limit, so it has no maximum. The interval is not closed, so the EVT does not apply.

**3.10** The IVT guarantees at least one root, not exactly one. The function could cross several times. Uniqueness needs an additional argument, such as strict monotonicity.

**3.11** Let \(f(x)=1/x\). Then \(f(-1)=-1<0\) and \(f(1)=1>0\), but \(f(x)\ne0\) for every nonzero \(x\). The function is not continuous on \([-1,1]\) because it is undefined at \(0\), so the IVT does not apply.

**3.12** Let \(f(x)=x^2-2\). Then \(f(1)=-1<0\) and \(f(2)=2>0\). The polynomial is continuous on \([1,2]\), so the IVT gives \(c\in(1,2)\) with \(f(c)=0\), i.e. \(c^2=2\).

**3.13** Let \(g(x)=\cos x-x\). Then \(g(0)=1>0\) and \(g(1)=\cos1-1<0\) because \(0<\cos1<1\). The function is continuous on \([0,1]\), so there is \(c\in(0,1)\) with \(\cos c=c\).

**3.14** \(f(1)=-1\), \(f(2)=5\). Midpoint \(1.5\): \(f(1.5)=0.875>0\), so root in \([1,1.5]\). Midpoint \(1.25\): \(f(1.25)\approx-0.297<0\), so root in \([1.25,1.5]\). Midpoint \(1.375\): \(f(1.375)\approx0.225>0\), so the root lies in \(\boxed{[1.25,1.375]}\).

**3.15** \(f(0)=-1\) and \(f(1)=1\), so the IVT gives at least one root. If \(x_2>x_1\), then \(x_2^3>x_1^3\) and \(x_2>x_1\), hence \(f(x_2)>f(x_1)\). The function is strictly increasing, so it cannot take the value \(0\) twice. Therefore there is exactly one real root.

**3.16** Left limit at \(2\): \(2^2=4\). Right limit: \(4(2)-4=4\). The value is \(f(2)=4\). All three agree, so the function is \(\boxed{\text{continuous at }2}\).

**3.17** Solve \(c^2=4\) with \(c\in[0,3]\). The solutions are \(\pm2\), and only \(\boxed{c=2}\) lies in the interval.

**3.18** Yes, the IVT guarantees at least one zero because the function is continuous and the endpoint signs differ. Its exact location cannot be determined from the two values alone; many continuous functions share those endpoints and have zeros in different places.

**3.19** Need \(x^2-1\ge0\), so \(x\le-1\) or \(x\ge1\). The domain is \(\boxed{(-\infty,-1]\cup[1,\infty)}\). On each interval it is a composition of continuous functions, so it is continuous there.

**3.20** \(f(0)=-1<0\) and \(f(1)=2>0\), so the IVT gives at least one root. For uniqueness, if \(x_2>x_1\), then \(x_2^3>x_1^3\) and \(2x_2>2x_1\), so \(f(x_2)>f(x_1)\). Thus \(f\) is strictly increasing and can have at most one root. Combining existence and uniqueness gives exactly one real root.
