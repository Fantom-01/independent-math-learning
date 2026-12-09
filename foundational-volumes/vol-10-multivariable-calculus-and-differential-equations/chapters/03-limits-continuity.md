# 3. Limits and Continuity in Several Variables

**Starting point:** Limits and continuity in one variable from Volume 7 Chapter 2; geometry of \(\mathbb{R}^n\) from Chapter 1.

**Destination:** Decide when \(\lim_{(x,y)\to(a,b)}f(x,y)\) exists, prove it with the \(\varepsilon\)-\(\delta\) definition or refute it by two paths, and use continuity under the standard operations.

## Readiness check

- **3.R1:** Find the distance from \((0,0)\) to \((3,4)\).
- **3.R2:** Recall \(\lim_{x\to0}\sin x/x\) (Volume 7) and state what continuity of \(\sin\) at \(0\) means.
- **3.R3:** Evaluate \(\lim_{(x,y)\to(1,2)}(x+y)\) informally by substitution, and say which one-variable limit idea you used.

## 3.1 The definition, with distance doing the work

For \(f\) defined near \((a,b)\) (in a punctured neighbourhood), \(L\) is the limit if for every \(\varepsilon>0\) there is \(\delta>0\) such that

\[
0<\sqrt{(x-a)^2+(y-b)^2}<\delta\ \Longrightarrow\ |f(x,y)-L|<\varepsilon.
\]

Everything is the one-variable story with Euclidean distance replacing absolute value (*definition, no proof needed*). The punctured condition \(0<\text{distance}\) means the value at the point itself is irrelevant to the limit. Two immediate consequences transfer verbatim from Volume 7: sums, products, and quotients (denominator limit nonzero) of limits are limits; and squeezing works. What does *not* transfer is the path test as a sufficient condition: approaching along every straight line, or even along every parabola, does not prove a limit exists. Paths can only *disprove* (two paths, two candidate values) — a one-way tool whose misuse is the classic trap of this chapter.

### Worked example: a limit proved by bounding

Show \(\lim_{(x,y)\to(0,0)}(x^2+y^2)\sin(1/(x^2+y^2))=0\). Since \(|\sin(\cdot)|\le1\), \(|f|\le x^2+y^2=r^2\). Given \(\varepsilon>0\), take \(\delta=\min(1,\sqrt\varepsilon)\): then \(r<\delta\) gives \(r^2<\varepsilon\) (if \(\varepsilon\ge1\), \(\delta=1\) already gives \(r^2<1\le\varepsilon\)). The squeeze, not the path, proves it. Note \(f\) needs any value at \((0,0)\); continuity there then forces the value \(0\).

:::figure paths-disagree
The function \(f(x,y)=xy/(x^2+y^2)\) has no limit at the origin: along \(y=0\) it is \(0\), along \(y=x\) (for \(x\ne0\)) it is \(x^2/(2x^2)=1/2\). The disk in the diagram is the \(\delta\)-neighbourhood; two paths inside every such disk already disagree, so no single \(L\) works for all points in the disk.
:::

:::figure squeeze-disk
The \(\varepsilon\)-\(\delta\) disk for §3.1's worked example: on the disk \(r<1/10\) we have \(x^2+y^2<0.01=\varepsilon\), and \(|f|\le x^2+y^2\) squeezes \(f\) to \(0\) — the \(\delta=0.1\) of exercise 3.19, drawn to scale. Every point of the disk counts, not only points on drawn paths.
:::

## 3.2 Path tests: powerful for refutation, useless for proof

If \(\lim_{(x,y)\to(a,b)}f\) exists, its value along every path is that value. Contrapositive: two paths with different limits kill the limit. The standard paths are lines \(y=mx\), the axes, and — when every line agrees — curves designed to expose the denominator, such as \(y=x^2\).

### Worked example: every line agrees, the limit still fails

Let \(f(x,y)=x^2y/(x^4+y^2)\) for \((x,y)\ne(0,0)\). Along \(y=mx\): \(f=mx^3/(x^4+m^2x^2)=mx/(x^2+m^2)\to0\) for each fixed \(m\) (including the axes). So every straight line suggests limit \(0\). Along the parabola \(y=x^2\): \(f=x^4/(x^4+x^4)=1/2\) for \(x\ne0\). Hence the two-variable limit does **not** exist. Moral, stated once and used throughout: line tests are a filter, never a proof.

Boundary case: restrict the domain. If the domain omits a path, that path says nothing (it is not part of the approach). Always check chosen paths lie in the domain.

## 3.3 Continuity

\(f\) is **continuous at** \((a,b)\) if it is defined there, the limit exists, and they agree: \(f(x,y)\to f(a,b)\). Polynomials and rational functions are continuous wherever defined (denominators nonzero); \(\exp,\sin,\cos,\log\) of continuous arguments follow by composition (*stated without proof; each follows from the one-variable continuity theorems of Volume 7 Chapter 3 and the limit laws — proof status: sketched by reduction to one variable*). A function is continuous on a set if continuous at every point of it (relative to the set).

### Worked example: a removable-looking hole that is essential

