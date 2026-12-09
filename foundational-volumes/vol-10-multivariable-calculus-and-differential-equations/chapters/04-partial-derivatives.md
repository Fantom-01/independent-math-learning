# 4. Partial Derivatives, Differentiability, and Tangent Planes

**Starting point:** Limits and continuity from Chapter 3; one-variable derivatives from Volume 7.

**Destination:** Compute partial derivatives, distinguish them from differentiability, prove Clairaut's theorem in the smooth case, and write tangent-plane equations.

## Readiness check

- **4.R1:** Find the distance between \((1,2)\) and \((4,6)\).
- **4.R2:** Find the midpoint of \((1,2,0)\) and \((3,0,4)\).
- **4.R3:** Give a direction vector for the line through \((0,1)\) and \((2,5)\).

## 4.1 Partial derivatives

Freeze all but one variable. \(f_x(a,b)=\frac{\partial f}{\partial x}(a,b)\) is the one-variable derivative of \(x\mapsto f(x,b)\) at \(a\); \(f_y\) likewise. Notation: \(f_x,f_y\); second partials \(f_{xx},f_{xy},f_{yx},f_{yy}\), where \(f_{xy}=\partial_y(f_x)\). Existence of both partials at a point does **not** imply continuity there, and continuity does not imply the partials exist — the implications in this subject are delicate, which is why differentiability (§4.3) is the notion that matters.

### Worked example: partials of \(f=x^2y+e^{xy}\)

\(f_x=2xy+ye^{xy}\), \(f_y=x^2+xe^{xy}\). At \((1,2)\): \(f_x=4+2e^2\approx18.78\), \(f_y=1+e^2\approx8.39\). Second partials: \(f_{xx}=2y+y^2e^{xy}\), \(f_{xy}=2x+e^{xy}+xye^{xy}=f_{yx}\). At \((1,2)\): \(f_{xy}=2+e^2+2e^2=2+3e^2\approx24.17\). The equality \(f_{xy}=f_{yx}\) here is not luck — §4.4 explains when it is guaranteed.

## 4.2 The classic counterexample: partials exist, function discontinuous

Define \(f(0,0)=0\) and \(f(x,y)=xy/(x^2+y^2)\) elsewhere. At the origin \(f_x(0,0)=\lim_{h\to0}f(h,0)/h=0\), likewise \(f_y(0,0)=0\); but §3 showed no limit at \((0,0)\) exists (values \(1/2\) along \(y=x\)). So: partials exist \(\not\Rightarrow\) continuous. The partials only interrogate two axes; continuity interrogates the whole disk. This single example refutes the most common false implication in the chapter.

:::figure partials-vs-continuity
For \(f(x,y)=xy/(x^2+y^2)\) the two axis traces are identically \(0\) (open dots at the origin mark the assigned value), while the diagonal trace \(y=x\) is the constant \(1/2\). Partial derivatives at the origin read only the axis traces and report \(0,0\); continuity fails because the diagonal approaches with value \(1/2\ne f(0,0)\).
:::

## 4.3 Differentiability and the tangent plane

\(f\) is **differentiable** at \((a,b)\) if there are numbers \(A,B\) with

\[
f(a+h,b+k)=f(a,b)+Ah+Bk+o\!\left(\sqrt{h^2+k^2}\right)\quad\text{as }(h,k)\to(0,0).
\]

Then \(A=f_x(a,b),B=f_y(a,b)\) (set \(k=0\), resp. \(h=0\)), differentiability implies continuity (*proved*: the error term tends to \(0\)), and the graph has the **tangent plane**

\[
z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b)
\]

touching to first order. The converse needs work: partials existing everywhere nearby **and continuous** at the point imply differentiable (*stated without proof here — proof via the mean value theorem in each variable; see references*). Continuous partials are the working sufficient condition used in every application below; label it every time.

### Worked example: tangent plane to \(z=x^2y\) at \((1,2)\)

\(f=2\); \(f_x=2xy=4\); \(f_y=x^2=1\). Tangent plane: \(z=2+4(x-1)+(y-2)=4x+y-4\). At \((1.1,2)\): plane gives \(4(1.1)+2-4=2.4\); true \(f=1.21\cdot2=2.42\). Error \(0.02\) is second-order in the displacement \(0.1\) (order \(h^2\) along this direction), as differentiability promises. At \((1,2.1)\): plane gives \(2.1\) and \(f(1,2.1)=2.1\) exactly — the function is linear in \(y\), so the plane is exact in that direction.

:::figure tangent-plane
Tangent plane \(z=4x+y-4\) to \(z=x^2y\) at \((1,2,2)\) (the worked example). Along \(y=2\) the surface trace is \(z=2x^2\) (parabola) and the plane trace is the tangent line \(z=4x-2\) at \(x=1\): locally the plane sits above the parabola, with gap \(2(x-1)^2\) — second-order contact made visible.
:::

## 4.4 Equality of mixed partials (Clairaut)

