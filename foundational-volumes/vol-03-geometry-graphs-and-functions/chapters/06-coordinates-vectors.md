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

<!-- SOLUTIONS -->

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