\(f(x,y)=(x^2-y^2)/(x^2+y^2)\) is continuous at every \((x,y)\ne(0,0)\) (rational, denominator nonzero). Assigning any value at \((0,0)\) cannot make it continuous there: the paths of §3.1 generalised (\(y=mx\) gives \((1-m^2)/(1+m^2)\), varying with \(m\)) show the limit does not exist. This is an *essential* discontinuity in two variables — no filled value repairs it. Contrast §3.1's example, where filling \(f(0,0)=0\) gives continuity: the difference is existence of the limit, not the size of the hole.

Common mistakes: (i) testing only the two axes; (ii) concluding continuity from "the formula is nice" at a point where the denominator vanishes; (iii) using sequential characterisation (paths \(t\mapsto(x(t),y(t))\) arbitrary) as if it were only straight lines — sequences allow curved approaches, which is exactly why the \(y=x^2\) example matters.

### Guided practice

- **3.G1:** Show \(\lim_{(x,y)\to(2,1)}(x^2y+3)\) by the limit laws, stating continuity used.
- **3.G2:** Find two paths showing \(g(x,y)=(x^2-y)/(xy)\) has no limit at \((0,0)\) (mind domains: pick paths where \(g\) is defined).

## Chapter summary

In several variables the limit is a statement about a full two-dimensional disk: every path, line or curve, must agree. Two disagreeing paths refute a limit; no collection of paths proves one — only \(\varepsilon\)-\(\delta\) bounds or limit laws do. Continuity is limit-equals-value; rational and standard compositions are continuous away from denominator zeros, and some holes are essential because the limit itself fails.

## Independent exercises

### A. Fluency

- **3.01:** Compute \(\lim_{(x,y)\to(0,0)}(x^2+3y^2)\) and justify by limit laws.
- **3.02:** Along which paths does \(h(x,y)=x/y\) (where defined) approach \((0,0)\) with value \(1\)? Give two.
- **3.03:** State the \(\varepsilon\)-\(\delta\) definition of continuity of \(f(x,y)\) at \((a,b)\).
- **3.04:** Give a value at \((0,0)\) making \(k(x,y)=\sin(x^2+y^2)/(x^2+y^2)\) continuous there, with reason.
- **3.05:** Evaluate \(\lim_{(x,y)\to(0,0)}xy\) by squeezing (\(|xy|\le x^2+y^2\)).
- **3.06:** Which is continuous on all of \(\mathbb{R}^2\): \(e^{xy}\), or \(1/(x-y)\)? Why?

### B. Understanding

- **3.07:** Explain why identical limits along all straight lines do not prove a two-variable limit.
- **3.08:** Why is the punctured condition \(0<\text{distance}\) in the definition?
- **3.09:** A student proves a limit by checking the \(x\)-axis, \(y\)-axis, and \(y=x\). List a class of approaches never tested.

### C. Checks and counterexamples

- **3.10:** Claim: "If \(f\) is unbounded near \((0,0)\) then \(\lim f\) cannot be \(0\)." True or false? Exhibit or refute.
- **3.11:** Claim: "Every line through \((0,0)\) gives limit \(0\) for \(x^2y/(x^4+y^2)\), so the limit is \(0\)." The error?

### D. Applications

- **3.12:** Temperature \(T(x,y)=20+x^2-y^2\) (where \(x\) is east, \(y\) north, metres). Is \(T\) continuous at \((0,0)\)? Compute \(T(0,0)\).
- **3.13:** A pressure formula \(p(x,y)=x/(x+y)\) governs a quadrant \(x,y>0\). Discuss \(\lim_{(x,y)\to(0,0)}\) restricted to that quadrant along \(y=x\) and \(y=3x\).
- **3.14:** Resistivity map \(R(x,y)=1/(1+x^2+y^2)\). At which points is it continuous, and what is \(\lim\) at infinity behaviour in words (values approach \(0\) along every ray)?

### E. Transfer and review

- **3.15:** Prove \(\lim_{(x,y)\to(0,0)}(x^2+y^2)^{1/2}\cos(1/(x^2+y^2))=0\) by squeeze.
- **3.16:** Show \(m(x,y)=(x-y)/(x+y)\) (where defined) has no limit at \((0,0)\) using two lines in its domain.
- **3.17:** Let \(f(x,y)=1\) if \(x=y\ne0\), \(0\) otherwise (and \(f(0,0)=0\)). Limits along \(y=x\) and along \(y=0\)? Conclusion?
- **3.18:** Explain why continuity of \(f(x,y)=\ln(x^2+y^2)\) at \((1,0)\) follows, naming the theorems used.
- **3.19:** Give \(\delta\) for \(\varepsilon=0.01\) in the worked example of §3.1.

### F. Optional challenge

- **3.20:** Let \(f(x,y)=x^2y/(x^4+y^2)\) for \((x,y)\ne(0,0)\), \(f(0,0)=0\). Is \(f\) bounded near \((0,0)\)? Use \(x^4+y^2\ge2x^2|y|\) (AM–GM). State whether \(f\) is continuous at \((0,0)\).

<!-- SOLUTIONS -->

**3.R1** \(\sqrt{3^2+4^2}=\boxed{5}\).

