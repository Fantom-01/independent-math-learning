# Geometry, Graphs, and Functions

**Volume 3 · Mathematics for Independent Learners**

## How to use this book

An equation can describe a shape; a graph can make a relationship visible; a geometric argument can explain why an algebraic rule works. This book develops those connections without treating a picture as a substitute for reasoning.

You need the arithmetic of Volume 1 and the algebra of Volume 2: substitution, equations, inequalities, factorisation, quadratics, powers, and logarithms. New notation is explained when introduced. No prior course in geometry, functions, or trigonometry is assumed.

### The route through the book

Chapters 1–4 develop geometry, similarity, lengths, areas, and volumes. Chapter 5 introduces right-triangle trigonometry. Chapters 6–7 connect geometry with coordinates, vectors, and straight lines.

Chapters 8–11 study functions and their graphs, including quadratic, rational, exponential, and logarithmic relationships. Chapters 12–13 return to trigonometry through the unit circle and general triangles. Chapter 14 brings the tools together in modelling and proof.

The two trigonometry stages are deliberate: first learn ratios in a right triangle, then extend them to rotations and non-right triangles. There is no need to memorise unfamiliar circular formulas before understanding the basic ratios.

### Work actively

Use paper, a pencil, and a ruler. A protractor is useful for exploring angles but not required for the calculated answers. Graph paper helps with scale. A scientific calculator is needed for some trigonometric and logarithmic approximations; those questions state the precision.

For each short section:

1. Sketch or label the situation yourself.
2. Cover the next line of a worked example and try it.
3. Attempt guided practice before opening its solution.
4. Mix calculation questions with explanation and error-analysis questions.
5. Check the answer against the original conditions and units.

Every chapter has a starting point, destination, readiness check, summary, and independent exercises. If the arithmetic or algebra is the difficulty, return briefly to the relevant earlier volume.

### What a diagram can and cannot establish

Diagrams are labelled illustrations, not permission to infer unmarked equalities, parallel lines, or right angles. Use stated information and proved relationships. Unless a question explicitly requests measurement, do not obtain its answer by measuring a printed drawing.

A labelled right-angle square or a stated perpendicularity is evidence of a right angle. A corner merely looking square is not. An exact graph or coordinate calculation may establish a result; a rough sketch usually suggests what to investigate.

### Questions and worked solutions

All labelled questions have worked solutions in the final part. **Click a question label to go to its solution; click the solution label to return.** The contents and PDF bookmarks provide additional navigation.

Labels such as **8.12**, **8.R1**, and **8.G1** identify a chapter's independent exercise, readiness question, and guided practice. Some have multiple parts.

After checking, close the solution and reproduce the argument. For a proof question, an alternative valid argument is welcome; matching the wording is not the objective.

### Conventions to watch

- Geometry is ordinary **Euclidean geometry on a flat plane**, unless a solid is explicitly discussed.
- Variables are real unless the domain is narrowed.
- Lengths are positive for nondegenerate shapes; zero lengths may describe boundary cases, not ordinary triangles or rectangles.
- Degrees are marked \(^{\circ}\). Radian examples are identified when introduced. Calculator angle mode must match.
- Exact answers such as \(5\sqrt2\) or \(12\pi\) are not replaced by rounded decimals unless requested.
- Angles are in the stated interval; finding one calculator answer may not find every solution.
- Monetary models use Nigerian naira: ₦ in prose and NGN in typeset calculations.

### Why these topics matter for programming

Coordinates and vectors describe movement and graphics. Functions organise inputs and outputs. Domain restrictions resemble input validation. Trigonometry connects rotations with components, and models turn assumptions into testable calculations.

Programming connections are optional. The mathematics does not require coding, and using a program to draw a plausible picture does not by itself prove a geometric claim.


---

# 1. Geometric Language, Angles, and Reasoning

**Starting point:** Arithmetic, units, and linear equations from Volumes 1–2.

**Destination:** Read geometric statements, calculate angles with reasons, and distinguish a measurement, an assumption, and a proof.

## Readiness check

- **1.R1:** Calculate \(180-67\).
- **1.R2:** Solve \(3x+15=180\).
- **1.R3:** Convert 2.5 metres to centimetres.

Review arithmetic, equations, or unit conversion if needed.

## 1.1 Objects, labels, and measurements

A **point** describes a position, with no size. A **line** extends indefinitely in both directions. A **line segment** joins two endpoints and has a finite length. A **ray** begins at an endpoint and extends indefinitely in one direction.

Points are usually labelled with capital letters. Segment \(AB\) joins \(A\) to \(B\); its length may also be written \(AB\) when the context is clear.

An **angle** measures a turn between two rays with a common endpoint, the **vertex**. In \(\angle ABC\), the middle letter \(B\) is the vertex: the rays point from \(B\) towards \(A\) and \(C\).

Equal lengths are **congruent segments**. Parallel lines never meet in the flat plane; perpendicular lines meet at a right angle. The symbols are \(\parallel\) and \(\perp\).

:::figure geometric-objects
A segment has two endpoints; a ray has one endpoint; a line continues both ways. In angle ABC, B is the vertex.
:::

Labels say what a drawing represents. They do not make every visible relationship a given. Two segments can look equal without being stated or proved equal.

## 1.2 Degrees describe a turn

A full turn is \(360^\circ\). A straight angle is \(180^\circ\); a right angle is \(90^\circ\).

- **Acute:** between \(0^\circ\) and \(90^\circ\).
- **Obtuse:** between \(90^\circ\) and \(180^\circ\).
- **Reflex:** between \(180^\circ\) and \(360^\circ\).

Zero and full-turn positions are useful boundaries, but are not acute or reflex angles under these strict definitions.

Two angles are **complementary** if they sum to \(90^\circ\), and **supplementary** if they sum to \(180^\circ\). They need not be next to one another.

### Worked example: a straight-line pair

Two adjacent angles together form a straight angle. One is \(67^\circ\), so the other is:

\[
180^\circ-67^\circ=113^\circ.
\]

The reason is not “they look like a straight line.” The problem states that their outer rays form one.

### Guided practice

- **1.G1:** Three angles around one point are \(85^\circ,\ 140^\circ,\) and \(x^\circ\), and together make one full turn without overlap. Find \(x\).

## 1.3 Intersecting lines

When two straight lines cross, adjacent angles sum to \(180^\circ\). Opposite angles, called **vertically opposite angles**, are equal.

Why are they equal? Let one angle be \(a\), its neighbour \(b\), and the opposite angle \(c\). Straight-line facts give \(a+b=180^\circ\) and \(b+c=180^\circ\). Subtract \(b\) to obtain \(a=c\).

This is a short proof: a conclusion follows from known facts, not from measuring the drawing.

### Worked example: algebraic angle labels

Vertically opposite angles are labelled \((3x+10)^\circ\) and \((5x-30)^\circ\). Their equality gives:

\[
3x+10=5x-30,\qquad x=20.
\]

Each angle is \(70^\circ\). Its adjacent angles are \(110^\circ\).

Do not report \(20^\circ\) as the angle: \(x\) is a parameter inside its expression.

## 1.4 Parallel lines and a transversal

A **transversal** crosses two lines at different points. If the two lines are parallel:

- **Corresponding angles** in matching positions are equal.
- **Alternate interior angles**, inside the lines and on opposite sides of the transversal, are equal.
- **Co-interior angles**, inside and on the same side, sum to \(180^\circ\).

:::figure parallel-angles
Alternate angles α and β are equal because the two horizontal lines are parallel. The position of each angle matters.
:::

### Worked example: co-interior angles

Co-interior angles between parallel lines are \(72^\circ\) and \(x^\circ\). Therefore \(x=180-72=108\).

The conclusion would not follow from their positions alone if parallelism were not given.

The converses also work: for two distinct coplanar lines cut by a transversal, equal corresponding angles, equal alternate interior angles, or supplementary co-interior angles establish parallelism.

### Guided practice

- **1.G2:** A transversal cuts two parallel lines. A pair of corresponding angles is labelled \((2x+15)^\circ\) and \((3x-10)^\circ\). Find \(x\) and the common angle.

## 1.5 Drawings, constructions, and proof

A **construction** creates a figure meeting specified conditions. For example, a perpendicular bisector passes through a segment's midpoint at a right angle.

An ideal ruler-and-compass construction can locate that bisector by drawing equal-radius arcs from both endpoints, choosing the radius greater than half the segment length, and joining the two intersections. Those intersections are equally distant from the endpoints. Chapter 2 explains how congruence justifies the construction.

Numerical measurement is useful for exploration, but has limited precision. Seeing \(89.9^\circ\) on a measuring tool does not prove a right angle, and a screen image may be distorted.

For angle problems, write **statement plus reason**:

1. Identify which angles are related.
2. State the applicable fact and its conditions.
3. Form an equation.
4. Solve and check the actual angles.

When using a theorem backwards, make sure its converse is valid. A square has four equal sides; four equal sides alone do not guarantee a square.

## Chapter summary

Read labels and identify vertices. Use full-turn, straight-line, opposite-angle, and parallel-line facts with their conditions. A diagram suggests relationships; given facts and valid arguments establish them.

## Independent exercises

### A. Fluency

- **1.01:** Find the complement of \(38^\circ\).
- **1.02:** Find the supplement of \(124^\circ\).
- **1.03:** Angles around a point are \(95^\circ,80^\circ,110^\circ,x^\circ\). Find \(x\).
- **1.04:** One angle at two intersecting lines is \(47^\circ\). Find its opposite angle and either adjacent angle.
- **1.05:** Two adjacent angles on a straight line are \(x^\circ\) and \(2x^\circ\). Find both.
- **1.06:** Co-interior angles between parallel lines are \((3x+5)^\circ\) and \((2x+25)^\circ\). Find \(x\) and both angles.

### B. Understanding

- **1.07:** In \(\angle PQR\), which point is the vertex, and which rays define it?
- **1.08:** Explain why vertically opposite angles are equal without measuring.
- **1.09:** Why does a pair of apparently equal angles in a sketch not by itself prove parallelism?

### C. Error analysis

- **1.10:** A learner says all angles formed by two intersecting lines are equal. Give the missing condition and a counterexample without it.
- **1.11:** A learner solves \(2x+10=70\), obtains \(x=30\), and reports an angle labelled \((2x+10)^\circ\) as \(30^\circ\). Correct the report.

### D. Applications

- **1.12:** A robot turns \(90^\circ\) clockwise, then \(35^\circ\) clockwise. What is the total turn?
- **1.13:** Two straight rails are parallel and a third line is a transversal. One acute angle is \(64^\circ\). What is its supplementary obtuse angle?
- **1.14:** A full-turn dial has turned \(275^\circ\) clockwise from its start. How much farther clockwise returns it to the start?

### E. Transfer and review

- **1.15:** Vertically opposite angles are \((4x-5)^\circ\) and \((2x+35)^\circ\). Find the angle.
- **1.16:** Classify \(90^\circ,\ 135^\circ,\ 225^\circ\) as right, obtuse, or reflex.
- **1.17:** Two distinct lines cut by a transversal have corresponding angles both exactly \(81^\circ\). What can you conclude?
- **1.18:** Complementary angles differ by \(20^\circ\). Find them.
- **1.19:** Can two obtuse angles be supplementary? Explain from their definitions.

### F. Optional challenge

- **1.20:** Prove that the bisectors of two adjacent supplementary angles are perpendicular. A bisector divides an angle into two equal angles.



---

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



---

# 3. Similarity, Scale, and Pythagoras

**Starting point:** Triangles, ratios, square roots, and equations.

**Destination:** Match similar figures, distinguish length, area, and volume scales, and use Pythagoras only when its conditions hold.

## Readiness check

- **3.R1:** Simplify the ratio \(12:18\).
- **3.R2:** Evaluate \(\sqrt{169}\).
- **3.R3:** Solve \(x/5=9/15\).

Review ratios, roots, or equations if needed.

## 3.1 Similarity preserves shape

Similar figures have equal corresponding angles and a common ratio between corresponding lengths. The **linear scale factor** \(k>0\) tells how lengths in the first figure become lengths in the second.

If a triangle with sides 3, 4, 5 is enlarged by factor 2, its new sides are 6, 8, 10. Its angles do not change.

For triangles, similarity follows from:

- **AA:** two corresponding angles equal; the third then agrees.
- **SSS similarity:** all corresponding side ratios equal.
- **SAS similarity:** two corresponding side ratios equal and the included angles equal.

Similarity and congruence differ: congruence is the special case \(k=1\).

:::figure similar-triangles
Corresponding sides of these 3–4–5 and 6–8–10 right triangles have ratio 2. Match positions before forming proportions.
:::

### Worked example: find a corresponding side

The first triangle has sides \(AB=4,\ AC=7\). In a similar second triangle, \(DE=10\) corresponds to \(AB\), and \(DF\) to \(AC\).

\[
k=\frac{10}{4}=\frac52,\qquad DF=7\cdot\frac52=\frac{35}{2}.
\]

Mixing a side from the first figure with an unrelated side from the second destroys the proportion.

### Guided practice

- **3.G1:** Two similar triangles have corresponding sides 6 cm and 15 cm. A different side of the smaller is 8 cm. Find its larger counterpart.

## 3.2 Shadows and assumptions

Vertical objects standing on level ground under the same sun direction form similar right triangles with their shadows.

### Worked example: an indirect height

A 1.5 m pole casts a 2 m shadow. A nearby tree casts an 8 m shadow. Assuming vertical objects, level ground, and matching sun conditions:

\[
\frac{\text{tree height}}8=\frac{1.5}2,
\]

so the height is 6 m.

The model may fail on sloping ground or with a leaning object. The proportion is justified by the angles, not by a rule that every height and shadow are always proportional.

## 3.3 Scale factors have dimensions

If all lengths multiply by \(k\):

- Perimeters multiply by \(k\).
- Areas multiply by \(k^2\).
- Volumes of similar solids multiply by \(k^3\).

For a rectangle, new area is \((kl)(kw)=k^2lw\). For a rectangular box, three scaled factors give \(k^3\). The same scale principles extend to similar figures and solids.

### Worked example: area does not scale linearly

An enlarged shape has linear factor 3. Its area factor is 9. If its original area is \(8\text{ cm}^2\), the new area is \(72\text{ cm}^2\).

If the **area** factor is 9, the positive length factor is \(\sqrt9=3\), not 9.

:::figure scale-area
Doubling each side of a square creates four copies of the original area. The perimeter doubles, but the area quadruples.
:::

## 3.4 Pythagoras and the hypotenuse

In a right triangle with perpendicular legs \(a,b\) and hypotenuse \(c\):

