# 7. Straight Lines and Coordinate Models

**Starting point:** Coordinates, simultaneous equations, and rearranging formulas.

**Destination:** Connect line equations with gradient and intercepts, handle vertical lines separately, and interpret slopes with units.

## Readiness check

- **7.R1:** Solve \(2x+3=11\).
- **7.R2:** Find the displacement from \((1,2)\) to \((4,8)\).
- **7.R3:** Rearrange \(2x+y=6\) to make \(y\) the subject.

Review Volume 2 or Chapter 6 if needed.

## 7.1 Gradient is change in y per change in x

For distinct points with \(x_2\ne x_1\), the **gradient** or **slope** is:

\[
m=\frac{y_2-y_1}{x_2-x_1}.
\]

The familiar “rise over run” must use the same order in numerator and denominator.

### Worked example: through \((1,2)\) and \((4,8)\)

\[
m=\frac{8-2}{4-1}=\frac63=2.
\]

Each increase of 1 in x corresponds to an increase of 2 in y along this line.

:::figure slope-triangle
The line's vertical change is 6 and horizontal change is 3, giving gradient 2. Similar right triangles give the same gradient elsewhere on the line.
:::

A horizontal line has gradient zero. A vertical line has zero horizontal change and therefore **undefined** gradient, not gradient zero.

## 7.2 Intercepts and \(y=mx+c\)

For a nonvertical line:

\[
y=mx+c.
\]

The constant \(c\) is the y-coordinate where the line meets the y-axis, because \(x=0\) gives \(y=c\). It is not generally the x-intercept.

### Worked example: sketch \(y=2x+1\)

At \(x=0\), \(y=1\). Increasing x by 1 increases y by 2, giving \((1,3)\). Draw the straight line through those points.

The x-intercept satisfies \(y=0\): \(2x+1=0\), so \(x=-1/2\).

Two distinct points determine a line. A third point is useful for checking a plotting error.

### Guided practice

- **7.G1:** For \(y=-3x+6\), state gradient, y-intercept, and x-intercept.

## 7.3 A point and a gradient determine a line

For a line through \((x_1,y_1)\) with gradient \(m\):

\[
y-y_1=m(x-x_1).
\]

This **point-gradient form** states the same rise/run relationship for every point on the line.

### Worked example: gradient 3 through \((2,-1)\)

\[
y+1=3(x-2),\qquad y=3x-7.
\]

Check: at \(x=2\), the equation gives \(-1\).

For two points, find the gradient first, then use either point.

If both points have the same x-coordinate, use the vertical equation \(x=k\) instead. A general line equation \(Ax+By=C\), with \(A,B\) not both zero, includes vertical lines; slope-intercept form does not.

### Guided practice

- **7.G2:** Find the equation of the line through \((1,4)\) and \((3,10)\).

## 7.4 Parallel and perpendicular lines

Distinct nonvertical parallel lines have the same gradient. If both gradient and y-intercept agree, the equations describe the same line, not two distinct parallel lines.

For two nonvertical, perpendicular lines with finite gradients:

\[
m_1m_2=-1.
\]

Thus a line perpendicular to gradient 2 has gradient \(-1/2\).

One justification uses direction vectors \((1,m_1)\) and \((1,m_2)\). Pythagoras for the triangle formed by these vectors makes the perpendicularity condition \(1+m_1m_2=0\).

The horizontal/vertical pair is a separate case: its gradients cannot both be inserted into a finite product formula.

### Worked example: perpendicular through a point

A line perpendicular to \(y=2x+3\) through \((4,1)\) has:

\[
y-1=-\frac12(x-4),\qquad y=-\frac12x+3.
\]

## 7.5 Intersections connect graphs and simultaneous equations

To intersect \(y=2x+1\) and \(y=-x+7\), equate the two y-expressions:

\[
2x+1=-x+7,\qquad x=2,\quad y=5.
\]

The exact intersection is \((2,5)\). A graph suggests the location; algebra verifies it.

Distinct parallel lines have no intersection. Coincident lines share every point, matching the dependent-system case in Volume 2.

## 7.6 Slope is meaningful only with its variables and units

Suppose \(C=500+120d\), where \(C\) is cost in naira and \(d\) is distance in kilometres. The slope is **₦120 per kilometre**, and the intercept is a **₦500 fixed charge**.

A steeper-looking graph is not automatically a larger numerical rate: changing axis scales changes visual steepness. Compare slopes in compatible units.

A straight-line model assumes a constant rate. A line drawn between two data points always exists, but two points do not prove that the relationship is linear between or beyond them.

## Chapter summary

Gradient is a ratio of changes, not a visual impression. Nonvertical lines use \(y=mx+c\); vertical lines need \(x=k\). Distinguish parallel, perpendicular, and coincident cases, and retain slope units in models.

