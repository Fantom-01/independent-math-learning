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

<!-- SOLUTIONS -->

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