\[
a^2+b^2=c^2.
\]

The hypotenuse is opposite the right angle and is the longest side. The theorem does not apply to arbitrary triangles.

A rearrangement proof compares a square of side \(a+b\) tiled with four copies of the right triangle. The remaining area can be represented as one square of area \(c^2\), or as two squares of areas \(a^2,b^2\). Subtracting the equal triangle areas gives the theorem.

:::figure pythagoras-squares
A right triangle with legs 3 and 4 has hypotenuse 5. The squares on its sides have areas 9, 16, and 25.
:::

### Worked example: find a missing leg

A right triangle has hypotenuse 13 cm and one leg 5 cm:

\[
b^2=13^2-5^2=169-25=144,\qquad b=12\text{ cm}.
\]

Choose the positive root because \(b\) is a length. Adding the squares would incorrectly produce a side longer than the hypotenuse.

### Guided practice

- **3.G2:** A right triangle has legs 6 cm and 8 cm. Find the hypotenuse and check it is the longest side.

## 3.5 The converse tests for a right angle

For three positive side lengths forming a triangle, order them so \(c\) is largest. If \(a^2+b^2=c^2\), the angle opposite \(c\) is a right angle.

For 7, 24, 25: \(49+576=625\), so it is right-angled.

If equality fails, it is not a right triangle. Do not round intermediate squares until an approximate equality appears: approximate measurements cannot prove an exact right angle.

## 3.6 Exact lengths and model boundaries

A square of side 1 has diagonal \(\sqrt2\). Keeping that exact form is often better than rounding to 1.41 before another calculation.

For a rectangular box with perpendicular edges \(a,b,c\), first find a face diagonal \(\sqrt{a^2+b^2}\), then apply Pythagoras again:

\[
\text{space diagonal}=\sqrt{a^2+b^2+c^2}.
\]

This relies on perpendicular edges. A slanted box needs different information.

**Programming connection:** Distances in coordinates will use this theorem. Comparing squared distances can sometimes avoid calculating square roots, provided the quantities being compared are nonnegative.

## Chapter summary

Similarity requires correspondence and matching ratios. Length, area, and volume scales differ. Identify the right angle before using Pythagoras, keep the hypotenuse distinct, and interpret roots as positive lengths.

## Independent exercises

### A. Fluency

- **3.01:** A length 7 cm is enlarged by factor 3. Find its new length.
- **3.02:** Similar triangles have corresponding lengths 4 and 10. Find the scale factor from smaller to larger.
- **3.03:** An area is \(12\text{ cm}^2\). Find the similar enlarged area for linear factor 2.
- **3.04:** A volume is \(5\text{ cm}^3\). Find the similar enlarged volume for linear factor 3.
- **3.05:** Find a right triangle's hypotenuse for legs 9 and 12.
- **3.06:** Find the missing leg for hypotenuse 17 and other leg 8.

### B. Understanding

- **3.07:** Why does AA establish triangle similarity but not congruence?
- **3.08:** Explain why area scales by \(k^2\), not \(k\).
- **3.09:** Why must the longest side be identified before testing the converse of Pythagoras?

### C. Error analysis

- **3.10:** A learner finds a missing leg for hypotenuse 10 and leg 6 using \(\sqrt{100+36}\). Correct it.
- **3.11:** A learner says an area factor of 16 means a length factor of 16. Correct it.

### D. Applications

- **3.12:** A 2 m pole casts a 3 m shadow; a tree casts 12 m under the same suitable conditions. Find the tree's height.
- **3.13:** A 5 m ladder rests on level ground against a vertical wall, with its foot 3 m from the wall. How high does it reach?
- **3.14:** A model has scale \(1:50\). A model length is 8 cm. Find the actual length in metres.

### E. Transfer and review

- **3.15:** Are lengths 5, 12, 13 a right triangle? Show the test.
- **3.16:** Are lengths 4, 5, 6 a right triangle? Show the test.
- **3.17:** Find a square's diagonal exactly when its side is 6 cm.
- **3.18:** Similar shapes have areas 20 and 45 square units. Find the positive length factor from first to second.
- **3.19:** Find the space diagonal of a rectangular box with edges 2, 3, and 6 cm.

### F. Optional challenge

- **3.20:** A similar solid's volume becomes eight times the original. Find its length factor, area factor, and perimeter factor for corresponding planar faces.



---

# 4. Circles, Area, and Solids

**Starting point:** Angles, similarity, square roots, and dimensional units.

**Destination:** Use circle facts and measurement formulas, distinguish curved from total surface area, and retain exact answers involving π.

## Readiness check

- **4.R1:** Find one quarter of 360.
- **4.R2:** Calculate \(7^2\).
- **4.R3:** Convert \(2\text{ m}^2\) to square centimetres.

Review fractions, powers, or squared-unit conversion if needed.

## 4.1 Circle language and π

A **circle** consists of points at a fixed distance \(r>0\), the **radius**, from a centre. A diameter passes through the centre and has length \(2r\). A chord joins two points on the circle. An arc is part of the circumference.

The **circumference** is the boundary length; the **disc** is the filled region. The constant \(\pi\) is the ratio of circumference to diameter for every circle:

\[
C=2\pi r,\qquad A=\pi r^2.
\]

\(\pi\approx3.14159\). It is not exactly 3.14 or \(22/7\). Use a stated approximation only when requested.

The area formula can be motivated by dividing a disc into narrow sectors and rearranging them into an increasingly rectangle-like shape with height \(r\) and base approaching \(\pi r\). A rigorous limiting proof belongs to later calculus.

:::figure circle-parts
The radius joins centre O to the circumference; a diameter is two radii. A chord need not pass through O.
:::

### Worked example: radius 7 cm

\[
C=14\pi\text{ cm},\qquad A=49\pi\text{ cm}^2.
\]

Circumference uses length units; area uses square units.

## 4.2 Arcs and sectors in degrees

A **sector** is bounded by two radii and their connecting arc. For central angle \(\theta^\circ\), with \(0\le\theta\le360\):

\[
\text{arc length}=\frac{\theta}{360}\,2\pi r,\qquad
\text{sector area}=\frac{\theta}{360}\,\pi r^2.
\]

The formula uses the same fraction of a full circle. A sector's **perimeter** also includes its two radii for an ordinary sector with \(0<\theta<360\).

### Worked example: \(60^\circ\) sector, radius 6 cm

Arc length \(=(1/6)(12\pi)=2\pi\) cm. Area \(=(1/6)(36\pi)=6\pi\text{ cm}^2\). Perimeter \(=12+2\pi\) cm.

### Guided practice

- **4.G1:** Find the arc length and sector area for radius 8 cm and central angle \(90^\circ\). Give exact answers.

## 4.3 Circle-angle relationships

For angles standing on the same chord and corresponding arc:

- The angle at the centre is twice the angle at the circumference.
- Angles at the circumference in the same segment are equal.
- An angle subtended by a diameter at the circumference is \(90^\circ\).
- Opposite angles of a **cyclic quadrilateral**, whose vertices lie on one circle, sum to \(180^\circ\).

The central-angle relation follows by joining the centre to the circumference-angle vertex and using isosceles triangles and triangle-angle sums. The diameter result is its \(180^\circ/2\) case.

:::figure circle-angle
Central angle AOB and inscribed angle ACB stand on the same minor arc AB, with C on the other arc. The central angle is twice the inscribed angle.
:::

For the central-angle statement, choose the angle corresponding to the intercepted arc. A reflex central angle is sometimes the relevant one; blindly doubling the smaller visible angle can fail.

### Worked example: a cyclic quadrilateral

If one angle is \(112^\circ\), its opposite is \(180-112=68^\circ\).

## 4.4 Tangents and equal lengths

A **tangent** touches a circle at one point and is perpendicular to the radius at that point. Tangent segments from the same external point have equal lengths.

:::figure tangent-radius
A tangent at T is perpendicular to radius OT. For an external point P on that tangent, OPT is a right triangle.
:::

### Worked example: tangent length

A circle has radius 5 cm, and an external point \(P\) is 13 cm from its centre \(O\). If \(PT\) is a tangent, then:

\[
PT=\sqrt{OP^2-OT^2}=\sqrt{169-25}=12\text{ cm}.
\]

The right angle is justified by the tangent theorem, not by appearance.

### Guided practice

- **4.G2:** A radius is 3 cm and an external point is 5 cm from the centre. Find its tangent-segment length.

## 4.5 Prisms, cylinders, and nets

A **prism** has the same cross-section along a perpendicular length. Its volume is cross-sectional area times length. A cylinder is the circular counterpart:

\[
V=\pi r^2h.
\]

Unrolling a cylinder's curved surface makes a rectangle of width \(2\pi r\) and height \(h\), so its curved area is \(2\pi rh\). A **closed** cylinder also has two circular ends:

\[
S=2\pi rh+2\pi r^2.
\]

An open-top container has only one base. Always identify which surfaces are included.

:::figure cylinder-net
The curved surface unrolls to a rectangle of width 2πr and height h. A closed cylinder adds two circular ends.
:::

### Worked example: closed cylinder, \(r=3,\ h=5\) cm

Volume \(=45\pi\text{ cm}^3\). Total surface area \(=30\pi+18\pi=48\pi\text{ cm}^2\).

## 4.6 Cones and spheres

For a right circular cone of radius \(r\), perpendicular height \(h\), and slant height \(l=\sqrt{r^2+h^2}\):

\[
V=\frac13\pi r^2h,\qquad
\text{curved area}=\pi rl.
\]

Include \(\pi r^2\) for a closed cone's base.

For a sphere of radius \(r\):

\[
V=\frac43\pi r^3,\qquad S=4\pi r^2.
\]

These volume and sphere-area formulas are supplied here as established geometric results. Their full derivations need additional arguments; we are not claiming that a diagram alone proves them.

Check dimensions: areas have squared lengths, volumes cubed lengths. Doubling a sphere's radius multiplies surface area by 4 and volume by 8.

## Chapter summary

Keep radius distinct from diameter and arc length distinct from sector perimeter. Use circle-angle and tangent conditions precisely. Identify the included surfaces of a solid, distinguish slant from perpendicular height, and retain π for exact answers.

## Independent exercises

### A. Fluency

- **4.01:** Find a circle's circumference and area for radius 4 cm.
- **4.02:** A circle has diameter 10 cm. Find its area.
- **4.03:** Find the arc length of a \(120^\circ\) sector of radius 9 cm.
- **4.04:** Find the area of that same sector.
- **4.05:** Find a cylinder's volume for \(r=2,\ h=7\) cm.
- **4.06:** Find a sphere's surface area for radius 3 cm.

### B. Understanding

- **4.07:** Why is \(\pi=22/7\) not an exact identity?
- **4.08:** Explain why sector perimeter is generally not the same as arc length.
- **4.09:** Why does a cylinder's curved surface area use circumference times height?

### C. Error analysis

- **4.10:** A learner uses radius 10 for a circle whose diameter is 10. Correct its area.
- **4.11:** A learner calculates a closed cylinder's total surface area using \(2\pi rh\) alone. What is missing?

### D. Applications

- **4.12:** A wheel has radius 0.3 m. How far does it travel in 10 complete revolutions without slipping? Give an exact answer.
- **4.13:** A tangent to a radius-8 circle is drawn from a point 17 units from the centre. Find the tangent length.
- **4.14:** A closed cylinder has radius 3 cm and height 4 cm. Find its total surface area.

### E. Transfer and review

- **4.15:** An inscribed angle is \(37^\circ\). Find the central angle standing on the same intercepted arc.
- **4.16:** One angle of a cyclic quadrilateral is \(104^\circ\). Find its opposite.
- **4.17:** A right cone has radius 3 cm and height 4 cm. Find slant height and curved surface area.
- **4.18:** Find a sphere's volume for radius 3 cm.
- **4.19:** A sphere's radius triples. State its surface-area and volume factors.

### F. Optional challenge

- **4.20:** A semicircular region has radius \(r>0\). Find its area and full boundary length, explaining why half the circumference is not the full perimeter.



---

# 5. Right-Triangle Trigonometry

**Starting point:** Similarity, Pythagoras, ratios, and equation rearrangement.

**Destination:** Choose sine, cosine, or tangent from a labelled triangle, calculate missing lengths and acute angles, and interpret practical angle models.

## Readiness check

- **5.R1:** Find a right triangle's hypotenuse for legs 3 and 4.
- **5.R2:** Solve \(x/10=0.6\).
- **5.R3:** Convert \(3/5\) to a decimal.

A scientific calculator is useful. All angles in this chapter are in **degrees**.

## 5.1 Similarity makes ratios depend on the angle

Two right triangles sharing the same acute angle have the same three angles, so they are similar. Corresponding side ratios are equal regardless of size.

Relative to a chosen acute angle \(\theta\):

- The **hypotenuse** is opposite the right angle.
- The **opposite** leg is across from \(\theta\).
- The **adjacent** leg touches \(\theta\) but is not the hypotenuse.

Changing the chosen acute angle swaps opposite and adjacent, but does not change the hypotenuse.

:::figure trig-sides
For angle θ at A, BC is opposite, AB is adjacent, and AC is the hypotenuse. These labels depend on the reference angle.
:::

Define:

\[
\sin\theta=\frac{\text{opposite}}{\text{hypotenuse}},\quad
\cos\theta=\frac{\text{adjacent}}{\text{hypotenuse}},\quad
\tan\theta=\frac{\text{opposite}}{\text{adjacent}}.
\]

The memory aid SOH–CAH–TOA records these ratios. It is useful only after the triangle and reference angle are labelled.

For acute angles, all three ratios are positive. Sine and cosine are less than 1 because each leg is shorter than the hypotenuse; tangent can exceed 1.

## 5.2 Choose the ratio from the known and wanted sides

### Worked example: opposite side from a hypotenuse

A right triangle has hypotenuse 10 cm and acute angle \(30^\circ\). Find the opposite side \(h\):

\[
\sin30^\circ=\frac h{10},\qquad h=10\sin30^\circ=5\text{ cm}.
\]

### Worked example: hypotenuse from an adjacent side

An adjacent leg is 8 cm and the angle is \(40^\circ\). If the hypotenuse is \(c\):

\[
\cos40^\circ=\frac8c,\qquad c=\frac8{\cos40^\circ}\approx10.4\text{ cm}.
\]

Multiplying 8 by cosine would give a shorter number, incompatible with a hypotenuse.

### Guided practice

- **5.G1:** A right triangle has an angle of \(35^\circ\) and adjacent leg 12 cm. Find its opposite leg to one decimal place.

## 5.3 Inverse trigonometric functions find angles

If opposite and adjacent legs are 3 and 4, then \(\tan\theta=3/4\). To recover the angle:

