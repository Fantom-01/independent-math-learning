# 9. Graph Transformations and Quadratics

**Starting point:** Functions, coordinates, completing the square, and quadratic equations.

**Destination:** Read transformations from equations, connect quadratic forms to graph features, and solve simple quadratic inequalities with correct endpoints.

## Readiness check

- **9.R1:** Rewrite \(x^2-6x+5\) by completing the square.
- **9.R2:** Solve \(x^2-5x+6=0\).
- **9.R3:** State the range of \(x^2\) on all real inputs.

Review Volume 2 or Chapter 8 as needed.

## 9.1 Move points, not just symbols

If \((u,f(u))\) lies on a graph, then the corresponding point on \(y=f(x-h)+k\) is:

\[
(u+h,\ f(u)+k).
\]

The input must satisfy \(x-h=u\), so \(x=u+h\). This explains why a subtraction **inside** the function shifts the graph right.

### Worked example: \(y=(x-3)^2+2\)

Starting from \(y=x^2\), shift right 3 and up 2. The original vertex \((0,0)\) becomes \((3,2)\).

The graph's domain is still all real numbers, and its range is now \(y\ge2\).

:::figure shift-parabola
The solid graph is y = x². The dashed graph is y = (x − 3)² + 2: its vertex moves right 3 and up 2.
:::

## 9.2 Stretching and reflecting

For \(y=af(x)\), every y-coordinate multiplies by \(a\). Positive \(a>1\) stretches vertically; \(0<a<1\) compresses vertically; negative \(a\) also reflects in the x-axis.

For \(y=f(bx)\), \(b>0\), an original x-coordinate \(u\) becomes \(u/b\). Thus \(b=2\) compresses horizontally by factor \(1/2\), not 2.

\(y=f(-x)\) reflects in the y-axis. Distinguish this from \(-f(x)\), which reflects in the x-axis.

### Worked example: \(y=-2(x-1)^2+4\)

The vertex is \((1,4)\). The negative coefficient makes the parabola open downward, with a vertical scale factor 2. Its maximum is 4, and its range is \(y\le4\).

For combined transformations, identify the final point mapping rather than applying vague “left-to-right” instructions. If \(a,b\ne0\):

\[
y=af(b(x-h))+k
\]

maps \((u,v)\) on \(f\) to \((h+u/b,\ k+av)\).

### Guided practice

- **9.G1:** State the vertex, opening direction, and range of \(y=3(x+2)^2-5\).

## 9.3 Three useful quadratic forms

For \(a\ne0\):

| Form | Most visible feature |
|---|---|
| \(ax^2+bx+c\) | y-intercept \(c\) |
| \(a(x-r_1)(x-r_2)\), when real factors exist | x-intercepts \(r_1,r_2\) |
| \(a(x-h)^2+k\) | Vertex \((h,k)\), symmetry line \(x=h\) |

A **parabola** is the graph of a quadratic function in these coordinates. For \(a>0\), the vertex is a minimum; for \(a<0\), a maximum.

### Worked example: \(y=x^2-4x+3\)

Factor: \(y=(x-1)(x-3)\), so roots are 1 and 3. Complete the square: \(y=(x-2)^2-1\), so vertex is \((2,-1)\).

The y-intercept is 3. The symmetry line \(x=2\) lies halfway between the roots. Plot these features and use the smooth upward shape.

:::figure quadratic-features
Roots (1, 0) and (3, 0), vertex (2, −1), and y-intercept (0, 3) describe the same quadratic.
:::

The discriminant \(b^2-4ac\) predicts whether the graph crosses the x-axis twice, touches it at one repeated root, or has no real x-intercepts.

## 9.4 Inequalities describe where the graph lies

### Worked example: \(x^2-5x+6\le0\)

Factor: \((x-2)(x-3)\le0\). Roots split the number line into intervals:

- \(x<2\): both factors negative, so product positive.
- \(2<x<3\): one positive and one negative, so product negative.
- \(x>3\): both positive.

The product is zero at the roots. Therefore:

\[
2\le x\le3.
\]

This is the part of the upward parabola on or below the x-axis. Dividing by \(x-2\) without knowing its sign would not safely preserve the inequality.

For a strict inequality, exclude the roots. For the product \(>0\), take the two outside intervals instead.

### Guided practice

- **9.G2:** Solve \(x^2-4<0\), explaining endpoint inclusion.

## 9.5 Other familiar graphs transform too

\(y=\lvert x\rvert\) has a corner at the origin. \(y=\lvert x-2\rvert+1\) moves that corner to \((2,1)\), with range \(y\ge1\).

\(y=\sqrt x\) has domain \(x\ge0\). The function \(y=\sqrt{x+3}-2\) begins at \((-3,-2)\), with domain \(x\ge-3\) and range \(y\ge-2\).

The transformed domain comes from allowed inputs to the **inside** rule, not just a visual shift of a memorised curve.

## 9.6 Optimisation without calculus

### Worked example: a rectangle with fixed perimeter

For perimeter 20 m, width \(x\) and length \(10-x\) require \(0<x<10\). Area:

\[
A(x)=x(10-x)=25-(x-5)^2.
\]

