# 7. Double Integrals: Iterated Integration, Regions, and Volumes

**Starting point:** Definite integrals and areas from Volume 7 Chapter 12; optimisation/bounds from Chapter 6.

**Destination:** Set up and evaluate double integrals over rectangles and general regions by choosing the order of integration, interpret them as volumes and masses, and change the order deliberately.

## Readiness check

- **7.R1:** Evaluate \(\int_0^2 x\,dx\) and \(\int_0^1 3\,dy\).
- **7.R2:** Find the area under \(y=x\) from \(0\) to \(2\) (one-variable integral).
- **7.R3:** Sketch-describe the region \(\{(x,y):0\le x\le1,\ 0\le y\le x\}\): bounds in words.

## 7.1 The double integral over a rectangle

For \(f\) continuous on \(R=[a,b]\times[c,d]\),

\[
\iint_R f\,dA=\int_a^b\!\!\int_c^d f(x,y)\,dy\,dx=\int_c^d\!\!\int_a^b f(x,y)\,dx\,dy
\]

(Fubini's theorem for continuous \(f\) on a rectangle; *proof status: stated without proof here — proof by Riemann sums factoring, or by defining the iterated integral and differentiating; see references*). Geometrically \(\iint_R f\) with \(f\ge0\) is the volume under \(z=f(x,y)\) over \(R\). Units: \(f\)-units times area units.

### Worked example: volume over a rectangle

\(\iint_R (x+2y)\,dA\), \(R=[0,1]\times[0,2]\). Inner in \(y\): \(\int_0^2(x+2y)dy=2x+4\) (at \(y=2\): \(2x+4\); at \(0\): \(0\)). Outer: \(\int_0^1(2x+4)dx=1+4=5\). Volume \(\boxed{5}\). Check by reversing order: \(\int_0^2\!\!\int_0^1(x+2y)dx\,dy=\int_0^2(\tfrac12+2y)dy=1+4=5\). Agreement is Fubini, not luck.

## 7.2 General regions and order choice

A **\(y\)-simple** region: \(a\le x\le b,\ g_1(x)\le y\le g_2(x)\). An **\(x\)-simple** region: \(c\le y\le d,\ h_1(y)\le x\le h_2(y)\). The same region may be simple in one order and not the other; splitting is sometimes unavoidable. Set up the iterated integral by: (1) sketch; (2) decide outer variable; (3) inner limits from the sketch; (4) integrate inner first. For continuous \(f\) the value is order-independent only with correct limits — wrong limits are not a Fubini failure.

:::figure double-integral-region
The triangular region \(0\le x\le1,\ 0\le y\le x\) (italics: \(y\)-simple). As an \(y\)-outer (\(x\)-simple) description it is \(0\le y\le1,\ y\le x\le1\), with the same area \(1/2\) either way: \(\int_0^1x\,dx=1/2\) and \(\int_0^1(1-y)dy=1/2\). A circular sector would force a choice between one order with \(\sqrt{\phantom{x}}\) limits and splitting — see §7.2's warning.
:::

### Worked example: changing the order

Region \(T\): \(0\le x\le1,\ 0\le y\le x\), integrand \(1\) (area). \(y\)-simple order: \(\int_0^1\!\int_0^x1\,dy\,dx=\int_0^1x\,dx=1/2\). Exchanged: \(0\le y\le1,\ y\le x\le1\): \(\int_0^1\!\int_y^1 1\,dx\,dy=\int_0^1(1-y)dy=1/2\). For integrand \(x\): \(\int_0^1\!\int_0^x x\,dy\,dx=\int_0^1x^2dx=1/3\); exchanged: \(\int_0^1\!\int_y^1x\,dx\,dy=\int_0^1\tfrac12(1-y^2)dy=\tfrac12(1-\tfrac13)=1/3\).

:::figure iterated-volume
The volume of §7.1's worked example sliced two ways over \(R=[0,1]\times[0,2]\), \(f=x+2y\), drawn as bar charts of the inner integrals (bar heights proportional to the values shown): vertical slices at fixed \(x\) have inner integral \(2x+4\) (integrating in \(y\) first, bars rising with \(x\)), horizontal strips at fixed \(y\) have inner integral \(\tfrac12+2y\) (integrating in \(x\) first, bars rising with \(y\)). Both iterate to \(5\): Fubini drawn as two slicings of one solid.
:::

## 7.3 Averages, mass, and centroids (formulas)

If \(f\) is density (mass per unit area), mass \(M=\iint_R f\,dA\), centroid \(\bar x=\frac1M\iint_R xf\,dA\), \(\bar y=\frac1M\iint_R yf\,dA\). Average value \(\bar f=\frac1{\text{Area}(R)}\iint_R f\). These are definitions; their computation is iterated integration as above. Boundary warning: centroid formulas need \(M\ne0\); sign-changing \(f\) ("mass") loses the physical reading though the integrals still exist for continuous \(f\).

Common mistakes: (i) inner limits depending on the outer variable in the wrong slot (e.g. \(\int_0^1\!\int_0^2\) constants for a triangle — that integrates over a rectangle); (ii) forgetting that the outer integral's variable appears in inner limits; (iii) volume claims for sign-changing \(f\) (signed volume instead).

### Guided practice

- **7.G1:** Evaluate \(\iint_R xy\,dA\) over \([0,1]\times[0,1]\) either order.
- **7.G2:** Set up (do not evaluate) \(\iint_T x\,dA\) for the triangle \(0\le y\le1,\ 0\le x\le y\) in \(y\)-outer order.

## Chapter summary

Double integrals over rectangles iterate by Fubini (continuous case, labelled); over general regions the sketch decides limits and order. Exchanging order means re-reading the same region with the other variable outer. Volumes, masses, averages, and centroids are the same integral with weights \(1,x,y\).

## Independent exercises

### A. Fluency

- **7.01:** \(\iint_{[0,1]^2}1\,dA\) and its meaning.
- **7.02:** \(\int_0^1\!\!\int_0^2 (2x+y)\,dy\,dx\).
- **7.03:** Area of triangle \(0\le x\le2,\ 0\le y\le x/2\) as iterated integral.
- **7.04:** \(\iint_R 3\,dA\) for \(R=[1,2]\times[0,2]\).
- **7.05:** Average of \(f=x\) over \([0,2]\times[0,1]\).
- **7.06:** Inner integral \(\int_0^x y\,dy\) as a function of \(x\).

### B. Understanding

- **7.07:** Why does region shape, not integrand, dictate whether limits are constants?
- **7.08:** When is splitting a region unavoidable for iterated integration?
- **7.09:** Explain signed volume for \(f\) taking both signs on \(R\).

### C. Checks and counterexamples

- **7.10:** Claim: "\(\iint_R f\,dA\) with constant limits always equals the iterated integral in either order." What is hidden?
- **7.11:** A student integrates \(1\) over a triangle using rectangle limits \(0\le x\le1,\ 0\le y\le1\) and reports area \(1\). Correct (true area?) and diagnose.

### D. Applications

- **7.12:** Volume under \(z=4-x^2\) (independent of \(y\)) over \([0,2]\times[0,3]\): set up and value (factor the \(y\)-integral \(3\)).
- **7.13:** Plate density \(\rho=2\) constant on unit square: mass.
- **7.14:** Centroid \(\bar x\) for density \(1\) on triangle \(0\le y\le x\le1\) (use symmetry/knowledge or compute \(\iint x\) over it: \(\int_0^1\!\int_0^x x\,dy\,dx=1/3\), area \(1/2\)).

### E. Transfer and review

- **7.15:** Exchange order: \(\int_0^1\!\int_{x}^1 f\,dy\,dx\) region description in \(x\)-simple form.
- **7.16:** \(\iint_R e^{x+y}\) over \([0,1]\times[0,1]\) (separable: \((e-1)^2\)).
- **7.17:** Compute \(\iint_T y\,dA\) for the triangle \(T\) of §7.2 (\(0\le x\le1,\ 0\le y\le x\)) in both orders and compare with \(\iint_T x\,dA=1/3\) from §7.2.
- **7.18:** Average of \(f=xy\) over unit square.
- **7.19:** Volume under \(z=x+y\) over triangle \(x\ge0,y\ge0,x+y\le1\) as iterated integral value.

### F. Optional challenge

- **7.20:** Region between \(y=x^2\) and \(y=x\) (\(0\le x\le1\)): compute the area by an iterated integral, and give the exchanged (\(x\)-simple) description, checking limit order.

<!-- SOLUTIONS -->

**7.R1** \(\boxed2\), \(\boxed3\).

**7.R2** \(\int_0^2x\,dx=\boxed2\).

**7.R3** Triangle with vertices \((0,0),(1,0),(1,1)\); below the diagonal \(y=x\) inside the unit square.

**7.G1** \(\int_0^1x\,dx\int_0^1y\,dy=\frac12\cdot\frac12=\boxed{1/4}\).

**7.G2** \(\boxed{\int_0^1\!\!\int_0^y x\,dx\,dy}\) (\(y\)-outer).

**7.01** \(\boxed1\): area of unit square (integrand \(1\) gives area).

**7.02** Inner: \(4x+2\) ( \(y=2\): \(2x+2\); sign: \(\int_0^2(2x+y)dy=4x+2\)). Outer \(\int_0^1(4x+2)dx=2+2=\boxed4\).

**7.03** \(\int_0^2 (x/2)\,dx=\boxed1\).

**7.04** \(3\cdot(\text{area }2)=\boxed6\).

**7.05** \(\iint x =1\cdot2=2\) ( \(\int_0^2x\,dx=2\), \(y\)-length \(1\)); area \(2\); average \(\boxed1\).

**7.06** \(\boxed{x^2/2}\).

**7.07** Limits express the region's boundary: straight sides parallel to axes give constants; slanted/curved boundaries give functions of the outer variable.

**7.08** When no single \(y\)-simple (resp. \(x\)-simple) description with one pair of boundary functions covers the region (e.g. a disk in Cartesian order needs two halves or \(\pm\sqrt{}\) branches; here one order suffices with \(\pm\sqrt{}\) but splitting at the widest point is cleaner).

**7.09** Positive parts add, negative parts subtract; the double integral is net signed volume, not total geometric volume \(\iint|f|\).

**7.10** Hidden: \(f\) continuous (Fubini hypotheses) and region a rectangle; for general regions "either order" needs correct region-dependent limits, not the same constant limits.

**7.11** True area is \(1/2\) (triangle). Error: integrated over the unit square instead of the triangle — limits must encode the region.

**7.12** \(\int_0^3dy\int_0^2(4-x^2)dx=3\bigl[4x-x^3/3\bigr]_0^2=3(8-8/3)=3\cdot16/3=\boxed{16}\).

**7.13** Mass \(=2\cdot1=\boxed2\).

**7.14** \(\bar x=(1/3)/(1/2)=\boxed{2/3}\). (Symmetry \(\bar y\): \(\iint y=\int_0^1\!\int_0^x y\,dy\,dx=\int_0^1x^2/2\,dx=1/6\); \(\bar y=1/3\).)

**7.15** Region \(0\le x\le1,\ x\le y\le1\) equals \(0\le y\le1,\ 0\le x\le y\): \(\boxed{\int_0^1\!\!\int_0^y f\,dx\,dy}\).

**7.16** \(\int_0^1 e^xdx\int_0^1e^ydy=(e-1)^2=\boxed{e^2-2e+1\approx2.952}\).

**7.17** \(y\)-simple: \(\int_0^1\!\int_0^x y\,dy\,dx=\int_0^1 x^2/2\,dx=1/6\). Exchanged (\(0\le y\le1,\ y\le x\le1\)): \(\int_0^1 y(1-y)\,dy=1/2-1/3=1/6\). Consistent: \(\boxed{\iint_T y\,dA=1/6}\). It differs from \(\iint_T x\,dA=1/3\) because \(T\) is not symmetric in \(x\) and \(y\).

**7.18** \(\iint xy=\frac12\cdot\frac12=\boxed{1/4}\); area \(1\), average \(1/4\).

**7.19** \(\int_0^1\!\int_0^{1-x}(x+y)\,dy\,dx=\int_0^1\bigl[x(1-x)+(1-x)^2/2\bigr]dx\). Compute: \(\int_0^1[x-x^2]dx=1/2-1/3=1/6\); \(\frac12\int_0^1(1-x)^2dx=1/6\); total \(\boxed{1/3}\).

**7.20** Area \(=\int_0^1(x-x^2)\,dx=1/2-1/3=\boxed{1/6}\). Exchanged: for \(0\le y\le1\), \(x\) runs between the two curves written as \(x=y\) (from \(y=x\)) and \(x=\sqrt y\) (from \(y=x^2\)). Since \(y\le\sqrt y\) on \([0,1]\), the order is \(\int_0^1\!\int_y^{\sqrt y}dx\,dy=\int_0^1(\sqrt y-y)\,dy=2/3-1/2=1/6\). Limit order matters: \(\sqrt y\) first would give the negative.