\[
\theta=\tan^{-1}(3/4)\approx36.9^\circ.
\]

Here \(\tan^{-1}\), also written \(\arctan\), means the inverse angle-finding function. It does **not** mean \(1/\tan\).

Similarly, \(\sin^{-1}\) and \(\cos^{-1}\) recover angles from suitable ratios. In this chapter the right-triangle condition selects an acute angle, so the positive side ratios identify it uniquely.

Later circular trigonometry permits many angles with the same sine. A calculator's inverse value then needs interpretation.

### Worked example: angle from a hypotenuse ratio

An opposite leg is 7 cm and hypotenuse 10 cm:

\[
\theta=\sin^{-1}(0.7)\approx44.4^\circ.
\]

Check the mode. A calculator in radians reports approximately 0.775 instead, a different angle unit, not a different triangle.

### Guided practice

- **5.G2:** Find the acute angle whose adjacent leg is 5 cm and hypotenuse is 13 cm, to one decimal place.

## 5.4 Exact special angles

An isosceles right triangle with legs 1 has hypotenuse \(\sqrt2\). Its acute angles are \(45^\circ\), giving \(\sin45^\circ=\cos45^\circ=\sqrt2/2\) and \(\tan45^\circ=1\).

Bisect an equilateral triangle of side 2. Each resulting right triangle has hypotenuse 2, short leg 1, and long leg \(\sqrt3\). Its acute angles are \(30^\circ\) and \(60^\circ\).

:::figure special-triangles
The 45–45–90 and 30–60–90 triangles explain exact ratios. The labels are lengths in a common unit.
:::

| Angle | Sine | Cosine | Tangent |
|---|---|---|---|
| \(30^\circ\) | \(1/2\) | \(\sqrt3/2\) | \(1/\sqrt3\) |
| \(45^\circ\) | \(\sqrt2/2\) | \(\sqrt2/2\) | \(1\) |
| \(60^\circ\) | \(\sqrt3/2\) | \(1/2\) | \(\sqrt3\) |

The two acute angles of a right triangle are complementary. Therefore \(\sin\theta=\cos(90^\circ-\theta)\) for acute \(\theta\).

## 5.5 Elevation, depression, and height

An **angle of elevation** is measured upward from the horizontal. An **angle of depression** is measured downward from the horizontal.

### Worked example: measuring a tower

An observer is 20 m horizontally from a vertical tower and looks upward at \(35^\circ\) from eye level. Their eye is 1.6 m above level ground.

The rise above eye level is \(20\tan35^\circ\approx14.0\) m. Total tower height:

\[
H=1.6+20\tan35^\circ\approx15.6\text{ m}.
\]

The eye-height correction is part of the model, not a trigonometric adjustment. Neglecting it answers a different question.

:::figure elevation
The right triangle measures the height above the observer's eye. Add the eye height to obtain the total tower height.
:::

Assume level ground, a vertical tower, and a horizontal measured distance. A sloping ground distance is not automatically the adjacent horizontal leg.

## 5.6 Components and useful checks

A length \(r\) directed at acute angle \(\theta\) above a horizontal line has horizontal component \(r\cos\theta\) and vertical component \(r\sin\theta\).

For \(r=10,\theta=30^\circ\), these are \(5\sqrt3\) and 5. Their squared lengths sum to \(100\), checking the construction by Pythagoras.

Before accepting an answer, ask:

- Is the triangle right-angled?
- Is the reference angle correct?
- Is the hypotenuse longest?
- Are degrees and radians being mixed?
- Does the requested precision apply only at the end?

Non-right triangles need the sine or cosine rule, introduced in Chapter 13 after we extend trig beyond acute angles.

## Chapter summary

Similarity justifies the ratios. Label the reference angle and relevant sides before choosing a function. Inverse trig finds angles; calculator mode and model assumptions remain essential.

## Independent exercises

### A. Fluency

- **5.01:** Give \(\sin30^\circ,\cos60^\circ,\tan45^\circ\) exactly.
- **5.02:** A hypotenuse is 14 cm and the angle is \(30^\circ\). Find the opposite leg.
- **5.03:** An adjacent leg is 9 cm and the angle is \(45^\circ\). Find the opposite leg.
- **5.04:** A hypotenuse is 12 cm and the angle is \(60^\circ\). Find the adjacent leg.
- **5.05:** Find the acute angle with opposite 5 and adjacent 12, to one decimal place.
- **5.06:** Find the acute angle with opposite 8 and hypotenuse 17, to one decimal place.

### B. Understanding

- **5.07:** Why do right triangles with the same acute angle give the same trig ratios?
- **5.08:** Can an acute-angle sine exceed 1? Explain geometrically.
- **5.09:** Explain why \(\sin^{-1}(x)\) is not generally \(1/\sin x\).

### C. Error analysis

- **5.10:** A learner labels the hypotenuse as “adjacent” because it touches the chosen angle. Correct the label rule.
- **5.11:** A learner finds a height with \(20\sin35^\circ\) when 20 m is the horizontal distance. Correct the ratio.

### D. Applications

- **5.12:** A 10 m ladder makes \(60^\circ\) with level ground. Find the vertical height reached exactly.
- **5.13:** From a point 30 m horizontally from a vertical pole, its top has elevation \(25^\circ\). Ignore eye height. Find the pole height to one decimal place.
- **5.14:** A 50 m straight displacement is \(30^\circ\) above horizontal. Find its exact horizontal and vertical components.

### E. Transfer and review

- **5.15:** A right triangle has opposite leg 6 cm and angle \(30^\circ\). Find the hypotenuse.
- **5.16:** A right triangle has adjacent leg 7 cm and angle \(50^\circ\). Find its hypotenuse to one decimal place.
- **5.17:** Show that the exact sine and cosine of \(45^\circ\) have squares summing to 1.
- **5.18:** Find \(\cos30^\circ\) from \(\sin60^\circ\), explaining the angle relationship.
- **5.19:** An observer's eye is 1.5 m high, 10 m horizontally from a tree, with elevation \(45^\circ\). Find total tree height.

### F. Optional challenge

- **5.20:** A right triangle's opposite and adjacent legs relative to \(\theta\) are \(a,b>0\). Use Pythagoras and the ratio definitions to prove \(\sin^2\theta+\cos^2\theta=1\).



---

# 6. Coordinates, Vectors, and Movements

**Starting point:** Signed numbers, Pythagoras, and right-triangle trigonometry.

**Destination:** Calculate distances and midpoints, distinguish positions from displacements, and describe plane transformations precisely.

## Readiness check

- **6.R1:** Calculate \(4-(-3)\).
- **6.R2:** Evaluate \(\sqrt{6^2+8^2}\).
- **6.R3:** Find the mean of 2 and 8.

Review signed arithmetic or Chapter 3 if needed.

## 6.1 Coordinates locate a point

An ordered pair \((x,y)\) records horizontal then vertical coordinates relative to perpendicular axes. The origin is \((0,0)\).

The point \((-3,2)\) is three units left and two up from the origin. Reversing the entries gives \((2,-3)\), a different point.

For physical distances, use compatible length units on both axes. You cannot apply an ordinary distance formula to an axis in kilograms and another in naira.

:::figure coordinate-plane
Coordinates record position relative to the chosen axes. The origin and labelled unit spacing fix the reference.
:::

## 6.2 Distance follows from Pythagoras

For \(A=(x_1,y_1)\) and \(B=(x_2,y_2)\), the horizontal and vertical changes are \(x_2-x_1\) and \(y_2-y_1\). Squaring makes their signs irrelevant to length:

\[
AB=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}.
\]

### Worked example: \(A=(-1,2),\ B=(5,10)\)

Changes are 6 and 8, so \(AB=\sqrt{36+64}=10\).

Subtracting in the opposite order gives \(-6,-8\), whose squares give the same distance. Mixing the coordinate order in only one term is unsafe.

The midpoint averages each coordinate:

\[
M=\left(\frac{x_1+x_2}{2},\frac{y_1+y_2}{2}\right).
\]

For the same points, \(M=(2,6)\).

### Guided practice

- **6.G1:** Find the distance and midpoint between \((-2,1)\) and \((4,9)\).

## 6.3 A vector is a displacement, not a location

The vector from \(A\) to \(B\) is:

\[
\overrightarrow{AB}=(x_2-x_1,\ y_2-y_1).
\]

It describes a movement. The displacement \((3,-2)\) means three units right and two down, wherever you start.

A **position vector** is the displacement from the origin to a point. Its components match that point's coordinates, but position and general displacement remain different ideas.

The magnitude or length of \(\mathbf v=(a,b)\) is:

\[
\lVert\mathbf v\rVert=\sqrt{a^2+b^2}.
\]

The double bars mean vector magnitude, not two extra coordinates. The zero vector has magnitude zero and no defined direction.

:::figure displacement
The same vector (3, −2) can start at different points. Translating an arrow changes its position, not its displacement.
:::

## 6.4 Add movements component by component

Moving by \(\mathbf u=(2,3)\), then \(\mathbf v=(4,-1)\), gives:

\[
\mathbf u+\mathbf v=(6,2).
\]

The **tip-to-tail** picture places the second arrow at the first arrow's endpoint. The sum joins the starting point to the final endpoint.

Scalar multiplication scales every component: \(3(2,-1)=(6,-3)\). A negative scalar reverses direction as well as scaling length.

Subtraction adds the opposite: \(\mathbf u-\mathbf v=\mathbf u+(-\mathbf v)\). Magnitudes do not generally add: the length of a journey and the magnitude of net displacement answer different questions.

### Worked example: a closed route

A route uses vectors \((3,1),(-1,4),(-2,-5)\). Their sum is \((0,0)\), so the route returns to its start. Its total travelled length is not zero.

### Guided practice

- **6.G2:** For \(\mathbf u=(3,-2),\mathbf v=(-1,5)\), find \(\mathbf u+\mathbf v\), \(2\mathbf u\), and \(\mathbf u-\mathbf v\).

## 6.5 Translations, reflections, rotations, and dilations

These coordinate rules apply to the stated reference:

| Transformation | Rule for \((x,y)\) |
|---|---|
| Translation by \((a,b)\) | \((x+a,y+b)\) |
| Reflection in x-axis | \((x,-y)\) |
| Reflection in y-axis | \((-x,y)\) |
| Reflection in line \(y=x\) | \((y,x)\) |
| \(90^\circ\) anticlockwise rotation about origin | \((-y,x)\) |
| \(180^\circ\) rotation about origin | \((-x,-y)\) |
| Dilation about origin, factor \(k>0\) | \((kx,ky)\) |

Translations, reflections, and rotations preserve lengths and angles: they are **isometries**. Dilations preserve angles but scale lengths.

### Worked example: order matters

Translate \((1,2)\) by \((3,0)\), then rotate \(90^\circ\) anticlockwise: \((1,2)\to(4,2)\to(-2,4)\).

Reverse the order: \((1,2)\to(-2,1)\to(1,1)\). Different results show that composition of transformations is not generally commutative.

To rotate around another centre, translate that centre to the origin, rotate, then translate back.

## 6.6 Trig components and direction

For a vector of magnitude \(r>0\) making an acute angle \(\theta\) above the positive x-direction, its components are \(r\cos\theta,r\sin\theta\).

For directions outside that first quadrant, signs must reflect direction. Chapter 12's unit circle will extend the formula to all angles.

In programs, screen coordinates may increase downward rather than upward. A transformation that is anticlockwise in mathematical coordinates can look clockwise on such a screen. Establish the coordinate convention first.

## Chapter summary

Coordinates locate points; vectors describe movement. Distances use Pythagoras, midpoints average coordinates, and vectors add by components. State the centre and direction of a transformation, and do not assume transformations commute.

## Independent exercises

### A. Fluency

- **6.01:** Find the displacement from \((2,3)\) to \((7,-1)\).
- **6.02:** Find the distance between \((0,0)\) and \((5,12)\).
- **6.03:** Find the midpoint of \((-4,6)\) and \((2,-2)\).
- **6.04:** Add vectors \((3,4)\) and \((-5,2)\).
- **6.05:** Find \(3(2,-4)\).
- **6.06:** Reflect \((3,-5)\) in the x-axis.

### B. Understanding

- **6.07:** Explain the difference between a point \((2,3)\) and a displacement \((2,3)\).
- **6.08:** Why can reversing both coordinate differences not change distance?
- **6.09:** Does a closed journey have zero travelled distance? Explain.

### C. Error analysis

- **6.10:** A learner reflects \((2,5)\) in the y-axis and gives \((2,-5)\). Correct the rule.
- **6.11:** A learner says vector magnitude \(\lVert(3,4)\rVert=3+4=7\). Correct it.

### D. Applications

- **6.12:** A robot starts at \((1,2)\), moves by \((4,-3)\), then by \((-2,5)\). Find its final position.
- **6.13:** A map uses metres on both axes. Two points are \((1,1)\) and \((7,9)\). Find straight-line distance.
- **6.14:** A 20 m displacement makes \(60^\circ\) with the positive horizontal direction in the first quadrant. Find exact components.

### E. Transfer and review

- **6.15:** Rotate \((2,3)\) \(90^\circ\) anticlockwise about the origin.
- **6.16:** Dilate \((-2,4)\) about the origin by factor \(3/2\).
- **6.17:** Reflect \((4,-1)\) in \(y=x\).
- **6.18:** Find a vector that completes the closed route \((2,1),(3,-4),\mathbf w\).
- **6.19:** Rotate \((3,2)\) \(180^\circ\) about \((1,1)\).

### F. Optional challenge

- **6.20:** Prove from the distance formula that translation by any fixed vector preserves the distance between two points.



---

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



---

# 8. Functions, Domains, and Inverses

**Starting point:** Substitution, equations, coordinates, and line graphs.

**Destination:** Treat a function as an input-output rule with a domain, distinguish range from codomain, and handle composition and inverses without losing restrictions.

## Readiness check

- **8.R1:** Evaluate \(2x^2-1\) at \(x=-3\).
- **8.R2:** State the excluded input of \(1/(x-4)\).
- **8.R3:** Solve \(y=3x-2\) for \(x\).

Review Volume 2 if needed.

## 8.1 One output for every allowed input

A **function** assigns exactly one output to each input in its **domain**. Different inputs may share an output.

For \(f(x)=x^2\) on the real numbers, both 2 and \(-2\) produce 4. This is still a function: each particular input has only one output.

\(f(3)\) means “the value of function \(f\) at input 3,” not \(f\times3\).

The **codomain** is a specified target set containing the outputs. The **range** is the set of outputs actually attained.

