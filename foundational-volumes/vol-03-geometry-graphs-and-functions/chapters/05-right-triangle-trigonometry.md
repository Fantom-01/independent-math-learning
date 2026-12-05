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

<!-- SOLUTIONS -->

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
