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

<!-- SOLUTIONS -->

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