For \(f:\mathbb R\to\mathbb R,\ f(x)=x^2\), the symbol \(\mathbb R\) denotes the real numbers. The domain and codomain are both real numbers, but the range is only \(y\ge0\).

:::figure function-mapping
A function assigns one output to each input. Two inputs may share an output; one input may not have two outputs.
:::

A rule without its domain may hide important distinctions. The same square rule on all real numbers and on nonnegative numbers has different inverse behaviour.

## 8.2 Find the domain before calculating

For real-valued formulas:

- Denominators must be nonzero.
- Square-root arguments must be nonnegative.
- Logarithm arguments must be positive, with a valid log base.
- A physical context may add positive-length or integer-count restrictions.

### Worked example: \(f(x)=\sqrt{x-2}\)

Require \(x-2\ge0\), so the natural real domain is \(x\ge2\). Outputs are nonnegative, and every nonnegative output can occur, so the range is \(y\ge0\).

### Worked example: \(g(x)=1/(x+3)\)

Domain: \(x\ne-3\). The output cannot be zero, because a fraction with numerator 1 cannot equal zero. Every nonzero real output is possible, so the range is \(y\ne0\).

“Natural domain” means all real inputs for which the stated formula is defined. A question can deliberately choose a smaller domain.

### Guided practice

- **8.G1:** Find the natural real domain of \(h(x)=\sqrt{x+1}/(x-2)\). Do not assume its range has the same restriction as its domain.

## 8.3 Graphs and the vertical-line test

The graph of \(f\) contains all points \((x,f(x))\) for allowed inputs.

A vertical line at one x-value must meet a function graph at most once. Two intersections would give two outputs for one input. It may meet zero times when that x-value is outside the domain.

The relation \(x^2+y^2=1\) describes a circle, not a single function \(y=f(x)\): at \(x=0\), both \(y=1\) and \(y=-1\) occur.

The upper semicircle \(y=\sqrt{1-x^2}\), for \(-1\le x\le1\), is a function. Choosing one branch changes the relation being represented.

:::figure vertical-test
A full circle fails the vertical-line test. Its upper semicircle assigns just one y-value to each input in its domain.
:::

## 8.4 Compose functions in the stated order

\[
(f\circ g)(x)=f(g(x))
\]

means apply \(g\) first, then \(f\). The symbol \(\circ\) denotes composition, not multiplication.

### Worked example: \(f(x)=2x+1,\ g(x)=x^2\)

\[
f(g(x))=2x^2+1,\qquad g(f(x))=(2x+1)^2.
\]

These are not generally equal. At \(x=1\), they give 3 and 9.

For composition, an input must be allowed by the inner function, and its intermediate output must be allowed by the outer one.

### Worked example: roots and composition

Let \(f(x)=\sqrt x\), domain \(x\ge0\), and \(g(x)=x-3\), domain all real.

- \(f(g(x))=\sqrt{x-3}\), domain \(x\ge3\).
- \(g(f(x))=\sqrt x-3\), domain \(x\ge0\).

Simplifying the formula does not remove the requirement that every stage exists.

### Guided practice

- **8.G2:** For \(f(x)=3x-2,\ g(x)=x+4\), find both \(f(g(x))\) and \(g(f(x))\).

## 8.5 Inverses undo a one-to-one function

A function is **one-to-one** when different inputs always give different outputs. Then each output in its range identifies a unique original input, allowing an inverse function.

### Worked example: \(f(x)=3x-2\)

Write \(y=3x-2\) and solve for \(x\): \(x=(y+2)/3\). The inverse rule is:

\[
f^{-1}(x)=\frac{x+2}{3}.
\]

The notation means inverse function, not reciprocal. Check:

\[
f^{-1}(f(x))=\frac{3x-2+2}{3}=x.
\]

The inverse has the original range as its domain and the original domain as its range.

For \(f(x)=x^2\) on all real numbers, outputs do not identify a unique input. Restricting to \(x\ge0\) makes the inverse \(f^{-1}(x)=\sqrt x\), with domain \(x\ge0\).

On the original all-real domain, \(\sqrt{x^2}=\lvert x\rvert\), not \(x\). This is exactly why the unrestricted square function cannot be undone by one square-root branch.

Graphically, an inverse swaps coordinates: \((a,b)\) becomes \((b,a)\). The two graphs reflect in the line \(y=x\).

## 8.6 Piecewise rules

A function can use different formulas on different parts of its domain:

\[
f(x)=
\begin{cases}
-x,&x<0,\\
x,&x\ge0.
\end{cases}
\]

This is the absolute-value function. It still assigns one output to every real input. Conditions at the boundaries prevent ambiguity or missing values.

A delivery tariff could charge ₦500 for \(0<m\le1\) kg and ₦800 for \(1<m\le2\) kg. At exactly 1 kg, the first fee applies. At 0 kg, no fee is defined by that particular tariff.

**Programming connection:** A piecewise rule resembles a conditional branch, but the mathematical specification should make clear which inputs are accepted and which single output each receives.

## Chapter summary

A function needs an input rule and domain. Range is what is attained, not automatically the codomain. Compose inside first, preserve intermediate domains, and require one-to-one behaviour before claiming an inverse function.

## Independent exercises

### A. Fluency

- **8.01:** For \(f(x)=3x^2-2\), find \(f(-2)\).
- **8.02:** Find the natural real domain of \(1/(x-5)\).
- **8.03:** Find the natural real domain of \(\sqrt{4-x}\).
- **8.04:** For \(f(x)=2x+3,\ g(x)=x-1\), find \(f(g(x))\).
- **8.05:** Find the inverse of \(f(x)=5x+1\) on all real numbers.
- **8.06:** State the range of \(f(x)=x^2+2\) on all real numbers.

### B. Understanding

- **8.07:** Can two inputs share an output in a function? Can one input have two outputs?
- **8.08:** Distinguish codomain and range for \(f:\mathbb R\to\mathbb R,\ f(x)=x^2\).
- **8.09:** Why does the full circle \(x^2+y^2=4\) fail to define a single y-function of x?

### C. Error analysis

- **8.10:** A learner writes \(f^{-1}(x)=1/f(x)\) for \(f(x)=2x+1\). Correct it.
- **8.11:** A learner says \(\sqrt{x^2}\) undoes squaring for every real \(x\). Give a counterexample and a suitable restriction.

### D. Applications

- **8.12:** A cost function is \(C(n)=300+200n\) for nonnegative integer item counts. Find \(C(4)\) and state the domain.
- **8.13:** A tariff charges ₦400 for \(0<m\le1\) kg and ₦700 for \(1<m\le3\) kg. Find the fees at 1 kg and 1.5 kg.
- **8.14:** A rectangle has fixed perimeter 20 m and width \(x\) m. Write its area as a function of \(x\) and give the nondegenerate physical domain.

### E. Transfer and review

- **8.15:** For \(f(x)=x^2,\ g(x)=x+2\), find both compositions.
- **8.16:** Find the domain of \(\sqrt{x-1}/(x-3)\).
- **8.17:** Find the inverse of \(f(x)=x^2\) when its domain is \(x\le0\).
- **8.18:** Let \(f(x)=1/x\), domain \(x\ne0\). Find \(f(f(x))\) and preserve its domain.
- **8.19:** Evaluate the piecewise absolute-value rule at \(-4,0,3\).

### F. Optional challenge

- **8.20:** On domain \(x\ge2\), \(f(x)=(x-2)^2+1\). Find its range and inverse, including the inverse's domain.



---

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



---

# 10. Polynomial and Rational Graphs

**Starting point:** Factorisation, algebraic fractions, functions, and inequalities.

**Destination:** Sketch from algebraic features, distinguish holes from asymptotes, and solve simple rational inequalities while preserving the original domain.

## Readiness check

- **10.R1:** Factorise \(x^2-1\).
- **10.R2:** State the original exclusion in \((x^2-1)/(x-1)\).
- **10.R3:** Solve \((x-1)(x+2)=0\).

Review Volume 2 or Chapters 8–9 as needed.

## 10.1 Roots, factors, and end behaviour

A polynomial is defined for every real input. In factored form, its zeros are visible.

### Worked example: \(p(x)=x(x+1)(x-2)\)

Zeros are \(-1,0,2\). Its highest-degree term is \(x^3\), so for sufficiently large positive x its value is positive and grows without bound; for sufficiently large negative x it is negative and decreases without bound.

The leading term controls this **end behaviour** because lower powers become relatively less influential as \(\lvert x\rvert\) grows. This observation does not locate every turning point.

For an even-degree polynomial with positive leading coefficient, both ends rise. A negative leading coefficient reverses the signs. For odd degree, the two ends point in opposite directions.

:::figure cubic-graph
The graph of x(x + 1)(x − 2) crosses at −1, 0, and 2. Its positive cubic leading term determines its far-left and far-right behaviour.
:::

## 10.2 Repeated roots change crossing behaviour

Near a root \(r\), write \(p(x)=(x-r)^m q(x)\), where \(q(r)\ne0\). The exponent \(m\) is the root's **multiplicity**.

- Odd \(m\): \((x-r)^m\) changes sign, so the graph crosses the axis.
- Even \(m\): it keeps its sign, so the graph touches and turns back locally.

For \(p(x)=(x-1)^2(x+2)\), the graph touches at 1 and crosses at \(-2\).

Repeated roots do not mean several distinct intercept points. Multiplicity records how often the factor occurs.

A sketch should show roots, y-intercept, sign intervals, and end behaviour. Without further analysis, do not claim that an arbitrary hand-drawn curve gives exact peak locations.

## 10.3 The reciprocal family

The function \(f(x)=1/x\) has domain \(x\ne0\) and range \(y\ne0\).

As x approaches zero from either side, values grow without bound in magnitude; the line \(x=0\) is a **vertical asymptote**. As \(\lvert x\rvert\) becomes large, \(1/x\) approaches zero; \(y=0\) is a **horizontal asymptote**.

An asymptote describes a limiting behaviour, not a rule that a graph is never permitted to cross any asymptote. A horizontal asymptote can be crossed at finite inputs.

### Worked example: \(f(x)=2/(x-3)+1\)

Shift the reciprocal shape right 3 and up 1, with vertical factor 2:

- Domain \(x\ne3\), range \(y\ne1\).
- Vertical asymptote \(x=3\).
- Horizontal asymptote \(y=1\).
- x-intercept from \(2/(x-3)+1=0\): \(x=1\).
- y-intercept \(f(0)=1/3\).

:::figure reciprocal-graph
For y = 2/(x − 3) + 1, the dashed lines x = 3 and y = 1 are asymptotes. Plot the branches separately across the excluded input.
:::

Do not connect plotted points across a vertical asymptote with a straight segment.

## 10.4 A removable hole is different

### Worked example: \(f(x)=(x^2-1)/(x-1)\)

Original domain: \(x\ne1\). Factor and simplify to \(x+1\), retaining the exclusion.

The graph is the line \(y=x+1\) with the point \((1,2)\) removed. Values near x = 1 remain close to 2; they do not become unbounded. This is a **hole**, not a vertical asymptote.

:::figure rational-hole
Cancellation reveals a straight line, but the original expression still excludes x = 1. The open point is (1, 2).
:::

A rational expression can have both holes and asymptotes. Factor first and record original exclusions before deciding which behaviour occurs.

## 10.5 Horizontal asymptotes by dominant terms

For \(f(x)=(2x+1)/(x+3)\), divide numerator and denominator by x for large nonzero x:

\[
f(x)=\frac{2+1/x}{1+3/x}.
\]

As \(1/x\) approaches zero, the ratio approaches 2. Thus \(y=2\) is a horizontal asymptote.

When numerator and denominator have the same degree, the ratio of their leading coefficients gives the horizontal asymptote. When numerator degree is smaller, the horizontal asymptote is zero.

If numerator degree is larger, there need not be a horizontal asymptote; polynomial division can reveal a sloping or curved polynomial asymptote. We do not need a general division algorithm here.

For example, \(f(x)=x+1/x\) approaches the line \(y=x\) in the sense that their difference \(1/x\) approaches zero.

## 10.6 Rational inequalities use signs and exclusions

### Worked example: \(\frac{x-1}{x+2}\ge0\)

Exclude \(-2\). Numerator zero 1 and denominator zero \(-2\) split the number line:

| Interval | Numerator | Denominator | Quotient |
|---|---|---|---|
| \(x<-2\) | − | − | + |
| \(-2<x<1\) | − | + | − |
| \(x>1\) | + | + | + |

Include x = 1 because zero is allowed; never include \(-2\). Solution:

\[
x<-2\quad\text{or}\quad x\ge1.
\]

### Guided practice

- **10.G1:** Solve \((x-3)/(x+1)<0\), retaining the denominator restriction.
- **10.G2:** Simplify \((x^2-4)/(x-2)\) and solve where the original expression is positive.

**Programming connection:** Sampling a graph on a coarse grid can miss a hole or jump across an asymptote. Domain analysis is part of graphing, not an optional check after drawing.

## Chapter summary

Use factors and leading terms to organise sketches. Multiplicity affects axis crossing. Denominator exclusions may produce holes or asymptotes, and rational inequalities need sign analysis rather than unrestricted multiplication by a variable denominator.

## Independent exercises

### A. Fluency

- **10.01:** Find the real zeros of \(x(x-4)(x+2)\).
- **10.02:** State the far-left and far-right behaviour of \(y=-x^4+2x\).
- **10.03:** For \((x-2)^2(x+1)\), state which root is crossed and which is touched.
- **10.04:** Find both asymptotes of \(y=3/(x+2)-4\).
- **10.05:** State the domain and hole of \((x^2-9)/(x-3)\).
- **10.06:** Find the horizontal asymptote of \((5x+1)/(2x-3)\).

### B. Understanding

- **10.07:** Why does a cancelled denominator factor still matter to the graph?
- **10.08:** Is every excluded input a vertical asymptote? Explain.
- **10.09:** Can a graph cross a horizontal asymptote? Explain using \(x/(x^2+1)\).

### C. Error analysis

- **10.10:** A learner graphs \(1/x\) by joining points across zero with a line segment. Explain the error.
- **10.11:** A learner multiplies \((x-2)/(x+1)>0\) by \(x+1\) without cases. Give the correct solution.

### D. Applications

- **10.12:** Average cost per item is \(A(n)=200+6000/n\), for positive integer n. Find \(A(20)\) and explain the long-run level predicted by the model.
- **10.13:** A distance-time model is \(t=120/v\), for speed \(v>0\). Find time at 40 km/h and describe behaviour as positive speed approaches zero.
- **10.14:** A graphing routine receives \((x^2-4)/(x-2)\). Which input must it reject even after simplification?

### E. Transfer and review

