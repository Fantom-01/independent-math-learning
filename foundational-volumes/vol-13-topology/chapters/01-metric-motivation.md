# 1. What Topology Is: Metric Motivation

**Starting point:** Real line, \(\varepsilon\)-\(\delta\) continuity, balls in \(\mathbb{R}^n\) (Volumes 7, 11).

**Destination:** Extract the topological content (open balls, neighbourhoods, convergence) from metric geometry, and see exactly what is lost when distance is forgotten.

## Readiness check

- **1.R1:** Define a metric and an open ball \(B(x,r)\).
- **1.R2:** In \(\mathbb{R}\) with usual metric, what is \(B(2,0.5)\) as an interval?
- **1.R3:** Does \(x_n\to x\) in a metric space mean \(d(x_n,x)\to0\)? (Yes — state quantifiers.)

## 1.1 Metric spaces (recap with purpose)

A **metric space** \((X,d)\) has \(d\) satisfying definiteness, symmetry, triangle inequality. Balls \(B(x,r)=\{y:d(x,y)<r\}\) are the neighbourhoods. \(U\) is **open** (metrics sense) if every \(x\in U\) has \(B(x,r)\subseteq U\) for some \(r>0\). Convergence \(x_n\to x\) is \(d(x_n,x)\to0\); continuity at \(x_0\) is the \(\varepsilon\)-\(\delta\) condition. Everything in Volume 11 is this framework for \(X=\mathbb{R}\).

### Worked example: same topology, different metrics

On \(\mathbb{R}^2\), Euclidean balls are disks; sup-metric balls \(d_\infty((x,y),(a,b))=\max(|x-a|,|y-b|)\) are squares. Each contains a ball of the other type about the same centre (inscribed/circumscribed squares), so they have the **same open sets** — same topology, different geometry. Topology remembers "arbitrarily small neighbourhoods exist", forgets shapes and distances.

:::figure metric-balls-13
Euclidean disk vs sup-metric square ball in \(\mathbb{R}^2\), radius \(1\) shapes drawn to scale. Inclusion of small balls of either type inside the other is the reason the topologies coincide in finite dimensions (**stated** here in general; the inclusion argument for this example is proved in exercises).
:::

## 1.2 What topology keeps and discards

**Kept:** open/closed, continuity, convergence of sequences, connectedness, compactness (Ch. 9: sequential compactness in metric spaces coincides with cover compactness — **stated**). **Discarded:** distance values, angles, straightness, completeness of the metric (completeness is metric, not topological: \(\mathbb{R}\) and \((0,1)\) are homeomorphic, one complete one not under usual metric — example proved by explicit homeomorphism in Ch. 4 exercises using \(\tan\) on \((-\pi/2,\pi/2)\) **stated** properties).

A topology need not come from any metric (Ch. 2–3): cofinite topology on an infinite set is a topology with too few opens to be metrisable, and it is not Hausdorff (Ch. 11). Metric intuition is a guide, not a definition.

:::figure open-disk
Open disk: centre has a whole disk inside the set. Closed disk: boundary points have no neighbourhood inside the set — the picture that motivates "open" before any metric is named.
:::

### Boundary cases and a second worked example

**Second worked example (two metrics, one topology, computed inclusions).** On \(\mathbb{R}\), \(d_1(x,y)=|x-y|\) and \(d_2(x,y)=|x-y|/(1+|x-y|)\). \(B_{d_2}(x,r)\) for \(r<1\) equals \((x-\delta,x+\delta)\) with \(\delta=r/(1-r)\) (solve \(t/(1+t)<r\iff t<r/(1-r)\)): an ordinary interval. Conversely every interval \((x-\delta,x+\delta)\) contains a \(d_2\)-ball (take \(r=\delta/(1+\delta)\)). Hence identical open sets, although \(d_2\) is bounded by \(1\) and \(d_1\) is not: **boundedness of the metric is not topological** (proved here by inclusions).

**Boundary cases.** (i) \(d(x,y)=|x-y|^2\) fails triangle (Ex. 1.09 in Vol. 11 pattern: \(d(0,2)=4\not\le2\)), so "balls are intervals" alone does not make a metric space. (ii) Discrete metric balls \(B(x,1/2)=\{x\}\): every topology question becomes set theory. (iii) Empty ball radius \(r\le0\) is empty by convention (\(d<r\le0\) impossible except... \(d(x,x)=0<r\) fails): \(B(x,0)=\varnothing\), \(B(x,r)\) for \(r>0\) always contains \(x\). (iv) Convergence \(x_n\to x\) in \((0,1)\) can hold in ambient \(\mathbb{R}\) with limit \(0\notin(0,1)\): limit must lie in the space considered (Ex. 1.04).

### Guided practice

