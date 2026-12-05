# 2. Triangles, Congruence, and Polygons

**Starting point:** Angle facts and geometric language (Chapter 1).

**Destination:** Reason about triangle and polygon angles, identify congruence conditions, and use precise shape definitions.

## Readiness check

- **2.R1:** Find the supplement of \(72^\circ\).
- **2.R2:** Solve \(2x+40=180\).
- **2.R3:** Explain what parallel lines are.

Review Chapter 1 if needed.

## 2.1 The angles of a triangle

A nondegenerate triangle has three non-collinear vertices and three positive-length sides. Its interior angles sum to \(180^\circ\).

One proof draws through a vertex a line parallel to the opposite side. Alternate-angle equalities place copies of the other two angles beside the vertex angle on a straight line. Together they make \(180^\circ\).

:::figure triangle-angle-proof
A line through A parallel to BC places copies of angles B and C next to angle A. Their sum is a straight angle.
:::

### Worked example: two angles determine the third

If two angles are \(48^\circ\) and \(67^\circ\), the third is \(180-48-67=65^\circ\).

An **exterior angle**, formed by extending one side, equals the sum of the two non-adjacent interior angles. It is supplementary to the interior angle at that vertex.

Triangles may be **equilateral** (three equal sides), **isosceles** (at least two equal sides), or **scalene** (no equal sides). An equilateral triangle is therefore a special isosceles triangle under our inclusive definition.

Equal sides of an isosceles triangle have equal opposite angles; equal angles have equal opposite sides. Every equilateral triangle has three \(60^\circ\) angles.

### Guided practice

- **2.G1:** An isosceles triangle has a vertex angle of \(44^\circ\) between its equal sides. Find its base angles.

## 2.2 Congruence: same shape and size

Two figures are **congruent** if a rigid movement—translation, rotation, or reflection—can place one exactly on the other. Corresponding lengths and angles match.

The order in \(\triangle ABC\cong\triangle DEF\) identifies correspondence: \(A\leftrightarrow D,\ B\leftrightarrow E,\ C\leftrightarrow F\). Thus \(AB\) matches \(DE\), not any convenient side.

For triangles, these conditions establish congruence:

| Condition | Required information |
|---|---|
| SSS | Three corresponding sides equal |
| SAS | Two corresponding sides and their included angle equal |
| ASA / AAS | Two corresponding angles and a corresponding side equal |
| RHS | Right angles, equal hypotenuses, and one other corresponding side equal |

The **hypotenuse** is the side opposite the right angle.

The included-angle requirement in SAS matters. Two sides and a non-included angle, often called SSA, do not generally guarantee a unique triangle.

:::figure congruent-triangles
Correspondence is preserved even when a triangle is rotated. Matching side marks indicate which lengths are equal.
:::

Three equal corresponding angles, AAA, establish the same shape but not necessarily the same size. That is similarity, developed in Chapter 3.

The perpendicular-bisector construction from Chapter 1 uses congruence. If P and Q are the two arc intersections from endpoints A and B, then triangles APQ and BPQ are congruent by SSS. Thus PQ bisects angle APB. Let M be where PQ meets AB. Triangles APM and BPM are congruent by SAS, giving \(AM=BM\) and equal adjacent angles at M. Those angles sum to \(180^\circ\), so both are \(90^\circ\): PQ is indeed the perpendicular bisector.

### Worked example: using SAS

Suppose \(AB=DE=5\) cm, \(AC=DF=7\) cm, and \(\angle BAC=\angle EDF=40^\circ\). Those angles lie between the two specified sides, so SAS gives congruence. Consequently \(BC=EF\), even if its numerical length is not given.

## 2.3 The triangle inequality

Any two side lengths of a nondegenerate triangle must sum to more than the third. A straight path between two points is shorter than a bent route through a third non-collinear point.

For proposed lengths 3, 4, 8, the condition fails because \(3+4<8\). For 3, 4, 7, equality would flatten the figure into a segment, not an ordinary triangle.

### Worked example: possible third side

Two sides are 5 cm and 8 cm; the third is \(x\) cm. The conditions reduce to:

\[
8-5<x<8+5,\qquad3<x<13.
\]

The endpoints are excluded.

### Guided practice

- **2.G2:** Two sides are 4 cm and 9 cm. State the possible range of the third side and list the integer lengths strictly below 9 cm that are allowed.

## 2.4 Quadrilaterals and inclusive definitions

Every simple quadrilateral has interior-angle sum \(360^\circ\), because a diagonal splits it into two triangles. “Simple” means its edges do not cross each other.

- **Parallelogram:** both pairs of opposite sides parallel.
- **Rectangle:** four right angles.
- **Rhombus:** four equal sides.
- **Square:** four equal sides and four right angles.

A square is both a rectangle and a rhombus; both are special parallelograms. Definitions overlap.

In a parallelogram, opposite sides and opposite angles are equal, adjacent angles are supplementary, and the diagonals bisect one another. Rectangles have equal diagonals; rhombuses have perpendicular diagonals. Do not transfer a special property to every parallelogram.

A **trapezium**, in this book, is a quadrilateral with at least one pair of parallel opposite sides. Terminology and inclusive conventions vary between countries, so state the definition when it matters.

## 2.5 Polygon angles

A **polygon** is a closed figure formed from straight segments. For a convex polygon with \(n\ge3\) sides, diagonals from one vertex form \(n-2\) triangles:

