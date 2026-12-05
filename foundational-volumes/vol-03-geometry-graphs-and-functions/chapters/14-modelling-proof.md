# 14. Modelling, Proof, and Putting It Together

**Starting point:** Geometry, graphs, functions, and trigonometry from Chapters 1–13.

**Destination:** Choose a representation, solve constrained models, compare exact arguments with numerical checks, and explain what a result does and does not establish.

## Readiness check

- **14.R1:** Find distance between \((0,0)\) and \((6,8)\).
- **14.R2:** Complete the square in \(x^2-8x+3\).
- **14.R3:** Find \(\sin150^\circ\) exactly.

Review the relevant earlier chapter if needed.

## 14.1 Choose the representation that exposes the structure

The same situation can be represented by:

- A diagram showing geometry and constraints.
- Coordinates showing position and displacement.
- An equation expressing equality.
- An inequality describing an allowable range.
- A function showing how an output depends on an input.
- A graph suggesting roots, extrema, or long-run behaviour.

No representation is best for every step. Use a diagram to identify a right triangle, algebra for an exact length, and a graph to inspect a function's domain or trend.

Before calculating, define the unknown, units, domain, and assumptions. Afterwards, return to the original question rather than stopping at a plausible intermediate number.

## 14.2 A shortest route by reflection

### Worked example: visit a boundary on the way

Two points above the x-axis are \(A=(0,2)\) and \(B=(6,4)\). A route must travel from A to some point P on the x-axis, then to B. Where should P be to minimise total straight-segment length?

Reflect B in the x-axis to \(B'=(6,-4)\). For every P on that axis, \(PB=PB'\), so:

\[
AP+PB=AP+PB'.
\]