- **1.G1:** Show Euclidean and sup-metric balls in \(\mathbb{R}^2\) mutually contain small balls of the other kind (radius comparison: square of "radius" \(r/\sqrt2\) inside disk radius \(r\), disk radius \(r\) inside square radius \(r\)).
- **1.G2:** Give a metric on \(\mathbb{R}\) different from \(|x-y|\) with the same topology (e.g. \(d(x,y)=|x^3-y^3|\) from Vol. 11 Ex. 16.05 — argue balls contain intervals).

## Chapter summary

Topology is neighbourhoods without distances. Metric spaces supply the motivating examples and the \(\varepsilon\)-\(\delta\) language; the general theory replaces balls by axiomatised open sets. Different metrics can give the same topology; some topologies admit no metric at all.

## Independent exercises

### A. Fluency

- **1.01:** Balls in \(\mathbb{R}\): \(B(0,1),B(3,2)\) as intervals.
- **1.02:** Is \((0,1)\cup(1,2)\) open in \(\mathbb{R}\) (metric sense)? Neighbourhood argument.
- **1.03:** \(d(x,y)=|x-y|/(1+|x-y|)\) on \(\mathbb{R}\): metric? Topology same as usual? (Bounded metric, balls are intervals — conclude.)
- **1.04:** Sequence \(x_n=1/n\to0\) in \((0,1]\) with usual metric? Limit in the space?
- **1.05:** Closed ball vs open ball in \(\mathbb{R}^2\): boundary points.
- **1.06:** \(B_{\text{sup}}((0,0),1)\) coordinates description.

### B. Understanding

