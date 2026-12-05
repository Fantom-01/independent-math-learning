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

<!-- SOLUTIONS -->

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