- **10.15:** Solve \((x-2)/(x+3)\le0\).
- **10.16:** Find the domain, vertical asymptote, and hole of \((x-1)/[(x-1)(x+2)]\).
- **10.17:** Find the y-intercept of \(x(x-1)(x+3)\).
- **10.18:** State the range of \(y=-2/(x-1)+3\).
- **10.19:** Give a polynomial with roots \(-1\) and 2, where 2 has multiplicity two.

### F. Optional challenge

- **10.20:** Solve \((x^2-1)/(x-1)\ge0\) on its original domain. Explain why one apparently allowed point must be removed.



---

# 11. Exponential and Logarithmic Graphs

**Starting point:** Exponents, logarithms, functions, and graph transformations.

**Destination:** Read domains, ranges, and asymptotes of exponential and logarithmic functions; fit simple models and interpret log-scaled data carefully.

## Readiness check

- **11.R1:** Evaluate \(2^{-2}\).
- **11.R2:** Evaluate \(\log_2 8\).
- **11.R3:** State the real domain of \(\log_2(x-3)\).

Review Volume 2's logarithms or Chapter 8 if needed.

## 11.1 The exponential family

For \(b>0,\ b\ne1\), the exponential function is \(f(x)=b^x\).

- Domain: all real x.
- Range: \(y>0\).
- Passes through \((0,1)\).
- Has no x-intercept.
- Horizontal asymptote: \(y=0\).

For \(b>1\), it increases. As x becomes very negative, outputs approach zero from above. For \(0<b<1\), it decreases and approaches zero as x becomes very positive.

:::figure exponential-pair
The functions 2ˣ and (1/2)ˣ both pass through (0, 1). One grows as x increases; the other decays.
:::

Approaching zero is not the same as becoming zero at a finite real input.

### Worked example: \(f(x)=3\cdot2^x\)

The y-intercept is 3. Each unit increase of x multiplies the output by 2. Values at x = 0,1,2 are 3,6,12; the differences are not constant.

Exponential growth is about a constant multiplicative factor, not simply an increasing graph.

## 11.2 Transform and track the range

### Worked example: \(g(x)=2^{x-1}+3\)

Shift right 1 and up 3. The domain remains all real numbers; the range is \(y>3\); the horizontal asymptote is \(y=3\).

At x = 1, \(g(1)=4\). At x = 0, \(g(0)=3.5\).

For \(h(x)=-2^x+3\), reflect in the x-axis then shift up 3. Its range is \(y<3\), and it decreases.

Parentheses matter: \(-2^x\) is the negative of \(2^x\), not a real-valued exponential with base \(-2\) at every real input.

### Guided practice

- **11.G1:** State the domain, range, horizontal asymptote, and y-intercept of \(y=4(1/2)^x-2\).

## 11.3 Logarithms are reflected exponential graphs

For the valid base b, \(y=\log_b x\) is the inverse of \(y=b^x\). Coordinates swap.

- Domain: \(x>0\).
- Range: all real y.
- Passes through \((1,0)\).
- Vertical asymptote: \(x=0\).
- Increases when \(b>1\), decreases when \(0<b<1\).

:::figure exponential-inverse
The graphs of y = 2ˣ and y = log₂x reflect in y = x. Their domains and ranges swap.
:::

For \(y=\log_2(x-3)+1\), domain \(x>3\), range all real, and vertical asymptote \(x=3\). The point \((4,1)\) replaces \((1,0)\).

### Worked example: inverse after a vertical shift

If \(f(x)=2^x+3\), its range is \(y>3\). Solve \(y-3=2^x\):

\[
x=\log_2(y-3).
\]

Thus \(f^{-1}(x)=\log_2(x-3)\), with domain \(x>3\). A shifted exponential's inverse is not obtained by ignoring its shift.

### Guided practice

- **11.G2:** Find the inverse of \(f(x)=3^x-2\), including its domain.

## 11.4 Fit a model from a factor, not a difference

Assume a model \(y=ab^x\), with \(a>0,b>0,b\ne1\).

### Worked example: \(y=3\) at x = 0, and \(y=12\) at x = 2

The first point gives \(a=3\). The second gives \(12=3b^2\), so \(b^2=4\). The positive-base condition selects \(b=2\).

The model is \(y=3\cdot2^x\). It predicts 6 at x = 1.

Two points fit the model's two parameters but do not prove that an actual process is exponential. Check further data and the mechanism.

For equally spaced x-values, a constant ratio of positive y-values supports an unshifted exponential model. A constant difference supports a straight-line model. Neither finite pattern alone proves a universal law.

## 11.5 Solving intersections and thresholds

### Worked example: \(2^x=8\)

This is the intersection of \(y=2^x\) and \(y=8\). Since \(8=2^3\), x = 3.

For \(2^x=10\), logarithms give \(x=\log10/\log2\approx3.322\).

Because \(2^x\) is increasing:

\[
2^x\ge10\quad\text{exactly when}\quad x\ge\frac{\log10}{\log2}.
\]

If x counts complete rounds, the first permitted count is 4.

For a decreasing exponential such as \((1/2)^x\), inequalities reverse when converting to an x-threshold. The monotonic direction plays the role that a sign check played in linear inequalities.

## 11.6 A logarithmic scale is not a linear scale

On a base-10 log-scaled axis, equal physical steps represent multiplication by 10: 1,10,100,1000. Zero and negative values cannot appear on that axis.

If \(y=ab^x>0\), taking common logs gives:

\[
\log y=\log a+x\log b.
\]

The transformed coordinates \((x,\log y)\) lie on a straight line. Its slope is \(\log b\), not b.

:::figure log-scale
Equal spacing on the upper linear axis represents equal additions. Equal spacing on the lower logarithmic axis represents equal multiplying factors.
:::

This can make large ranges readable, but visual steepness must be interpreted using the scale labels. A straight line on a semilog plot need not be a straight-line relationship in the original variables.

## 11.7 Model units and periods

If time t is in years, \(1000(1.05)^t\) models a 5% factor per year. Expressing t in months changes the exponent to \(t/12\), if the same continuous-time interpolation is assumed.

Year-end-only crediting is different: balances are then specified at integer years, and a fractional threshold time may only guide which full year first reaches a target.

This distinction separates a graph's mathematical domain from the observation or payment schedule in the situation.

## Chapter summary

Exponential and logarithmic functions are inverse families with different domains and asymptotes. Track shifts and monotonicity, use ratios for exponential models, and interpret log axes and time periods explicitly.

## Independent exercises

### A. Fluency

- **11.01:** State domain and range of \(y=5\cdot3^x\).
- **11.02:** State the horizontal asymptote and range of \(y=2^x-4\).
- **11.03:** Find the y-intercept of \(y=3(1/2)^x+1\).
- **11.04:** State domain and vertical asymptote of \(y=\log_3(x+2)\).
- **11.05:** Find the inverse of \(f(x)=2^x-5\), with its domain.
- **11.06:** Solve \(3^x=81\).

### B. Understanding

- **11.07:** Why does \(b^x\), for positive b, have no real x-intercept?
- **11.08:** Does a constant increase in output describe exponential growth? Explain.
- **11.09:** Why can zero not be placed on an ordinary real logarithmic axis?

### C. Error analysis

- **11.10:** A learner gives range all real for \(y=2^x+7\). Correct it.
- **11.11:** A learner says \((1/2)^x\ge1/8\) implies \(x\ge3\). Correct the threshold direction.

### D. Applications

- **11.12:** A positive exponential model has \(y=4\) at x = 0 and \(y=36\) at x = 2. Find the model.
- **11.13:** A quantity starts at 500 and decreases by factor 0.8 each round. Write a model and find its value after 3 rounds.
- **11.14:** A quantity doubles each round. At what first whole round is its factor at least 20?

### E. Transfer and review

- **11.15:** Find the x-intercept of \(y=2^x-8\).
- **11.16:** Find the inverse of \(f(x)=5^x+1\), including the domain.
- **11.17:** Solve \(2^x<16\) for real x.
- **11.18:** For \(y=2\cdot10^{3x}\), write \(\log_{10}y\) as a linear expression in x.
- **11.19:** A process has values 2,6,18 at equally spaced inputs 0,1,2. State an exponential model fitting them and one reason this is not proof of future values.

### F. Optional challenge

- **11.20:** Find domain, range, asymptote, and inverse of \(f(x)=2^{x-1}+4\).



---

# 12. The Unit Circle and Trigonometric Graphs

**Starting point:** Right-triangle trig, coordinates, functions, and graph transformations.

**Destination:** Extend sine and cosine to every real angle, use radians, understand periodic graphs, and find all solutions in a stated interval.

## Readiness check

- **12.R1:** Give \(\sin30^\circ\) and \(\cos60^\circ\).
- **12.R2:** State the coordinates after a \(90^\circ\) anticlockwise rotation of \((1,0)\).
- **12.R3:** State the range of \(2x^2+1\) for real x.

Keep track of **degrees versus radians**. Radian formulas below are explicitly identified.

## 12.1 Radians measure arc length relative to radius

An angle of **one radian** subtends an arc equal in length to the circle's radius. For angle \(\theta\) in radians:

\[
s=r\theta.
\]

A full circumference is \(2\pi r\), so a full turn is \(2\pi\) radians. Therefore:

\[
180^\circ=\pi\text{ radians},\qquad
90^\circ=\frac\pi2,\qquad30^\circ=\frac\pi6.
\]

Convert degrees to radians by multiplying by \(\pi/180\), and radians to degrees by \(180/\pi\).

For a sector with \(0\le\theta\le2\pi\) radians:

\[
A=\frac12r^2\theta.
\]

These formulas are not valid with the same numerical \(\theta\) in degrees. For r = 3 and \(\theta=\pi/3\), arc length is \(\pi\) and sector area \(3\pi/2\).

### Guided practice

- **12.G1:** Convert \(150^\circ\) to radians. Find arc length for radius 6 m and that angle.

## 12.2 Define sine and cosine using a rotating radius

On a radius-1 circle centred at the origin, start from \((1,0)\) and rotate anticlockwise by \(\theta\). Define the endpoint:

\[
(\cos\theta,\sin\theta).
\]

Clockwise angles are negative. Extra full turns return to the same endpoint.

:::figure unit-circle
The unit circle defines cosine as horizontal coordinate and sine as vertical coordinate. Signs follow the quadrant.
:::

This agrees with right-triangle definitions in the first quadrant and extends them to all real angles.

| Quadrant | Cosine sign | Sine sign |
|---|---|---|
| I | + | + |
| II | − | + |
| III | − | − |
| IV | + | − |

For example, \(150^\circ\) has reference angle \(30^\circ\) in quadrant II:

\[
\cos150^\circ=-\frac{\sqrt3}{2},\qquad
\sin150^\circ=\frac12.
\]

The angles \(0,\pi/2,\pi,3\pi/2,2\pi\) give endpoints \((1,0),(0,1),(-1,0),(0,-1),(1,0)\).

## 12.3 Identities from the circle

Every endpoint satisfies \(x^2+y^2=1\), so:

\[
\cos^2\theta+\sin^2\theta=1.
\]

Reflection in the x-axis gives \(\cos(-\theta)=\cos\theta\) and \(\sin(-\theta)=-\sin\theta\).

Where \(\cos\theta\ne0\), define:

\[
\tan\theta=\frac{\sin\theta}{\cos\theta}.
\]

Tangent is undefined at \(\theta=\pi/2+k\pi\), for integer k. Zero cosine is a domain exclusion, not a very large finite tangent.

## 12.4 Periodic graphs

A **period** repeats the function: \(f(x+T)=f(x)\). The smallest positive period of sine and cosine is \(2\pi\) radians, or \(360^\circ\). For tangent it is \(\pi\), or \(180^\circ\).

:::figure trig-graphs
Sine and cosine repeat every 2π and remain between −1 and 1. Tangent has separate branches divided by vertical asymptotes.
:::

For \(y=A\sin(B(x-h))+D\), with \(A\ne0,B\ne0\), using radians:

- Amplitude: \(\lvert A\rvert\).
- Period: \(2\pi/\lvert B\rvert\).
- Midline: \(y=D\).
- Range: \(D-\lvert A\rvert\le y\le D+\lvert A\rvert\).
- A positive B gives the shift h in the usual phase description.

### Worked example: \(y=2\sin(3x)+1\)

Amplitude 2, period \(2\pi/3\), midline 1, range \(-1\le y\le3\).

Amplitude describes distance from the midline, not distance from zero. A negative A reflects the graph but does not give a negative amplitude.

## 12.5 Solve on the required interval

### Worked example: \(\sin x=1/2,\ 0\le x<2\pi\)

The unit circle has vertical coordinate \(1/2\) in quadrants I and II. Thus:

\[
x=\frac\pi6\quad\text{or}\quad x=\frac{5\pi}6.
\]

Over all real angles, add full turns to each branch: \(x=\pi/6+2k\pi\) or \(5\pi/6+2k\pi\), with integer k.

### Worked example: \(2\cos x=-1,\ 0^\circ\le x<360^\circ\)

Cosine is \(-1/2\) in quadrants II and III. Solutions are \(120^\circ,240^\circ\).

### Guided practice

- **12.G2:** Solve \(\sin x=-\sqrt2/2\) for \(0\le x<2\pi\).

State endpoints carefully. Including both 0 and \(2\pi\) counts two distinct inputs, even though they represent the same circle position.

## 12.6 Principal inverse branches

A periodic function is not one-to-one on its full domain, so inverse functions use restricted branches:

| Inverse | Input domain | Principal output range, radians |
|---|---|---|
| \(\arcsin x\) | \(-1\le x\le1\) | \(-\pi/2\le y\le\pi/2\) |
| \(\arccos x\) | \(-1\le x\le1\) | \(0\le y\le\pi\) |
| \(\arctan x\) | All real | \(-\pi/2<y<\pi/2\) |

\(\arcsin(\sin150^\circ)=30^\circ\), not \(150^\circ\). The calculator returns its principal value, after which the original problem's interval determines other solutions.

## 12.7 Rotation and oscillation

A point on a radius-r circle has position \((r\cos\theta,r\sin\theta)\). Its coordinate graph oscillates even though its speed around the circle may be constant.

A model \(h(t)=5+2\sin(\pi t/6)\), with t in seconds and radian argument, has midline 5, amplitude 2, and period 12 seconds. Values stay between 3 and 7.

This is a model of a repeating quantity, not automatically every oscillating process. Real motion can have changing amplitude or timing.

## Chapter summary

Radians link angles to arc length. The unit circle extends trig to all quadrants and explains signs, identities, and periodicity. Use principal inverses as tools, not as a substitute for finding every allowed angle.