## Independent exercises

### A. Fluency

- **7.01:** Find the gradient through \((2,1)\) and \((6,9)\).
- **7.02:** State gradient and y-intercept of \(y=-2x+5\).
- **7.03:** Find the x-intercept of \(y=3x-12\).
- **7.04:** Find a line of gradient 4 through \((1,2)\).
- **7.05:** Write the vertical line through \((-3,7)\).
- **7.06:** Write the horizontal line through \((2,-4)\).

### B. Understanding

- **7.07:** Why is a vertical gradient undefined?
- **7.08:** Does equal gradient always mean two equations describe distinct parallel lines? Explain.
- **7.09:** Why can axis scaling change a graph's apparent steepness?

### C. Error analysis

- **7.10:** A learner calculates gradient using \((y_2-y_1)/(x_1-x_2)\). Explain the sign error.
- **7.11:** A learner says the line perpendicular to gradient 3 has gradient \(1/3\). Correct it.

### D. Applications

- **7.12:** A cost model is \(C=800+250n\). Interpret gradient and intercept.
- **7.13:** Temperature rises linearly from \(10^\circ\text{C}\) at time 0 to \(22^\circ\text{C}\) at time 4 hours. Find the model and rate.
- **7.14:** A line passes through \((0,5)\) and \((4,13)\). Find its equation.

### E. Transfer and review

- **7.15:** Find the line parallel to \(y=2x-1\) through \((3,8)\).
- **7.16:** Find the line perpendicular to \(y=-x/2+4\) through \((1,3)\).
- **7.17:** Find the intersection of \(y=3x-2\) and \(y=x+4\).
- **7.18:** Rearrange \(3x+2y=12\); state gradient and both intercepts.
- **7.19:** Are \(2x-y=3\) and \(4x-2y=6\) distinct parallel lines?

### F. Optional challenge

- **7.20:** Find the perpendicular bisector of the segment joining \((0,0)\) and \((4,2)\). Check that each endpoint is equally distant from a sample point on your line.

<!-- SOLUTIONS -->

**7.R1** \(2x=8\), so \(\boxed{x=4}\).

**7.R2** \(\boxed{(3,6)}\).

**7.R3** \(\boxed{y=-2x+6}\).

**7.G1** Gradient \(\boxed{-3}\); y-intercept \(\boxed{6}\); x-intercept from \(-3x+6=0\): \(\boxed2\).

**7.G2** \(m=(10-4)/(3-1)=3\). Thus \(y-4=3(x-1)\), or \(\boxed{y=3x+1}\).

**7.01** \(8/4=\boxed2\).

**7.02** Gradient \(\boxed{-2}\), y-intercept \(\boxed5\).

**7.03** \(3x-12=0\) gives \(\boxed{x=4}\).

**7.04** \(y-2=4(x-1)\), so \(\boxed{y=4x-2}\).

**7.05** \(\boxed{x=-3}\).

**7.06** \(\boxed{y=-4}\).

**7.07** Its horizontal change is zero, so the gradient quotient requires division by zero.

**7.08** **No.** Matching intercepts make the lines coincident. Equal gradients with different intercepts give distinct parallel lines.

**7.09** Visual rise and run depend on printed unit spacing. Numerical slope depends on coordinate changes in the stated units.

**7.10** The denominator is reversed but the numerator is not, changing the sign. Use the same endpoint order for both.

**7.11** The perpendicular gradient is \(\boxed{-1/3}\), since the product must be \(-1\).

**7.12** **₦250 per item** variable cost and **₦800 fixed charge**.

**7.13** Rate \(=(22-10)/4=\boxed{3^\circ\text{C per hour}}\). Model \(\boxed{T=10+3t}\), for the period over which linearity is assumed.

**7.14** Gradient \(8/4=2\), so \(\boxed{y=2x+5}\).

**7.15** \(y-8=2(x-3)\), giving \(\boxed{y=2x+2}\).

**7.16** Perpendicular gradient 2; \(y-3=2(x-1)\), so \(\boxed{y=2x+1}\).

**7.17** \(3x-2=x+4\) gives \(x=3,\ y=7\). Intersection \(\boxed{(3,7)}\).

**7.18** \(\boxed{y=-3x/2+6}\). Gradient \(-3/2\), y-intercept 6, x-intercept 4.

**7.19** **No.** The second is twice the first, so they describe the same line.

**7.20** Midpoint \((2,1)\); segment gradient \(1/2\), so bisector gradient \(-2\). Equation \(\boxed{y=-2x+5}\). At \((0,5)\), distances to the endpoints are 5 and \(\sqrt{16+9}=5\).