**Theorem (Clairaut).** *If \(f_{xy}\) and \(f_{yx}\) are continuous on an open set, they are equal there.* (*Proof status: stated without proof here; the proof compares two ways of computing a rectangle difference quotient \(\Delta_h\Delta_k f/(hk)\) and passes to limits — the argument assumes continuity of the mixed partials and is standard; see references.*) Without continuity hypotheses mixed partials can differ: the standard counterexample is \(f(x,y)=xy(x^2-y^2)/(x^2+y^2)\) ( \(f(0,0)=0\)), where \(f_{xy}(0,0)=-1\) but \(f_{yx}(0,0)=1\). Smooth (\(C^\infty\) away from the origin, non-smooth at it) functions are safe; the theorem is a licence with hypotheses, not a slogan.

Common mistakes: (i) differentiating \(f_x\) with respect to \(x\) to get \(f_{xy}\) (order matters in notation); (ii) quoting Clairaut where mixed partials are discontinuous; (iii) concluding differentiability from existence of partials alone (§4.2).

### Guided practice

- **4.G1:** For \(f(x,y)=x^3-y^2\), compute all second partials and check Clairaut.
- **4.G2:** Find the tangent plane to \(z=e^{x+y}\) at \((0,0)\).

## Chapter summary

Partials are one-variable derivatives along coordinate directions. They can exist where the function is discontinuous, so differentiability — approximation by a tangent plane with little-\(o\) error — is the real smoothness notion; continuous partials suffice (labelled). Mixed partials commute when continuous (Clairaut, labelled), and can disagree at a nonsmooth point.

## Independent exercises

### A. Fluency

- **4.01:** For \(f=x^2+xy+y^2\), compute \(f_x,f_y\) and their values at \((1,-1)\).
- **4.02:** For \(f=\sin(xy)\), compute \(f_x(1,0)\) and \(f_y(1,0)\).
- **4.03:** Compute \(f_{xx}\) for \(f=e^{x^2y}\) at \((0,1)\).
- **4.04:** Write the tangent plane to \(z=x^2+y^2\) at \((1,1)\).
- **4.05:** Compute \(f_{xy}\) and \(f_{yx}\) for \(f=x^3y^2\) and confirm equality.
- **4.06:** For \(f(x,y)=xy/(x^2+y^2)\), \(f(0,0)=0\), compute \(f_x(0,0)\) from the definition.

### B. Understanding

- **4.07:** Why does differentiability imply continuity, in one sentence?
- **4.08:** Give the precise hypothesis of Clairaut's theorem that the nonsmooth counterexample violates.
- **4.09:** A function has continuous partials on a disk. What may you conclude at each interior point, and what is the proof status?

### C. Checks and counterexamples

- **4.10:** Claim: "If \(f_x,f_y\) exist at \((a,b)\) then \(f\) is continuous at \((a,b)\)." True or false?
- **4.11:** Claim: "If \(f\) is continuous at \((a,b)\) then \(f_x(a,b)\) exists." True or false? Give a one-variable-style reason in two variables, e.g. \(f(x,y)=|x|\).

### D. Applications

- **4.12:** Height \(h(x,y)=10-x^2-2y^2\) metres. Find \(\partial h/\partial x\) at \((1,1)\) in words (rate eastward) and its value.
- **4.13:** Cost \(C(q_1,q_2)=q_1^2+4q_2^2+q_1q_2\). Marginal cost of good 1 at \((q_1,q_2)=(2,1)\): compute \(C_{q_1}\).
- **4.14:** Potential \(V(x,y)=x^2-y^2\) near \((0,0)\). Partial derivatives at \((0,0)\) and tangent plane there.

### E. Transfer and review

- **4.15:** Show \(f(x,y)=x^2y\) is differentiable at \((1,2)\) by exhibiting \(A,B\) and bounding the error \(\bigl|(1+h)^2(2+k)-2-4h-k\bigr|/\sqrt{h^2+k^2}\to0\).
- **4.16:** For \(f=x^2y\), verify directly that \(f(1+h,2)-[2+4h]=2h^2\), and interpret this as \(\tfrac{h^2}{2}f_{xx}(1,2)\), computing \(f_{xx}\).
- **4.17:** For \(f=xy(x^2-y^2)/(x^2+y^2)\) (\(f(0,0)=0\)), state \(f_{xy}(0,0)\) and \(f_{yx}(0,0)\) as given in §4.4 and pinpoint the failed hypothesis.
- **4.18:** Find tangent plane to \(z=\ln(x+y)\) at \((1,1)\) (note \(f_x=f_y=1/2\)).
- **4.19:** If \(f_{xx}=f_{yy}=0\) identically on a disk and \(f_{xy}=2\), what is \(f\) up to linear terms? (Integrate: \(f=2xy+\) linear.)

### F. Optional challenge

- **4.20:** Prove: if \(f\) is differentiable at \((a,b)\) then \(A=f_x(a,b)\) must hold, by setting \(k=0\) in the definition and dividing by \(h\).

<!-- SOLUTIONS -->