**3.R2** \(\lim_{x\to0}\sin x/x=\boxed{1}\); continuity at \(0\) means \(\sin x\to\sin0=0\) as \(x\to0\) (limit equals value), which is used as \(\sin u/u\to1\) for \(u\to0\).

**3.R3** \(\boxed{3}\): the sum limit law — each coordinate tends to its limit, so \(x+y\) tends to \(1+2\). (This pattern becomes the two-variable limit laws in §3.1, valid when proven per-coordinate.)

**3.G1** Polynomial, continuous everywhere; limit \(=\boxed{2^2\cdot1+3=7}\) by limit laws (product, sum rules).

**3.G2** Along \(y=x^2\) (\(x\ne0\)): \(g=(x^2-x^2)/(x\cdot x^2)=0\). Along \(y=2x\) (\(x\ne0\), \(y\ne0\) where needed): \(g=(x^2-2x)/(2x^2)\to\infty\) in magnitude (unbounded as \(x\to0\)). Different behaviour ( \(0\) vs unbounded), so no (finite) limit. (Both paths lie in the domain for small \(x\ne0\).)

**3.01** \(\boxed{0}\) by sum/product limit laws (polynomial).

**3.02** Any path with \(x/y\to1\) while \(x,y\to0\), e.g. \(y=x\) gives \(1\); \(y=x-x^2\) gives \(x/(x-x^2)\to1\).

**3.03** For every \(\varepsilon>0\) there is \(\delta>0\) with \(\sqrt{(x-a)^2+(y-b)^2}<\delta\Rightarrow|f(x,y)-f(a,b)|<\varepsilon\) (with \(f\) defined on that disk, relative to its domain).

**3.04** \(\boxed{k(0,0)=1}\): \(\sin u/u\to1\) as \(u=x^2+y^2\to0\) (Volume 7), composition of continuous maps.

**3.05** \(|xy|\le x^2+y^2\to0\); squeeze gives \(\boxed{0}\).

**3.06** \(e^{xy}\) (composition of continuous). \(1/(x-y)\) fails/undefined on the line \(x=y\); continuous only on its domain \(\{(x,y):x\ne y\}\).

**3.07** Lines are a measure-zero subset of approaches; curved paths (e.g. \(y=x^2\) in §3.2) can carry different values while every straight line agrees.

**3.08** So the limit depends only on nearby values, not the assigned value at the point; continuity then separately imposes equality with that value.

**3.09** Curved approaches such as parabolas \(y=x^2\), cubics, or spiral/variable approaches not equal to any of the three tested lines.

**3.10** True. If \(\lim f=L\) finite, take \(\varepsilon=1\): some punctured \(\delta\)-disk has \(|f-L|<1\), so \(|f|<|L|+1\) there. "Unbounded in every neighbourhood" therefore contradicts any finite limit. (The converse is false: boundedness near a point does not imply a limit exists, e.g. \(\sin(1/(x^2+y^2))\).)

**3.11** The \(\varepsilon\)-\(\delta\) disk contains the parabola \(y=x^2\) where \(f=1/2\); lines agree at \(0\) but the full limit fails (§3.2). Lines are necessary, not sufficient.

**3.12** Polynomial, continuous; \(T(0,0)=\boxed{20}\).

**3.13** Along \(y=x\): \(p=1/2\). Along \(y=3x\): \(p=1/4\). Different limits along paths in the quadrant, so no limit at \((0,0)\) even restricted to \(x,y>0\).

**3.14** Continuous wherever defined, i.e. everywhere \(\mathbb{R}^2\) (denominator \(\ge1\)). As \(\|(x,y)\|\to\infty\), \(R\to0\) along every ray (and in fact uniformly in direction, since it depends only on radius).

**3.15** \(|f|\le\sqrt{x^2+y^2}\to0\); squeeze: \(\boxed{0}\).

**3.16** Along \(y=0\) (\(x\ne0\)): \(m=1\). Along \(x=0\): \(m=-1\). Both in domain, limits differ: no limit.

**3.17** Along \(y=x\): \(1\). Along \(y=0\): \(0\). Hence no limit at \((0,0)\), despite \(f(0,0)=0\).

**3.18** \((x,y)\mapsto x^2+y^2\) is polynomial hence continuous, value \(1\) at \((1,0)\); \(\ln\) is continuous at \(1\) (Volume 7); composition of continuous maps is continuous (limit law for composition, sketched in §3.3).

**3.19** Need \(r^2<0.01\), i.e. \(r<0.1\): \(\boxed{\delta=0.1}\) works.

**3.20** Bounded: if \(x=0\) or \(y=0\) then \(f=0\); otherwise \(|f|=x^2|y|/(x^4+y^2)\le x^2|y|/(2x^2|y|)=1/2\) by AM–GM \(x^4+y^2\ge2x^2|y|\). Along \(y=x^2\), \(f=1/2\) identically (\(x\ne0\)), so values \(1/2\) occur arbitrarily close to \(0\) while \(f(0,0)=0\): not continuous at \(0\) (limit does not exist). Boundedness does not rescue continuity.