\[
\text{interior-angle sum}=(n-2)180^\circ.
\]

In a **regular polygon**, all sides and interior angles are equal. Each interior angle is \((n-2)180^\circ/n\).

Walking once around a convex polygon and turning in the same direction at each vertex gives a total exterior turn of \(360^\circ\). Thus each exterior angle of a regular polygon is \(360^\circ/n\).

### Worked example: a regular hexagon

With \(n=6\), each exterior angle is \(60^\circ\), and each interior angle is \(180-60=120^\circ\).

## Chapter summary

Triangle angles sum to a straight angle; congruence requires enough matching information with correct correspondence. Triangle inequalities exclude flattened cases. Shape categories can overlap. Polygon-angle formulas follow from triangles or a full exterior turn.

## Independent exercises

### A. Fluency

- **2.01:** A triangle has angles \(52^\circ\) and \(73^\circ\). Find the third.
- **2.02:** An isosceles triangle has base angles of \(71^\circ\). Find its vertex angle.
- **2.03:** A triangle's exterior angle is \(125^\circ\); one non-adjacent interior angle is \(48^\circ\). Find the other.
- **2.04:** Find the interior-angle sum of a heptagon.
- **2.05:** Find each interior angle of a regular octagon.
- **2.06:** A regular polygon has exterior angle \(24^\circ\). How many sides?

### B. Understanding

- **2.07:** Why does AAA not guarantee congruence?
- **2.08:** Explain why a square counts as a rectangle under our definition.
- **2.09:** Why do lengths 2, 5, 7 fail to form a nondegenerate triangle?

### C. Error analysis

- **2.10:** A learner uses SAS when the known angle is not between the two known sides. Identify the issue.
- **2.11:** A learner says every parallelogram has equal diagonals. Give a counterexample description.

### D. Applications

- **2.12:** A triangular brace has sides 6 cm and 10 cm. State the possible third-side range.
- **2.13:** Two triangular panels have corresponding side lengths 4, 6, and 7 cm. What congruence test establishes that they match?
- **2.14:** A regular pentagonal sign has five equal interior angles. Find one.

### E. Transfer and review

- **2.15:** Triangle angles are \(x^\circ,2x^\circ,3x^\circ\). Find all three.
- **2.16:** In \(\triangle ABC\cong\triangle PQR\), identify the side corresponding to \(BC\) and the angle corresponding to \(A\).
- **2.17:** A parallelogram has one angle \(68^\circ\). Find its other three angles.
- **2.18:** Two sides of a triangle are 3 and 7 units. List every allowed integer third-side length.
- **2.19:** Can a triangle have two right angles? Explain.

### F. Optional challenge

- **2.20:** A regular polygon's interior angle is five times its exterior angle. Find the number of sides and justify your equation.

<!-- SOLUTIONS -->

**2.R1** \(180-72=\boxed{108^\circ}\).

**2.R2** \(2x=140\), so \(\boxed{x=70}\).

**2.R3** Distinct coplanar lines that never meet, however far extended.

**2.G1** The equal base angles sum to \(180-44=136^\circ\), so each is \(\boxed{68^\circ}\).

**2.G2** \(\boxed{5<x<13}\) cm. The permitted integers below 9 are \(\boxed{6,7,8}\) cm.

**2.01** \(180-52-73=\boxed{55^\circ}\).

**2.02** \(180-2(71)=\boxed{38^\circ}\).

**2.03** \(125-48=\boxed{77^\circ}\), by the exterior-angle theorem.

**2.04** \((7-2)180=\boxed{900^\circ}\).

**2.05** \(180-360/8=\boxed{135^\circ}\).

**2.06** \(360/24=\boxed{15\text{ sides}}\).

**2.07** Equal angles fix shape but allow enlargement. An equilateral triangle of side 2 and one of side 5 both have three \(60^\circ\) angles but different sizes.

**2.08** A square has four right angles, meeting the rectangle definition. The additional equal-side condition does not remove it from that category.

**2.09** \(2+5=7\): the figure would be flat. The triangle inequality requires a strict greater-than relation.

**2.10** SAS requires the **included angle**. SSA information may permit more than one triangle, so the stated test is not justified.

**2.11** A slanted rhombus that is not a square has unequal diagonals. A generic non-rectangular parallelogram need not have equal diagonals.

**2.12** \(10-6<x<10+6\), so \(\boxed{4<x<16\text{ cm}}\).

**2.13** **SSS**, matching all three corresponding sides.

**2.14** \((5-2)180/5=\boxed{108^\circ}\).

**2.15** \(6x=180\), so the angles are \(\boxed{30^\circ,60^\circ,90^\circ}\).

**2.16** \(BC\leftrightarrow\boxed{QR}\); angle \(A\leftrightarrow\boxed{P}\).

**2.17** Opposite \(68^\circ\); the two adjacent angles are \(112^\circ\). The other three are \(\boxed{112^\circ,68^\circ,112^\circ}\) in order.

**2.18** \(4<x<10\), so \(\boxed{5,6,7,8,9}\) units.

**2.19** **No** for a nondegenerate triangle: two right angles already total \(180^\circ\), leaving zero for the third.

**2.20** Let the exterior angle be \(e^\circ\). Its supplementary interior angle is \(5e^\circ\), so \(6e=180\), \(e=30\). Thus \(n=360/30=\boxed{12}\).