**4.R1** Differences \((4-1,6-2)=(3,4)\); distance \(\boxed{5}\).

**4.R2** Midpoint \(((1+3)/2,(2+0)/2,(0+4)/2)=\boxed{(2,1,2)}\).

**4.R3** Direction \((2-0,5-1)=(2,4)\), e.g. \(\boxed{(1,2)}\).

**4.G1** \(f_x=3x^2,\ f_y=-2y\); \(f_{xx}=6x,\ f_{yy}=-2,\ f_{xy}=f_{yx}=0\). Clairaut holds (polynomial).

**4.G2** \(f(0,0)=1,\ f_x=f_y=1\); plane \(\boxed{z=1+x+y}\).

**4.01** \(f_x=2x+y,\ f_y=x+2y\); at \((1,-1)\): \(\boxed{1,-1}\).

**4.02** \(f_x=y\cos(xy)\) so \(f_x(1,0)=\boxed{0}\); \(f_y=x\cos(xy)\), \(f_y(1,0)=\boxed{1}\).

**4.03** \(f_x=2xy\,e^{x^2y}\); \(f_{xx}=(2y+4x^2y^2)e^{x^2y}\); at \((0,1)\): \(\boxed{2}\).

**4.04** \(f=2,\ f_x=f_y=2\); plane \(z=2+2(x-1)+2(y-1)\), i.e. \(\boxed{z=2x+2y-2}\).

**4.05** \(f_x=3x^2y^2,\ f_{xy}=6x^2y\); \(f_y=2x^3y,\ f_{yx}=6x^2y\). Equal.

**4.06** \(f(h,0)=0\), so \(f_x(0,0)=\lim 0/h=\boxed{0}\).

**4.07** \(f(a+h,b+k)-f(a,b)=Ah+Bk+o(\sqrt{h^2+k^2})\to0\) as \((h,k)\to0\).

**4.08** Continuity of both mixed partials on an open set containing the point; at \((0,0)\) the mixed partials of the counterexample are discontinuous (value at \(0\) differs from nearby limits). Also \(f\) must have the mixed partials in a neighbourhood.

**4.09** Differentiable at each point (tangent plane exists); proof status: stated without proof here (sufficient condition via MVT; see references).

**4.10** False: §4.2, \(xy/(x^2+y^2)\) has \(f_x=f_y=0\) at origin but no limit there, hence discontinuous.

**4.11** False: \(f(x,y)=|x|\) is continuous everywhere but \(f_x(0,y)\) does not exist (corner in \(x\) at \(0\) for every \(y\)).

**4.12** \(h_x=-2x\); at \((1,1)\): \(\boxed{-2\ \text{m per m eastward}}\): height falls \(2\) m per metre east there.

**4.13** \(C_{q_1}=2q_1+q_2\); at \((2,1)\): \(\boxed{5}\).

**4.14** \(V_x=2x,\ V_y=-2y\); both \(0\) at origin; tangent plane \(\boxed{z=0}\) (the surface itself is a saddle through it).

**4.15** Expand: \((1+2h+h^2)(2+k)=2+4h+k+2h^2+2hk+h^2k\); error \(=2h^2+2hk+h^2k\). Divide bound: \(|error|\le2h^2+2|h||k|+h^2|k|\le C(h^2+k^2)\) for \((h,k)\) near \((0,0)\) (using \(2|h||k|\le h^2+k^2\)), and \((h^2+k^2)/\sqrt{h^2+k^2}=\sqrt{h^2+k^2}\to0\). So \(A=4,B=1\): differentiable.

**4.16** \(f(1+h,2)=(1+h)^2\cdot2=2+4h+2h^2\); linear part \(2+4h\); remainder \(2h^2=(h^2/2)\cdot4\), and \(f_{xx}=2y\) gives \(f_{xx}(1,2)=4\). Agrees with Taylor in \(x\).

**4.17** \(f_{xy}(0,0)=-1,\ f_{yx}(0,0)=1\) (direct difference-quotient computation, §4.4). Failed hypothesis: continuity of the mixed partials at \((0,0)\) (they are unbounded/discontinuous there), so Clairaut does not apply.

**4.18** \(f=\ln2\); plane \(z=\ln2+\tfrac12(x-1)+\tfrac12(y-1)=\boxed{\ln2+(x+y-2)/2}\).

**4.19** Integrate \(f_{xy}=2\) in \(y\): \(f_x=2y+g(x)\); \(f_{xx}=g'(x)=0\Rightarrow g\) constant \(a\): \(f=2xy+ay+b(y)\); \(f_{yy}=b''(y)=0\Rightarrow b=cy+d\). So \(f=\boxed{2xy+ax+cy+d}\).

**4.20** Set \(k=0\): \(f(a+h,b)-f(a,b)=Ah+o(|h|)\). Divide by \(h\ne0\) and let \(h\to0\): difference quotient \(\to A\). But that limit is \(f_x(a,b)\) by definition. Hence \(A=f_x(a,b)\) (likewise \(B=f_y\)).