## Independent exercises

### A. Fluency

- **12.01:** Convert \(120^\circ\) to radians.
- **12.02:** Convert \(3\pi/4\) radians to degrees.
- **12.03:** Find exact sine and cosine of \(210^\circ\).
- **12.04:** Find arc length for radius 4 and angle \(\pi/2\) radians.
- **12.05:** State amplitude, period, and range of \(y=3\sin(2x)-1\), in radians.
- **12.06:** Solve \(\cos x=0\) for \(0\le x<2\pi\).

### B. Understanding

- **12.07:** Why does \(s=r\theta\) require a radian angle?
- **12.08:** Why can tangent not be defined at every real angle?
- **12.09:** Why is \(\arcsin(\sin x)=x\) not an all-real identity?

### C. Error analysis

- **12.10:** A learner says the amplitude of \(-4\sin x+2\) is \(-4\). Correct it and give the range.
- **12.11:** A learner gives only \(30^\circ\) for \(\sin x=1/2\) on \(0^\circ\le x<360^\circ\). Complete it.

### D. Applications

- **12.12:** A radius-5 wheel rotates through 2 radians. Find the arc length.
- **12.13:** A point on a radius-10 circle is at angle \(150^\circ\). Find its exact coordinates.
- **12.14:** \(h(t)=8+3\cos(\pi t/4)\). State its range and period, with t in seconds and radian argument.

### E. Transfer and review

- **12.15:** Solve \(\sin x=0\) for \(0\le x\le2\pi\).
- **12.16:** Solve \(\tan x=1\) for \(0\le x<2\pi\).
- **12.17:** Find \(\arccos(-1/2)\) in radians.
- **12.18:** If \(\sin\theta=3/5\) and \(\theta\) is in quadrant II, find cosine and tangent exactly.
- **12.19:** Find a radius-6 sector's area for angle \(\pi/3\) radians.

### F. Optional challenge

- **12.20:** Describe all real angles solving \(\cos x=1\), and explain why the answer is an infinite set although the unit-circle endpoint is a single point.



---

# 13. Non-Right Triangles and Trigonometric Models

**Starting point:** Triangle geometry, Pythagoras, unit-circle trig, and inverse branches.

**Destination:** Select the sine or cosine rule, calculate triangle area, identify the ambiguous SSA case, and relate vectors to angles.

## Readiness check

- **13.R1:** Find the third angle when a triangle has \(40^\circ\) and \(65^\circ\).
- **13.R2:** Give \(\sin120^\circ\) and \(\cos120^\circ\) exactly.
- **13.R3:** Simplify \(\sqrt{49}\).

Use degree mode for approximate triangle angles in this chapter.

## 13.1 Label opposite sides consistently

In triangle \(ABC\), lowercase \(a,b,c\) denote the lengths opposite uppercase angles \(A,B,C\).

Thus sides a and b meet at angle C. Reversing this pairing is a common source of wrong formulas.

:::figure triangle-labels
Each lowercase side is opposite its matching uppercase angle. The included angle between sides a and b is C.
:::

All triangle sides are positive, all interior angles lie strictly between \(0^\circ\) and \(180^\circ\), and their sum is \(180^\circ\).

## 13.2 The cosine rule

\[
c^2=a^2+b^2-2ab\cos C.
\]

This handles two sides with their included angle, or three sides when finding an angle. The other versions follow by relabelling.

To see why, place \(C=(0,0),B=(a,0)\), and \(A=(b\cos C,b\sin C)\). The coordinate distance between A and B gives:

\[
c^2=(b\cos C-a)^2+(b\sin C)^2
=a^2+b^2-2ab\cos C.
\]

The identity \(\sin^2C+\cos^2C=1\) completes the simplification, including obtuse angles with negative cosine.

### Worked example: two sides 5, 7 and included angle \(60^\circ\)

\[
c^2=25+49-70(1/2)=39,\qquad c=\sqrt{39}.
\]

At \(C=90^\circ\), cosine is zero and the rule becomes Pythagoras.

### Worked example: three sides 5, 6, 7

For the angle opposite 7:

\[
\cos C=\frac{5^2+6^2-7^2}{2(5)(6)}=\frac15,
\]

so \(C=\cos^{-1}(1/5)\approx78.5^\circ\).

### Guided practice

- **13.G1:** Two sides are 4 cm and 6 cm with included angle \(120^\circ\). Find the third side exactly.

## 13.3 Area from two sides and the included angle

Using a perpendicular height:

\[
K=\frac12ab\sin C.
\]

For an obtuse included angle, the altitude may fall on an extended side, but the same positive sine gives the area.

### Worked example: sides 8 and 5 with included \(30^\circ\)

\[
K=\frac12(8)(5)(1/2)=10
\]

square units. The included-angle requirement matters just as it does for the cosine rule.

## 13.4 The sine rule

Writing the same area three ways gives:

\[
\frac12bc\sin A=\frac12ac\sin B=\frac12ab\sin C.
\]

Divide by the positive product abc to obtain:

\[
\frac{\sin A}{a}=\frac{\sin B}{b}=\frac{\sin C}{c},
\]

or, since triangle-angle sines are positive:

\[
\frac a{\sin A}=\frac b{\sin B}=\frac c{\sin C}.
\]

Use it when you know a matching side-and-opposite-angle pair.

### Worked example: \(A=30^\circ,\ B=45^\circ,\ a=6\)

\[
b=\frac{6\sin45^\circ}{\sin30^\circ}=6\sqrt2.
\]

The third angle is \(105^\circ\). The complete angle information fixes the triangle's shape; one side fixes its size.

## 13.5 SSA may produce two triangles

### Worked example: \(A=30^\circ,\ a=5,\ b=8\)

The sine rule gives:

\[
\sin B=\frac{8\sin30^\circ}{5}=0.8.
\]

The principal inverse gives \(B_1\approx53.1^\circ\), but the supplementary angle \(B_2\approx126.9^\circ\) has the same sine.

Both fit:

- First triangle: \(C_1\approx96.9^\circ\).
- Second triangle: \(C_2\approx23.1^\circ\).

Both have positive third angles and valid sides. The data do not identify a unique triangle.

:::figure ambiguous-triangles
The same A = 30°, a = 5, b = 8 data permit two placements of the remaining vertex. A calculator's principal inverse finds only one branch.
:::

A systematic check is:

1. Compute the proposed sine value.
2. If it exceeds 1, there is no triangle.
3. Check the principal and supplementary candidates.
4. Keep only angles for which \(A+B<180^\circ\).
5. Avoid counting the same \(90^\circ\) candidate twice.

There may be zero, one, or two triangles. The triangle inequality and original measurements remain useful checks.

### Guided practice

- **13.G2:** For \(A=30^\circ,\ a=5,\ b=8\), list both valid B and C pairs to one decimal place. Use full calculator precision before rounding.

## 13.6 Choose the method from the information

| Given data | Useful approach |
|---|---|
| Two angles and one side | Angle sum, then sine rule |
| Two sides and included angle | Cosine rule; area formula if needed |
| Three sides | Cosine rule for an angle |
| Two sides and a non-included angle | Sine rule with ambiguity checks |

A right triangle allows the simpler right-triangle ratios, but the general rules remain valid.

### Worked example: surveying across an obstacle

Two straight paths from one station are 5 km and 7 km long, with included angle \(120^\circ\). The distance between their endpoints is:

\[
d^2=25+49-70\cos120^\circ=109,\qquad d=\sqrt{109}\text{ km}.
\]

A route's **turn angle** is not always a triangle's interior included angle. Sketch the directions before inserting an angle into a formula.

## 13.7 A vector-angle connection

For vectors \(\mathbf u=(u_1,u_2)\) and \(\mathbf v=(v_1,v_2)\), define their **dot product**:

\[
\mathbf u\cdot\mathbf v=u_1v_1+u_2v_2.
\]

Expanding \(\lVert\mathbf u-\mathbf v\rVert^2\) and comparing with the cosine rule yields, for nonzero vectors:

\[
\cos\theta=\frac{\mathbf u\cdot\mathbf v}
{\lVert\mathbf u\rVert\lVert\mathbf v\rVert},
\]

where \(0\le\theta\le\pi\) is the smaller angle between their directions.

Zero dot product means perpendicularity for **nonzero** vectors. The zero vector has no direction, so it cannot be assigned an angle by this quotient.

## Chapter summary

Match sides with opposite angles. Use cosine for SAS or SSS, sine for an opposite pair, and included-angle sine for area. Check SSA branches and angle sums. The cosine rule also explains vector dot products.

## Independent exercises

### A. Fluency

- **13.01:** Find the third side for sides 3,5 and included angle \(60^\circ\), exactly.
- **13.02:** Find the angle opposite side 5 in a 3–4–5 triangle.
- **13.03:** Find area for sides 6,8 and included \(30^\circ\).
- **13.04:** If \(A=30^\circ,\ B=90^\circ,\ a=4\), find b.
- **13.05:** If \(A=45^\circ,\ B=60^\circ,\ a=6\), find b exactly.
- **13.06:** For \(A=30^\circ,\ a=6,\ b=6\), find every valid B.

### B. Understanding

- **13.07:** Why does the cosine rule reduce to Pythagoras at a right angle?
- **13.08:** Why can inverse sine produce an incomplete triangle answer?
- **13.09:** Why must the angle in \(\frac12ab\sin C\) lie between sides a and b?

### C. Error analysis

- **13.10:** A learner calculates \(c^2=a^2+b^2+2ab\cos C\). Correct the general sign and explain why obtuse cases can still increase the squared length.
- **13.11:** A candidate triangle has \(A=40^\circ,B=140^\circ\). Is it valid?

### D. Applications

- **13.12:** Two paths from a station are 8 km and 11 km with included \(60^\circ\). Find endpoint separation exactly.
- **13.13:** A triangular field has sides 10 m and 12 m with included \(30^\circ\). Find its area.
- **13.14:** Find the smaller angle between vectors \((1,0)\) and \((1,1)\).

### E. Transfer and review

- **13.15:** Find \((2,3)\cdot(4,-1)\).
- **13.16:** Are nonzero vectors \((2,1)\) and \((1,-2)\) perpendicular? Show the test.
- **13.17:** For \(A=30^\circ,\ a=3,\ b=8\), how many triangles exist?
- **13.18:** Find angle C opposite side 7 when the other sides are 3 and 5, to one decimal place.
- **13.19:** If \(A=60^\circ,\ B=60^\circ,\ a=9\), find b and c.

### F. Optional challenge

- **13.20:** For a triangle with fixed positive sides a,b enclosing angle \(0<C<180^\circ\), prove its area is at most \(ab/2\), and identify the equality case.



---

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



---

# Quick Reference

## Language and notation

| Term or symbol | Meaning |
|---|---|
| \(\angle ABC\) | Angle with vertex B |
| \(AB\) | Segment or its length, as context specifies |
| \(\parallel,\ \perp\) | Parallel; perpendicular |
| Congruent | Same shape and size under rigid movement |
| Similar | Same shape, with corresponding lengths in a common ratio |
| Hypotenuse | Side opposite a right triangle's right angle |
| Radius, diameter | Centre-to-circle distance r; full width \(2r\) through the centre |
| Tangent | Line meeting a circle at one point; perpendicular to the radius there |
| Cyclic quadrilateral | Quadrilateral whose vertices lie on one circle |
| Radian | Angle whose subtended arc equals the radius |
| \(\pi\) | Exact circumference-to-diameter ratio, approximately 3.14159 |
| \((x,y)\) | Ordered coordinates or vector components, according to context |
| \(\lVert\mathbf v\rVert\) | Vector magnitude |
| \(\mathbf u\cdot\mathbf v\) | Dot product |
| Gradient | Change in y divided by change in x, when the latter is nonzero |
| Domain | Permitted inputs of a function |
| Codomain | Specified target set containing a function's outputs |
| Range | Outputs actually attained |
| \(f\circ g\) | Composition: apply g, then f |
| \(f^{-1}\) | Inverse function, when defined; not a reciprocal |
| One-to-one | Different inputs always have different outputs |
| Asymptote | Line approached in the stated unbounded or near-input behaviour |
| Hole | Removed finite point in a graph due to an original domain exclusion |
| Multiplicity | Number of copies of a root's factor in a polynomial |
| Period | Input increment repeating a function |
| Amplitude | Distance from the midline to a sinusoid's extreme |
| \(\mathbb R\) | Real numbers |
| \([a,b],\ (a,b)\) | Interval including both endpoints; interval excluding both |
| \([a,b),\ (a,b]\) | Include only the left; include only the right endpoint |

Parentheses also denote ordered pairs; context distinguishes a point from an interval. Variables are real unless restricted. Ordinary shape lengths are positive. No printed diagram should be measured for an exact answer unless the question asks for measurement.

## Angles, triangles, and scale

| Fact | Conditions or reminder |
|---|---|
| Angles around a point sum to \(360^\circ\) | A full turn without overlap |
| Angles on a straight line sum to \(180^\circ\) | Adjacent pair forming a straight angle |
| Vertically opposite angles equal | Two intersecting lines |
| Corresponding / alternate interior angles equal | Parallel lines and a transversal |
| Co-interior angles sum to \(180^\circ\) | Parallel lines and a transversal |
| Triangle angles sum to \(180^\circ\) | Nondegenerate flat-plane triangle |
| Polygon interior sum \((n-2)180^\circ\) | Convex n-sided polygon, \(n\ge3\) |
| Regular polygon exterior angle \(360^\circ/n\) | Same turn at every vertex |
| Length, area, volume factors \(k,k^2,k^3\) | Similar figures or solids; \(k>0\) |
| \(a^2+b^2=c^2\) | Right triangle; c is hypotenuse |

Triangle congruence: SSS, SAS with included angle, ASA/AAS, or RHS. AAA gives similarity, not size. SSA needs ambiguity checks.

## Measurement formulas

| Quantity | Formula |
|---|---|
| Circle circumference and disc area | \(2\pi r,\ \pi r^2\) |
| Arc and sector, degree angle \(\theta\) | \(s=(\theta/360)2\pi r,\ K=(\theta/360)\pi r^2\) |
| Arc and sector, radian angle \(\theta\) | \(s=r\theta,\ K=r^2\theta/2\) |
| Cylinder volume | \(\pi r^2h\) |
| Cylinder curved area | \(2\pi rh\) |
| Closed cylinder total area | \(2\pi rh+2\pi r^2\) |
| Right cone volume | \(\pi r^2h/3\) |
| Right cone curved area | \(\pi rl\), with \(l=\sqrt{r^2+h^2}\) |
| Sphere volume and surface area | \(4\pi r^3/3,\ 4\pi r^2\) |

