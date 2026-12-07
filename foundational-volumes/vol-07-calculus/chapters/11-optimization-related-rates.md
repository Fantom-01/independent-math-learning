# 11. Optimization and Related Rates

**Starting point:** Derivative tests and the Mean Value Theorem from Chapter 10.

**Destination:** Solve constrained optimization problems, distinguish local from global extrema, and relate rates that change together in time.

## Readiness check

- **11.R1:** Find the vertex of \(y=-x^2+4x\).
- **11.R2:** Factor \(3x^2-12x\).
- **11.R3:** In a right triangle with legs \(3\) and \(4\), find the hypotenuse.

## 11.1 The optimization workflow

For a quantity \(Q(x)\) on an interval:

1. State the variable and its allowed interval.
2. Write the quantity to optimize as a function of one variable, using the constraint to eliminate others.
3. Find critical points where \(Q'=0\) or fails to exist.
4. Evaluate \(Q\) at critical points and endpoints.
5. Compare values and interpret the answer in context.

Step 5 is not decoration. A mathematical maximum may be physically impossible, or may occur at a boundary that the model does not actually allow.

The **closed-interval method** is justified by the Extreme Value Theorem: a continuous function on a closed bounded interval attains its global maximum and minimum, and those extrema occur at critical points or endpoints.

## 11.2 Local versus global

A local maximum is only the highest point in some neighbourhood. A global maximum is the highest value on the entire specified domain. A function may have several local maxima and a global maximum at an endpoint.

On an open interval, a continuous function need not attain a maximum. For example, \(f(x)=x\) on \((0,1)\) has no maximum. If a practical model uses an open interval, the "best" value may be a limiting value that is never reached.

### Worked example: a quadratic profit

A profit function is \(P(x)=-x^2+10x\) for \(x\ge0\). Then \(P'(x)=-2x+10=0\) gives \(x=5\). Since \(P''=-2<0\), this is a local maximum. It is also global on \([0,\infty)\), because \(P(x)\to-\infty\) as \(x\to\infty\) and \(P(0)=0<P(5)=25\). The maximum profit is \(25\).

### Worked example: a box from a square sheet

A \(12\times12\) square sheet has squares of side \(x\) cut from each corner, and the flaps are folded up. The base is \(12-2x\) by \(12-2x\), so

\[
V(x)=x(12-2x)^2,\qquad 0<x<6.
\]

Expanding, \(V=144x-48x^2+4x^3\), so

\[
V'(x)=144-96x+12x^2=12(x-2)(x-6).
\]

The only critical point in \((0,6)\) is \(x=2\). Since \(V(0)=V(6)=0\) and \(V(2)=128>0\), this is the global maximum on the closed interval \([0,6]\). The physical domain excludes the endpoints because a zero cut or a zero base gives no box, but the maximum is interior.

:::figure optimization-box
The volume rises from zero, reaches a maximum at \(x=2\), and returns to zero at \(x=6\). Checking endpoints and the critical point establishes the global maximum.
:::

## 11.3 Constraints and elimination

Most optimization problems begin with two variables and one constraint. For a rectangle with perimeter \(20\), let the sides be \(x\) and \(y\). The constraint is \(2x+2y=20\), so \(y=10-x\). The area is

\[
A(x)=x(10-x),\qquad 0<x<10.
\]

Then \(A'=10-2x=0\) gives \(x=5\), and \(y=5\). The maximum area is \(25\). The arithmetic mean–geometric mean inequality confirms that the square maximizes area among rectangles with fixed perimeter.

Eliminating a variable is not always the best method. Sometimes implicit differentiation or a ratio is cleaner. The constraint must be used honestly: substituting an expression that is only valid on part of the domain can lose solutions.

## 11.4 Related rates

When several quantities change with time, their rates are linked by an equation. The workflow is:

1. Draw and label the situation.
2. Write an equation relating the quantities.
3. Differentiate both sides with respect to time.
4. Substitute the instantaneous values and solve for the unknown rate.
5. Attach units and check the sign.

### Worked example: a sliding ladder

A \(10\)-metre ladder leans against a wall. Let \(x\) be the distance from the wall to the foot and \(y\) the height on the wall. Then

\[
x^2+y^2=100.
\]

Differentiating with respect to \(t\),

\[
2x\frac{dx}{dt}+2y\frac{dy}{dt}=0,
\]

so

\[
\frac{dy}{dt}=-\frac{x}{y}\frac{dx}{dt}.
\]

If \(x=6\), then \(y=8\). If the foot moves away at \(dx/dt=2\) m/s, then

\[
\frac{dy}{dt}=-\frac{6}{8}(2)=-\frac32\text{ m/s}.
\]

The negative sign means the top is sliding down, as expected.

:::figure related-rates-ladder
The ladder length is fixed, but the coordinates and their rates are not. Differentiating the constraint links the horizontal and vertical rates.
:::

## 11.5 Units and sign checks

In a related-rates problem, every derivative has units. If \(V\) is volume in cubic metres and \(t\) is minutes, \(dV/dt\) is cubic metres per minute. A rate of change of a length has length per time.

A sign is part of the answer. "The height is changing at \(1.5\) m/s" is ambiguous; "decreasing at \(1.5\) m/s" or \(dy/dt=-1.5\) is precise.

Check that the computed rate is plausible. If a ladder's foot moves away slowly, the top should fall slowly at first and faster as the ladder becomes nearly horizontal. The formula reflects this: as \(y\to0\), \(|dy/dt|\) grows.

## 11.6 When the model breaks

Related-rates formulas assume differentiability and fixed relationships. A ladder model breaks when the top loses contact with the wall, when the foot passes a physical obstacle, or when the ladder bends. An optimization model may have a maximum outside the range where its cost or demand assumptions hold.

The mathematics answers the question you wrote down. Interpreting whether that question matches reality is a separate responsibility.

### Guided practice

- **11.G1:** Maximize \(x(10-x)\) on \([0,10]\).
- **11.G2:** For a \(5\)-metre ladder with \(x=3\) and \(dx/dt=1\), find \(dy/dt\).

## Chapter summary

Optimization requires a stated domain, a single-variable objective, critical points, and endpoint checks. Local extrema need not be global, and open intervals may lack extrema. Related rates differentiate a constraint with respect to time, then substitute instantaneous values. Units and signs are part of the solution.

## Independent exercises

### A. Fluency

- **11.01:** Find the minimum of \(f(x)=x^2-6x+5\).
- **11.02:** Find the maximum of \(f(x)=-x^2+8x\).
- **11.03:** Find the global extrema of \(f(x)=x^3-3x\) on \([-2,2]\).
- **11.04:** A rectangle has perimeter \(20\). Maximize its area.
- **11.05:** Two nonnegative numbers sum to \(10\). Maximize their product.
- **11.06:** A \(12\times12\) square sheet makes an open box by cutting squares of side \(x\). Find the \(x\) that maximizes volume.

### B. Understanding

- **11.07:** A farmer has \(100\) m of fence along a river and needs no fence on the river side. Maximize the rectangular area.
- **11.08:** A closed cylinder has fixed volume. Show that surface area is minimized when its height equals its diameter.
- **11.09:** A circle's radius grows at \(2\) cm/s. Find the rate of change of area when \(r=3\) cm.

### C. Error analysis

- **11.10:** A learner finds extrema by solving \(f'=0\) only, ignoring endpoints. Use \(f(x)=x\) on \([0,1]\) to explain the problem.
- **11.11:** A learner finds a local maximum and calls it the global maximum. Use \(f(x)=x^4-2x^2\) on \([-2,2]\) to show why this can fail.

### D. Applications

- **11.12:** Water fills a cone of radius \(2\) m and height \(4\) m at \(2\) m³/min. Find the rate at which the depth rises when the depth is \(2\) m.
- **11.13:** A \(10\)-m ladder slides with its foot \(6\) m from the wall and moving away at \(2\) m/s. Find the rate of change of the top's height.
- **11.14:** A \(2\)-m person walks away from a \(4\)-m lamp at \(1.5\) m/s. Find the rate at which the shadow length grows.

### E. Transfer and review

- **11.15:** Minimize the average cost \(A(x)=x+100/x\) for \(x>0\).
- **11.16:** Find the point on \(y=x+2\) closest to the origin.
- **11.17:** A demand relation is \(q=100-2p\). Maximize revenue \(R=pq\).
- **11.18:** An open box with a square base has volume \(32\). Minimize its surface area.
- **11.19:** A square's side grows at \(0.5\) cm/s. Find the rate of change of area when the side is \(4\) cm.

### F. Optional challenge

- **11.20:** Prove that among all rectangles with a fixed perimeter, the square has the largest area.

<!-- SOLUTIONS -->

**11.R1** Complete the square or use \(-b/(2a)\): \(x=2\).

**11.R2** \(3x(x-4)\).

**11.R3** \(\sqrt{9+16}=\boxed{5}\).

**11.G1** \(A'=10-2x=0\) gives \(x=5\). \(A(5)=25\), and endpoints give \(0\). Maximum \(\boxed{25}\).

**11.G2** \(x^2+y^2=25\), with \(x=3\) gives \(y=4\). Differentiating, \(2x x'+2y y'=0\), so \(y'=-x x'/y=-(3)(1)/4=\boxed{-3/4}\).

**11.01** \(f'=2x-6=0\) gives \(x=3\). \(f(3)=9-18+5=\boxed{-4}\), a minimum because \(f''=2>0\).

**11.02** \(f'=-2x+8=0\) gives \(x=4\). \(f(4)=-16+32=\boxed{16}\).

**11.03** Critical points \(\pm1\). Values: \(f(-2)=-2\), \(f(-1)=2\), \(f(1)=-2\), \(f(2)=2\). Global maximum \(\boxed{2}\) at \(x=-1,2\); global minimum \(\boxed{-2}\) at \(x=-2,1\).

**11.04** \(2x+2y=20\), so \(y=10-x\) and \(A=x(10-x)\). \(A'=10-2x=0\), \(x=5\), \(y=5\). Maximum area \(\boxed{25}\).

**11.05** \(y=10-x\), product \(P=x(10-x)\). \(P'=10-2x=0\), \(x=5\), maximum product \(\boxed{25}\).

**11.06** \(V=x(12-2x)^2\). \(V'=12(x-2)(x-6)\). In \((0,6)\), \(x=2\). \(V(2)=2(8)^2=\boxed{128}\). The endpoints give zero volume, so this is the maximum.

**11.07** Let \(x\) be the side perpendicular to the river and \(y\) the parallel side. Fence used: \(2x+y=100\), so \(y=100-2x\). Area \(A=x(100-2x)=100x-2x^2\). \(A'=100-4x=0\), \(x=25\), \(y=50\). Maximum area \(\boxed{1250\text{ m}^2}\).

**11.08** Volume \(V=\pi r^2h\) fixed, so \(h=V/(\pi r^2)\). Surface \(S=2\pi r^2+2\pi rh=2\pi r^2+2V/r\). Then \(S'=4\pi r-2V/r^2=0\), so \(2\pi r^3=V\). Substituting \(V=\pi r^2h\) gives \(2\pi r^3=\pi r^2h\), hence \(h=2r\). Since \(S''=4\pi+4V/r^3>0\), this is a minimum. The height equals the diameter \(2r\).

**11.09** \(A=\pi r^2\), so \(dA/dt=2\pi r\,dr/dt=2\pi(3)(2)=\boxed{12\pi\text{ cm}^2/\text{s}}\).

**11.10** \(f(x)=x\) has \(f'=1\ne0\), so there are no critical points. Its maximum on \([0,1]\) is at the endpoint \(x=1\), and its minimum at \(x=0\). Ignoring endpoints would miss both.

**11.11** \(f'(x)=4x^3-4x=4x(x-1)(x+1)\). Critical points \(0,\pm1\). \(f(0)=0\) is a local maximum, but \(f(\pm2)=16-8=8>0\), so the global maximum is \(8\) at the endpoints. A local maximum need not be global.

**11.12** By similar triangles, the water surface radius is \(r=h/2\). Water volume \(V=\tfrac13\pi r^2h=\tfrac13\pi(h^2/4)h=\pi h^3/12\). Then \(dV/dt=(\pi h^2/4)\,dh/dt\). With \(dV/dt=2\) and \(h=2\):

\[
2=\frac{\pi(4)}4\frac{dh}{dt}=\pi\frac{dh}{dt},
\]

so \(\boxed{dh/dt=2/\pi\text{ m/min}}\).

**11.13** \(x^2+y^2=100\). At \(x=6\), \(y=8\). Differentiating, \(2x x'+2y y'=0\), so with \(x'=2\):

\[
y'=-\frac{x}{y}x'=-\frac68(2)=\boxed{-\frac32\text{ m/s}}.
\]

The top is descending at \(1.5\) m/s.

**11.14** Let \(x\) be the person's distance from the lamp and \(s\) the shadow length. Similar triangles:

\[
\frac{2}{4}=\frac{s}{x+s}.
\]

Thus \(2(x+s)=4s\), so \(s=x\). Therefore \(ds/dt=dx/dt=\boxed{1.5\text{ m/s}}\).

**11.15** \(A'(x)=1-100/x^2=0\), so \(x^2=100\) and \(x=10\) (positive). \(A(10)=10+10=\boxed{20}\). \(A''=200/x^3>0\), so this is a minimum.

**11.16** Minimize \(D^2=x^2+(x+2)^2=2x^2+4x+4\). Derivative \(4x+4=0\), so \(x=-1\), \(y=1\). The point is \(\boxed{(-1,1)}\), and the distance is \(\sqrt{2}\).

**11.17** \(R(p)=p(100-2p)=100p-2p^2\). \(R'=100-4p=0\), so \(p=25\). Then \(q=50\) and \(R=1250\). Maximum revenue \(\boxed{1250}\).

**11.18** Let the base side be \(x\) and height \(h\). Volume \(x^2h=32\), so \(h=32/x^2\). Surface \(S=x^2+4xh=x^2+128/x\). \(S'=2x-128/x^2=0\), so \(x^3=64\), \(x=4\), \(h=2\). Minimum surface \(\boxed{4^2+4(4)(2)=48}\).

**11.19** \(A=s^2\), so \(dA/dt=2s\,ds/dt=2(4)(0.5)=\boxed{4\text{ cm}^2/\text{s}}\).

**11.20** Let the perimeter be \(P\), and let one side be \(x\). The other side is \(P/2-x\), with \(0<x<P/2\). Area

\[
A(x)=x(P/2-x)=Px/2-x^2.
\]

Then \(A'(x)=P/2-2x=0\), so \(x=P/4\). The other side is also \(P/4\), so the rectangle is a square. Since \(A''=-2<0\), this critical point is a maximum, and the endpoints give zero area. Thus the square maximizes area among rectangles of fixed perimeter.