A square is nonnegative, so \(A\le25\), with equality exactly at \(x=5\). The maximum area is \(25\text{ m}^2\), achieved by a 5 m square.

This argument is global: it checks every allowed width, not just sampled points on a graph.

## Chapter summary

Track point mappings, especially inside signs. Quadratic forms reveal different features of one function. Use factors or graph position for inequalities, and use the sign of a square to justify maximum or minimum claims.

## Independent exercises

### A. Fluency

- **9.01:** State the vertex of \(y=(x-4)^2+7\).
- **9.02:** State the range of \(y=-3(x+1)^2+5\).
- **9.03:** Find roots and vertex of \(y=x^2-6x+8\).
- **9.04:** Find the y-intercept of \(y=2x^2-3x-4\).
- **9.05:** Solve \(x^2-9\le0\).
- **9.06:** Solve \(x^2-9>0\).

### B. Understanding

- **9.07:** Why does \(f(x-2)\) shift right rather than left?
- **9.08:** Distinguish \(-f(x)\) and \(f(-x)\).
- **9.09:** Why does a completed-square form justify an extremum for every real input?

### C. Error analysis

- **9.10:** A learner says \(f(2x)\) stretches a graph horizontally by factor 2. Correct it.
- **9.11:** A learner solves \((x-1)(x-4)<0\) by dividing by \(x-1\) without cases. Give the correct solution and explain the risk.

### D. Applications

- **9.12:** A height model in metres is \(h(t)=9-(t-2)^2\), with t in seconds and \(0\le t\le5\). Find its maximum and when it occurs.
- **9.13:** A rectangle has perimeter 24 m. Find the maximum area and its dimensions.
- **9.14:** A profit model is \(P(n)=100-(n-10)^2\) naira for integer \(0\le n\le20\). Find the greatest profit.

### E. Transfer and review

- **9.15:** Find the domain and range of \(y=\sqrt{x-2}+3\).
- **9.16:** State the corner and range of \(y=2\lvert x+1\rvert-4\).
- **9.17:** Solve \(x^2-4x+3\ge0\).
- **9.18:** State the x-intercept count of \(y=x^2+2x+5\), using its completed square.
- **9.19:** A point \((2,5)\) lies on \(y=f(x)\). Find the corresponding point on \(y=-2f(x-3)+1\).

### F. Optional challenge

- **9.20:** Find the minimum of \(2x^2-8x+11\), its location, and the range. Justify without calculus.

<!-- SOLUTIONS -->

**9.R1** \(\boxed{(x-3)^2-4}\).

**9.R2** \((x-2)(x-3)=0\), giving \(\boxed{2,3}\).

**9.R3** \(\boxed{y\ge0}\).

**9.G1** Vertex \(\boxed{(-2,-5)}\), opens upward, range \(\boxed{y\ge-5}\).

**9.G2** \((x-2)(x+2)<0\) between roots: \(\boxed{-2<x<2}\). Endpoints give zero, not a negative value.

**9.01** \(\boxed{(4,7)}\).

**9.02** \(\boxed{y\le5}\).

**9.03** \((x-2)(x-4)\) gives roots 2,4; \((x-3)^2-1\) gives vertex \(\boxed{(3,-1)}\).

**9.04** At \(x=0\), \(\boxed{-4}\).

**9.05** \(\boxed{-3\le x\le3}\).

**9.06** \(\boxed{x<-3\text{ or }x>3}\).

**9.07** To recover an original input \(u\), set \(x-2=u\), so the new coordinate is \(u+2\).

**9.08** The first changes y-coordinates' signs, reflecting in the x-axis. The second changes input signs, reflecting in the y-axis.

**9.09** A real square is always nonnegative. Its coefficient's sign determines whether the constant vertex value is a lower or upper bound, attained when the square is zero.

**9.10** It compresses horizontally by factor \(\boxed{1/2}\): original input \(u\) now occurs at \(x=u/2\).

**9.11** \(\boxed{1<x<4}\). The divisor changes sign across 1 and is zero there; one fixed inequality direction is unjustified.

**9.12** Maximum \(\boxed{9\text{ m}}\), at \(\boxed{t=2\text{ s}}\). The stated domain includes the vertex.

**9.13** \(A=x(12-x)=36-(x-6)^2\). Maximum \(\boxed{36\text{ m}^2}\), dimensions \(\boxed{6\text{ m by }6\text{ m}}\).

**9.14** Maximum \(\boxed{\text{₦}100}\) at integer \(\boxed{n=10}\).

**9.15** Domain \(\boxed{x\ge2}\); range \(\boxed{y\ge3}\).

**9.16** Corner \(\boxed{(-1,-4)}\), range \(\boxed{y\ge-4}\).

**9.17** \((x-1)(x-3)\ge0\), so \(\boxed{x\le1\text{ or }x\ge3}\).

**9.18** \((x+1)^2+4>0\) always, so \(\boxed0\) x-intercepts.

**9.19** Input coordinate shifts \(2+3=5\); output becomes \(-2(5)+1=-9\). Point \(\boxed{(5,-9)}\).

**9.20** \(2x^2-8x+11=2(x-2)^2+3\). Minimum \(\boxed3\), at \(\boxed{x=2}\); range \(\boxed{y\ge3}\).