Ordinary sector formulas use an angle between zero and a full turn; add radial edges for a sector perimeter. Include a cone's base only when required. Length units, square units, and cubic units are not interchangeable.

## Coordinates and lines

| Quantity | Formula or rule |
|---|---|
| Displacement A to B | \((x_2-x_1,y_2-y_1)\) |
| Distance | \(\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\) |
| Midpoint | \(((x_1+x_2)/2,(y_1+y_2)/2)\) |
| Magnitude of \((a,b)\) | \(\sqrt{a^2+b^2}\) |
| Gradient | \((y_2-y_1)/(x_2-x_1)\), \(x_2\ne x_1\) |
| Nonvertical line | \(y=mx+c\) |
| Point-gradient form | \(y-y_1=m(x-x_1)\) |
| Vertical line | \(x=k\), undefined gradient |
| Perpendicular finite gradients | \(m_1m_2=-1\); handle horizontal/vertical separately |
| Dot product in two dimensions | \(u_1v_1+u_2v_2\) |
| Angle between nonzero vectors | \(\cos\theta=(\mathbf u\cdot\mathbf v)/(\lVert\mathbf u\rVert\lVert\mathbf v\rVert)\) |

Use compatible units for Euclidean distance. A zero vector has no direction.

## Functions and transformations

For a point \((u,v)\) on \(y=f(x)\), the graph \(y=af(b(x-h))+k\), with \(a,b\ne0\), has corresponding point:

\[
(h+u/b,\ k+av).
\]

Domain rules: denominator nonzero, real square-root argument nonnegative, log argument positive. A composition must have every intermediate stage defined. An inverse function requires one-to-one behaviour on the chosen domain.

Quadratic \(a(x-h)^2+k\): vertex \((h,k)\); minimum k if \(a>0\), maximum k if \(a<0\). Retain physical domain restrictions.

Reciprocal \(a/(x-h)+k\), \(a\ne0\): domain \(x\ne h\), range \(y\ne k\), vertical asymptote \(x=h\), horizontal asymptote \(y=k\).

Exponential \(b^x\), \(b>0,b\ne1\): domain all real, range positive, horizontal asymptote zero. Logarithm \(\log_bx\): domain positive, range all real, vertical asymptote zero.

## Trigonometry

| Relationship | Conditions or reminder |
|---|---|
| \(\sin\theta=o/c,\ \cos\theta=a/c,\ \tan\theta=o/a\) | Right triangle; c hypotenuse, o opposite, a adjacent to the acute angle |
| \(180^\circ=\pi\) radians | Convert before mixing angle units |
| Unit-circle point | \((\cos\theta,\sin\theta)\) |
| \(\sin^2\theta+\cos^2\theta=1\) | Every real angle |
| \(\tan\theta=\sin\theta/\cos\theta\) | Cosine nonzero |
| Sine/cosine periods | \(2\pi\) radians or \(360^\circ\) |
| Tangent period | \(\pi\) radians or \(180^\circ\) |
| \(A\sin(B(x-h))+D\) | Amplitude \(\lvert A\rvert\), period \(2\pi/\lvert B\rvert\) in radians; \(A,B\ne0\) |
| Sine rule | \(a/\sin A=b/\sin B=c/\sin C\) |
| Cosine rule | \(c^2=a^2+b^2-2ab\cos C\) |
| Triangle area | \(K=ab\sin C/2\), C included between a,b |

For general triangles, lowercase sides are opposite their matching uppercase angles. Check supplementary inverse-sine candidates. For periodic equations, find every solution in the requested interval, not just a principal calculator value.


---

# Worked Solutions


---

## Chapter 1



**1.R1** \(180-67=\boxed{113}\).

**1.R2** \(3x=165\), so \(\boxed{x=55}\).

**1.R3** \(2.5\times100=\boxed{250\text{ cm}}\).

**1.G1** \(85+140+x=360\), giving \(\boxed{x=135}\).

**1.G2** Corresponding angles are equal: \(2x+15=3x-10\), so \(x=25\). Each angle is \(\boxed{65^\circ}\).

**1.01** \(90-38=\boxed{52^\circ}\).

**1.02** \(180-124=\boxed{56^\circ}\).

**1.03** \(360-95-80-110=\boxed{75^\circ}\).

**1.04** Opposite: \(\boxed{47^\circ}\). Adjacent: \(180-47=\boxed{133^\circ}\).

**1.05** \(3x=180\), so the angles are \(\boxed{60^\circ\text{ and }120^\circ}\).

**1.06** Their sum is 180: \(5x+30=180\), so \(x=30\). Angles: \(\boxed{95^\circ\text{ and }85^\circ}\).

**1.07** Vertex **\(Q\)**; the rays run from \(Q\) towards \(P\) and from \(Q\) towards \(R\).

**1.08** Each opposite angle is supplementary to the same adjacent angle. Subtracting that common angle from \(180^\circ\) gives equal results.

**1.09** A sketch is approximate and may not be to scale. Exact equality plus the appropriate corresponding or alternate positions can prove parallelism; apparent equality cannot.

**1.10** All four are equal only if the lines are **perpendicular**, making them \(90^\circ\). At another intersection, \(60^\circ\) and \(120^\circ\) alternate.

**1.11** The parameter is 30, but the angle is \(2(30)+10=\boxed{70^\circ}\).

**1.12** Same-direction turns add: \(90+35=\boxed{125^\circ\text{ clockwise}}\).

**1.13** \(180-64=\boxed{116^\circ}\).

**1.14** \(360-275=\boxed{85^\circ}\).

**1.15** \(4x-5=2x+35\), so \(x=20\). Angle \(=80-5=\boxed{75^\circ}\).

**1.16** \(90^\circ\): **right**; \(135^\circ\): **obtuse**; \(225^\circ\): **reflex**.

**1.17** The lines are **parallel**, by the converse corresponding-angle theorem.

**1.18** Let the smaller be \(x^\circ\). \(x+(x+20)=90\), so the angles are \(\boxed{35^\circ\text{ and }55^\circ}\).

**1.19** **No.** Each exceeds \(90^\circ\), so their sum exceeds \(180^\circ\).

**1.20** Let the adjacent angles be \(a^\circ,b^\circ\), with \(a+b=180\). The angle between their internal bisectors is \(a/2+b/2=90^\circ\). Therefore the bisector lines are perpendicular.


---

## Chapter 2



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


---

## Chapter 3



**3.R1** Divide both terms by 6: \(\boxed{2:3}\).

**3.R2** \(\boxed{13}\).

**3.R3** \(x=5(9/15)=\boxed3\).

**3.G1** Factor \(15/6=5/2\). New side \(8(5/2)=\boxed{20\text{ cm}}\).

**3.G2** \(c=\sqrt{36+64}=\boxed{10\text{ cm}}\), greater than both legs.

**3.01** \(7(3)=\boxed{21\text{ cm}}\).

**3.02** \(10/4=\boxed{5/2}\).

**3.03** \(12(2^2)=\boxed{48\text{ cm}^2}\).

**3.04** \(5(3^3)=\boxed{135\text{ cm}^3}\).

**3.05** \(\sqrt{81+144}=\boxed{15}\) in the same length unit.

**3.06** \(\sqrt{289-64}=\boxed{15}\).

**3.07** The angles fix shape, but every positive enlargement preserves them. Congruence additionally fixes size.

**3.08** Area involves two length dimensions; scaling both contributes \(k\cdot k=k^2\).

**3.09** The theorem's \(c\) is the hypotenuse, opposite the potential right angle. Testing a smaller side as \(c\) misassigns the theorem.

**3.10** Subtract the known leg's square: \(\sqrt{100-36}=\boxed8\).

**3.11** The positive length factor is \(\sqrt{16}=\boxed4\).

**3.12** \(h/12=2/3\), so \(\boxed{h=8\text{ m}}\).

**3.13** Height \(=\sqrt{25-9}=\boxed{4\text{ m}}\).

**3.14** \(8(50)=400\) cm, or \(\boxed{4\text{ m}}\).

**3.15** **Yes:** \(5^2+12^2=25+144=169=13^2\).

**3.16** **No:** \(4^2+5^2=41\ne36=6^2\).

**3.17** \(\sqrt{36+36}=\boxed{6\sqrt2\text{ cm}}\).

**3.18** \(k^2=45/20=9/4\), so \(\boxed{k=3/2}\).

**3.19** \(\sqrt{4+9+36}=\boxed{7\text{ cm}}\).

**3.20** \(k^3=8\), so \(k=2\). Area factor \(\boxed4\); length and face-perimeter factors \(\boxed2\).


---

## Chapter 4



**4.R1** \(360/4=\boxed{90}\).

**4.R2** \(\boxed{49}\).

**4.R3** \(2(100^2)=\boxed{20,000\text{ cm}^2}\).

**4.G1** One quarter of a circle: arc \(\boxed{4\pi\text{ cm}}\), area \(\boxed{16\pi\text{ cm}^2}\).

**4.G2** \(\sqrt{25-9}=\boxed{4\text{ cm}}\).

**4.01** \(\boxed{8\pi\text{ cm}}\) and \(\boxed{16\pi\text{ cm}^2}\).

**4.02** Radius 5: \(\boxed{25\pi\text{ cm}^2}\).

**4.03** \((120/360)(18\pi)=\boxed{6\pi\text{ cm}}\).

**4.04** \((1/3)(81\pi)=\boxed{27\pi\text{ cm}^2}\).

**4.05** \(\pi(2^2)(7)=\boxed{28\pi\text{ cm}^3}\).

**4.06** \(4\pi(3^2)=\boxed{36\pi\text{ cm}^2}\).

**4.07** \(\pi\) is irrational, while \(22/7\) is rational. The fraction is an approximation, not the exact circumference-to-diameter ratio.

**4.08** An ordinary sector also has two straight radial edges. Its perimeter is arc length plus \(2r\).

**4.09** Unrolling the surface makes a rectangle whose width is the circular boundary length and whose height is the cylinder height.

**4.10** Radius \(=5\), so area \(\boxed{25\pi}\) square units, not \(100\pi\).

**4.11** The two circular ends, with combined area \(\boxed{2\pi r^2}\).

**4.12** \(10(2\pi\cdot0.3)=\boxed{6\pi\text{ m}}\).

**4.13** \(\sqrt{17^2-8^2}=\sqrt{225}=\boxed{15}\) units.

**4.14** \(2\pi(3)(4)+2\pi(3^2)=\boxed{42\pi\text{ cm}^2}\).

**4.15** \(2(37)=\boxed{74^\circ}\), using the corresponding central angle.

**4.16** \(180-104=\boxed{76^\circ}\).

**4.17** Slant height \(=\sqrt{9+16}=\boxed{5\text{ cm}}\). Curved area \(=\boxed{15\pi\text{ cm}^2}\).

**4.18** \((4/3)\pi(27)=\boxed{36\pi\text{ cm}^3}\).

**4.19** Surface factor \(\boxed9\); volume factor \(\boxed{27}\).

**4.20** Area \(\boxed{\pi r^2/2}\). Boundary length \(\boxed{\pi r+2r}\): half the circumference plus the diameter.


---

## Chapter 5



**5.R1** \(\sqrt{9+16}=\boxed5\).

**5.R2** Multiply by 10: \(\boxed{x=6}\).

**5.R3** \(\boxed{0.6}\).

**5.G1** \(\tan35^\circ=h/12\), so \(h=12\tan35^\circ\approx\boxed{8.4\text{ cm}}\).

**5.G2** \(\theta=\cos^{-1}(5/13)\approx\boxed{67.4^\circ}\).

**5.01** \(\boxed{1/2,\ 1/2,\ 1}\).

**5.02** \(14\sin30^\circ=\boxed{7\text{ cm}}\).

**5.03** \(9\tan45^\circ=\boxed{9\text{ cm}}\).

**5.04** \(12\cos60^\circ=\boxed{6\text{ cm}}\).

**5.05** \(\tan^{-1}(5/12)\approx\boxed{22.6^\circ}\).

**5.06** \(\sin^{-1}(8/17)\approx\boxed{28.1^\circ}\).

**5.07** AA makes them similar, so corresponding length ratios agree.

**5.08** **No.** The opposite leg is shorter than the hypotenuse, so their positive ratio is less than 1.

**5.09** The inverse function returns an angle from a ratio. The reciprocal returns the reciprocal of a trig value and has a different input-output meaning.

**5.10** The hypotenuse has its own role. “Adjacent” in the ratio means the **non-hypotenuse leg** touching the reference angle.

**5.11** Opposite over adjacent uses tangent: \(\boxed{h=20\tan35^\circ}\), approximately 14.0 m.

**5.12** \(10\sin60^\circ=\boxed{5\sqrt3\text{ m}}\).

**5.13** \(30\tan25^\circ\approx\boxed{14.0\text{ m}}\).

**5.14** Horizontal \(50\cos30^\circ=\boxed{25\sqrt3\text{ m}}\); vertical \(50\sin30^\circ=\boxed{25\text{ m}}\).

**5.15** \(6/c=1/2\), so \(\boxed{c=12\text{ cm}}\).

**5.16** \(c=7/\cos50^\circ\approx\boxed{10.9\text{ cm}}\).

**5.17** \((\sqrt2/2)^2+(\sqrt2/2)^2=1/2+1/2=\boxed1\).

**5.18** The angles are complementary, so \(\boxed{\cos30^\circ=\sin60^\circ=\sqrt3/2}\).

**5.19** Rise above eye level \(=10\tan45^\circ=10\). Total \(\boxed{11.5\text{ m}}\).

**5.20** With hypotenuse \(c=\sqrt{a^2+b^2}\),

\[
\sin^2\theta+\cos^2\theta=\frac{a^2}{c^2}+\frac{b^2}{c^2}
=\frac{a^2+b^2}{c^2}=1.
\]


---

## Chapter 6



**6.R1** \(4+3=\boxed7\).

**6.R2** \(\sqrt{36+64}=\boxed{10}\).

**6.R3** \((2+8)/2=\boxed5\).

**6.G1** Changes 6 and 8 give distance \(\boxed{10}\). Midpoint \(\boxed{(1,5)}\).

**6.G2** Sum \(\boxed{(2,3)}\); \(2\mathbf u=\boxed{(6,-4)}\); difference \(\boxed{(4,-7)}\).

**6.01** \((7-2,-1-3)=\boxed{(5,-4)}\).

**6.02** \(\sqrt{25+144}=\boxed{13}\).

**6.03** \(\boxed{(-1,2)}\), averaging each coordinate.

**6.04** \(\boxed{(-2,6)}\).

**6.05** \(\boxed{(6,-12)}\).

