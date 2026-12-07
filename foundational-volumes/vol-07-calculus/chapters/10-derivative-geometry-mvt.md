# 10. Derivative Geometry, Extrema, and the Mean Value Theorem

**Starting point:** Differentiation rules and tangent lines from Chapters 5–9.

**Destination:** Read increasing/decreasing behaviour and concavity from derivatives, locate local extrema, and use the Mean Value Theorem with its hypotheses.

## Readiness check

- **10.R1:** Solve \(3x^2-3=0\).
- **10.R2:** Evaluate \(f(x)=x^3-3x\) at \(x=1\).
- **10.R3:** Find the average rate of \(x^2\) on \([0,2]\).

## 10.1 Critical points

A **critical point** of \(f\) is an interior point \(c\) where \(f'(c)=0\) or \(f'(c)\) does not exist. These are the only interior candidates for a local extremum of a differentiable function.

**Fermat's theorem (used).** If \(f\) has a local maximum or minimum at an interior point \(c\) and \(f'(c)\) exists, then \(f'(c)=0\).

The converse is false. \(f(x)=x^3\) has \(f'(0)=0\), but \(0\) is neither a local maximum nor a local minimum: the function is increasing through it. A zero derivative is a candidate, not a conclusion.

Endpoints also need separate attention. A global extremum on a closed interval can occur at an endpoint even when the derivative there is nonzero or one-sided.

## 10.2 Signs of the derivative and monotonicity

On an interval where \(f'(x)>0\), the function is increasing. Where \(f'(x)<0\), it is decreasing. This follows from the Mean Value Theorem: for \(x_2>x_1\),

\[
f(x_2)-f(x_1)=f'(c)(x_2-x_1)
\]

for some \(c\in(x_1,x_2)\). If \(f'>0\), the right side is positive, so \(f(x_2)>f(x_1)\).

If \(f'\ge0\) and \(f'\) is zero only at isolated points, the function is still strictly increasing. For \(f(x)=x^3\), \(f'(0)=0\), but \(f'>0\) on both sides, and the function is strictly increasing everywhere.

:::figure extrema-signs
Sign changes of the derivative identify local extrema. A change from positive to negative gives a local maximum; negative to positive gives a local minimum.
:::

## 10.3 The first derivative test

Suppose \(c\) is a critical point and \(f\) is continuous there.

- If \(f'\) changes from positive to negative at \(c\), then \(f(c)\) is a local maximum.
- If \(f'\) changes from negative to positive, then \(f(c)\) is a local minimum.
- If \(f'\) does not change sign, there is no local extremum at \(c\).

### Worked example: a cubic

For \(f(x)=x^3-3x\),

\[
f'(x)=3x^2-3=3(x-1)(x+1).
\]

Critical points are \(x=-1\) and \(x=1\). For \(x<-1\), \(f'>0\); for \(-1<x<1\), \(f'<0\); for \(x>1\), \(f'>0\). Thus \(f(-1)=2\) is a local maximum and \(f(1)=-2\) is a local minimum.

The function is increasing on \((-\infty,-1)\) and \((1,\infty)\), and decreasing on \((-1,1)\). These intervals are open because the derivative is zero at the endpoints; including or excluding the critical points does not change the monotonicity on the surrounding intervals.

## 10.4 Concavity and the second derivative

The second derivative measures how the slope changes.

- If \(f''>0\) on an interval, \(f'\) is increasing and the graph is **concave up**.
- If \(f''<0\), \(f'\) is decreasing and the graph is **concave down**.

An **inflection point** is a point where concavity changes. A zero second derivative is a candidate, not automatically an inflection point. For \(f(x)=x^4\), \(f''(0)=0\), but \(f''>0\) on both sides; concavity does not change.

:::figure concavity
Concave up curves bend upward, and their tangent lines lie below the graph locally. Concave down curves bend downward, with tangents above the graph locally.
:::

## 10.5 The second derivative test

At a critical point \(c\) with \(f'(c)=0\):

- if \(f''(c)>0\), then \(f\) has a local minimum at \(c\);
- if \(f''(c)<0\), then \(f\) has a local maximum at \(c\);
- if \(f''(c)=0\), the test is inconclusive.

For \(f(x)=x^3-3x\), \(f''(x)=6x\). At \(-1\), \(f''(-1)=-6<0\), confirming a local maximum. At \(1\), \(f''(1)=6>0\), confirming a local minimum.

## 10.6 The Mean Value Theorem

**Mean Value Theorem (MVT).** If \(f\) is continuous on \([a,b]\) and differentiable on \((a,b)\), then there is at least one \(c\in(a,b)\) such that

\[
f'(c)=\frac{f(b)-f(a)}{b-a}.
\]

Geometrically, some tangent is parallel to the secant joining the endpoints. The theorem guarantees existence; it does not identify \(c\), and there may be more than one such point.

**Rolle's theorem** is the special case \(f(a)=f(b)\): then some interior point has \(f'(c)=0\). The MVT is proved from Rolle's theorem by subtracting the secant line. We use both without reproducing the full real-analysis proof.

:::figure mvt-secant
The average slope over \([a,b]\) is attained by at least one tangent slope inside the interval, provided the function is continuous on the closed interval and differentiable inside.
:::

### Worked example: finding a mean point

For \(f(x)=x^3\) on \([0,2]\), the average slope is

\[
\frac{8-0}{2-0}=4.
\]

We need \(3c^2=4\), so \(c=2/\sqrt3\approx1.155\), which lies in \((0,2)\). The other algebraic solution \(-2/\sqrt3\) is outside the interval and is discarded.

## 10.7 Consequences of the MVT

If \(f'(x)=0\) for every \(x\) in an interval, then \(f\) is constant there. For any \(a<b\), the MVT gives \(f(b)-f(a)=f'(c)(b-a)=0\), so \(f(b)=f(a)\).

If two functions have the same derivative on an interval, they differ by a constant. This fact is essential for antiderivatives and integration.

The MVT also gives error estimates. If \(|f'|\le M\), then

\[
|f(b)-f(a)|\le M|b-a|.
\]

For example, \(|\sin a-\sin b|\le|a-b|\), since \(|\cos c|\le1\). This is a global bound derived from a local derivative bound.

## 10.8 Local versus global extrema

A local extremum compares \(f(c)\) only with nearby values. A global extremum compares it with every value on the specified domain. A function can have many local maxima and minima but only one global maximum value (possibly attained at several inputs).

On a closed interval, the global extrema occur among critical points and endpoints. Chapter 11 turns this into the closed-interval method. The distinction between local and global is not pedantic: an optimization problem asks for the best overall value under its constraints, not merely a nearby peak.

### Guided practice

- **10.G1:** Find and classify the critical point of \(f(x)=x^2-4x\).
- **10.G2:** Verify the MVT for \(f(x)=x^2\) on \([0,2]\) by finding \(c\).

## Chapter summary

Critical points are where \(f'=0\) or fails to exist. Derivative signs determine increasing and decreasing intervals; sign changes classify local extrema. The second derivative determines concavity, with zero values requiring further checking. The MVT connects average and instantaneous slopes under continuity and differentiability hypotheses. It implies that zero derivative on an interval means constant function.

## Independent exercises

### A. Fluency

- **10.01:** Find the critical points of \(f(x)=x^3-3x\).
- **10.02:** Find where \(f(x)=x^2-4x\) is increasing.
- **10.03:** Find where \(f(x)=x^3\) is decreasing.
- **10.04:** Classify the critical points of \(f(x)=x^3-3x\).
- **10.05:** Determine the concavity of \(f(x)=x^2\) on \(\mathbb R\).
- **10.06:** Find the inflection point of \(f(x)=x^3\).

### B. Understanding

- **10.07:** What does the second derivative test say about \(f(x)=x^4\) at \(x=0\)?
- **10.08:** Verify the MVT for \(f(x)=x^3\) on \([0,2]\) by finding \(c\).
- **10.09:** Verify Rolle's theorem for \(f(x)=x^2-1\) on \([-1,1]\).

### C. Error analysis

- **10.10:** A learner says any point with \(f'(c)=0\) is a global maximum. Give a counterexample and explain.
- **10.11:** A learner says a function is increasing exactly where \(f'>0\). Explain the subtlety using \(f(x)=x^3\).

### D. Applications

- **10.12:** A profit function is \(P(x)=-x^2+10x\). Find the production level that maximizes profit.
- **10.13:** An object has position \(s(t)=t^3-3t^2\). Find its acceleration at \(t=2\).
- **10.14:** A car's average speed over a \(2\)-hour trip is \(60\) km/h. If its position is differentiable, what does the MVT guarantee about its instantaneous speed?

### E. Transfer and review

- **10.15:** Find the global maximum and minimum of \(f(x)=x^3-3x\) on \([-2,2]\).
- **10.16:** Show that \(x^3+3x+1=0\) has exactly one real root.
- **10.17:** Prove that if \(f'(x)=0\) for every \(x\) in an interval, then \(f\) is constant there.
- **10.18:** Suppose \(f'(x)>0\) on \((0,1)\), \(f'(1)=0\), and \(f'(x)<0\) on \((1,2)\). What happens at \(x=1\)?
- **10.19:** Find \(a,b\) so that \(f(x)=x^3+ax^2+bx\) has a local maximum at \(x=-1\) and a local minimum at \(x=3\).

### F. Optional challenge

- **10.20:** Use the MVT to prove \(|\sin a-\sin b|\le|a-b|\) for all real \(a,b\).

<!-- SOLUTIONS -->

**10.R1** \(3(x^2-1)=0\), so \(\boxed{x=\pm1}\).

**10.R2** \(1-3=\boxed{-2}\).

**10.R3** \((4-0)/(2-0)=\boxed{2}\).

**10.G1** \(f'(x)=2x-4=0\) gives \(x=2\). \(f''(2)=2>0\), so \(f(2)=-4\) is a local (and global) minimum.

**10.G2** Average slope \((4-0)/2=2\). Need \(2c=2\), so \(\boxed{c=1}\), which lies in \((0,2)\).

**10.01** \(f'(x)=3x^2-3=3(x-1)(x+1)\), so \(\boxed{x=-1,1}\).

**10.02** \(f'(x)=2x-4>0\) when \(\boxed{x>2}\), i.e. on \((2,\infty)\).

**10.03** \(f'(x)=3x^2\ge0\), and \(f'\) is zero only at \(0\). The function is increasing everywhere; it is \(\boxed{\text{nowhere decreasing}}\).

**10.04** \(f'\) changes from positive to negative at \(-1\), so \(f(-1)=2\) is a local maximum. It changes from negative to positive at \(1\), so \(f(1)=-2\) is a local minimum.

**10.05** \(f''(x)=2>0\) everywhere, so the graph is \(\boxed{\text{concave up on all of }\mathbb R}\).

**10.06** \(f''(x)=6x\), which changes sign at \(0\). The inflection point is \(\boxed{(0,0)}\).

**10.07** \(f'(x)=4x^3\), so \(f'(0)=0\). \(f''(x)=12x^2\), so \(f''(0)=0\). The test is \(\boxed{\text{inconclusive}}\). In fact \(x^4\ge0=f(0)\), so \(0\) is a global minimum, but that conclusion needs a separate argument.

**10.08** Average slope \(8/2=4\). Solve \(3c^2=4\): \(c=\pm2/\sqrt3\). Only \(\boxed{c=2/\sqrt3}\) lies in \((0,2)\).

**10.09** \(f(-1)=0=f(1)\), so Rolle's theorem applies. \(f'(x)=2x=0\) gives \(\boxed{c=0}\), which lies in \((-1,1)\).

**10.10** \(f(x)=x^3\) has \(f'(0)=0\), but \(0\) is neither a local nor a global maximum: \(f(2)=8>0=f(0)\) and \(f(-2)=-8<0\). A zero derivative identifies a candidate, not a maximum.

**10.11** \(f(x)=x^3\) has \(f'(0)=0\), yet it is strictly increasing everywhere. The correct statement is that \(f'>0\) on an interval implies increasing; \(f'\ge0\) with zeros only at isolated points also implies strictly increasing. The converse "increasing implies \(f'>0\) everywhere" is false because the derivative may vanish at isolated points.

**10.12** \(P'(x)=-2x+10=0\) gives \(x=5\). \(P''=-2<0\), so \(x=5\) is a maximum. Maximum profit \(P(5)=-25+50=\boxed{25}\).

**10.13** \(v(t)=3t^2-6t\), \(a(t)=6t-6\). At \(t=2\), \(a=\boxed{6}\) units per time squared.

**10.14** The MVT applied to position \(s(t)\) on the trip interval gives some instant \(c\) with \(s'(c)\) equal to the average velocity. Thus the car's instantaneous velocity equals \(60\) km/h at least once, assuming differentiability. Since that velocity is positive, its speed is also \(60\) km/h at that instant.

**10.15** \(f'(x)=3(x^2-1)\), critical points \(\pm1\). Values: \(f(-2)=-2\), \(f(-1)=2\), \(f(1)=-2\), \(f(2)=2\). Global maximum \(\boxed{2}\), attained at \(x=-1\) and \(x=2\); global minimum \(\boxed{-2}\), attained at \(x=-2\) and \(x=1\).

**10.16** \(f(-1)=-3<0\) and \(f(0)=1>0\), so the IVT gives a root. If \(x_2>x_1\), then \(x_2^3>x_1^3\) and \(3x_2>3x_1\), so \(f(x_2)>f(x_1)\). The function is strictly increasing, so the root is unique.

**10.17** For any \(a<b\) in the interval, the MVT gives \(f(b)-f(a)=f'(c)(b-a)=0\). Hence \(f(b)=f(a)\) for all pairs, so \(f\) is constant.

**10.18** The derivative changes from positive to negative at \(1\), so \(f\) has a \(\boxed{\text{local maximum}}\) at \(x=1\) (assuming continuity there). The value cannot be determined without knowing \(f\).

**10.19** \(f'(x)=3x^2+2ax+b\). The critical points are \(-1\) and \(3\), so

\[
3x^2+2ax+b=3(x+1)(x-3)=3x^2-6x-9.
\]

Matching coefficients gives \(2a=-6\), so \(a=-3\), and \(b=-9\). Then \(f''(-1)=-12<0\) and \(f''(3)=12>0\), confirming the required types. \(\boxed{a=-3,\ b=-9}\).

**10.20** If \(a=b\), both sides are zero. Otherwise apply the MVT to \(\sin x\) on the interval between \(a\) and \(b\): there is \(c\) with

\[
\sin a-\sin b=\cos c\,(a-b).
\]

Taking absolute values, \(|\sin a-\sin b|=|\cos c||a-b|\le|a-b|\), since \(|\cos c|\le1\).