- **1.07:** Explain "same topology, different metric" with \(\mathbb{R}^2\) example (§1.1).
- **1.08:** Why is completeness not topological? Homeomorphism \(\mathbb{R}\cong(0,1)\) idea (tan formula **stated**).
- **1.09:** What breaks if metric triangle inequality dropped (\((|x-y|^2\) example)?

### C. Error analysis

- **1.10:** Student: "open sets are unions of *Euclidean* balls in any topology." Correct: balls belong to a metric; general topologies axiomatise openness directly.
- **1.11:** Student: "homeomorphic spaces have same diameter." Refute \((0,1)\cong\mathbb{R}\).

### D. Applications

- **1.12:** Show \(d(x,y)=\sqrt{|x-y|}\) on \(\mathbb{R}\) is a metric generating usual topology (\(B(x,r)=(x-r^2,x+r^2)\); triangle via \(\sqrt{a+b}\le\sqrt a+\sqrt b\)).
- **1.13:** Convergence in discrete metric \(d(x,y)=1\) if \(x\ne y\): which sequences converge? (Only eventually constant.)
- **1.14:** \(\mathbb{R}\) with metric \(d(x,y)=|\arctan x-\arctan y|\): bounded, same topology? Balls contain intervals — argue.

### E. Transfer and review

- **1.15:** Prove: \(U\) metric-open iff complement's points... i.e. \(F\) closed (metric) iff it contains its sequential limits. (Sketch via balls/sequences; sequential criterion for \(\mathbb{R}\)-like metric spaces **stated** in general metric setting.)
- **1.16:** Two metrics \(d,d'\) with \(d'\le d\le C d'\) (\(C\) const) give same topology. Prove ball inclusion.
- **1.17:** Discrete topology (every subset open) from discrete metric \(d=1_{x\ne y}\): balls \(B(x,1/2)=\{x\}\).
- **1.18:** Trivial topology \(\{\varnothing,X\}\): no metric on \(|X|>1\) induces it (balls separate points). Argue.

### F. Optional challenge

- **1.19:** Metrisability warning (**stated without proof**): second-countable \(+\) regular \(+\) ... Urysohn metrisable in flavour — the precise Urysohn metrisable theorem is **stated without proof** here; name hypotheses (second countable + Hausdorff + regular) and do not use it as a proved tool.
- **1.20:** Sorgenfrey line preview: topology basis \([x,x+\varepsilon)\) has no metric (**stated**, Fig. in Ch. 16). Why it warns metric intuition: finer than usual, still first-countable... State claim only; proof is beyond scope (flagged).

<!-- SOLUTIONS -->

**1.R1** §1.1 axioms; \(B(x,r)=\{y:d(x,y)<r\}\).

**1.R2** \((1.5,2.5)\).

**1.R3** \(\forall\varepsilon>0\,\exists N\,\forall n\ge N:\ d(x_n,x)<\varepsilon\).

**1.G1** Sup-ball of radius \(r/2\) about \(c\) sits inside the Euclidean disk of radius \(r\) (its corners are at Euclidean distance \(\sqrt2\cdot(r/2)<r\)). Conversely the Euclidean disk of radius \(r\) sits inside the sup-square of radius \(r\) (coordinates differ by \(<r\)). Hence each metric's balls are neighbourhood bases for the other: same topology.

**1.G2** \(d(x,y)=|x^3-y^3|\): \(B(x,r)=\{y:|y^3-x^3|<r\}=( (x^3-r)^{1/3},(x^3+r)^{1/3})\), an interval neighbourhood; intervals contain such balls and vice versa. Same topology.

**1.01** \((-1,1)\); \((1,5)\).

**1.02** Yes: point in \((0,1)\) has small interval inside first component; similarly other. Metric-open.

**1.03** Metric (increasing function of \(|x-y|\) preserving definiteness/symmetry; triangle: \(\phi(t)=t/(1+t)\) satisfies \(\phi(a+b)\le\phi(a)+\phi(b)\) since \(\phi(a)=a/(1+a)>a/(1+a+b)\) and likewise for \(b\), whose sum is \(\phi(a+b)\)... precisely \(\phi(a)+\phi(b)>a/(1+a+b)+b/(1+a+b)=\phi(a+b)\)). Balls are intervals \((x-\delta,x+\delta)\) with \(\delta=r/(1-r)\) for \(r<1\): same topology.

**1.04** \(1/n\to0\) in \(\mathbb{R}\) metric, but \(0\notin(0,1]\): sequence has no limit *in the subspace* \((0,1]\). Convergence in ambient vs subspace distinguished (Ch. 5).

**1.05** Open ball excludes boundary circle; closed ball includes it. Boundary points of closed ball have no ball inside the set.

**1.06** \(\{(x,y):|x|<1,\ |y|<1\}=(-1,1)^2\) open square.

**1.07** §1.1 inclusion argument.

**1.08** Completeness depends on chosen metric/Cauchy sequences; homeomorphism \(\tan:(-\pi/2,\pi/2)\to\mathbb{R}\) (inverse \(\arctan\), both continuous **stated** standard) identifies spaces topologically while usual metrics have different completeness. Hence completeness not invariant under homeomorphism.

**1.09** \(d=|x-y|^2\): triangle fails (\(0,1,2\): \(4\not\le1+1\)), balls still intervals but axioms used in proofs (e.g. \(B\) inclusions, convergence uniqueness) may fail — metric axioms are load-bearing.

**1.10** Correct statement Ch. 2: topologies are families satisfying union/finite-intersection axioms; metric-open families are examples.

**1.11** Diameter is metric. \((0,1)\) diameter \(1\), \(\mathbb{R}\) infinite, homeomorphic via tan/arctan (**stated** formulas).

**1.12** \(\sqrt{|x-y|}\): definiteness/symmetry clear; triangle: \(|x-z|\le|x-y|+|y-z|\Rightarrow\sqrt{|x-z|}\le\sqrt{|x-y|+|y-z|}\le\sqrt{|x-y|}+\sqrt{|y-z|}\). \(B(x,r)=(x-r^2,x+r^2)\): same intervals, same topology.

**1.13** \(x_n\to x\) needs eventually \(d=0\), i.e. \(x_n=x\). Only eventually-constant sequences converge (to that constant).

**1.14** \(\arctan\) strictly increasing continuous (**stated**); \(B\) is preimage of interval under monotone map = interval containing \(x\) in interior; contains/is contained in usual balls appropriately. Same topology, bounded metric (\(\le\pi\)).

**1.15** Metric closed \(\iff\) contains sequential limits: (\(\Rightarrow\)) limit outside closed set has ball in open complement eventually contradicting membership... full proof mirrors Vol. 11 Ch. 7 in metric language. **Sketch flagged** for general metric (first-countability of metric spaces used implicitly for sequences to detect closure).

**1.16** \(B_d(x,r)\supseteq B_{d'}(x,r/C)\) etc. from inequalities: neighbourhoods interlace \(\Rightarrow\) same opens.

**1.17** \(B(x,1/2)=\{x\}\) open; singletons open \(\Rightarrow\) all subsets open (unions).

**1.18** In any metric with \(|X|>1\), points \(x\ne y\): \(B(x,d(x,y)/2)\) is a neighbourhood not containing \(y\), open nonempty proper — trivial topology has none. Hence not metrisable.

**1.19** Urysohn metrisable (**stated without proof**): second-countable regular Hausdorff \(\Rightarrow\) metrisable. Flagged; not used later as proved input.

**1.20** Sorgenfrey line (**stated claim**): topology with basis \([x,x+\varepsilon)\) is Hausdorff, first-countable, not metrisable and not second-countable (**stated without proof**). Figure Ch. 16 schematic. Metric \(\varepsilon\)-\(\delta\) intuition fails for its neighbourhoods (one-sided).