**6.06** \(\boxed{(3,5)}\).

**6.07** The point is one location relative to an origin. The vector describes a movement that can begin at any point.

**6.08** Each difference changes sign, but its square does not. Their squared sum remains the same.

**6.09** **No.** Net displacement is zero, but a nontrivial journey has positive total path length.

**6.10** Reflection in the y-axis changes the horizontal coordinate: \(\boxed{(-2,5)}\).

**6.11** Magnitude \(=\sqrt{3^2+4^2}=\boxed5\).

**6.12** \((1,2)+(4,-3)+(-2,5)=\boxed{(3,4)}\).

**6.13** Changes 6 and 8 give \(\boxed{10\text{ m}}\).

**6.14** \(\boxed{(10,10\sqrt3)\text{ m}}\).

**6.15** \((x,y)\mapsto(-y,x)\), so \(\boxed{(-3,2)}\).

**6.16** \(\boxed{(-3,6)}\).

**6.17** \(\boxed{(-1,4)}\).

**6.18** The first two sum to \((5,-3)\), so \(\boxed{\mathbf w=(-5,3)}\).

**6.19** Relative to centre, the vector is \((2,1)\). Reverse it to \((-2,-1)\) and add centre: \(\boxed{(-1,0)}\).

**6.20** Under translation by \((a,b)\), the x-difference becomes \((x_2+a)-(x_1+a)=x_2-x_1\), and similarly for y. The distance formula is unchanged.


---

## Chapter 7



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


---

## Chapter 8



**8.R1** \(2(9)-1=\boxed{17}\).

**8.R2** \(\boxed{x=4}\).

**8.R3** \(\boxed{x=(y+2)/3}\).

**8.G1** Need \(x\ge-1\) and \(x\ne2\). Both conditions must hold.

**8.G2** \(f(g(x))=3(x+4)-2=\boxed{3x+10}\); \(g(f(x))=3x-2+4=\boxed{3x+2}\).

**8.01** \(3(4)-2=\boxed{10}\).

**8.02** \(\boxed{x\ne5}\).

**8.03** \(4-x\ge0\), so \(\boxed{x\le4}\).

**8.04** \(2(x-1)+3=\boxed{2x+1}\).

**8.05** \(\boxed{f^{-1}(x)=(x-1)/5}\).

**8.06** \(\boxed{y\ge2}\), with minimum 2 at \(x=0\).

**8.07** Different inputs **may** share one output. One input **may not** have two outputs in a function.

**8.08** Codomain: all real numbers. Range: only nonnegative reals, because squares cannot be negative and every nonnegative real is a square.

**8.09** At \(x=0\), both \(y=2\) and \(y=-2\) satisfy it, giving two outputs.

**8.10** Solve \(y=2x+1\) for the original input: \(\boxed{f^{-1}(x)=(x-1)/2}\), not \(1/(2x+1)\).

**8.11** At \(x=-3\), \(\sqrt{x^2}=3\ne-3\). Restrict the original square function to \(\boxed{x\ge0}\) for the nonnegative square root to undo it.

**8.12** \(\boxed{C(4)=\text{₦}1,100}\). Domain \(n=0,1,2,\ldots\).

**8.13** At 1 kg: \(\boxed{\text{₦}400}\). At 1.5 kg: \(\boxed{\text{₦}700}\).

**8.14** Length \(10-x\). Area \(\boxed{A(x)=x(10-x)}\), with \(\boxed{0<x<10}\).

**8.15** \(f(g(x))=\boxed{(x+2)^2}\); \(g(f(x))=\boxed{x^2+2}\).

**8.16** \(\boxed{x\ge1,\ x\ne3}\).

**8.17** The negative branch: \(\boxed{f^{-1}(x)=-\sqrt x}\), domain \(\boxed{x\ge0}\).

**8.18** \(1/(1/x)=\boxed x\), but \(\boxed{x\ne0}\) remains.

**8.19** Outputs \(\boxed{4,0,3}\), respectively.

**8.20** The range is \(\boxed{y\ge1}\). From \(y-1=(x-2)^2\), the domain selects \(x-2\ge0\), so \(\boxed{f^{-1}(x)=2+\sqrt{x-1}}\), domain \(\boxed{x\ge1}\).


---

## Chapter 9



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


---

## Chapter 10



**10.R1** \(\boxed{(x-1)(x+1)}\).

**10.R2** \(\boxed{x=1}\).

**10.R3** \(\boxed{x=1\text{ or }-2}\).

**10.G1** Critical values \(-1,3\). The quotient is negative between them: \(\boxed{-1<x<3}\). Both endpoints are excluded.

**10.G2** Original exclusion \(x=2\); simplified value \(x+2\). Positivity requires \(x>-2\), with \(\boxed{x\ne2}\) retained.

**10.01** \(\boxed{-2,0,4}\).

**10.02** Both ends decrease without bound: the negative even leading term dominates.

**10.03** Crosses at \(\boxed{-1}\), touches at \(\boxed2\).

**10.04** Vertical \(\boxed{x=-2}\); horizontal \(\boxed{y=-4}\).

**10.05** Domain \(\boxed{x\ne3}\); simplified \(x+3\), hole \(\boxed{(3,6)}\).

**10.06** Leading-coefficient ratio: \(\boxed{y=5/2}\).

**10.07** The original expression was undefined there. Simplification preserves values on the original domain, not at an excluded input.

**10.08** **No.** A cancelled factor can produce a finite hole, as in \((x^2-1)/(x-1)\) at 1.

**10.09** **Yes.** The horizontal asymptote is zero, but the graph passes through \((0,0)\). Its values still approach zero as \(\lvert x\rvert\) grows.

**10.10** Zero is excluded and separates two unbounded branches. The connecting segment inserts points not on the function and misrepresents its behaviour.

**10.11** Use signs with critical values \(-1,2\). The solution is \(\boxed{x<-1\text{ or }x>2}\); \(-1\) is undefined and 2 gives zero.

**10.12** \(A(20)=200+300=\boxed{\text{₦}500}\) per item. As n increases, the fixed-cost share decreases towards zero, so average cost approaches **₦200 per item**, from above.

**10.13** \(120/40=\boxed{3\text{ hours}}\). As positive v approaches zero, predicted time increases without bound; v = 0 is not permitted.

**10.14** \(\boxed{x=2}\).

**10.15** The quotient is nonpositive on \(\boxed{-3<x\le2}\). Exclude denominator zero and include numerator zero.

**10.16** Domain excludes \(\boxed{1,-2}\). Simplified \(1/(x+2)\): vertical asymptote \(\boxed{x=-2}\), hole \(\boxed{(1,1/3)}\).

**10.17** At zero, \(\boxed0\).

**10.18** \(\boxed{y\ne3}\).

**10.19** For example, \(\boxed{p(x)=(x+1)(x-2)^2}\).

**10.20** Simplify to \(x+1\) but exclude 1. Thus \(\boxed{x\ge-1,\ x\ne1}\). The missing point is \((1,2)\).


---

## Chapter 11



**11.R1** \(1/4=\boxed{0.25}\).

**11.R2** \(\boxed3\).

**11.R3** Require \(x-3>0\): \(\boxed{x>3}\).

**11.G1** Domain all real; range \(\boxed{y>-2}\); horizontal asymptote \(\boxed{y=-2}\); y-intercept \(\boxed2\).

**11.G2** \(y+2=3^x\), so \(\boxed{f^{-1}(x)=\log_3(x+2)}\), domain \(\boxed{x>-2}\).

**11.01** Domain all real; range \(\boxed{y>0}\).

**11.02** Asymptote \(\boxed{y=-4}\); range \(\boxed{y>-4}\).

**11.03** \(3(1)+1=\boxed4\).

**11.04** Domain \(\boxed{x>-2}\); vertical asymptote \(\boxed{x=-2}\).

**11.05** \(\boxed{f^{-1}(x)=\log_2(x+5)}\), domain \(\boxed{x>-5}\).

**11.06** \(\boxed{x=4}\).

**11.07** A positive base to any real power is positive, so the output never equals zero at a finite input.

**11.08** A constant difference describes an arithmetic or linear pattern. Exponential growth uses a constant multiplicative factor over equal input steps.

**11.09** No real power of a valid positive log base produces zero, so its real logarithm is undefined.

**11.10** Since \(2^x>0\), the range is \(\boxed{y>7}\), not all real numbers.

**11.11** The function decreases, so \(\boxed{x\le3}\). At x = 4 its value is \(1/16<1/8\).

**11.12** \(a=4\), \(b^2=36/4=9\), positive \(b=3\). Model \(\boxed{y=4\cdot3^x}\).

**11.13** \(\boxed{Q(n)=500(0.8)^n}\), nonnegative integer n; \(Q(3)=\boxed{256}\).

**11.14** \(2^4=16<20\), \(2^5=32\ge20\). First round \(\boxed5\).

**11.15** \(2^x=8\), so \(\boxed{x=3}\).

**11.16** \(\boxed{f^{-1}(x)=\log_5(x-1)}\), domain \(\boxed{x>1}\).

**11.17** Increasing base 2 gives \(\boxed{x<4}\).

**11.18** \(\boxed{\log_{10}y=\log_{10}2+3x}\).

**11.19** \(\boxed{y=2\cdot3^x}\). Other rules can match a finite data set, and the actual process may change.

**11.20** Domain all real; range \(y>4\); horizontal asymptote \(y=4\). From \(y-4=2^{x-1}\), inverse \(\boxed{f^{-1}(x)=1+\log_2(x-4)}\), domain \(\boxed{x>4}\).


---

## Chapter 12



**12.R1** Both are \(\boxed{1/2}\).

**12.R2** \(\boxed{(0,1)}\).

**12.R3** \(\boxed{y\ge1}\).

**12.G1** \(150\pi/180=\boxed{5\pi/6}\). Arc \(6(5\pi/6)=\boxed{5\pi\text{ m}}\).

**12.G2** Negative sine in quadrants III and IV: \(\boxed{5\pi/4,\ 7\pi/4}\).

**12.01** \(\boxed{2\pi/3}\).

**12.02** \(\boxed{135^\circ}\).

**12.03** Quadrant III, reference \(30^\circ\): \(\boxed{\sin=-1/2,\ \cos=-\sqrt3/2}\).

**12.04** \(4(\pi/2)=\boxed{2\pi}\) length units.

**12.05** Amplitude \(\boxed3\), period \(\boxed\pi\), range \(\boxed{-4\le y\le2}\).

**12.06** \(\boxed{\pi/2,\ 3\pi/2}\).

**12.07** Radians are defined by \(\theta=s/r\). Degree values require conversion by \(\pi/180\) before that formula applies.

**12.08** Tangent divides sine by cosine, which is zero at \(\pi/2+k\pi\).

**12.09** Sine repeats and is not one-to-one on all reals. The inverse returns only its principal branch; \(150^\circ\) returns \(30^\circ\).

**12.10** Amplitude \(\boxed4\), range \(\boxed{-2\le y\le6}\).

**12.11** Both \(\boxed{30^\circ,150^\circ}\) give the required sine.

**12.12** \(5(2)=\boxed{10}\) length units.

**12.13** \(\boxed{(-5\sqrt3,5)}\).

**12.14** Range \(\boxed{5\le h\le11}\), period \(2\pi/(\pi/4)=\boxed{8\text{ s}}\).

**12.15** \(\boxed{0,\pi,2\pi}\); both endpoints are included in this question.

**12.16** \(\boxed{\pi/4,5\pi/4}\).

**12.17** Principal arccos range is \([0,\pi]\): \(\boxed{2\pi/3}\).

**12.18** Cosine is negative: \(\boxed{-4/5}\); tangent \(\boxed{-3/4}\).

**12.19** \((1/2)(36)(\pi/3)=\boxed{6\pi}\) square units.

**12.20** \(\boxed{x=2k\pi,\ k\text{ any integer}}\). Every full positive or negative turn reaches the same endpoint, but the real input angles differ.


---

## Chapter 13



**13.R1** \(180-40-65=\boxed{75^\circ}\).

**13.R2** \(\boxed{\sqrt3/2,\ -1/2}\).

**13.R3** \(\boxed7\).

**13.G1** \(c^2=16+36-48(-1/2)=76\), so \(\boxed{2\sqrt{19}\text{ cm}}\).

**13.G2** \(\boxed{(B,C)\approx(53.1^\circ,96.9^\circ)}\) or \(\boxed{(126.9^\circ,23.1^\circ)}\).

**13.01** \(c^2=9+25-30(1/2)=19\), so \(\boxed{\sqrt{19}}\).

**13.02** Cosine \(=(9+16-25)/(24)=0\), so \(\boxed{90^\circ}\).

**13.03** \((1/2)(6)(8)(1/2)=\boxed{12}\) square units.

**13.04** \(b=4\sin90^\circ/\sin30^\circ=\boxed8\).

**13.05** \(b=6(\sqrt3/2)/(\sqrt2/2)=\boxed{3\sqrt6}\).

**13.06** \(\sin B=1/2\), candidates \(30^\circ,150^\circ\). The latter gives zero third angle. Only \(\boxed{B=30^\circ}\) is valid.

**13.07** \(\cos90^\circ=0\), so the correction term vanishes.

**13.08** Supplementary angles have equal sine. Both must be tested against the triangle's strict angle-sum conditions.

**13.09** The altitude is obtained by projecting one of those two sides using their included angle. An unrelated angle does not give that height.

**13.10** Correct term: \(\boxed{-2ab\cos C}\). For obtuse C, cosine is negative, so subtracting it adds a positive amount.

**13.11** **No.** Their sum is already \(180^\circ\), leaving a zero third angle.

**13.12** \(d^2=64+121-176(1/2)=97\), so \(\boxed{\sqrt{97}\text{ km}}\).

**13.13** \((1/2)(10)(12)(1/2)=\boxed{30\text{ m}^2}\).

**13.14** Cosine \(=1/\sqrt2\), so \(\boxed{45^\circ}\).

**13.15** \(2(4)+3(-1)=\boxed5\).

**13.16** **Yes:** \(2(1)+1(-2)=0\), and both are nonzero.

**13.17** The proposed \(\sin B=8(1/2)/3=4/3>1\). \(\boxed0\) triangles.

**13.18** \(\cos C=(9+25-49)/(30)=-1/2\), so \(\boxed{120.0^\circ}\).

**13.19** Third angle \(60^\circ\), so it is equilateral: \(\boxed{b=c=9}\).

**13.20** \(0<\sin C\le1\), so \(K=(ab/2)\sin C\le ab/2\). Equality requires \(\boxed{C=90^\circ}\).


---

## Chapter 14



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