The shortest route from A to \(B'\) is a straight segment. Its equation is \(y=2-x\), crossing the axis at \(\boxed{P=(2,0)}\).

The minimum length is \(AB'=\sqrt{6^2+(-6)^2}=6\sqrt2\).

:::figure reflected-route
Reflecting B to B′ preserves the final segment length. The straight route from A to B′ identifies the best contact point P.
:::

This is not merely a guessed minimum from a plot: the triangle inequality proves that every bent route to \(B'\) is at least as long as the straight segment. The segment crosses the permitted boundary, so the lower bound is attained.

If contact were restricted to only part of the boundary, the crossing might be disallowed. The feasible domain must still be checked.

### Guided practice

- **14.G1:** For \(A=(0,3),B=(8,1)\), find the best contact point on the x-axis by reflection and the minimum route length.

## 14.3 Optimise a constrained area

### Worked example: fencing three sides

A rectangular enclosure sits against a straight wall. One hundred metres of fence covers the other three sides. Let x be each perpendicular side, so the remaining fenced side is \(100-2x\).

Nondegenerate dimensions require \(0<x<50\). Area:

\[
A(x)=x(100-2x)=1250-2(x-25)^2.
\]

Therefore \(A\le1250\), attained at x = 25. The rectangle is 25 m by 50 m.

:::figure three-side-fence
Only three sides use fencing. The wall is not counted in the 100 m total, so the area model differs from a four-side perimeter model.
:::

An incorrect perimeter equation could still produce neat algebra. Check the model before checking its arithmetic.

### Guided practice

- **14.G2:** If 60 m of fence covers three sides of a rectangle against a wall, find the maximum area and dimensions.

## 14.4 A coordinate proof covers more than a drawing

### Worked example: parallelogram diagonals bisect each other

Choose \(A=(0,0),B=(a,0),D=(b,c),C=(a+b,c)\), where \(a>0,c\ne0\). These coordinates describe a nondegenerate parallelogram.

The midpoint of AC is \(((a+b)/2,c/2)\). The midpoint of BD is also:

\[
\left(\frac{a+b}{2},\frac{0+c}{2}\right).
\]

The diagonals share a midpoint, so each bisects the other.

The letters were not given particular numerical values, so the computation covers all parallelograms in this coordinate setup. A rigid movement can align any nondegenerate parallelogram this way.

Proof depends on generality and valid assumptions, not merely on the presence of letters.

## 14.5 Sensitivity without calculus

### Worked example: a slightly larger radius

A circle's radius changes from r to \(r+\delta\), with both radii positive. Exact area change:

\[
\Delta A=\pi(r+\delta)^2-\pi r^2
=2\pi r\delta+\pi\delta^2.
\]

If the radius grows by 1%, the area multiplier is \(1.01^2=1.0201\), so the area increases **2.01%**, not exactly 2%.

For small relative changes, twice the radius percentage is a useful approximation because the squared small change is smaller still. State when you are approximating; do not replace an exact statement with it.

This finite-change reasoning prepares the way for derivatives without assuming calculus.

## 14.6 Numerical evidence and exact claims

A plotted curve appearing to touch an axis does not establish a repeated root. Exact factorisation or a zero discriminant does.

A measured angle close to \(90^\circ\) may support a right-angle model but does not prove exact perpendicularity. A dot product of exactly zero for nonzero vectors does.

A numerical inverse solver may return one root, while a trig equation or a quadratic has more. Use the mathematical structure to decide how many to search for.

When testing a model or program, include:

- Known exact cases.
- Domain boundaries and excluded inputs.
- Negative and zero values where allowed.
- Units and coordinate conventions.
- Alternative methods that should agree.

Independent checks are stronger than repeating the same computation.

## Chapter summary

Define a model before manipulating it. Use transformations for shortest paths, completed squares for global bounds, and coordinates for general proofs. Distinguish exact results, approximations, and empirical evidence. These habits prepare you for discrete mathematics, linear algebra, and calculus without depending on memorising every possible curve.

## Independent exercises

### A. Fluency

- **14.01:** Find the distance between \((-1,2)\) and \((5,10)\).
- **14.02:** Find the vertex and range of \(y=(x+2)^2-9\).
- **14.03:** Convert \(60^\circ\) to radians.
- **14.04:** Find the sector area for radius 4 and angle \(\pi/2\) radians.
- **14.05:** Find the inverse of \(f(x)=4x-3\).
- **14.06:** Solve \((x-2)/(x+1)\le0\).

### B. Understanding

- **14.07:** Why is a neat numerical result not enough to validate a model?
- **14.08:** Distinguish a coordinate proof with general parameters from checking one numerical diagram.
- **14.09:** Why must a proposed optimum be checked against its feasible domain?

### C. Error analysis

- **14.10:** A learner uses \(4x=100\) for a three-side enclosure with two equal perpendicular sides x and one unknown remaining side. Identify the unjustified assumption.
- **14.11:** A learner says a 10% radius increase gives exactly a 20% area increase. Correct it.

### D. Applications

- **14.12:** Eighty metres of fence covers three sides against a wall. Find maximum area and dimensions.
- **14.13:** Find the shortest route from \((0,1)\) to the x-axis then to \((4,3)\), with the contact point unrestricted on the axis.
- **14.14:** A radius doubles. Compare circumference, disc area, and sphere volume scale factors.

### E. Transfer and review

- **14.15:** A point moves by \((3,4)\) and then \((-3,-4)\). Find net displacement and total path length.
- **14.16:** Solve \(\sin x=1\) for \(0\le x<2\pi\).
- **14.17:** Find the positive x-value where \(y=2^x\) meets \(y=16\).
- **14.18:** Find and compare diagonal midpoints for \(A=(0,0),B=(6,0),D=(2,4),C=(8,4)\).
- **14.19:** Give an allowed input showing that \(\sqrt{x^2}=x\) is not an all-real identity.

### F. Optional challenge

- **14.20:** A rectangle has diagonal length 10 m. Prove its area is at most \(50\text{ m}^2\), and find the equality dimensions without calculus.

<!-- SOLUTIONS -->

**14.R1** \(\sqrt{36+64}=\boxed{10}\).

**14.R2** \(\boxed{(x-4)^2-13}\).

**14.R3** \(\boxed{1/2}\).

**14.G1** Reflect B to \((8,-1)\). The connecting line is \(y=3-x/2\), reaching zero at \(\boxed{(6,0)}\). Minimum distance \(\sqrt{64+16}=\boxed{4\sqrt5}\).

**14.G2** \(A=x(60-2x)=450-2(x-15)^2\). Dimensions \(\boxed{15\text{ m by }30\text{ m}}\), maximum \(\boxed{450\text{ m}^2}\).

**14.01** \(\sqrt{6^2+8^2}=\boxed{10}\).

**14.02** Vertex \(\boxed{(-2,-9)}\); range \(\boxed{y\ge-9}\).

**14.03** \(\boxed{\pi/3}\).

**14.04** \((1/2)(16)(\pi/2)=\boxed{4\pi}\) square units.

**14.05** \(\boxed{f^{-1}(x)=(x+3)/4}\).

**14.06** Sign analysis with excluded \(-1\) gives \(\boxed{-1<x\le2}\).

**14.07** The equations may describe the wrong quantities, units, or constraints. Correct arithmetic only establishes consequences of the model actually used.

**14.08** One numerical diagram verifies one case. General parameters, with justified assumptions and coverage, can establish the claim for every case they represent.

**14.09** An algebraic vertex or shortest-line crossing may lie outside the permitted inputs or geometry. Only feasible points solve the stated problem.

**14.10** The equation assumes all four sides of a square are fenced, although the model has only three fenced sides and does not assume a square. If the third side is l, the fence equation is \(2x+l=100\).

**14.11** Area factor \(1.1^2=1.21\), so the increase is \(\boxed{21\%}\).

**14.12** \(A=x(80-2x)=800-2(x-20)^2\). Maximum \(\boxed{800\text{ m}^2}\), dimensions \(\boxed{20\text{ m by }40\text{ m}}\).

**14.13** Reflect the second endpoint to \((4,-3)\). Line from \((0,1)\) is \(y=1-x\), so contact \(\boxed{(1,0)}\); minimum length \(\boxed{4\sqrt2}\).

**14.14** Factors: circumference \(\boxed2\), area \(\boxed4\), volume \(\boxed8\).

**14.15** Net \(\boxed{(0,0)}\); each leg length 5, so total path \(\boxed{10}\).

**14.16** \(\boxed{x=\pi/2}\).

**14.17** \(16=2^4\), so \(\boxed{x=4}\).

**14.18** Midpoint AC \((4,2)\); midpoint BD \((4,2)\). They coincide, illustrating bisection.

**14.19** For example \(x=-2\): \(\sqrt4=2\ne-2\).

**14.20** Positive sides w,h satisfy \(w^2+h^2=100\). Since \((w-h)^2\ge0\), \(100-2wh\ge0\), so \(wh\le50\). Equality means \(w=h\), giving \(\boxed{w=h=5\sqrt2\text{ m}}\).
