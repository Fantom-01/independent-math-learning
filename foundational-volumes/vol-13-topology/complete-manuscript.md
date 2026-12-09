# Topology

**Volume 13 · Mathematics for Independent Learners**

## How to use this book

Topology studies properties unchanged by stretching, bending, and gluing — properties that survive any continuous deformation. A coffee cup and a donut share a topological property (each has one hole) that no amount of accurate measurement of sizes could detect. This book builds that viewpoint rigorously: open sets first, then continuity, products and quotients, connectedness, compactness, separation, and finally homotopy, fundamental group, covering spaces, and classification of surfaces — with deep classification results explicitly labelled as stated, not proved.

The route is deliberate. Chapters 1–4 found the language: metric motivation, topological spaces, bases, continuity and homeomorphism. Chapters 5–8 construct new spaces (subspace, product, quotient) and the first global properties (connectedness, path-connectedness). Chapters 9–11 treat compactness and separation. Chapters 12–16 go further: function spaces, homotopy and the fundamental group, covering spaces, classification of surfaces, and pathological examples that warn against metric intuition.

### Prerequisites

Use sets, functions, and proof from Volume 4; real numbers, sequences, and compactness in \(\mathbb{R}\) from Volume 11; basic algebra of groups from Volume 8 for Chapter 14. Real-analysis \(\varepsilon\)-\(\delta\) intuition (Volume 7/11) motivates Chapter 1 but is then deliberately discarded: topology needs no metric.

### The route through the book

- **Chapters 1–4:** metrics and balls as motivation; topological spaces, open/closed/interior/closure; bases and subbases; continuity via preimages, homeomorphism, invariance of domain-flavoured warnings (labelled).
- **Chapters 5–6:** subspace, product (basis of boxes), quotient topologies; gluing examples: circle, torus, Möbius strip admitted as constructions.
- **Chapters 7–8:** connectedness via separations, intermediate value theorem as a corollary; path-connectedness, homotopy of paths.
- **Chapters 9–12:** compactness (covers), Heine–Borel in \(\mathbb{R}^n\) (labelled), Hausdorff and separation axioms, compactness criteria in metric spaces; function spaces briefly (sup metric).
- **Chapters 13–16:** homotopy, fundamental group \(\pi_1\) (circle computed/stated with proof sketch; \(\mathbb{R}^n\) simply connected), covering spaces (exponential map), classification of closed surfaces (**stated**), pathological examples and applications.

### How to study

Topology proofs are inclusions and preimages, not estimates. For every claim ask: open in which topology? Preimage or image? Constructed space or ambient space? Most errors are topology-confusion errors: a set open in a subspace need not be open in the whole space; a continuous bijection need not be a homeomorphism; connected need not be path-connected. Diagrams are labelled schematic where the drawing cannot be faithful (Möbius strip, covering wrap, torus) — the caption says so, and the text states the exact gluing pattern in words.

### Questions, solutions, and navigation

Every indexed question has a solution after all chapters and the reference. Click a question label to visit its solution; click the solution label to return. For example, **7.R1** is a readiness check, **7.G1** guided practice, and **7.12** Independent Exercise 12 of Chapter 7. The contents contain actual PDF page numbers, and bookmarks provide further navigation.

### Conventions and proof-status labels

- A topology is declared before any set is called open/closed/continuous. "Usual topology" on \(\mathbb{R}^n\) means Euclidean metric topology unless stated.
- Theorems proved here say **proved**. **Stated without proof** results include: full classification of closed surfaces, Heine–Borel in \(\mathbb{R}^n\) (one direction sketched), invariance of domain, the computation \(\pi_1(S^1)\cong\mathbb{Z}\) in full generality (key lifting step sketched), and Brouwer/ Borsuk–Ulam flavours where named.
- **Schematic figure:** shape illustrative; exact combinatorial gluing/pattern stated in caption/text.
- Path-connected \(\Rightarrow\) connected is proved; converse is false (topologist's sine curve discussion, Ch. 8).

### What this volume does—and does not—promise

It gives a first course: spaces, continuity, constructions, connectedness, compactness, separation, homotopy, \(\pi_1\) for the key examples, covering spaces introduced, and surface classification stated honestly. It does not prove classification, develop homology/cohomology, or treat manifolds/differential topology beyond naming them. Pathological examples are included precisely so you do not over-trust pictures.


---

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



---

# 2. Topological Spaces: Open, Closed, Interior, Closure

**Starting point:** Metric neighbourhoods (Ch. 1).

**Destination:** Define topology axiomatically, work with closed sets, interiors, closures, boundaries, and limit points without any metric.

## Readiness check

- **2.R1:** List the topology axioms.
- **2.R2:** Is \(\{\varnothing,X\}\) a topology on any \(X\)? Is the power set?
- **2.R3:** Define closed set from open sets.

## 2.1 Axioms and first examples (proved facts)

A **topology** \(\mathcal T\) on \(X\): (T1) \(\varnothing,X\in\mathcal T\); (T2) arbitrary unions of opens open; (T3) finite intersections of opens open. Members are **open**; complements **closed**. Examples: indiscrete \(\{\varnothing,X\}\); discrete (power set); cofinite on infinite \(X\) ( \(U\) open iff \(U=\varnothing\) or \(X\setminus U\) finite — axioms checked in exercises); Sierpiński space \(\{0,1\}\) with \(\{\varnothing,\{1\},X\}\) (smallest non-discrete, non-indiscrete example).

**Proved from axioms:** arbitrary intersections of closeds closed; finite unions of closeds closed; \(\bar A\) = intersection of all closed sets containing \(A\) is closed (closure); \(\operatorname{int}A\) = union of all opens contained in \(A\) is open.

### Worked example: cofinite topology axioms

\(U=\varnothing\) or complement finite. Union: complement of union \(\subseteq\) complement of one piece... if union nonempty, its complement is contained in finite complement of a nonempty piece, hence finite. Finite intersection: complement is finite union of finites. So (T2)(T3) hold. Cofinite topology is \(T_1\) but not Hausdorff on infinite \(X\) (Ch. 11).

## 2.2 Interior, closure, boundary, limit points

\(\operatorname{int}A\): largest open inside \(A\). \(\bar A\): smallest closed containing \(A\); \(x\in\bar A\) iff every open neighbourhood of \(x\) meets \(A\) (**proved** from definitions: if neighbourhood misses \(A\), its complement is closed containing \(A\) but not \(x\)). \(A\) open \(\iff A=\operatorname{int}A\); closed \(\iff A=\bar A\). Boundary \(\partial A=\bar A\cap\overline{X\setminus A}\). **Limit point** (general): every neighbourhood meets \(A\) in a point \(\ne x\) — in non-\(T_1\) spaces closure points need not be limit points (Sierpiński/cofinite warnings, exercises).

:::figure open-closed-disk2
Open vs closed disk intuition survives without metric: boundary points are exactly where "neighbourhood inside" fails. In general spaces, interior/closure replace balls.
:::

### Boundary cases and a second worked example

**Second worked example (Sierpiński space in full).** \(X=\{0,1\}\), opens \(\varnothing,\{1\},X\); closeds \(\varnothing,\{0\},X\). \(\overline{\{1\}}=X\) (only closed superset is \(X\)), \(\overline{\{0\}}=\{0\}\), \(\operatorname{int}\{1\}=\{1\}\), \(\operatorname{int}\{0\}=\varnothing\), \(\partial\{1\}=\bar{\{1\}}\cap\overline{\{0\}}=X\cap\{0\}=\{0\}\) (compute: \(\bar{\{1\}}=X\), \(\overline{\{0\}}=\{0\}\)). Check axioms: unions/intersections of the three opens stay in family (finite list). This two-point space is \(T_0\) not \(T_1\) (Ch. 11 Ex. 11.03) — the smallest witness that open/closed need not be symmetric.

**Boundary cases.** (i) \(\varnothing\) open and closed always; \(X\) open and closed always. (ii) A set can be neither \(((0,1])\) nor both (\(\varnothing,X\), clopen sets in disconnected spaces Ch. 7). (iii) Closure of closure is closure (idempotence from minimality). (iv) In cofinite topology every infinite subset is dense (closure \(X\)): any nonempty open meets it (two cofinite sets intersect when \(X\) infinite).

### Guided practice

- **2.G1:** In indiscrete topology on \(X=\{a,b,c\}\), find all closed sets, \(\overline{\{a\}}\), \(\operatorname{int}\{a\}\).
- **2.G2:** Prove arbitrary intersection of closed sets is closed (De Morgan + axioms).

## Chapter summary

Topology = open-set axioms. Closed/interior/closure/boundary follow by complement/union/intersection constructions. The neighbourhood-meets-set characterisation of closure is the workhorse; limit points need separation care outside metric spaces.

## Independent exercises

### A. Fluency

- **2.01:** Discrete topology on \(\{0,1\}\): list opens; it is a topology?
- **2.02:** Sierpiński: \(\overline{\{0\}}\)? \(\operatorname{int}\{0\}\)? (Opens \(\varnothing,\{1\},\{0,1\}\).)
- **2.03:** Cofinite on \(\mathbb{N}\): is \(\{1\}\) open? Closed? \(\overline{\{1\}}\)?
- **2.04:** In \(\mathbb{R}\) usual: \(\bar{(0,1)}\), \(\operatorname{int}[0,1]\), \(\partial(0,1)\).
- **2.05:** \(\varnothing\) and \(X\) are both open and closed in any topology. Why?
- **2.06:** \(\overline{A\cup B}=\bar A\cup\bar B\) (finite unions). One-line proof idea.

### B. Understanding

- **2.07:** Prove \(x\in\bar A\iff\) every neighbourhood meets \(A\) (§2.2).
- **2.08:** Why infinite intersections of opens can fail: cofinite or \(\mathbb{R}\) example \(\bigcap_n(-1/n,1/n)=\{0\}\).
- **2.09:** Prove \(\bar A=A\cup\{\text{limit points of }A\}\) in any topological space. Check the indiscrete example \(A=\{a\}\): every other point is a limit point.

### C. Error analysis

- **2.10:** Student: "arbitrary intersections of opens are open." Refute (Ex. 2.08).
- **2.11:** Student: "complement of open is open." Correct with picture/example: \([0,1]\) complement \((-\infty,0)\cup(1,\infty)\) open, but complement of \((0,1)\) is not open.

### D. Applications

- **2.12:** Verify cofinite topology axioms (§2.1 worked example — reproduce union step).
- **2.13:** Particular point topology flavour: fix \(p\), opens are sets containing \(p\) plus \(\varnothing\). Check axioms; \(\overline{\{x\}}\) for \(x\ne p\)?
- **2.14:** \(\mathbb{R}\) usual: \(\overline{\mathbb{Q}}=\mathbb{R}\), \(\operatorname{int}\mathbb{Q}=\varnothing\). Justify via neighbourhoods meeting both.

### E. Transfer and review

- **2.15:** Prove \(\operatorname{int}(A\cap B)=\operatorname{int}A\cap\operatorname{int}B\); give failure example for union equality direction \(\supseteq\) strict possible? (Interior of union \(\supseteq\) union of interiors, strict example \(A=(0,1),B=[1,2)\) in \(\mathbb{R}\): int union \((0,2)\ne(0,1)\cup(1,2)\).)
- **2.16:** \(A\subseteq B\Rightarrow\bar A\subseteq\bar B,\ \operatorname{int}A\subseteq\operatorname{int}B\).
- **2.17:** \(\partial A=\varnothing\iff A\) clopen. In \(\mathbb{R}\) only \(\varnothing,\mathbb{R}\) (connectedness, Ch. 7 preview — state, proof later).
- **2.18:** Sequential closure in metric spaces: \(x\in\bar A\iff\) sequence in \(A\to x\) (metric only; **stated** general metric fact, Ch. 1 Ex. 1.15 link).

### F. Optional challenge

- **2.19:** Kuratowski closure axioms: \(\bar\varnothing=\varnothing\), \(A\subseteq\bar A\), \(\bar{\bar A}=\bar A\), \(\overline{A\cup B}=\bar A\cup\bar B\) characterise closure operators (**stated**). Verify from §2.2 definitions.
- **2.20:** Excluded point topology / particular point failure modes: find a family satisfying (T1)(T2) but not (T3) on a 3-point set, proving finite intersection axiom is independent (give explicit \(\mathcal T\) failing one intersection, verify others hold).



---

# 3. Bases and Subbases

**Starting point:** Topological spaces (Ch. 2).

**Destination:** Generate topologies from small families, recognise basis conditions, and convert between subbasis and basis descriptions.

## Readiness check

- **3.R1:** Define basis \(\mathcal B\) for a topology.
- **3.R2:** Open intervals \((a,b)\) in \(\mathbb{R}\): basis? Why do unions give all opens?
- **3.R3:** Subbasis \(\mathcal S\): how is the generated topology built?

## 3.1 Basis criterion (proved)

\(\mathcal B\) is a **basis** for \(X\) if (B1) \(\bigcup\mathcal B=X\); (B2) if \(x\in B_1\cap B_2\) then some \(B_3\in\mathcal B\) has \(x\in B_3\subseteq B_1\cap B_2\). Then unions of basis elements form a topology (**proved**: unions/intersections reduce to basis unions via B2). Every open is a union of basis elements; basis elements are open.

### Worked example: rational intervals in \(\mathbb{R}\)

Basis: \((p,q)\) with \(p,q\in\mathbb{Q}\), \(p<q\). B1 clear. B2: for \(x\in(p_1,q_1)\cap(p_2,q_2)\), choose rationals \(p,q\) with \(\max(p_1,p_2)<p<x<q<\min(q_1,q_2)\) (density of \(\mathbb{Q}\), Vol. 11) — needs rationals strictly between reals, available. Unions give all usual opens.

:::figure basis-boxes
Basis elements (boxes) generate opens by union; the overlap condition B2 is what makes finite intersections of unions again unions. Small boxes near a point give its neighbourhood base.
:::

## 3.2 Subbases and generated topologies

A **subbasis** \(\mathcal S\) generates topology whose basis is finite intersections of subbasis elements (plus \(X\) conventions). E.g. topology on \(\mathbb{R}^2\) product: subbasis from projections (Ch. 5). Lower topology flavour: sets \((a,\infty)\) as subbasis generate usual topology on \(\mathbb{R}\)? Finite intersections \((a,\infty)\cap(-\infty,b)\) need both families: subbasis \(\{(a,\infty),( -\infty,b)\}\) generates interval basis. **Proved** by checking finite intersections give intervals.

**Neighbourhood base at \(x\):** basis elements containing \(x\). In metric spaces, balls of radius \(1/n\) form a (countable) local base — first-countability of metric spaces (**stated** consequence used for sequences, Ch. 1).

### Boundary cases and a second worked example

**Second worked example (subbasis on a three-point set).** \(X=\{1,2,3\}\), subbasis \(\mathcal S=\{\{1,2\},\{2,3\}\}\). Finite intersections: \(\{1,2\},\{2,3\},\{2\},X\) (add \(X\) as empty intersection convention). Basis = those four; topology = all unions: \(\varnothing,\{2\},\{1,2\},\{2,3\},X,\{1,2,3\}\) plus \(\{1,2\}\cup\{2,3\}=X\) already; list: \(\varnothing,\{2\},\{1,2\},\{2,3\},X\). Note \(\{1\}\notin\mathcal T\): point \(1\) cannot be separated from \(2\) (every open containing \(1\) contains \(2\)) — not \(T_1\). Generated-topology bookkeeping by hand on finite sets is the fastest way to internalise basis/subbasis order of operations.

**Boundary cases.** (i) Basis must cover \(X\) (B1): missing a point breaks generation. (ii) B2 failure example Ex. 3.10: covering is not enough. (iii) Empty set as basis element is harmless but unnecessary (empty union). (iv) Sorgenfrey half-open intervals satisfy B2 formally (Ex. 3.05) yet topology is not metrisable (**stated** Ch. 1) — basis existence does not imply metric.

### Guided practice

- **3.G1:** Verify open intervals with rational endpoints satisfy B2 (reproduce worked example step).
- **3.G2:** Subbasis on \(\mathbb{R}\): \(\mathcal S=\{(a,\infty):a\in\mathbb{R}\}\cup\{(-\infty,b)\}\). Show finite intersections are intervals (possibly rays/half-lines), unions give usual opens.

## Chapter summary

Bases are economical generating families characterised by B1+B2. Subbases generate via finite intersections first. Rational intervals exemplify countable bases; boxes exemplify product bases (Ch. 5).

## Independent exercises

### A. Fluency

- **3.01:** Is \(\{(0,1),(1,2)\}\) a basis for \(\mathbb{R}\) usual? B1 fails at which points?
- **3.02:** Basis for discrete topology on \(X\): singletons. Check B2.
- **3.03:** Indiscrete topology basis: \(\{X\}\) alone (with \(\varnothing\) as the empty union). State its unions.
- **3.04:** Cofinite topology on infinite \(X\): basis = cofinite sets themselves. B2?
- **3.05:** Half-open intervals \([a,b)\) in Sorgenfrey: basis claim (**stated**, Ch. 1 preview) — verify B2 formally for intervals.
- **3.06:** Rays \((a,\infty)\) alone as subbasis generate which topology on \(\mathbb{R}\)? (Lower topology: opens are unions of rays = \((a,\infty)\)-unions; not usual.)

### B. Understanding

- **3.07:** Prove unions of a basis satisfying B1/B2 form a topology (intersection step via B2).
- **3.08:** Why are arbitrary intersections of subbasis elements *not* taken (only finite)? Link to topology axiom T3.
- **3.09:** Second-countable: basis countable. \(\mathbb{R}\) usual is; discrete uncountable \(X\) is not. Explain.

### C. Error analysis

- **3.10:** Student: "any cover of \(X\) is a basis." Refute: \(\{(0,2),(1,3)\}\) covers \((0,3)\) but B2 at \(x=1.5\): need basis element inside \((1,2)\) containing \(1.5\) — neither piece works.
- **3.11:** Student generates topology from subbasis by arbitrary unions only. Correct with finite intersections first.

### D. Applications

- **3.12:** Product basis preview: boxes \(U\times V\) in \(\mathbb{R}^2\) satisfy B2 (rectangles inside rectangles). Verify for overlapping boxes.
- **3.13:** Topology on \(\mathbb{R}\) from basis of intervals \((a,b)\) irrational endpoints also basis? Density both ways — argue yes.
- **3.14:** Show \(\{(a,\infty)\}\) subbasis topology \(\ne\) usual: \((0,1)\) not a union of rays. (Any ray containing \(0.5\) contains points \(>1\).)

### E. Transfer and review

- **3.15:** Neighbourhood base: \(\mathcal B_x=\{B\in\mathcal B:x\in B\}\). In \(\mathbb{R}\), rational intervals containing \(x\) form local base. Argue.
- **3.16:** Basis elements in a topology are open (**proved** by generation construction — unions are opens by definition of generated topology).
- **3.17:** Finite intersection of basis elements is a union of basis elements (B2 iterated). Prove for two, note induction.
- **3.18:** Order topology on \(\mathbb{R}\) flavour: intervals \((a,b)\), rays basis. State without new proof (usual topology).

### F. Optional challenge

- **3.19:** Topology generated by a basis criterion converse: given \(\mathcal B\) satisfying B1/B2, generated family is the *coarsest* topology containing \(\mathcal B\) (**stated**; proof: any topology containing \(\mathcal B\) must contain unions).
- **3.20:** Weight/second-countability consequences (**stated**): second-countable \(\Rightarrow\) Lindelöf for covers in this book's usage — state Lindelöf (every cover has countable subcover) and flag as **stated without proof**; \(\mathbb{R}\) usual second-countable via rational intervals.



---

# 4. Continuity and Homeomorphism

**Starting point:** Bases (Ch. 3); \(\varepsilon\)-\(\delta\) continuity (Vol. 11).

**Destination:** Characterise continuity by preimages, prove composition/product rules topologically, and distinguish continuous bijections from homeomorphisms sharply.

## Readiness check

- **4.R1:** \(f:X\to Y\) continuous (topological def.) in one sentence.
- **4.R2:** Continuous image of open need not be open — example idea \((\sin\) on \(\mathbb{R})\)?
- **4.R3:** Homeomorphism definition.

## 4.1 Preimage characterisation (proved equivalence with metric definition)

\(f\) is **continuous** if \(f^{-1}(V)\) open for every open \(V\subseteq Y\). **Proved:** in metric spaces this equals \(\varepsilon\)-\(\delta\) (Vol. 11): preimage of ball \(B(f(x_0),\varepsilon)\) is neighbourhood \(\Rightarrow\delta\) exists; conversely \(\delta\) gives ball inside preimage. Equivalently, preimages of closeds are closed (complements), and \(f(\bar A)\subseteq\overline{f(A)}\) (**proved** via closed preimages).

**Basis criterion (proved):** suffices to check preimages of basis elements are open.

### Worked example: projections and inclusions

Projection \(\pi_1:\mathbb{R}^2\to\mathbb{R}\), \(\pi_1^{-1}(a,b)=(a,b)\times\mathbb{R}\) open \(\Rightarrow\) continuous. Inclusion \(i:Y\hookrightarrow X\) (subspace) continuous; inclusion \(\mathbb{R}_{\text{discrete}}\to\mathbb{R}_{\text{usual}}\) identity continuous? Preimage of usual open under identity is itself, usual-open hence discrete-open (all sets open): continuous. Reverse identity \(\mathbb{R}_{\text{usual}}\to\mathbb{R}_{\text{discrete}}\): preimage of \(\{0\}\) is \(\{0\}\) not usual-open: discontinuous. Direction of topology refinement matters.

## 4.2 Composition, products (proved)

Compositions continuous: \((g\circ f)^{-1}(V)=f^{-1}(g^{-1}(V))\). \(f:X\to Y\times Z\) continuous iff components continuous (preimage of box \(U\times V\) is intersection). \(f\times g\) continuous for product topologies.

:::figure function-space
Curves as points of function space (Ch. 12 preview): continuity of evaluation maps and sup-norm topology make "nearby functions" precise. Schematic curves \(\sin x\), \(\sin x+0.15\sin3x\), \(e^{-x}\) drawn from formulas.
:::

## 4.3 Homeomorphisms and warnings

**Homeomorphism:** \(f\) bijective, \(f\) and \(f^{-1}\) continuous. Invariants: openness, closedness, connectedness, compactness (Chs. 7, 9). **Continuous bijection need not be homeomorphism.** Clean examples: (i) identity from discrete to usual topology (§4.1): continuous bijection, inverse discontinuous; (ii) wrap map \(f:[0,2\pi)\to S^1\), \(f(t)=e^{it}\) (exponential **stated**, Vol. 14): bijective and continuous, inverse discontinuous at \((1,0)\) (angles approaching \(2\pi\) from below approach \(0\) in the domain). Bijection plus continuity of *both* directions is required.

**Invariance warnings (stated without proof):** \(\mathbb{R}^n\not\cong\mathbb{R}^m\) for \(n\ne m\) (invariance of domain flavour — **stated**); \([0,1]\not\cong(0,1)\) by compactness (proved Ch. 9 once compactness defined: compactness is topological invariant).

### Boundary cases and a second worked example

**Second worked example (basis criterion saves work).** \(f:\mathbb{R}\to\mathbb{R}\), \(f(x)=x^3\). Basis criterion (Ch. 4 §4.1): suffices \(f^{-1}(a,b)\) open for all intervals. \(f^{-1}(a,b)=(\sqrt[3]{a},\sqrt[3]{b})\) (cube root strictly increasing — **stated** real fact) which is open. Hence continuous. Inverse continuous by same argument with \(\sqrt[3]{\ }\) preimages \((a^3,b^3)\). Homeomorphism proved with two basis checks instead of \(\varepsilon\)-\(\delta\) estimates.

**Boundary cases.** (i) Continuous bijection \([0,1)\to S^1\) wrap fails inverse continuity at \((1,0)\) only — one point destroys homeomorphism. (ii) Identity discrete\(\to\)usual continuous, usual\(\to\)discrete discontinuous: refinement direction matters (finer domain topology helps continuity). (iii) Constant maps always continuous, never injective unless domain singleton. (iv) \(f(\bar A)\subseteq\overline{f(A)}\) can be strict: \(f(x)=1/(1+x^2)\), \(A=(0,\infty)\): \(f(\bar A)=f([0,\infty))=(0,1]\), while \(\overline{f(A)}=[0,1]\). The point \(0\) is a limit of values \(f(x)\) as \(x\to\infty\) in the closure but is not \(f(\) of any point of \(\bar A\) (since \(f>0\) everywhere). **Proved** by direct computation.

### Guided practice

- **4.G1:** Prove preimage-of-closed criterion from preimage-of-open (complements).
- **4.G2:** Show \(f(x)=x^3\) is a homeomorphism \(\mathbb{R}\to\mathbb{R}\) (continuous inverse \(\sqrt[3]{\ }\), both continuous by Vol. 11 standard limits **stated**).

## Chapter summary

Continuity = open preimages. Metric \(\varepsilon\)-\(\delta\) is the special case. Homeomorphism = isomorphism of topologies; one-sided continuity of a bijection is a classic trap (discrete/usual identity, wrapped interval).

## Independent exercises

### A. Fluency

- **4.01:** Identity \( \mathrm{id}:X_{\text{disc}}\to X_{\text{usual}}\) (\(X=\mathbb{R}\)): continuous? Reverse?
- **4.02:** Constant maps continuous in any topologies? Preimage check.
- **4.03:** \(f:\mathbb{R}\to\mathbb{R}\), \(f(x)=x^2\): continuous (polynomial, Vol. 11) — state topological verification sketch via basis intervals.
- **4.04:** Inclusion \(i:[0,1]\hookrightarrow\mathbb{R}\): continuous? Open map? (Image of open in \([0,1]\) need not be open in \(\mathbb{R}\): \((0,1]\)... \((a,b)\cap[0,1]=[0,b)\) not open in \(\mathbb{R}\).)
- **4.05:** \(f(\bar A)\subseteq\overline{f(A)}\) for continuous \(f\): restate.
- **4.06:** Projection \(\pi_2:\mathbb{R}^2\to\mathbb{R}\) continuous.

### B. Understanding

- **4.07:** Prove composition continuity topologically.
- **4.08:** Basis criterion proof (suffices basis preimages).
- **4.09:** Why continuous bijection \(\ne\) homeomorphism: two examples (§4.3) with inverse discontinuity exhibited.

### C. Error analysis

- **4.10:** Student claims: "continuous \(\Rightarrow\) image of open is open." Refute it (consider a constant map), and state the correct preservation statement (preimages of opens).
- **4.11:** Student proves \(f\) homeomorphism by bijectivity + continuity of \(f\) only. Missing: continuity of \(f^{-1}\).

### D. Applications

- **4.12:** \(f(x)=1/x\) on \(\mathbb{R}\setminus\{0\}\): homeomorphism onto itself (own inverse, continuous) — verify domains.
- **4.13:** \(\tan:(-\pi/2,\pi/2)\to\mathbb{R}\) homeomorphism (**stated** standard: continuous both ways with \(\arctan\)). Conclude \(\mathbb{R}\cong\) bounded interval topologically.
- **4.14:** Product continuity: \(F(t)=(t,t^2)\) into \(\mathbb{R}^2\) continuous iff components... state via §4.2.

### E. Transfer and review

- **4.15:** Prove metric equivalence \(\varepsilon\)-\(\delta\iff\) preimage-open (both directions sketch §4.1 reproduced).
- **4.16:** Prove: \(f\) continuous iff preimages of closed sets are closed (4.G1), and state the closure form: continuity implies \(f(\bar A)\subseteq\overline{f(A)}\) for all \(A\) (one direction proved; converse **stated**).
- **4.17:** \(f:[0,1]\to\mathbb{R}\) continuous \(\Rightarrow\) bounded (EVT preview from Vol. 11; topological proof Ch. 9).
- **4.18:** Sequential continuity in metric spaces equals continuity (**stated** for metrics; proof uses first-countability — flag).

### F. Optional challenge

- **4.19:** \([0,1]\not\cong[0,1)\): compactness invariant argument deferred to Ch. 9 — state the invariant claim now (**stated preview**): homeomorphisms preserve compactness (proved Ch. 9).
- **4.20:** Invariance of domain (**stated without proof**): injective continuous \(\mathbb{R}^n\to\mathbb{R}^n\) open map; corollary \(\mathbb{R}^n\not\cong\mathbb{R}^m\) (\(n\ne m\)). State precisely; do not use as proved tool elsewhere.



---

# 5. Subspace and Product Topologies

**Starting point:** Continuity, bases (Chs. 3–4).

**Destination:** Build spaces from old ones: subspace (relative opens), product (boxes), and prove their universal properties.

## Readiness check

- **5.R1:** Subspace topology on \(Y\subseteq X\): opens are what sets?
- **5.R2:** Product basis on \(X\times Y\): basic opens?
- **5.R3:** Projection \(\pi_1:X\times Y\to X\) continuous?

## 5.1 Subspace topology

\(Y\) with opens \(\{U\cap Y:U\text{ open in }X\}\) is the **subspace topology** — coarsest making inclusion continuous (and on metric spaces just metric from ambient, **proved** by ball intersection: \(B(x,r)\cap Y\)). Open in \(Y\) need not be open in \(X\) (\([0,b)\) in \([0,1]\): open in subspace, not in \(\mathbb{R}\)).

:::figure subspace-topology
Diameter line inside a disk: relative opens are intersections (diameter segments inside the trace). The subspace inherits its neighbourhoods; it does not inherit openness in the ambient space.
:::

### Worked example: \([0,1]\) subspace continuity

\(f:[0,1]\to\mathbb{R}\) continuous (subspace domain) iff restriction of a continuous \(\tilde f:\mathbb{R}\to\mathbb{R}\)... precise statement: continuous iff \(\varepsilon\)-\(\delta\) within \([0,1]\) distances, equivalently extends... **Proved here directly:** preimage of open intersected with \([0,1]\) is relatively open by definition of continuity for subspace domain (Ch. 4 criterion applied). Extension to \(\mathbb{R}\) (Tietze flavour) is **not** claimed.

## 5.2 Product topology

Basis: boxes \(U\times V\). Topology axioms via Ch. 3 B2 (rectangles in rectangles). **Proved:** \(f:Z\to X\times Y\) continuous iff both components continuous; projections continuous; \(X\times Y\) with boxes is coarsest such (universal property, Ch. 4 §4.2 directions proved there).

:::figure product-topology
Grid of boxes \(U\times V\) in \(\mathbb{R}^2\) (product of interval topologies): one basis box highlighted. Open in product = union of boxes; single horizontal/vertical lines are not open (closed strips' complements...). Computed grid lines at integer coordinates.
:::

**Metric product:** \(d_\infty\) on \(\mathbb{R}^2\) induces product topology (balls are squares containing/are contained in boxes — Ch. 1 argument). Finite products only in this book; infinite products (Tychonoff, **stated without proof**: product of compact is compact — named in Ch. 9 exercises with flag).

### Boundary cases and a second worked example

**Second worked example (product continuity via components).** \(F:\mathbb{R}\to\mathbb{R}^2\) ellipse parametrisation \(F(t)=(\cos t,\sin t)\): components continuous (Vol. 11 trig continuity **stated**) \(\Rightarrow\) \(F\) continuous into product (§5.2 criterion, proved). Preimage of box \((a,b)\times(c,d)\) is \(\{t:\cos t\in(a,b)\}\cap\{t:\sin t\in(c,d)\}\), intersection of opens — direct check confirming criterion instance.

**Boundary cases.** (i) Subspace open \(\ne\) ambient open (\([0,\tfrac12)\) in \([0,1]\), Ex. 5.01). (ii) Product of discrete with usual is not discrete (Ex. 5.09 argument). (iii) Diagonal closed in Hausdorff product (Ex. 5.05 **stated** forward + 5.G2 \(\mathbb{R}^2\) proved). (iv) Singleton \(\{0\}\times\mathbb{R}\) (y-axis) closed in \(\mathbb{R}^2\): trace topology usual on line; complement open (points off axis have boxes missing axis).

### Guided practice

- **5.G1:** \(Y=\{1/n\}\cup\{0\}\subseteq\mathbb{R}\) subspace: is \(\{1/n:n\ge N\}\cup\{0\}\) open in \(Y\)? Closed? (Both.)
- **5.G2:** Show diagonal \(\Delta=\{(x,x)\}\) closed in \(\mathbb{R}^2\) product (complement open: off-diagonal points have boxes missing diagonal).

## Chapter summary

Subspace = trace of ambient opens. Product = boxes. Both are characterised by universal properties (inclusion/projections). "Open in \(Y\)" never means "open in \(X\)" without proof.

## Independent exercises

### A. Fluency

- **5.01:** Let \(Y=[0,1]\subseteq\mathbb{R}\) with subspace topology. Is \([0,1/2)\) open in \(Y\)? In \(\mathbb{R}\)? Justify via traces.
- **5.02:** Product basis element in \(\mathbb{R}^2\): \((0,1)\times(2,3)\) open?
- **5.03:** \(\mathbb{R}^2\) as product \(\mathbb{R}\times\mathbb{R}\): usual topology equals product? (Via \(d_\infty\) balls/boxes — yes, argue.)
- **5.04:** Subspace metric: \(B_{Y}(y,r)=B_X(y,r)\cap Y\) for metric subspace.
- **5.05:** Diagonal in \(X\times X\) for Hausdorff \(X\) closed (generalises 5.G2 — **stated** with Hausdorff proof idea: separate \(x\ne y\) by boxes missing diagonal).
- **5.06:** \(\{1/n\}\) subspace of \(\mathbb{R}\): discrete? (Each singleton open in subspace: \(\{1/n\}=Y\cap(1/n-\delta,1/n+\delta)\) small \(\delta\).)

### B. Understanding

- **5.07:** Prove subspace topology is topology (unions/intersections of traces).
- **5.08:** Prove product universal property: \(f\) into product continuous iff components (**proved** Ch. 4 — reproduce preimage of box argument).
- **5.09:** Why product of two discrete spaces discrete; product discrete with non-discrete not discrete (box basis contains non-singletons...).

### C. Error analysis

- **5.10:** Student: "open in subspace \(\Rightarrow\) open in ambient." Refute \([0,1/2)\) in \([0,1]\).
- **5.11:** Student: "product topology basis is all subsets \(U\times V\) with \(U,V\) arbitrary." Fix: \(U,V\) open in factors.

### D. Applications

- **5.12:** \(f:\mathbb{R}\to\mathbb{R}^2\), \(f(t)=(t,\sin t)\) continuous into product (components). 
- **5.13:** \(Y=x\)-axis in \(\mathbb{R}^2\): subspace topology usual on line (trace intervals).
- **5.14:** Graph of continuous \(f\) in \(\mathbb{R}^2\) closed? (For Hausdorff codomain \(\mathbb{R}\): graph closed using diagonal closed + continuity — **sketch flagged**: preimage of diagonal under \((x,y)\mapsto(x,f(x))\)... state.)

### E. Transfer and review

- **5.15:** \(Y\subseteq X\) subspace, \(Z\subseteq Y\): subspace topology on \(Z\) from \(Y\) equals from \(X\) (transitivity of traces).
- **5.16:** Product of subspace topologies: \((Y_1\times Y_2)\subseteq(X_1\times X_2)\) subspace = product topology. (Boxes intersect.)
- **5.17:** \(\pi_1^{-1}(U)=U\times Y\) open in product. Hence projections open maps too? (Image of box is factor open or... \(\pi_1(U\times V)=U\) open — projections open **proved**.)
- **5.18:** \(f^{-1}\) continuity under subspace restriction: continuous \(f:X\to Z\) restricts to \(f|_Y:Y\to Z\) continuous.

### F. Optional challenge

- **5.19:** Box topology warning: infinite products with box topology differ drastically (not product topology) — **stated** distinction; product topology uses boxes open in *all but finitely many* factors (finite products here: all factors, no distinction).
- **5.20:** Tychonoff theorem (**stated without proof**): arbitrary product of compact spaces compact (uses axiom of choice in general). Finite products proved via Heine–Borel/ sequential arguments in Ch. 9 for \(\mathbb{R}^n\) cases; general finite product of compacts proved in Ch. 9 exercises.



---

# 6. Quotient Topologies and Gluing

**Starting point:** Subspace/product (Ch. 5), continuity (Ch. 4).

**Destination:** Define quotient topology, recognise gluing constructions (circle, torus, Möbius strip, wedge), and use the quotient universal property correctly.

## Readiness check

- **6.R1:** Quotient topology on \(Y=X/{\sim}\): \(U\) open iff ___.
- **6.R2:** Quotient map \(q:X\to Y\) continuous? Open/closed maps?
- **6.R3:** \(S^1\) as \([0,1]/(0\sim1)\): picture in words.

## 6.1 Definition and universal property

Equivalence \(\sim\) on \(X\), \(Y=X/{\sim}\), \(q(x)=[x]\). **Quotient topology:** \(U\subseteq Y\) open iff \(q^{-1}(U)\) open in \(X\). **Proved:** this is a topology (preimages preserve unions/intersections, \(q^{-1}\)), \(q\) continuous, and it is the **finest** topology making \(q\) continuous (any topology making \(q\) continuous has \(U\) open \(\Rightarrow q^{-1}(U)\) open... precisely: coarser). **Universal property (proved):** \(f:Y\to Z\) continuous iff \(f\circ q:X\to Z\) continuous (for quotient \(Y\)).

:::figure quotient-circle
Left: \([0,1]\) bar with endpoints \(0\sim1\) (red). Right: circle \(S^1\) obtained by wrapping. Gluing pattern exact; bending the bar is illustrative, identification is the content.
:::

## 6.2 Gluing examples

- **Circle:** \([0,1]/(0\sim1)\cong S^1\) (**stated homeomorphism** via wrap map \(\theta\mapsto e^{2\pi i\theta}\) continuous both ways in metric sense — Vol. 14 exponential; identification flagged **stated homeomorphism**, quotient construction proved).
- **Torus:** square with opposite edges identified same direction (**figure schematic**, gluing exact).
- **Möbius strip:** rectangle with one pair of edges identified reversed (**schematic figure; flat drawing cannot be faithful — caption says so**). Result one-sided.
- **Wedge (figure-eight):** two circles with points identified.

:::figure torus-quotient
Square with opposite edges identified (arrows) gives torus. Surface drawn at right is schematic: identification instructions (left/right edges together, top/bottom together) are exact; embedding shape is illustrative only.
:::

:::figure mobius-strip
Rectangle with ends glued after half-twist. The flat drawing cannot faithfully show the twist — it is schematic; the identification rule (reverse orientation on gluing) is the exact mathematical content.
:::

### Boundary cases and a second worked example

**Second worked example (continuity out of the circle).** Define \(g:S^1\to\mathbb{C}\) by \(g([t])=e^{2\pi it}\) on \([0,1]\) quotient (well-defined since \(e^{0}=e^{2\pi i}\): endpoints agree). Universal property (§6.1): \(g\) continuous iff \(g\circ q(t)=e^{2\pi it}\) continuous on \([0,1]\) — true (Vol. 14 exponential **stated** here). This is the wrap homeomorphism direction proved modulo stated exponential continuity. Without the universal property one would need neighbourhood arguments at the glued point.

**Boundary cases.** (i) Collapsing all of \(X\) to a point gives singleton quotient. (ii) Collapsing a closed subspace \(A\subseteq X\) to a point: neighbourhoods of collapsed point are sets whose preimage is open saturated (contains \(X\setminus A\) interior-controlled… precise: \(U\ni[A]\) open iff \(q^{-1}U\) open in \(X\), i.e. \(U\) contains a saturated neighbourhood). (iii) Quotient topology is finest making \(q\) continuous — coarser topologies on \(Y\) also make \(q\) continuous but are different spaces. (iv) Möbius/torus pictures schematic; gluing words exact (Ch. 16 cell counts depend on words, not pictures).

### Guided practice

- **6.G1:** Show \(q^{-1}(U)\) saturated (\ union of classes) open characterization: \(U\) open iff \(q^{-1}(U)\) is saturated open.
- **6.G2:** Wedge of two circles: quotient of disjoint union identifying chosen points. Describe neighbourhoods of wedge point (unions of neighbourhoods in each circle).

## Chapter summary

Quotient topology = finest making \(q\) continuous; test continuity out of quotient by composing with \(q\). Gluings are quotients of nice pieces; [0,1] wrapping, square\(\to\)torus, twisted rectangle\(\to\)Möbius are the paradigms. Pictures of glued surfaces are schematic — identification rules are exact.

## Independent exercises

### A. Fluency

- **6.01:** Is \(q\) always surjective? Open map? (Quotient maps need not be open in general — saturated-open image condition; give caution, no false claim.)
- **6.02:** Discrete quotient: \(X\) discrete \(\Rightarrow\) any quotient discrete? (\(q^{-1}(U)\) always open.) 
- **6.03:** Trivial relation \(x\sim y\) all: quotient is singleton. Topology?
- **6.04:** Identity relation: quotient topology = original.
- **6.05:** Wedge point neighbourhoods (6.G2 restate).
- **6.06:** \([0,1]/\{0,1\}\) as singleton pair identification — same as circle? (Yes with 0~1 only.)

### B. Understanding

- **6.07:** Prove quotient family is topology.
- **6.08:** Prove universal property (continuity out of quotient).
- **6.09:** Why is \([0,1]\) quotient circle *not* just subspace picture? (Identification changes neighbourhoods at glued point: half-intervals from both ends combine.)

### C. Error analysis

- **6.10:** Student: "\(U\) open in quotient iff \(q(U)\) open in \(X\)." Correct: condition is on \(q^{-1}(U)\) saturated open; image criterion reverses quantifiers.
- **6.11:** Student draws Möbius strip flat and argues one-sidedness from picture. Correct: one-sidedness is about paths/orientation in identification, picture schematic only.

### D. Applications

- **6.12:** Two collapsing facts: (a) collapsing the boundary circle of the closed disk \(D^2\) to a point gives \(S^2\); (b) the cone on \(S^1\) is homeomorphic to \(D^2\). State both (**stated** identifications, flagged; do not prove here).
- **6.13:** Two-interval glue: \([0,1]\cup[1,2]\) identifying \(1\)'s is \([0,2]\) — quotient/subspace agreement case.
- **6.14:** Pinched torus / sphere with north-south points identified: \(S^2/(N\sim S)\cong S^2\vee S^1\) flavour (**stated without proof** identification; do not draw conclusions beyond naming).

### E. Transfer and review

- **6.15:** \(f\circ q\) continuous \(\Rightarrow f\) continuous (universal property direction used to define maps out of glued spaces, e.g. wrap map \(S^1\to\mathbb{C}\)).
- **6.16:** Quotient of Hausdorff need not be Hausdorff: line with two origins is quotient-like (**stated example**, Ch. 11 figure). State warning.
- **6.17:** Closed sets in quotient: \(F\) closed iff \(q^{-1}(F)\) closed in \(X\).
- **6.18:** \(q\) is continuous, final topology: any \(U\) with \(q^{-1}(U)\) open is open even if \(U\) "small" at glued points (half-open ends combine).

### F. Optional challenge

- **6.19:** Classification preview (**stated**, Ch. 16): every closed orientable surface is sphere, connected sum of tori (**stated classification**). Möbius strip has boundary, nonorientable closed analogue is projective plane (**stated name only**).
- **6.20:** Suspension (**stated construction**): \(X\times[0,1]\) collapsing top/bottom slices to points — used for \(S^2\) from \(S^1\) flavour. Define precisely, prove nothing beyond definition; flag **stated construction**.



---

# 7. Connectedness

**Starting point:** Open/closed (Ch. 2), continuity (Ch. 4).

**Destination:** Define connectedness by separations, prove continuous images preserve it, derive IVT, and separate connected from path-connected.

## Readiness check

- **7.R1:** Define separation and connected space.
- **7.R2:** Is \(\mathbb{Q}\) connected (usual topology)? Intuition via irrationals.
- **7.R3:** Continuous image of connected is connected (statement).

## 7.1 Separations (proved core theorem)

\(X\) **disconnected** if \(X=U\cup V\) with \(U,V\) disjoint nonempty opens in \(X\). **Theorem (proved):** continuous image of connected is connected. Proof: separation pulls back to separation of domain (preimages open, disjoint, nonempty by surjectivity onto image pieces...). Corollary: intervals in \(\mathbb{R}\) connected (usual topology) — proof via IVT (Vol. 11 proved IVT from completeness): if interval separated, sign function... Direct: suppose \([a,b]=U\cup V\) separation; IVT applied to a continuous \(f\)... Standard derivation: connectedness of intervals \(\iff\) IVT for all continuous real functions (both directions **sketch flagged**: interval disconnected \(\Rightarrow\) construct locally constant \(\pm1\) function violating IVT — construction given in exercises sketch).

:::figure connected-separated
Two disjoint open blobs: their union is disconnected. A separation is a global splitting, not merely "two pieces" (touching intervals \([0,1]\cup[1,2]\) is connected — point \(1\) joins them; neither piece open in union).
:::

### Worked example: \(f\) locally constant on connected \(\Rightarrow\) constant

Fibres \(f^{-1}(y)\) are open (preimage of singleton... needs Hausdorff codomain \(\mathbb{R}\): singleton closed?? Correct argument: sets \(\{x:f(x)<c\},\{x:f(x)>c\}\) open separation unless empty — IVT form. For locally constant \(f:X\to\mathbb{R}\) on connected \(X\): \(f(X)\) connected in \(\mathbb{R}\) \(\Rightarrow\) interval; locally constant image has no interval except point (each value neighbourhood constant) \(\Rightarrow\) singleton. **Proved** using intervals-connected (IVT).

## 7.2 Connected \(\ne\) path-connected (preview)

Path-connected \(\Rightarrow\) connected (**proved** Ch. 8). Converse false: topologist's sine curve closure (Ch. 8, **stated example**) is connected not path-connected. \(\mathbb{Q}\) totally disconnected flavour: between reals, irrationals separate (every separation... statement: connected subsets of \(\mathbb{Q}\) are singletons/empty — **stated** with IVT-gap argument sketch).

### Boundary cases and a second worked example

**Second worked example (union with common point, concretely).** \(A=[0,1]\), \(B=[1,2]\), union \([0,2]\) connected by Ex. 7.15: separation of union would put common point \(1\) in one piece, forcing the other interval (connected, meeting that piece at \(1\)) entirely into it, leaving other piece empty. Contrast \(A=[0,1]\), \(B=[2,3]\): no common point, union disconnected (7.G2). The common-point hypothesis is exactly what fails in the disconnected case.

**Boundary cases.** (i) Empty space and singleton connected vacuously. (ii) Connected \(\Rightarrow\) clopen sets trivial only; converse splitting needs separation construction (Ex. 7.18). (iii) \(\mathbb{Q}\) connected subsets are singletons (**stated** Ex. 7.19 totally disconnected — proof: two rationals separated by irrational cut trace). (iv) Closure of connected is connected (Ex. 7.16 **sketch**): e.g. \(\overline{(0,1)}=[0,1]\) connected, consistent.

### Guided practice

- **7.G1:** Prove continuous image of connected is connected (full preimage argument).
- **7.G2:** Show \([0,1]\cup[2,3]\) disconnected: separation \((-1,1.5)\cap X\), \((1.5,4)\cap X\).

## Chapter summary

Connectedness = no separation. Preserved by continuous maps (proved). Intervals are connected exactly via completeness/IVT. Connectedness is weaker than path-connectedness — the gap is Ch. 8.

## Independent exercises

### A. Fluency

- **7.01:** Is \((0,1)\cup(1,2)\) connected? Separation pieces.
- **7.02:** Is \(\{0\}\cup\{1\}\) (subspace \(\mathbb{R}\)) connected?
- **7.03:** Singleton and empty space connected? (Convention: nonempty separation needed — vacuous **proved** by definition chase.)
- **7.04:** \(S^1\) connected? (Image of \([0,1]\) under wrap, continuous image — yes.)
- **7.05:** Clopen sets in connected space: only \(\varnothing,X\). (Separation complement form.)
- **7.06:** Continuous \(f:\mathbb{R}\to\mathbb{R}\) with \(f(0)<0<f(1)\) has zero: IVT restated via connectedness.

### B. Understanding

- **7.07:** Prove continuous image theorem (reproduce 7.G1 with surjectivity onto image).
- **7.08:** \([0,1]\cup[1,2]=[0,2]\) connected despite "two pieces": neither piece open in whole. Explain separation definition's load.
- **7.09:** Prove: connected subsets of \(\mathbb{R}\) are intervals — both inclusions (intervals connected via IVT §7.1; a subset containing \(a<c\) but missing some \(b\in(a,c)\) is separated by the traces of \((-\infty,b),(b,\infty)\)).

### C. Error analysis

- **7.10:** Student: "disconnected iff it can be written as two nonempty sets." Correct: pieces must be *open in \(X\)* (equivalently clopen pieces / separation).
- **7.11:** Student: "connected \(\Rightarrow\) path-connected." Counterexample pointer Ch. 8 (topologist's sine curve **stated**).

### D. Applications

- **7.12:** IVT: \(f(x)=x^3- x-1\) root in \((1,2)\) signs... \(f(1)=-1,f(2)=5\) continuous image connected argument.
- **7.13:** Show any continuous \(f:S^1\to\{0,1\}\) (codomain discrete) must be constant (locally constant argument §7.1: fibres are clopen).
- **7.14:** \(\mathbb{Q}\) disconnected: \(X=(\mathbb{Q}\cap(-\infty,\sqrt2))\cup(\mathbb{Q}\cap(\sqrt2,\infty))\) separation.

### E. Transfer and review

- **7.15:** Union of connected sets with common point is connected (**proved**: separation would separate common point into one piece, other piece's points in other piece contradict connectedness of that set... reproduction required).
- **7.16:** Closure of connected is connected (**stated** with proof idea: separation of closure restricts to separation of set — flag sketch level).
- **7.17:** Prove \(f\) locally constant on \([0,1]\) \(\Rightarrow\) constant, by the §7.1 method (image is a connected subset of \(\mathbb{R}\)).
- **7.18:** \(X\) connected iff only clopen sets trivial. Prove (\(\Leftarrow\)): separation gives nontrivial clopen piece.

### F. Optional challenge

- **7.19:** Totally disconnected (**defined**): all connected components singletons. \(\mathbb{Q}\) (**stated** totally disconnected by 7.14-type separations at every irrational). Cantor set also totally disconnected (**stated**).
- **7.20:** Components: equivalence relation \(x\sim y\) iff in some connected subset; components are closed (**stated** for components in general spaces — proof via closure-connected 7.16 flagged). Path components in Ch. 8 finer.



---

# 8. Paths, Path-Connectedness, and Homotopy of Paths

**Starting point:** Connectedness (Ch. 7), products (Ch. 5).

**Destination:** Prove path-connected \(\Rightarrow\) connected, compute path-connected examples, introduce homotopy and its endpoint-fixed form.

## Readiness check

- **8.R1:** Path in \(X\) from \(a\) to \(b\): definition.
- **8.R2:** Path-connected implies connected (idea: image of \([0,1]\)).
- **8.R3:** Homotopy \(F:X\times I\to Y\): endpoints fixed means?

## 8.1 Paths and path-connectedness (proved implication)

Path: continuous \(\gamma:I\to X\). \(X\) **path-connected** if any two points joined by a path. **Theorem (proved):** path-connected \(\Rightarrow\) connected: fix \(x_0\); every point lies in path image \(\gamma([0,1])\) from \(x_0\), continuous image of connected interval, union with common point \(x_0\) connected (Ch. 7 Ex. 7.15).

### Worked example: \(\mathbb{R}^n\) path-connected

Segment \(\gamma(t)=(1-t)a+tb\) continuous (components polynomial) joins \(a,b\). Convex sets in \(\mathbb{R}^n\) path-connected by same formula (**proved** for convex subsets: segment stays inside by convexity definition).

:::figure path-homotopy
Two paths from \((0,1)\) to \((3,1)\) in the plane (bulging up/down, computed sine arcs) and a dashed intermediate path: preview of homotopy — paths deform into each other in a disk with endpoints fixed. In a disk this deformation exists; on a circle-hole complement it may not (Ch. 13).
:::

## 8.2 Homotopy

\(F:X\times I\to Y\) **homotopy** between \(f,g:X\to Y\) if \(F(x,0)=f(x),F(x,1)=g(x)\); **relative/endpoints fixed** if \(F(\text{basepoint},t)\) constant etc. For paths: homotopy rel \(\{0,1\}\) (`paths with same endpoints deforming`). Homotopic maps into \(Y\) from \(S^1\) previews \(\pi_1\) (Ch. 14).

**Topologist's sine curve (stated counterexample):** closure of \(\{(x,\sin(1/x)):0<x\le1\}\) in \(\mathbb{R}^2\) is connected (closure of connected graph, Ch. 7 Ex. 7.16 modulo sketch) but **not path-connected** (**stated**: no path joins a point on the \(y\)-axis segment to the graph — proof uses oscillation/continuity estimates, omitted and flagged). This is the standard proof converse fails.

:::figure wedge-circles
Wedge of two circles: path-connected (travel through wedge point), fundamental group computed in Ch. 14 (**stated** there as free group flavour — only \(\pi_1(S^1)\) needed here).
:::

### Boundary cases and a second worked example

**Second worked example (concatenation continuity at the joint, metric proof).** Paths \(\gamma,\delta\) in metric \(X\) with \(\gamma(1)=\delta(0)=p\). Concatenation \(\eta(t)=\gamma(2t)\) (\(t\le1/2\)), \(\delta(2t-1)\) (\(t\ge1/2\)). Continuity at \(t=1/2\): given \(\varepsilon\), continuity of \(\gamma\) gives \(s_1\) with \(d(\gamma(s),p)<\varepsilon\) for \(s\) near \(1\); similarly \(\delta\); take \(|t-1/2|<\min(s_1,s_2)/2\) — both halves within \(\varepsilon\) of \(p=\eta(1/2)\). **Proved** directly in metric spaces (pasting lemma in general spaces **stated** Ex. 8.17).

**Boundary cases.** (i) Path-connected \(\Rightarrow\) connected; converse fails (sine curve **stated**). (ii) \(\mathbb{R}^2\setminus\{0\}\) path-connected, \(\mathbb{R}\setminus\{0\}\) not (Ex. 8.04 dimension matters). (iii) Homotopy rel endpoints vs free: endpoint drift changes concatenation compatibility (§8 Ex. 8.09). (iv) Constant path joins point to itself in any space; discrete \(>1\)-point spaces have only constant paths (Ex. 8.18).

### Guided practice

- **8.G1:** Straight-line paths: show disk in \(\mathbb{R}^2\) path-connected.
- **8.G2:** \(S^1\) path-connected: arc parametrisation \(\gamma(t)=e^{2\pi it}\) (**stated** continuity from Vol. 14; joins points by subarcs — argument given, exponential continuity flagged stated).

## Chapter summary

Paths are maps from \(I\). Path-connected \(\Rightarrow\) connected (proved). Homotopy deforms paths/maps with endpoints controlled. Connected \(\not\Rightarrow\) path-connected: topologist's sine curve closure is the named counterexample (**stated** non-path-connectedness).

## Independent exercises

### A. Fluency

- **8.01:** Constant path at \(x_0\): formula.
- **8.02:** Concatenation of paths \(\gamma_1*\gamma_2\) (reparametrise halves): continuous at join? (Pasting lemma flavour — **stated** pasting for two closed pieces; check here directly by \(\varepsilon\)-\(\delta\) in metric case.)
- **8.03:** Reverse path \(\bar\gamma(t)=\gamma(1-t)\) continuous.
- **8.04:** \(\mathbb{R}^n\setminus\{0\}\) path-connected? (Go around in plane perpendicular... for \(n\ge2\) yes via semicircle; \(n=1\): no. Distinguish.)
- **8.05:** \((0,1)\cup(1,2)\) path-connected? (No: path image connected would cross \(1\).)
- **8.06:** Homotopy between constant path and itself trivial: \(F\) formula.

### B. Understanding

- **8.07:** Prove path-connected \(\Rightarrow\) connected (reproduce §8.1).
- **8.08:** Why does straight-line argument fail for non-convex sets (annulus segment may leave set)?
- **8.09:** Homotopy rel endpoints vs free homotopy: path from \(a\) to \(b\) deformed must keep endpoints fixed why for \(\pi_1\) (Ch. 14 preview).

### C. Error analysis

- **8.10:** Student: "connected \(\Rightarrow\) path-connected by definition chase." Refute with topologist's sine curve (**stated**).
- **8.11:** Student concatenates paths without endpoint matching condition \(\gamma_1(1)=\gamma_2(0)\). Correct precondition.

### D. Applications

- **8.12:** Star-shaped sets (segment from centre stays inside) path-connected — generalise convex proof.
- **8.13:** \(S^1\) minus a point path-connected (arc the short way / parametrise).
- **8.14:** Homotopy in disk: paths in Fig. path-homotopy are homotopic rel endpoints via straight-line homotopy \(F(x,t)\) linear interpolation — formula \( (1-t)\gamma_0+t\gamma_1\) stays in disk by convexity; endpoints fixed since formulas agree at ends.

### E. Transfer and review

- **8.15:** Continuous image of path-connected is path-connected (compose paths with \(f\)).
- **8.16:** Path components vs components: path component \(\subseteq\) component always; topologist's sine curve shows strict (**stated**).
- **8.17:** Pasting lemma (**stated**): continuous on each of two closed pieces agreeing on overlap \(\Rightarrow\) continuous on union. Used for concatenation; proof omitted (flagged).
- **8.18:** Show a discrete space with \(>1\) point is not path-connected (a path's image is connected; connected subsets of a discrete space are singletons).

### F. Optional challenge

- **8.19:** Contractible (**defined**): \(X\) homotopic to point (identity homotopic to constant); \(\mathbb{R}^n\) contractible via \(F(x,t)=(1-t)x\) (**proved here**). \(S^1\) not contractible (**stated**, \(\pi_1\) Ch. 14 gives proof route).
- **8.20:** Homotopy equivalence (**defined**): maps \(f,g\) with \(g\circ f\simeq\mathrm{id},\ f\circ g\simeq\mathrm{id}\). Disk \(\simeq\) point; \(S^1\) not (**stated** via \(\pi_1\)). Definitions only; invariants Ch. 14.



---

# 9. Compactness

**Starting point:** Open covers (Ch. 2), \(\mathbb{R}\) compactness preview (Vol. 11 Ch. 7).

**Destination:** Define compactness by covers, prove invariance under continuous maps and homeomorphisms, and use Heine–Borel in \(\mathbb{R}\) with honest proof status.

## Readiness check

- **9.R1:** Define open cover and compact space.
- **9.R2:** Finite space compact? Discrete infinite?
- **9.R3:** Continuous image of compact is compact (statement).

## 9.1 Covers and compactness (proved invariance)

\(X\) **compact** if every open cover has finite subcover. **Theorem (proved):** continuous image of compact is compact (pull back cover, finite subcover pushes forward); hence homeomorphic spaces share compactness; compact subsets of Hausdorff spaces are closed (proved Ch. 11 separation argument — forward reference; in Hausdorff/metric setting proved via points outside separated). Finite unions of compacts compact; closed subset of compact compact (**proved**: extend cover by complement).

:::figure compact-cover-2d
Closed rectangle covered by overlapping opens (schematic boxes): compactness says finitely many always suffice. Boxes drawn as rectangles covering the filled rectangle; the finiteness assertion is the theorem, picture illustrates the pattern.
:::

### Worked example: \((0,1)\) not compact

Cover \((1/n,1)\)-type as Vol. 11 Ex. 7.G2 generalised: \(U_k=(1/(k+2),2)\cap(0,1)\) covers; any finite subfamily misses points near \(0\). Hence not compact. \([0,1]\) compact: **Heine–Borel in \(\mathbb{R}\)** (Vol. 11 sketched bisection proof; here **cited as Vol. 11 Ch. 7 sketched theorem**, proof status inherited and flagged).

## 9.2 Heine–Borel and sequential compactness

**Heine–Borel for \(\mathbb{R}^n\) (stated; \(\mathbb{R}\) case sketched Vol. 11):** \(K\subseteq\mathbb{R}^n\) compact \(\iff\) closed and bounded. **Sequential compactness in metric spaces (stated):** compact \(\iff\) every sequence has convergent subsequence with limit in space (proof uses metric first-countability; **stated without proof** here though \(\mathbb{R}\) case is Bolzano–Weierstrass **sketched Vol. 11**).

Finite products of compacts compact (**proved** for metric/\(\mathbb{R}^n\) via Heine–Borel + sequences; general finite product proof via tube lemma **sketched in exercises**, flagged).

### Boundary cases and a second worked example

**Second worked example (finite subcover extraction, [0,1]).** Cover \([0,1]\) by \(U_n=(0,1+1/n)\) for \(n\ge1\) plus \((-1,1/2)\). Any finite subfamily: let \(N\) be largest index chosen; \(U_N\) alone covers \((0,1]\) (since \(1+1/N>1\)) — actually one set suffices here. Sharper example: cover by intervals \((k/2-0.6,k/2+0.6)\) stepping along \([0,3]\): finite subcover needs \(\approx4\) intervals, and compactness (Heine–Borel **sketched** Vol. 11) guarantees some finite choice works however fine the cover. The theorem's content is uniformity over all covers.

**Boundary cases.** (i) Finite spaces compact (Ex. 9.01). (ii) Open subset of compact need not be compact (\((0,1)\subset[0,1]\), Ex. 9.08). (iii) Compact \(\Rightarrow\) closed needs Hausdorff (Sierpiński finite compact non-closed singleton, Ex. 11.11). (iv) Product \([0,1]\times[0,1]\) compact by Heine–Borel \(\mathbb{R}^2\) (**stated**, Ex. 9.16).

### Guided practice

- **9.G1:** Prove continuous image of compact compact (full argument).
- **9.G2:** Show infinite discrete space not compact (cover by singletons).

## Chapter summary

Compactness = finite subcovers for all covers. Preserved by continuous images and homeomorphisms (proved). In \(\mathbb{R}^n\): closed+bounded (Heine–Borel **stated**, \(\mathbb{R}\) sketched earlier). Sequential compactness coincides in metric spaces (**stated**).

## Independent exercises

### A. Fluency

- **9.01:** Finite topological space compact? (Cover pick one per point... finite subcover = whole finite family of chosen opens, one per point.)
- **9.02:** \(S^1\) compact: continuous image of \([0,1]\) compact (9.G1).
- **9.03:** \([0,2]\) compact cite Heine–Borel \(\mathbb{R}\) (sketch status).
- **9.04:** \((0,1]\) compact? Cover argument / closedness in \(\mathbb{R}\).
- **9.05:** Closed subset of \([0,1]\) compact? (Closed in \(\mathbb{R}\)+bounded \(\Rightarrow\) HB; also closed-subset-of-compact general fact.)
- **9.06:** \(\mathbb{R}\) not compact: cover \((-n,n)\) has no finite subcover overshooting all...

### B. Understanding

- **9.07:** Prove continuous image compact (reproduce 9.G1).
- **9.08:** Open subset of compact need not be compact: \((0,1)\subseteq[0,1]\).
- **9.09:** Compact \(\Rightarrow\) bounded in \(\mathbb{R}^n\) (cover by balls \(B(0,n)\)): finite subcover gives bound. Converse needs closed.

### C. Error analysis

- **9.10:** Student: "one finite subcover for one cover \(\Rightarrow\) compact." Correct: must work for *every* cover.
- **9.11:** Student: "bounded \(\Rightarrow\) compact in \(\mathbb{R}\)." Refute \((0,1)\).

### D. Applications

- **9.12:** \([0,1]\not\cong(0,1)\): compactness invariant (Ch. 4 preview discharged: \([0,1]\) compact HB, \((0,1)\) not).
- **9.13:** \(f:[0,1]\to\mathbb{R}\) continuous bounded (compact image compact in \(\mathbb{R}\) hence bounded+closed... image compact \(\Rightarrow\) EVT attainment restated topologically).
- **9.14:** Finite union of compacts compact (cover restricts).

### E. Transfer and review

- **9.15:** Closed subset of compact is compact (**proved** sketch §9.1: add complement open to cover, drop it).
- **9.16:** \([0,1]\times[0,1]\) compact in \(\mathbb{R}^2\) via HB \(\mathbb{R}^2\) (**stated** HB; product finite case).
- **9.17:** Sequential compactness in metric spaces (**stated** equivalence §9.2): apply to \([0,1]^2\) sequences (coordinate BW subsequences diagonal — argument for this case given).
- **9.18:** Compact Hausdorff \(\Rightarrow\) every continuous real function attains max (EVT topological form: image compact in \(\mathbb{R}\) closed bounded, sup attained since compact contains... attainment: sup in image because image closed (compact in Hausdorff \(\mathbb{R}\)) — **proved with Ch. 11 closed fact flagged**).

### F. Optional challenge

- **9.19:** Tube lemma (**stated sketch**): compact slice product neighbourhoods — used for finite products of compacts in general spaces; state precisely, proof omitted (flagged). Finite products in metric/\(\mathbb{R}^n\) avoided needing it via HB.
- **9.20:** One-point compactification flavour (**stated**): \(\mathbb{R}\cup\{\infty\}\) reparametrised \(\cong S^1\) (**stated homeomorphism** via stereographic/angle — construction named, proof **stated**). Compactification makes non-compact spaces compact by adding point at infinity.



---

# 10. Compactness Criteria in Metric Spaces

**Starting point:** Compactness (Ch. 9), sequences (Vol. 11).

**Destination:** Use sequential compactness and total boundedness criteria in metric spaces, with proof-status discipline, and locate Heine–Borel's \(\mathbb{R}^n\) proof boundary.

## Readiness check

- **10.R1:** Sequentially compact (metric) definition.
- **10.R2:** Totally bounded definition.
- **10.R3:** \([0,1]\) in \(\mathbb{R}\): totally bounded? Complete? Compact?

## 10.1 Criteria (stated with \(\mathbb{R}^n\) working proofs)

**Theorems (stated without full proof in general metric spaces):** In a metric space, compact \(\iff\) complete + totally bounded \(\iff\) sequentially compact. This book **uses** the \(\mathbb{R}^n\) case via Heine–Borel (**stated** Ch. 9) and proves sequential compactness for closed bounded \(\mathbb{R}^n\) sets by coordinate Bolzano–Weierstrass + diagonal (**proved for \(\mathbb{R}^n\)** by iteration). General metric proof omitted — flagged, not smuggled.

**Totally bounded:** \(\forall\varepsilon>0\), finitely many \(\varepsilon\)-balls cover \(X\). **Complete:** every Cauchy sequence converges (metric definition, Vol. 11 Ch. 5 pattern, Ch. 16/Vol. 11 synthesis).

### Worked example: diagonal extraction in \(\mathbb{R}^2\)

Bounded sequence \((x_n,y_n)\): BW subsequence in first coordinate \(\to x^\ast\) (indices \(n_k\)); BW again on \((x_{n_k},y_{n_k})\) second coordinates \(\to y^\ast\) (sub-subsequence). Limit \((x^\ast,y^\ast)\); if set closed, limit in set. **Proved** given BW (Vol. 11 sketched). \(n\) coordinates iterate.

:::figure compact-cover-2d-b
Finite \(\varepsilon\)-balls covering a closed rectangle (totally bounded picture): compactness strengthens "finitely many at each scale" with completeness/limit-point control — in \(\mathbb{R}^n\) closed+bounded packages both.
:::

## 10.2 Limit-point compactness flavour

In metric/Hausdorff settings: compact \(\iff\) every infinite subset has a limit point in the set (**stated**). \(\mathbb{R}^n\) version via HB+sequences is the working form. Outside Hausdorff/metric, limit-point formulations diverge — Ch. 11 warnings.

### Boundary cases and a second worked example

**Second worked example (diagonal in \(\mathbb{R}^3\), three steps).** Bounded sequence \((x_n,y_n,z_n)\): BW subsequence \(n_k\) with \(x_{n_k}\to x^*\); BW on \(y_{n_k}\) gives sub-subsequence \(n_{k_j}\) with \(y\to y^*\) (and \(x\) still \(\to x^*\) as subsequence of convergent); repeat for \(z\). Final sub-subsequence converges in all coordinates \(\Rightarrow\) in \(\mathbb{R}^3\) (product/metric convergence). Closedness puts limit in the set. Each step is Bolzano–Weierstrass (**sketched** Vol. 11) — the diagonal bookkeeping is the only new content, fully **proved** here for \(\mathbb{R}^n\).

**Boundary cases.** (i) \(\mathbb{Q}\cap[0,1]\): totally bounded, incomplete, not compact. (ii) \(\mathbb{R}\): complete, not totally bounded, not compact. (iii) Finite metric spaces: all three properties hold (Ex. 10.01). (iv) Totally bounded/completeness are metric, not topological (Ex. 10.16 homeomorphism \(\mathbb{R}\cong(0,1)\)).

### Guided practice

- **10.G1:** \([0,1]\) totally bounded: cover by intervals length \(\varepsilon\) (finitely many). Complete as closed subset of \(\mathbb{R}\) (**stated** closed subsets of complete are complete — Vol. 11 Cauchy argument pattern, flagged).
- **10.G2:** \(\mathbb{Q}\cap[0,1]\) totally bounded but not complete (Cauchy rationals \(\to\sqrt2/2\)) \(\Rightarrow\) not compact — matches Vol. 11 Ch. 7.

## Chapter summary

Metric compactness = complete + totally bounded = sequential compactness (**stated generally**; \(\mathbb{R}^n\) sequential case proved by diagonal BW). Heine–Borel \(\mathbb{R}^n\) remains **stated**. Do not cite general metric criteria as proved here.

## Independent exercises

### A. Fluency

- **10.01:** Finite metric space totally bounded? Compact?
- **10.02:** \((0,1)\) totally bounded in \(\mathbb{R}\)? Complete? Compact?
- **10.03:** \(\varepsilon\)-net for \([0,1]\), \(\varepsilon=0.1\): how many balls radius \(0.1\) suffice (intervals)?
- **10.04:** Bounded in \(\mathbb{R}\) \(\Rightarrow\) totally bounded (cover segment by small intervals — argument).
- **10.05:** Closed bounded in \(\mathbb{R}^2\) sequentially compact (diagonal sketch reproduced).
- **10.06:** Cauchy sequence in compact metric converges (subsequence limit + Cauchy forces whole sequence — standard argument, **sketch**).

### B. Understanding

- **10.07:** Why completeness needed separately: \(\mathbb{Q}\cap[0,1]\) totally bounded, not compact.
- **10.08:** Why total boundedness needed: \(\mathbb{R}\) complete, not totally bounded, not compact.
- **10.09:** Diagonal argument: why subsequences of subsequences still converge in first coordinate (subsequence of convergent).

### C. Error analysis

- **10.10:** Student cites "compact \(\iff\) complete+totally bounded" as proved here. Correct status: **stated** for general metric; \(\mathbb{R}^n\) sequential proved, HB **stated**.
- **10.11:** Student: totally bounded \(\Rightarrow\) compact. Refute \(\mathbb{Q}\cap[0,1]\).

### D. Applications

- **10.12:** \(S^1\subseteq\mathbb{R}^2\) sequentially compact: bounded sequence, diagonal to limit, continuity of norm \(\Rightarrow\) limit on circle (**stated** norm continuity standard).
- **10.13:** Infinite discrete metric \(d=1\): not totally bounded for \(\varepsilon=1/2\) (balls singletons, infinitely many needed) \(\Rightarrow\) not compact.
- **10.14:** \([0,\infty)\) in \(\mathbb{R}\): complete (closed), not totally bounded, not compact.

### E. Transfer and review

- **10.15:** Prove bounded \(\Rightarrow\) totally bounded in \(\mathbb{R}\) (segment cover).
- **10.16:** Totally bounded is topological? No — metric property (homeomorphic \(\mathbb{R}\cong(0,1)\) totally bounded vs \(\mathbb{R}\) not under usual metrics — both? \((0,1)\) totally bounded, \(\mathbb{R}\) usual not: homeomorphic spaces differ \(\Rightarrow\) not topological invariant. Argue.)
- **10.17:** Sequential compactness + Hausdorff \(\Rightarrow\) compact in metric (**stated** equivalence, no new proof).
- **10.18:** Cantor-set diagonal flavour: nested intervals totally bounded+complete (**stated** compact by HB in \(\mathbb{R}\)).

### F. Optional challenge

- **10.19:** Arzelà–Ascoli (**stated without proof**): equicontinuous pointwise bounded sequence of functions on compact interval has uniformly convergent subsequence. State hypotheses precisely; used only as named criterion (proof beyond scope, flagged).
- **10.20:** \([0,1]\)-valued functions with sup metric: is the whole space compact? (No: \(x^n\) sequence no uniform subsequence to continuous limit — pointwise limit discontinuous; Arzelà–Ascoli hypotheses fail equicontinuity. Analysis only, flag.)



---

# 11. Hausdorff and Separation Axioms

**Starting point:** Compactness (Ch. 9), subspace/product (Ch. 5).

**Destination:** Define \(T_0,T_1,T_2\) (Hausdorff), prove compact subsets of Hausdorff spaces are closed, uniqueness of limits, and recognise standard non-Hausdorff warnings.

## Readiness check

- **11.R1:** Hausdorff (\(T_2\)) definition.
- **11.R2:** Metric spaces Hausdorff? (Balls of radius \(d(x,y)/3\).)
- **11.R3:** \(T_1\) vs \(T_2\) in one line each.

## 11.1 Separation axioms

\(T_0\): distinct points have a neighbourhood of one not containing other. \(T_1\): each point has neighbourhood excluding any given other point (equivalently singletons closed — **proved** below). \(T_2\)/Hausdorff: distinct points have *disjoint* neighbourhoods. \(T_2\Rightarrow T_1\Rightarrow T_0\) (proved by definitions). Metric \(\Rightarrow T_2\) (disjoint small balls). Regular/normal (**defined only**): further separation of points/closed sets by neighbourhoods — named, theory beyond scope except definition.

:::figure hausdorff-separation
Distinct points \(x,y\) with disjoint neighbourhoods \(U,V\): Hausdorff separates points simultaneously. Computed circles radius \(55\) centred \(200\) apart (disjoint since \(200>110\)).
:::

### Worked example: \(T_1\iff\) singletons closed

(\(\Rightarrow\)) For each \(y\ne x\) choose open \(U_y\ni x,\ y\notin U_y\); \(\bigcap_y U_y\)... complement of \(\{x\}\) is union of neighbourhoods of \(y\ne x\) excluding \(x\): open. (\(\Leftarrow\)) \(X\setminus\{y\}\) open neighbourhood of \(x\) excludes \(y\). **Proved.**

## 11.2 Consequences (proved)

- **Uniqueness of sequential limits** in Hausdorff spaces (disjoint neighbourhoods eventually-force both... proof: sequence converging to \(x\) and \(y\) has tail in both disjoint neighbourhoods, empty intersection contradiction — tail points exist).
- **Compact subsets of Hausdorff are closed (proved):** \(K\) compact, \(p\notin K\); for each \(k\in K\) disjoint \(U_k\ni p,V_k\ni k\); finitely many \(V_{k_i}\) cover \(K\); \(U=\bigcap U_{k_i}\) is neighbourhood of \(p\) missing \(K\); complement of \(K\) open.
- **Continuous maps to Hausdorff:** equalizer \(\{x:f(x)=g(x)\}\) closed (diagonal closed, Ch. 5 Ex. 5.05) — union of above.

:::figure line-with-two-origins
Line with two origins (schematic fork): points \(a,b\) over same location cannot be separated — every neighbourhoods of \(a,b\) share punctured-line points. Not Hausdorff; limits not unique. Drawing schematic; separation failure is the exact claim.
:::

### Boundary cases and a second worked example

**Second worked example (compact \(\Rightarrow\) closed, mechanism).** \(K=[0,1]\subseteq\mathbb{R}\), \(p=2\notin K\). For each \(k\in K\), disjoint intervals \(U_k\ni2\), \(V_k\ni k\) (e.g. \(U_k=(1.5,2.5)\) works for all \(k\) simultaneously here — metric shortcut). In general topology no uniform \(U_k\) exists; compactness extracts finitely many \(V_{k_i}\) covering \(K\), and \(U=\bigcap_{i\le n}U_{k_i}\) is the neighbourhood of \(p\) missing \(K\) (§11.2 **proved**). The finite intersection is open (T3) — compactness is used exactly once, to make it finite.

**Boundary cases.** (i) Cofinite: \(T_1\) not \(T_2\) (11.G1). (ii) Sierpiński: \(T_0\) not \(T_1\) (Ex. 11.03). (iii) Indiscrete \(>1\) point: not \(T_0\). (iv) Sequences converge to every point in cofinite topology if injective (Ex. 11.13 **proved**) — Hausdorff uniqueness is sharp.

### Guided practice

- **11.G1:** Cofinite topology infinite \(X\) is \(T_1\) not Hausdorff: singletons closed; any two nonempty opens intersect (complements finite, union... intersection complement finite union... nonempty if \(X\) infinite). Prove.
- **11.G2:** Indiscrete \(|X|>1\) is not \(T_0\).

## Chapter summary

\(T_2\Rightarrow T_1\Rightarrow T_0\). Hausdorff gives uniqueness of limits and compact\(\Rightarrow\)closed. Cofinite is \(T_1\) non-Hausdorff; line with two origins is the standard \(T_1\)-non-\(T_2\) doubling warning (**stated construction**, failure proved from neighbourhood description).

## Independent exercises

### A. Fluency

- **11.01:** Discrete space \(T_2\)? (Singletons disjoint neighbourhoods.)
- **11.02:** Particular point topology (Ch. 2 Ex. 2.13) \(T_0\)? (Points \(\ne p\): neighbourhoods all contain \(p\)... \(x\ne p\): open \(\{p,x\}\) contains \(x\) not... check separation one-way. State result with argument.)
- **11.03:** Sierpiński \(T_0\) not \(T_1\): \(\{1\}\) open, \(\{0\}\) not closed... verify singletons: \(\{0\}\) closed (complement \(\{1\}\) open), \(\{1\}\) not closed (complement \(\{0\}\) not open). Hence not \(T_1\).
- **11.04:** Metric space \(T_2\): balls radius \(d(x,y)/3\) disjoint (triangle).
- **11.05:** Subspace of Hausdorff is Hausdorff (trace disjoint neighbourhoods).
- **11.06:** Product of Hausdorff is Hausdorff (boxes).

### B. Understanding

- **11.07:** Prove compact \(K\) in Hausdorff \(X\) is closed (§11.2 reproduce).
- **11.08:** Prove limits unique in Hausdorff (sequences).
- **11.09:** Why cofinite infinite is \(T_1\) not \(T_2\) (11.G1 reproduce).

### C. Error analysis

- **11.10:** Student: "\(T_1\Rightarrow T_2\)." Refute cofinite.
- **11.11:** Student claims: "compact \(\Rightarrow\) closed always." Refute with a compact non-closed subset of a non-Hausdorff space (consider Sierpiński space, §2.1).

### D. Applications

- **11.12:** Equalizer closed: \(f,g:X\to\mathbb{R}\) continuous \(\Rightarrow\{f=g\}\) closed (Hausdorff diagonal argument or \(\varepsilon\) sign sets — give topological proof via \(h=f-g\) closed zero preimage).
- **11.13:** Convergent sequence in Hausdorff has at most one limit — apply (11.08) to metric vs cofinite (in cofinite infinite, sequence of distinct points converges to *every* point — **verify**: neighbourhoods cofinite contain all but finitely many terms... sequence injective \(\to\) every \(x\)? Given cofinite neighbourhood \(U\) of \(x\), terms outside \(U\) finite many indices... injective sequence hits complement finitely... tail in \(U\) after max index: converges to all points. Remarkable warning — prove.)
- **11.14:** \([0,1]\) in \(\mathbb{R}\) closed compact both; compactness+ Hausdorff consistency.

### E. Transfer and review

- **11.15:** \(T_2\Rightarrow T_1\Rightarrow T_0\) chain proved (definitions).
- **11.16:** Homeomorphisms preserve \(T_0/T_1/T_2\) (neighbourhoods transport).
- **11.17:** Continuous bijection from compact to Hausdorff is homeomorphism (**proved**: closed subsets compact \(\Rightarrow\) images closed \(\Rightarrow\) inverse continuous via closed preimages... reproduce: \(f\) closed map since closed \(C\subseteq\) compact domain compact image \(\Rightarrow\) closed in Hausdorff codomain; closed map + bijection \(\Rightarrow\) inverse continuous.)
- **11.18:** Regular (**defined**): point and closed set disjoint have disjoint neighbourhoods. Metric spaces regular (**stated** consequence of balls — proof sketch via distances to closed set, flagged).

### F. Optional challenge

- **11.19:** Normal (**defined**): disjoint closed sets separated. Metric spaces normal (**stated** Urysohn flavour — distance functions \(d(x,A)/(d(x,A)+d(x,B))\) continuous separate; formula proves metric normal here: **proved for metric** by formula check, exercises in Vol. 14 flavour... present formula argument as proved metric case).
- **11.20:** \(T_2\) not preserved by quotients (line with two origins **stated construction** Ch. 6): quotient of Hausdorff \(\mathbb{R}\)-doubling... state construction: take \(\mathbb{R}\sqcup\mathbb{R}\) identify \(x\sim x\) for \(x\ne0\), two zeros remain: neighbourhoods of either zero contain punctured interval pieces from both copies — cannot separate. **Stated construction with separation argument sketched.**



---

# 12. Function Spaces Briefly

**Starting point:** Products (Ch. 5), uniform convergence (Vol. 11 Ch. 15).

**Destination:** Put metrics/topologies on sets of functions, connect uniform convergence to topology, and state Arzelà–Ascoli honestly.

## Readiness check

- **12.R1:** Sup metric on bounded functions: formula.
- **12.R2:** Convergence in sup metric = uniform convergence? (Vol. 11.)
- **12.R3:** Pointwise topology basis flavour (finite point constraints).

## 12.1 Sup metric and uniform topology

\(C([0,1])\) bounded functions \(\mathbb{R}^{[0,1]}_{\text{bdd}}\) with \(d_\infty(f,g)=\sup_x|f(x)-g(x)|\) (finite by boundedness assumption): metric space; balls = uniform neighbourhoods. **Proved (Vol. 11 Ch. 15 sup criterion):** \(f_n\to f\) in \(d_\infty\) \(\iff\) uniformly. Continuous functions closed in sup metric within all bounded functions? Uniform limit of continuous is continuous (Vol. 11 proved) \(\Rightarrow C([0,1])\) closed subspace (**proved**).

:::figure curves-function-space
Functions \(\sin x\), \(\sin x+0.15\sin3x\), \(e^{-x}\) on \([0,3]\) as points of a function space: sup distance measures worst pointwise gap. Curves computed from formulas.
:::

## 12.2 Pointwise topology and compactness warnings

**Pointwise topology** on \(\mathbb{R}^X\): subbasis sets constraining finitely many coordinates (product topology, Ch. 5). Convergence = pointwise. \([0,1]^{[0,1]}\) with product topology compact (**stated** Tychonoff for this product, Ch. 9 Ex. 9.20 — flagged). Arzelà–Ascoli (**stated** Ch. 10): uniformly convergent subsequences need equicontinuity; \(x^n\) obstructs.

**Evaluation continuity:** in sup topology, \(\mathrm{ev}_x(f)=f(x)\) continuous (since \(|\mathrm{ev}_x(f)-\mathrm{ev}_x(g)|\le d_\infty\) — **proved**). In pointwise topology also continuous (subbasis). Joint continuity \(\mathrm{ev}(f,x)=f(x)\) on \(C\times X\) in sup topology (**stated** standard; proof via \(3\varepsilon\) — sketch in exercises).

### Boundary cases and a second worked example

**Second worked example (evaluation joint continuity, direct).** \((f,x)\mapsto f(x)\) on \(C([0,1])_{\sup}\times[0,1]\): \(|f(x)-f_0(x_0)|\le|f(x)-f_0(x)|+|f_0(x)-f_0(x_0)|\le d_\infty(f,f_0)+|f_0(x)-f_0(x_0)|\). Given \(\varepsilon\), take \(d_\infty<\varepsilon/2\) and \(|x-x_0|\) small for \(f_0\) within \(\varepsilon/2\) (continuity of the fixed \(f_0\)): total \(<\varepsilon\). **Proved** (Ex. 12.14 restated as worked example). Without sup topology (pointwise), joint continuity fails in general (**stated** flavour — pointwise topology controls finitely many points only).

**Boundary cases.** (i) \(d_\infty\) needs bounded functions (Ex. 12.11). (ii) \(C([0,1])\) sup-closed in bounded functions (uniform limits continuous). (iii) \(x^n\) obstructs compactness of \(C([0,1])\) (12.G2). (iv) Polynomials dense sup-norm (**stated** Weierstrass Ex. 12.06).

### Guided practice

- **12.G1:** \(d_\infty\) triangle inequality from sup properties (sup of sums \(\le\) sum sups).
- **12.G2:** Show \(f_n(x)=x^n\) has no uniformly convergent subsequence in \(C([0,1])\) (uniform limit continuous, pointwise limit discontinuous — Vol. 11 argument; subsequence pointwise limits coincide off \(x=1\)).

## Chapter summary

Function spaces inherit metric (sup/uniform) or product (pointwise) topologies. Uniform convergence is topological convergence in sup metric. Compactness of function families needs Arzelà–Ascoli equicontinuity (**stated**).

## Independent exercises

### A. Fluency

- **12.01:** \(d_\infty(\sin,\ \sin+0.15\sin3x)\) bound: \(\le0.15\).
- **12.02:** Bounded functions on \([0,1]\) complete in sup metric? (**Stated**: uniform limit of bounded functions bounded; Cauchy uniform \(\Rightarrow\) pointwise limit uniform (**sketch** Vol. 11).)
- **12.03:** Evaluation \(\mathrm{ev}_{1/2}\) continuous in sup metric.
- **12.04:** Pointwise convergence \(x^n\to1_{\{1\}}\) in product topology sense — discontinuous limit allowed.
- **12.05:** \(C([0,1])\) subspace of bounded functions: closed (§12.1).
- **12.06:** Polynomials dense in \(C([0,1])\) sup metric? Weierstrass (**stated without proof** Vol. 11 flag carried).

### B. Understanding

- **12.07:** Prove sup-metric convergence \(\iff\) uniform (Vol. 11 sup criterion restated).
- **12.08:** Why pointwise topology too weak for differentiation/integration continuity — examples \(x^n\) integrals... \(\int f_n\to\int f\) pointwise fails without domination (**stated** dominated convergence flavour beyond Riemann scope — flag Vol. 14/measure).
- **12.09:** Equicontinuity prevents \(x^n\) pathology near \(1\) in Arzelà–Ascoli (Ch. 10 stated).

### C. Error analysis

- **12.10:** Student: "pointwise bounded sequence has uniformly convergent subsequence." Refute \(x^n\).
- **12.11:** Student assumes \(d_\infty\) finite for unbounded functions. Correct: restrict to bounded or allow extended metric (\(\infty\) values) — theory choice flagged.

### D. Applications

- **12.12:** \(\sin(nx)/n\to0\) uniformly: \(d_\infty\le1/n\) (Vol. 11 Ex. 15.06 as function-space convergence).
- **12.13:** Tent spikes: pointwise \(0\), \(d_\infty=1\): no sup convergence (Vol. 11 Fig.).
- **12.14:** Joint evaluation sketch: \(|f(x)-g(x_0)|\le d_\infty(f,g)+|g(x)-g(x_0)|\): continuity of \(g\) controls second term (**sketch proved here** for sup topology \(\times\) interval).

### E. Transfer and review

- **12.15:** \(d_\infty\) is metric on bounded functions (12.G1 + definiteness: sup \(0\iff\) equal everywhere).
- **12.16:** Continuous maps into function space: \(t\mapsto f_t\) continuity in sup metric = uniform continuity in \((t,x)\) (**stated** equivalence flavour; one direction via joint evaluation).
- **12.17:** Compact-open topology (**named only**): topology on \(C(X,Y)\) for general \(X\) — definition beyond scope (**stated name**, sup metric is its metric-space avatar for compact \(X\) with metric \(Y\)... flag precision).
- **12.18:** \(C([0,1])\) not compact in sup metric (12.G2 sequence no convergent subsequence \(\Rightarrow\) not sequentially compact \(\Rightarrow\) not compact by stated metric equivalence Ch. 10).

### F. Optional challenge

- **12.19:** Arzelà–Ascoli restated (**stated**, Ch. 10): equicontinuous + pointwise bounded \(\Rightarrow\) every sequence has uniformly convergent subsequence (**stated without proof**).
- **12.20:** Banach-space preview (**named**): complete normed spaces, \(C([0,1])\) sup norm complete (**stated** here in metric language 12.02) — functional analysis named, not developed.



---

# 13. Homotopy

**Starting point:** Paths (Ch. 8), products (Ch. 5).

**Destination:** Define homotopy of maps, prove homotopy invariance of induced... (for endpoints: path classes preview), and compute contractible examples.

## Readiness check

- **13.R1:** Homotopy \(F\) between \(f,g:X\to Y\): definition.
- **13.R2:** Homotopic maps \(S^1\to\mathbb{R}\) constant? (IVT intuition.)
- **13.R3:** Identity on disk homotopic to constant (rel? free?).

## 13.1 Homotopy relation (proved properties)

Homotopy is an equivalence relation on maps \(X\to Y\) (**proved**: reflexivity constant in \(t\); symmetry \(F(x,1-t)\); transitivity by pasting \(t\)-halves — pasting lemma **stated** Ch. 8, transitivity modulo that lemma flagged). Constant maps: \(X\) **contractible** if \(\mathrm{id}_X\simeq\) constant (**defined** Ch. 8). Free vs pointed homotopies distinguished by basepoint behaviour.

### Worked example: disk contraction

\(F(x,t)=(1-t)x\) on unit disk \(D\): \(F(\cdot,0)=\mathrm{id}\), \(F(\cdot,1)=0\). Continuous (polynomial components). Disk contractible (**proved**). Straight-line homotopy between paths in convex sets (Ch. 8 Ex. 8.14) is the same formula.

:::figure disk-homotopy
Paths in a disk deform (linear homotopy) into each other rel endpoints — disk contractible intuition computed with sine-arc paths and linear interpolation staying in convex set.
:::

## 13.2 Homotopy invariance flavours

Maps \(S^1\to\mathbb{R}\) all null-homotopic (homotopic to constant): \(F(z,t)=t\cdot f(z)\) lands in \(\mathbb{R}\) (star-shaped/convex target) — **proved** for convex targets: any two maps into convex \(Y\subseteq\mathbb{R}^n\) homotopic via straight lines (formula \((1-t)f+tg\)). Circle-to-circle degree is *not* invariant-trivial: winding survives (Ch. 14 \(\pi_1(S^1)=\mathbb{Z}\) **sketched/stated**). Constant-speed intuition: homotopy cannot change winding number (**stated** preview; proof via lifting Ch. 15).

### Boundary cases and a second worked example

**Second worked example (transitivity pasting, metric version).** \(F\) homotopies \(f\simeq g\), \(G\) homotopies \(g\simeq h\). Define \(H(x,t)=F(x,2t)\) (\(t\le1/2\)), \(G(x,2t-1)\) (\(t\ge1/2\)): at \(t=1/2\) both equal \(g(x)\). Continuity at the seam \(X\times\{1/2\}\) in product topology: pasting lemma for two closed pieces \(X\times[0,1/2]\), \(X\times[1/2,1]\) (**stated** Ex. 8.17) gives continuity of \(H\). In metric \(X\times I\) the \(\varepsilon\)-\(\delta\) joint argument of Ch. 8 Ex. 8.02 adapts (**sketch**). Flagged dependency: transitivity modulo pasting (stated).

**Boundary cases.** (i) Homotopic maps can have different images (Ex. 13.10). (ii) \(S^1\) identity not null-homotopic (**stated**, Ch. 14 degree). (iii) Inclusion \(S^1\hookrightarrow\mathbb{R}^2\) null-homotopic in \(\mathbb{R}^2\) — codomain matters (Ex. 13.18 **proved** convex target). (iv) Free vs pointed homotopy: basepoint drift (Ex. 13.09).

### Guided practice

- **13.G1:** Prove symmetry/reflexivity of homotopy; transitivity modulo pasting (state where pasting used).
- **13.G2:** Any \(f:[0,1]\to\mathbb{R}^n\) homotopic to constant (convex target formula). Identity on \([0,1]\) too (contractible interval).

## Chapter summary

Homotopy = continuous deformation through maps. Equivalence relation modulo pasting (**stated lemma**). Convex targets kill homotopy information; circle targets preserve winding (next chapters).

## Independent exercises

### A. Fluency

- **13.01:** Constant homotopy \(F(x,t)=f(x)\): between what maps?
- **13.02:** \(F(x,t)=(1-t)f(x)+tg(x)\) in \(\mathbb{R}^n\): continuity components.
- **13.03:** Identity on \(S^1\) homotopic to constant? (Answer: no — **stated**, Ch. 14 \(\pi_1\) will distinguish; here only claim flagged.)
- **13.04:** Pointed homotopy: \(F(x_0,t)=y_0\) constant.
- **13.05:** Homotopy of paths rel endpoints in disk (8.14 restate as \(F\)).
- **13.06:** \(f\simeq g\Rightarrow f\circ h\simeq g\circ h\) and \(k\circ f\simeq k\circ g\) (composition respects homotopy — prove by composing \(F\)).

### B. Understanding

- **13.07:** Prove homotopy equivalence relation (13.G1 expand).
- **13.08:** Why pasting needed for transitivity ( \(t\)-intervals \([0,\tfrac12],[\tfrac12,1]\)).
- **13.09:** Contractible \(\Rightarrow\) \(\pi_1\) trivial preview: loops contract to constant via \(F\) (argument: loop \(\gamma\), \(F(\gamma(s),t)\) deformation to constant loop — endpoints? Basepoint may move in free contraction; pointed version needs care — flag distinction).

### C. Error analysis

- **13.10:** Student: "homotopic maps have same image." Refute: constant vs identity on interval (images differ: point vs interval), homotopic.
- **13.11:** Student assumes \(S^1\) identity null-homotopic "by shrinking circle to point in plane." Correct: shrinking in plane misses \(S^1\) (intermediate maps must land in \(S^1\)); in \(\mathbb{R}^2\) loops contract, in \(S^1\) winding obstructs (**stated**).

### D. Applications

- **13.12:** Retraction flavour: disk \(\to\) centre... deformation retraction of disk to point (13 worked example restated as homotopy).
- **13.13:** Maps \([0,1]\to S^1\) with endpoints \(1\): two paths (short/long way around) not homotopic rel endpoints in \(S^1\) (**stated** — lifting Ch. 15 distinguishes).
- **13.14:** Homotopy extension flavour warning: extending homotopies from subspaces needs cofibration hypotheses (**named only**, not used).

### E. Transfer and review

- **13.15:** Prove composition respects homotopy (13.06).
- **13.16:** Homotopic maps induce same map on \(\pi_1\)/connectedness invariants preview: \(f\simeq g\Rightarrow f(X),g(X)\) both... images both connected if \(X\) connected (trivially) — state precisely what homotopy preserves: path-connectedness of target pairs... honest limited claim: \(f\simeq g\Rightarrow\) for path-connected \(X\), \(f(x_0)\) and \(g(x_0)\) in same path component of \(Y\) (path \(t\mapsto F(x_0,t)\)). **Proved here.**
- **13.17:** Convex subsets of \(\mathbb{R}^n\) contractible (straight-line \(F\) to chosen centre).
- **13.18:** \(S^1\) viewed in \(\mathbb{R}^2\) (ambient contractible) vs intrinsic: inclusion null-homotopic as map into \(\mathbb{R}^2\) but identity on \(S^1\) not — codomain matters (13.11 restated formally).

### F. Optional challenge

- **13.19:** Homotopy equivalence (**defined** Ch. 8): disk \(\simeq\) point proved; \(S^1\not\simeq\) point **stated** via \(\pi_1\) (Ch. 14).
- **13.20:** Whitehead flavour (**named only**): weak homotopy equivalence inducing isomorphisms on all \(\pi_n\)... named, not used; \(\pi_1\) next chapter is the working invariant.



---

# 14. The Fundamental Group

**Starting point:** Homotopy rel endpoints (Ch. 13), paths (Ch. 8), groups (Vol. 8).

**Destination:** Define \(\pi_1(X,x_0)\), prove group structure modulo pasting lemma, compute contractible and circle cases with honest proof status.

## Readiness check

- **14.R1:** Loop at \(x_0\): path \(\gamma\) with \(\gamma(0)=\gamma(1)=x_0\).
- **14.R2:** Concatenation \(\gamma*\delta\) of loops: endpoints match.
- **14.R3:** Constant loop identity in \(\pi_1\)?

## 14.1 Definition and group operations

\(\pi_1(X,x_0)\) = rel-endpoint homotopy classes of loops at \(x_0\), operation concatenation \([\gamma][\delta]=[\gamma*\delta]\) (first \(\gamma\) then \(\delta\), Ch. 8 formula). **Proved modulo pasting lemma (stated Ch. 8):** well-defined (homotopies concatenate), associative (reparametrisation homotopy), identity constant loop, inverses reverse paths \(\bar\gamma\). Hence a group. (Associativity/identity computations use reparametrisation homotopies — **sketched**, pasting flagged.)

**Change of basepoint (stated):** path-connected \(X\): \(\pi_1\) groups at different points isomorphic (conjugation by path class — **stated**, proof omitted). Abelianity not general (wedge of circles nonabelian flavour **stated** Ch. 14 exercises).

### Worked example: interval and disk

\(\pi_1([0,1])\) trivial: any loop \(\gamma\) homotopic rel endpoints to constant via \(F(s,t)=(1-t)\gamma(s)\)? Endpoints: \(\gamma(0)=\gamma(1)=0\) say basepoint \(0\): \(F(0,t)=0,F(1,t)=0\) rel holds; \(F(\cdot,1)\) constant loop. **Proved** (convex/interval straight-line). Disk similarly trivial around centre (contractible, Ch. 13; pointed care: centre fixed by \(F(x,t)=(1-t)x\)). \(\mathbb{R}^n\) trivial \(\pi_1\) similarly.

:::figure wedge-two-circles
Wedge of two circles at a point: \(\pi_1\) is free group on two generators (**stated** — words in loop classes don't commute; proof via covering spaces Ch. 15 flavour, flagged stated).
:::

## 14.2 The circle: \(\pi_1(S^1)\cong\mathbb{Z}\) (sketched via covering)

**Statement:** \(\pi_1(S^1,1)\cong(\mathbb{Z},+)\) via winding/degree: loop class \(\mapsto\) lift endpoint integer (Ch. 15 covering \(\mathbb{R}\to S^1\)). **Proof status: sketched** — degree defined by lifting (existence of lifts **stated** covering homotopy lemma Ch. 15), homotopic loops have same lift endpoint (continuity/discreteness argument), concatenation adds integers (**sketched steps given**; full lifting lemma proof omitted, flagged). Degree \(n\) loop \(\gamma_n(t)=e^{2\pi int}\) has class \(n\): generator \(= [\gamma_1]\). Identity \(\mathrm{id}_{S^1}\) represents \(1\) (hence not null-homotopic, discharging Ch. 13 stated claim **modulo sketched \(\pi_1\)**).

### Boundary cases and a second worked example

**Second worked example (degree additivity on the nose for standard loops).** \(\gamma_n(t)=e^{2\pi int}\) round \(S^1\). Lift to \(\mathbb{R}\): \(\tilde\gamma_n(t)=nt\) starting \(0\), endpoint \(n\). Concatenation \(\gamma_n*\gamma_m\) lifts by concatenation of lifts (\(nt\) then \(m\)-speed second lap reparametrised), endpoint \(n+m\). Hence \([\gamma_n][\gamma_m]=[\gamma_{n+m}]\) **modulo sketched \(\pi_1\) framework** (lifting lemma **stated** Ch. 15): the standard loops already exhibit the \(\mathbb{Z}\) subgroup, and surjectivity onto \(\mathbb{Z}\) (every integer hit) is proved by these examples; injectivity (different degrees \(\Rightarrow\) different classes) is the sketched/stated half.

**Boundary cases.** (i) Backtracking loop \(\gamma*\bar\gamma\) class \(1\) (Ex. 14.01 **sketch**). (ii) Constant loop identity. (iii) Wedge nonabelian (**stated**) vs circle abelian (\(\mathbb{Z}\)). (iv) Simply connected = path-connected + trivial \(\pi_1\) (Ex. 14.18 definition).

### Guided practice

- **14.G1:** Constant loop is identity: \(\gamma*c\simeq\gamma\) reparametrisation sketch (speed pause homotopy — flagged routine).
- **14.G2:** \(\gamma_n*\gamma_m\simeq\gamma_{n+m}\) for circle loops (angle addition reparametrisation — direct parametrisation check).

## Chapter summary

\(\pi_1\) = loop classes under concatenation (group modulo pasting). Contractible spaces trivial (proved examples). Circle: \(\mathbb{Z}\) (**sketched** via covering lift; full lift lemma **stated** in Ch. 15). Wedge: free group (**stated**).

## Independent exercises

### A. Fluency

- **14.01:** Reverse loop class inverse: \([\gamma][\bar\gamma]=1\) (backtracking homotopy shrinks spike — **sketch**).
- **14.02:** Constant loop class in \(\pi_1(S^1)\): degree \(0\).
- **14.03:** \(\gamma_2\) twice around: class \(2\) stated via degree definition.
- **14.04:** \(\pi_1\) of point: trivial group (one loop).
- **14.05:** Loop vs path: \(\gamma_1*\gamma_1\) parametrisation speed.
- **14.06:** Basepoint change flavour: \(\pi_1(S^1)\) at \(-1\) also \(\mathbb{Z}\) (**stated** path-connected isomorphism).

### B. Understanding

- **14.07:** Where pasting lemma used in group axioms (well-definedness, associativity).
- **14.08:** Why rel-endpoint homotopy essential for group (free homotopy would identify different degrees? loops as free maps \(S^1\to S^1\)... basepoint drift changes concatenation compatibility).
- **14.09:** Degree homomorphism idea: lift endpoint integer additive under concatenation (**sketched** §14.2).

### C. Error analysis

- **14.10:** Student asserts \(\pi_1(S^1)\cong\mathbb{Z}\) fully proved here. Correct status: sketched + lifting lemma stated Ch. 15.
- **14.11:** Student: abelian always. Refute wedge (**stated** free group nonabelian).

### D. Applications

- **14.12:** No-retraction argument via \(\pi_1\) functoriality (**stated** in §14.1/Ex. 14.16 form: continuous \(f\) induces \(f_*:\pi_1(X)\to\pi_1(Y)\)): a retraction \(r:D^2\to S^1\) with \(r|_{S^1}=\mathrm{id}\) would factor \(\mathrm{id}_{\mathbb{Z}}\) through the trivial group \(\pi_1(D^2)=0\) — impossible. (Status: modulo the sketched \(\pi_1(S^1)\cong\mathbb{Z}\); full proof via Ch. 15 lifting.)
- **14.13:** Contractible \(\Rightarrow\pi_1\) trivial (pointed contraction care Ch. 13 Ex. 13.09 — disk/ \(\mathbb{R}^n\) examples proved; general pointed statement **stated with care flag**).
- **14.14:** \(\gamma_{-1}\) inverse of \(\gamma_1\) in \(\pi_1(S^1)\) (degrees add).

### E. Transfer and review

- **14.15:** Reparametrisation invariance: \([\gamma\circ\varphi]=[\gamma]\) for monotone \(\varphi:I\to I\) fixing endpoints (**stated**; linear reparametrisation homotopies sketch).
- **14.16:** Functoriality definition \(f_*[\gamma]=[f\circ\gamma]\); \(f_*\) homomorphism modulo pasting (flagged).
- **14.17:** \(\pi_1\) of disjoint union components: undefined/multi-point flavour — state per-component groups.
- **14.18:** Simply connected (**defined**): path-connected + \(\pi_1\) trivial. \(\mathbb{R}^n\), disk simply connected (examples proved/sketched as above).

### F. Optional challenge

- **14.19:** Van Kampen (**stated without proof**): \(\pi_1\) from open cover by simply connected pieces computes wedge free group. State hypotheses (open cover, path-connected intersections) — **stated theorem**, used nowhere as proved.
- **14.20:** Higher homotopy groups \(\pi_n\) (**named only**): spheres in higher dimensions — named, not developed.



---

# 15. Covering Spaces (Introduction)

**Starting point:** Fundamental group sketch (Ch. 14), products/quotients (Chs. 5–6).

**Destination:** Define covering maps, verify \(\mathbb{R}\to S^1\) and \(z\mapsto z^n\) on \(S^1\), state path-lifting, and connect lifts to \(\pi_1(S^1)\).

## Readiness check

- **15.R1:** Evenly covered neighbourhood definition.
- **15.R2:** \(p:\mathbb{R}\to S^1\), \(p(t)=e^{2\pi it}\): fibres?
- **15.R3:** Lift of a path: \(\tilde\gamma\) with \(p\circ\tilde\gamma=\gamma\).

## 15.1 Covering maps

\(p:E\to B\) is a **covering map** if every \(b\in B\) has neighbourhood \(U\) with \(p^{-1}(U)\) a disjoint union of open sets each mapped homeomorphically onto \(U\) (**evenly covered**). Covering maps are open/continuous (**stated** consequences: local homeomorphism — sheets). Fibres discrete in \(E\) (sheet separation).

:::figure covering-map
Covering \(p:S^1\to S^1\) wrapping three times (schematic — wrapping drawn compressed, caption flags it): each point below has three preimages (red dots shown for one fibre), small arcs map homeomorphically. The sheet count \(3\) is exact; drawing scale is schematic.
:::

### Worked example: \(\mathbb{R}\to S^1\) exponential covering

\(p(t)=e^{2\pi it}\) (continuous, **stated** Vol. 14). Fibre over \(1\): \(\mathbb{Z}\). Small arc \(U\) not containing antipode: preimage is disjoint union of intervals \((k-\delta,k+\delta)\)-preimages each mapping homeomorphically (angle chart) — verification sketch with angle intervals (**stated charts**, exponential local inverse). \(p\) is covering (**sketched verification** with stated exponential properties).

## 15.2 Path lifting (stated lemma) and \(\pi_1\)

**Path lifting lemma (stated without proof).** For covering \(p:E\to B\), path \(\gamma:I\to B\) and \(\tilde\gamma(0)\in p^{-1}(\gamma(0))\), exists unique lift \(\tilde\gamma:I\to E\). **Homotopy lifting (stated)** similarly for squares. Uniqueness via sheets/discreteness (**sketch idea**: lifts agree on open-closed sets... flagged). Application: loops in \(S^1\) lift to \(\mathbb{R}\); endpoint integer well-defined, homotopy-invariant (**sketched** Ch. 14 §14.2 using stated lemma): \(\pi_1(S^1)\cong\mathbb{Z}\) (**sketched theorem**, lemma **stated**).

\(p_n:S^1\to S^1\), \(p_n(z)=z^n\) is \(n\)-sheeted covering (**stated**; local homeomorphism away... everywhere local degree \(n\) — charts by roots, sketched claim).

### Boundary cases and a second worked example

**Second worked example (sheet neighbourhoods concretely).** \(p(t)=e^{2\pi it}\), \(U=S^1\setminus\{-1\}\) (arc \(-\pi<\theta<\pi\)). \(p^{-1}(U)=\bigcup_{k\in\mathbb{Z}}(k-\tfrac12,k+\tfrac12)\): disjoint open intervals, each mapped by \(p\) homeomorphically onto \(U\) (angle \(\theta=2\pi(t-k)\in(-\pi,\pi)\) is a homeomorphism of intervals — **sketched** with stated exponential properties). Sheets are indexed by \(\mathbb{Z}\); deck translations permute them (Ex. 15.16).

**Boundary cases.** (i) Identity covering 1-sheeted. (ii) \(p_n(z)=z^n\) \(n\)-sheeted (**stated**). (iii) Constant map not covering (Ex. 15.03 cardinality). (iv) Local homeomorphism \(\ne\) covering (Ex. 15.10 **stated warning**).

### Guided practice

- **15.G1:** Fibres of \(p(t)=e^{2\pi it}\): \(p^{-1}(e^{2\pi i\theta})=\theta+\mathbb{Z}\) (θ representative).
- **15.G2:** Lift of \(\gamma_1(t)=e^{2\pi it}\) starting at \(0\): \(\tilde\gamma(t)=t\); starting at \(k\): \(t+k\). Endpoint difference \(1\) = degree.

## Chapter summary

Coverings unwrap spaces sheet by sheet. \(\mathbb{R}\to S^1\) is the paradigm (**sketched** verification). Path lifting is **stated** and yields \(\pi_1(S^1)=\mathbb{Z}\) (**sketched**). No full covering-space classification is attempted.

## Independent exercises

### A. Fluency

- **15.01:** \(p^{-1}(1)\) for exponential cover.
- **15.02:** Is identity \(S^1\to S^1\) a covering? (1-sheeted: yes trivially.)
- **15.03:** Constant map \(S^1\to S^1\) covering? (Neighbours \(U\) small: preimage whole \(S^1\)... if \(b\) = value, every neighbourhood preimage is \(S^1\) mapping constantly, not homeomorphically onto \(U\) unless... not covering. Argue.)
- **15.04:** \(p_2(z)=z^2\) fibre over \(1\): \(\{1,-1\}\).
- **15.05:** Lift of constant loop at \(1\) starting \(0\) in \(\mathbb{R}\): constant \(0\); endpoint integer \(0\).
- **15.06:** Sheet neighbourhood: interval \((k,k+1)\)-type preimages of arc missing \(1\)... state arcs avoiding a point.

### B. Understanding

- **15.07:** State path lifting lemma precisely (existence+uniqueness, starting point in fibre).
- **15.08:** Why endpoint integer is homotopy invariant (homotopy lifting for square, endpoint varies continuously in discrete fibre \(\mathbb{Z}\) \(\Rightarrow\) constant — **sketched** using stated homotopy lifting).
- **15.09:** Covering maps are local homeomorphisms (sheets): consequence for lifts locally segments.

### C. Error analysis

- **15.10:** Student claims: "every surjective local homeomorphism is a covering." Refute: evenly covered neighbourhoods are a stronger global condition. Counterexample: \(p:(0,2)\sqcup\big((0,1)\cup(1,2)\big)\to(0,2)\) the identity on each piece. Then \(p\) is a surjective local homeomorphism (each piece is open in the disjoint union and \(p\) is a homeomorphism there), but no neighbourhood of \(1\) is evenly covered: fibres over \(x\ne1\) near \(1\) have two points (one per piece), while the fibre over \(1\) has one point (only the first piece contains \(1\)), and evenly covered neighbourhoods of a connected \(U\) have constant fibre cardinalities across sheets. Hence \(p\) is not a covering. (**Proved** by the fibre count.)
- **15.11:** Student lifts path starting at wrong fibre point claiming degree changes. Correct: degree = endpoint minus startpoint; start choice shifts both by same integer.

### D. Applications

- **15.12:** Degree of \(\gamma_n\) via lift \(t\mapsto nt\): endpoint \(n\).
- **15.13:** \(p_n\) covering (**stated** §15.2): fibres \(n\)th roots.
- **15.14:** No continuous section \(S^1\to\mathbb{R}\)... section of exponential: \(s\) with \(p\circ s=\mathrm{id}\): would give \(\pi_1\) splitting (**stated** impossibility via degree: lift identity loop... argument sketch: \(s\circ p\)... state conclusion **stated without full proof**).

### E. Transfer and review

- **15.15:** Uniqueness of lifts is part of the stated lifting lemma (§15.2): two lifts of the same path with the same starting point coincide. (No global injectivity claim for lifts is made: a lift need not be injective even when the path is, if sheets are revisited — state the uniqueness conclusion only.)
- **15.16:** Deck transformations flavour (**defined**): homeomorphisms \(h:E\to E\) with \(p\circ h=p\); integer translations deck \(\mathbb{R}\to S^1\). (**Defined** only.)
- **15.17:** Covering homotopy lemma (**stated**): lifts of homotopies rel start... state precisely.
- **15.18:** \(\mathbb{R}^n\to\) torus quotient covering flavour: \(\mathbb{R}^2\to T^2\) coordinate exponentials (**stated** covering, analogous to §15.1 sketch).

### F. Optional challenge

- **15.19:** Classification of coverings (**stated without proof**): connected coverings of \(B\) correspond to subgroups of \(\pi_1(B)\) (pointed). State correspondence; proof beyond scope flagged.
- **15.20:** Universal cover (**defined**): simply connected covering (if exists): \(\mathbb{R}\) covers \(S^1\); \(S^2\) simply connected (**stated** \(\pi_1(S^2)=0\) — proof via covering/Van Kampen beyond scope, flagged).



---

# 16. Classification of Surfaces, Pathologies, Applications

**Starting point:** Quotients (Ch. 6), connectedness/compactness (Chs. 7, 9), \(\pi_1\) (Ch. 14).

**Destination:** State classification of closed surfaces, survey pathological examples that break naive intuition, and name applications with proof status.

## Readiness check

- **16.R1:** Closed surface: compact, no boundary (defined flavour).
- **16.R2:** Torus vs sphere: \(\pi_1\) distinguishes? (Sphere trivial **stated**, torus \(\mathbb{Z}^2\) flavour **stated**.)
- **16.R3:** Pathological example warning from Ch. 8 (sine curve).

## 16.1 Classification (stated)

**Theorem (classification of closed connected surfaces — stated without proof).** Every closed connected surface is homeomorphic to exactly one of: \(S^2\); connected sum of \(g\ge1\) tori (orientable genus \(g\)); connected sum of \(k\ge1\) projective planes (nonorientable genus \(k\)). Connected sum (**defined** Ch. 6 gluing pattern, Fig. connected-sum schematic). Orientability (**defined flavour**): Möbius strip contained in surface \(\Rightarrow\) nonorientable; else orientable — precise definition via \(\pi_1\)/local homology beyond scope (**stated informal criterion**). Euler characteristic \(\chi=V-E+F\) distinguishes (**stated** invariant; computation for polygon gluings elementary and shown).

:::figure connected-sum
Connected sum schematic: remove a disk from each surface (white circles), glue boundary circles by a tube (red segment). Gluing pattern exact; shapes illustrative (spheres drawn).
:::

### Worked example: Euler characteristic of torus via square gluing

Square with opposite edges identified, one vertex class, two edge classes, one face: \(\chi=1-2+1=0\). Sphere: \(\chi=2\) (tetrahedron cell count \(V-E+F=4-6+4=2\)). Klein bottle (square one pair reversed — **named**, gluing described): \(\chi=0\), nonorientable, distinguished from torus by orientability (**stated invariant**). Computations are cell counts from gluings (**proved here** as arithmetic given cell structures; invariance of \(\chi\) under homeomorphism **stated**).

## 16.2 Pathologies and cautions

- **Topologist's sine curve:** connected not path-connected (**stated** Ch. 8).
- **Warsaw circle / pseudo-arc flavours (named only):** pathological continua — named, properties **stated** without construction.
- **Hawaiian earring:** countably many shrinking circles wedged: \(\pi_1\) huge (**stated**); path-connected, compact — warns \(\pi_1\) of wedge-like spaces subtle.
- **Line with two origins, cofinite limits:** Hausdorff failures (Ch. 11).
- **Sorgenfrey line:** finer topology, metric intuition fails (**stated** Ch. 1).

:::figure sorgenfrey-warning
Sorgenfrey basic neighbourhoods \([x,x+\varepsilon)\) (half-open intervals from points): topology finer than usual. Schematic intervals; basis verification in Ch. 3, non-metrisability **stated** Ch. 1.
:::

## 16.3 Applications (named, with status)

Jordan curve theorem (**stated without proof**: simple closed curve in plane separates plane into interior/exterior). Brouwer fixed point (**stated without proof**: continuous \(D^2\to D^2\) has fixed point; \(\pi_1\)/homology obstruction flavour). Configuration spaces / robotics (**named applications**). Hairy ball (**stated**: \(S^2\) has no nowhere-zero tangent vector field — manifolds beyond scope, named only).

### Boundary cases and a second worked example

**Second worked example (genus from \(\chi\), arithmetic).** Orientable genus \(g\): \(\chi=2-2g\) (**stated** formula from classification list). \(g=0\): sphere \(\chi=2\) ✓ tetrahedron count. \(g=1\): torus \(0\) ✓ square count. \(g=2\): double torus \(\chi=-2\) (connected sum formula \(0+0-2=-2\) **stated** Ex. 16.08 arithmetic). Nonorientable \(k\): \(\chi=2-k\): projective plane \(1\), Klein \(0\) (same \(\chi\) as torus but nonorientable — \(\chi\) alone does not classify; orientability invariant needed, **stated**).

**Boundary cases.** (i) Sphere simply connected (**stated** Ex. 15.20) distinguishes it before classification. (ii) Klein bottle \(\ne\) torus despite equal \(\chi\) (orientability). (iii) Möbius strip has boundary — not a closed surface, excluded from classification list (its double is Klein bottle flavour **stated**). (iv) Pathologies (sine curve, Sorgenfrey, Hawaiian earring) show classification hypotheses (manifold/local Euclidean) cannot be dropped: Hawaiian earring is compact path-connected but not a manifold (**stated**).

### Guided practice

- **16.G1:** \(\chi\) for sphere via octahedron cells \(6-12+8=2\). Torus via square (§16.1).
- **16.G2:** Klein bottle gluing words: square edges \(aba^{-1}b\) flavour — describe identification and orientability via Möbius loops (**stated criterion**).

## Chapter summary

Classification is **stated**: sphere, torus sums (orientable), projective-plane sums (nonorientable). \(\chi\) computes from gluings (**proved arithmetic**, invariance **stated**). Pathologies (sine curve, Hawaiian earring named, Sorgenfrey) limit picture-based intuition. Applications (Jordan, Brouwer, hairy ball flavour) are **stated**.

## Independent exercises

### A. Fluency

- **16.01:** \(\chi(S^2)\) via tetrahedron count.
- **16.02:** \(\chi(T^2)\) via square gluing (§16.1).
- **16.03:** Connected sum \(S^2\# S^2\cong S^2\) (**stated** classification consequence — gluing two spheres yields sphere picture).
- **16.04:** Projective plane: disk with antipodal boundary points identified (**stated construction**, cannot embed in \(\mathbb{R}^3\) without self-intersection — named).
- **16.05:** Möbius strip orientable? (No — one-sided.)
- **16.06:** Torus orientable? (Yes — two-sided, square gluing preserves orientation.)

### B. Understanding

- **16.07:** Why classification is stated not proved: polygon normal form (cutting along loops) proof is long; \(\pi_1\)/\(\chi\) invariants only distinguish listed models here.
- **16.08:** \(\chi\) additive under connected sum (**stated** formula \(\chi(A\# B)=\chi(A)+\chi(B)-2\); verify sphere/torus cases: \(2+2-2=2\), \(2+0-2=0\)).
- **16.09:** Pathologies list: which chapters proved what (§16.2 status recall).

### C. Error analysis

- **16.10:** Student cites classification as proved in this book. Correct status **stated**.
- **16.11:** Student computes \(\chi\) from a drawing count that is not a cell decomposition (counts vertices where edges cross incorrectly). Correct: \(\chi\) needs genuine cell structure of quotient.

### D. Applications

- **16.12:** Jordan curve (**stated**): circle separates plane; points inside/outside paths... state precisely, no proof.
- **16.13:** Brouwer (**stated**): no retraction \(D^2\to S^1\) reformulation equivalent flavour (retraction \(\Rightarrow\) \(\pi_1\) contradiction via functoriality **sketched** Ch. 14 — full equivalence **stated**).
- **16.14:** Coffee cup \(\cong\) torus topologically (**stated** classification/homeomorphism intuition — precise model depends on cup handle solid torus flavour, flagged informal).

### E. Transfer and review

- **16.15:** Genus from \(\chi\): orientable \(\chi=2-2g\) (**stated** formula from classification list): torus \(g=1\Rightarrow0\) ✓.
- **16.16:** Nonorientable \(\chi=2-k\) (**stated**): projective plane \(k=1\Rightarrow1\); Klein \(k=2\Rightarrow0\) ✓ (matches gluing count flavour).
- **16.17:** Hawaiian earring (**stated** \(\pi_1\) enormous) vs wedge of finitely many circles (free group): infinite wedge subtlety named.
- **16.18:** Synthesis map: list each chapter's proved vs stated headline results (one line each).

### F. Optional challenge

- **16.19:** Poincaré conjecture flavour (**named**): simply connected closed 3-manifold \(\cong S^3\) (Perelman, **stated named theorem**, proof far beyond scope). State precisely as named landmark.
- **16.20:** What is next (**named roadmap**): homology/cohomology (invariants beyond \(\pi_1\)), manifolds (local Euclidean + differentiability), differential topology — named directions, no claims proved.



---

# Quick Reference · Glossary and Symbols

## Core definitions

Topology \(\mathcal T\) on \(X\): \(\varnothing,X\in\mathcal T\); closed under arbitrary unions and finite intersections. \(f:X\to Y\) continuous iff \(f^{-1}(V)\) open for all open \(V\) (equivalently preimages of closed are closed). Homeomorphism: continuous bijection with continuous inverse.

Subspace: \(U\cap Y\). Product basis: \(U\times V\). Quotient: \(U\) open iff \(q^{-1}(U)\) open. Connected: no separation \(X=U\cup V\) disjoint nonempty opens. Path-connected: any two points joined by a path. Compact: every open cover has finite subcover. Hausdorff (T2): distinct points have disjoint neighbourhoods.

## Theorems: proof status

- **Proved here:** bases generate topologies; continuity criteria (preimage, composition, products, metric \(\varepsilon\)-\(\delta\) equivalence in metric spaces); subspace/product/quotient universal properties (stated as characterisations, directions proved); path-connected \(\Rightarrow\) connected; continuous image of connected/compact is connected/compact; IVT as connectedness of \(\mathbb{R}\); compact subsets of Hausdorff spaces closed; \([0,1]\) compact (Heine–Borel in \(\mathbb{R}\)); \(\pi_1\) of contractible spaces trivial (homotopy argument).
- **Sketched:** \(\pi_1(S^1)\cong\mathbb{Z}\) via covering/lifting idea (full lifting lemma flagged).
- **Stated without proof:** Heine–Borel \(\mathbb{R}^n\) full equivalence; classification of closed connected surfaces; invariance of domain; Jordan curve theorem (named in Ch. 16); Brouwer fixed point (named, Ch. 16 application flavour).

## Glossary

- **Basis / subbasis:** generating families; finite intersections of subbasis elements form a basis.
- **Homotopy:** continuous deformation \(F:X\times I\to Y\); relative endpoints for paths.
- **Fundamental group \(\pi_1(X,x_0)\):** homotopy classes of loops at \(x_0\) under concatenation.
- **Covering map:** evenly covered local homeomorphism; \(S^1\to S^1\), \(z\mapsto z^n\); \(\mathbb{R}\to S^1\).
- **Manifold (named):** locally Euclidean — classification context only.

## Symbols

\(\overline A\) closure; \(\operatorname{int}A\); \(\partial A\); \(X\setminus A\); \(f^{-1},f(A)\); \(X\times Y\); \(X/A\sim\); \(S^1,S^n\); \(I=[0,1]\); \(\pi_1(X,x_0)\).

## Proof-status labels used

- **Proved:** argument in chapter. **Sketched:** key idea, routine steps omitted and flagged.
- **Stated without proof:** hypotheses in full. **Schematic figure:** drawing illustrative; exact pattern in text.


---

# Worked Solutions


---

## Chapter 1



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


---

## Chapter 2



**2.R1** (T1)(T2)(T3) §2.1.

**2.R2** Both are topologies on any \(X\) (check axioms; power set: unions/intersections of subsets are subsets).

**2.R3** \(F\) closed iff \(X\setminus F\) open.

**2.G1** Opens: \(\varnothing,X\). Closeds: \(X,\varnothing\). \(\overline{\{a\}}=X\) (only closed superset). \(\operatorname{int}\{a\}=\varnothing\) (only open subset is \(\varnothing\)).

**2.G2** Complement of intersection = union of complements (open by T2); hence intersection closed.

**2.01** Opens: \(\varnothing,\{0\},\{1\},\{0,1\}\); closed under unions/intersections, topology.

**2.02** Closeds are \(\varnothing,\{0\},X\). \(\overline{\{0\}}=\{0\}\); \(\operatorname{int}\{0\}=\varnothing\) (no nonempty open inside; \(\{1\}\not\subseteq\{0\}\)).

**2.03** \(\{1\}\) not open (complement infinite); closed (complement cofinite? complement \(\mathbb{N}\setminus\{1\}\) has cofinite complement \(\{1\}\) finite — yes closed). \(\overline{\{1\}}=\{1\}\).

**2.04** \([0,1]\); \((0,1)\); \(\{0,1\}\).

**2.05** \(\varnothing^c=X\) open; \(X^c=\varnothing\) open; so both complements open \(\Rightarrow\) both closed, and both open by axioms.

**2.06** \(\bar A\cup\bar B\) closed containing \(A\cup B\); any closed containing union contains each, hence contains union of closures.

**2.07** §2.2: if some neighbourhood \(U\) of \(x\) misses \(A\), \(X\setminus U\) closed \(\supseteq A\), \(x\notin\) it, so \(x\notin\bar A\). Conversely if \(x\notin\bar A\), \(X\setminus\bar A\) is neighbourhood missing \(A\).

**2.08** Intersection \(\{0\}\) not open in \(\mathbb{R}\).

**2.09** In indiscrete space every neighbourhood of \(b\) is \(X\), which contains \(a\ne b\), so \(b\) is a limit point of \(\{a\}\) and \(\overline{\{a\}}=X\). General facts (proved from §2.2 characterisation): every limit point of \(A\) lies in \(\bar A\). Conversely, if \(x\in\bar A\setminus A\), every neighbourhood of \(x\) meets \(A\), and any meeting point is automatically \(\ne x\) (since \(x\notin A\)), so \(x\) is a limit point. Hence \(\bar A=A\cup\{\text{limit points of }A\}\) in every topological space. (Isolated points of \(A\) lie in \(A\) but are not limit points; the union still works.)

**2.10** \(\bigcap(-1/n,1/n)=\{0\}\) not open.

**2.11** Complement of open is closed, not necessarily open: \(\mathbb{R}\setminus(0,1)\) not open at \(0,1\).

**2.12** §2.1 reproduction.

**2.13** Opens containing \(p\) form topology (unions/intersections contain \(p\); plus \(\varnothing\)). Closed sets: sets not containing \(p\) (plus \(X\)). For \(x\ne p\): \(\overline{\{x\}}=\{x\}\)? Closed supersets of \(\{x\}\): \(\{x\}\) itself (doesn't contain \(p\)) is closed, so closure \(\{x\}\). \(\overline{\{p\}}=X\) (closed sets containing \(p\): only \(X\)).

**2.14** Every neighbourhood of any real contains rationals and irrationals (density, Vol. 11): \(\mathbb{Q}\) meets... \(\overline{\mathbb{Q}}=\mathbb{R}\); no neighbourhood of any point is inside \(\mathbb{Q}\): interior empty.

**2.15** \(\operatorname{int}A\cap\operatorname{int}B\) open inside \(A\cap B\) \(\Rightarrow\subseteq\); reverse: interior of intersection is open inside each \(\Rightarrow\) inside each interior. Union strict example as stated: \(\operatorname{int}((0,1)\cup[1,2))=(0,2)\supsetneq(0,1)\cup(1,2)\).

**2.16** Monotonicity from minimality/maximality definitions.

**2.17** \(\partial A=\bar A\cap\overline{A^c}=\varnothing\) iff no point in both closures... in \(\mathbb{R}\) connected preview: clopen sets are \(\varnothing,\mathbb{R}\) only (proved Ch. 7).

**2.18** Metric sequential closure (**stated**): in metric spaces \(x\in\bar A\) iff sequence in \(A\) converges to \(x\). Proof idea Ch. 1 Ex 1.15.

**2.19** Kuratowski (**stated** characterisation); verification: \(\bar\varnothing=\varnothing\) (intersection includes \(\varnothing\) closed); extensive/monotone/idempotent from definitions; finite unions §2.06.

**2.20** Example on \(X=\{1,2,3\}\): \(\mathcal T=\{\varnothing,X,\{1,2\},\{2,3\}\}\): (T1) ok, unions: \(\{1,2\}\cup\{2,3\}=X\) ok, but intersection \(\{2\}\notin\mathcal T\): (T3) fails while (T1)(T2) hold. Axioms independent in this sense.


---

## Chapter 3



**3.R1** Family \(\mathcal B\) of opens such that every open is a union of members.

**3.R2** §3.1 worked example (B2 via rational density).

**3.R3** Finite intersections of subbasis elements form basis of generated topology.

**3.G1** §3.1.

**3.G2** Finite intersection: \(\bigcap_i(a_i,\infty)=( \max a_i,\infty)\); similarly left rays; mixed: \((\max a,\min b)\) interval or empty. Unions of intervals = usual opens.

**3.01** B1 fails: points \(\le0\) or \(\ge2\) (e.g. \(0,3\)) in no basis element; union \(\ne\mathbb{R}\).

**3.02** Singletons cover; intersection point \(x\) has \(\{x\}\subseteq B_1\cap B_2\) when \(x\) in both (both must be \(\{x\}\)). B2 holds.

**3.03** Basis \(\{X\}\): unions are \(\varnothing,X\): indiscrete topology. (\(\varnothing\) as empty union.)

**3.04** B1 ok. B2: \(x\in B_1\cap B_2\) cofinite intersection is cofinite, itself a basis element containing \(x\). Holds.

**3.05** \(x\in[a_1,b_1)\cap[a_2,b_2)\Rightarrow x\ge\max a_i\); take \([\max a_i,\min b_i)\) contains \(x\) inside intersection. B2 formal check holds — topology properties beyond are Ch. 16 stated claims.

**3.06** Lower topology: opens are \(\varnothing\) and unions of \((a,\infty)\), i.e. sets of form \((a,\infty)\) (union of rays is ray with inf endpoint). Not usual topology, not Hausdorff (points cannot be separated by rays containing... \(x<y\): any ray containing \(x\) contains \(y\)). Verify separation failure in Ch. 11.

**3.07** Unions: union of unions is union. Intersection: \(( \bigcup\mathcal B_i)\cap(\bigcup\mathcal C_j)=\bigcup_{ij}(B_i\cap C_j)\); each \(B_i\cap C_j\) is union of basis elements by B2 (pointwise: each \(x\) in intersection lies in some basis element inside). Hence open. \(\varnothing,X\) ok.

**3.08** Topology allows only finite intersections (T3); arbitrary intersections of opens need not be open (§2 Ex. 2.08). Subbasis generation must respect that: finite intersections first, then arbitrary unions.

**3.09** Second-countable = topology has countable basis. \(\mathbb{R}\): rational intervals countable basis. Discrete \(X\) uncountable: singletons must all be open unions... any basis must contain each singleton essentially (only way to get \(\{x\}\) as union of basis elements inside it forces \(\{x\}\in\mathcal B\) up to...): uncountable basis needed. Hence not second-countable.

**3.10** Cover \(\ne\) basis: B2 fails at \(1.5\) as stated; \((1,2)\) cannot be expressed... correct refutation.

**3.11** Correct order: finite intersections \(\to\) basis \(\to\) arbitrary unions \(\to\) topology. Unions only would miss intersections like \((a,b)=(a,\infty)\cap(-\infty,b)\) from two-sided subbasis.

**3.12** Boxes \(U_1\times V_1,\ U_2\times V_2\): point \((x,y)\) in intersection \(\Rightarrow\) \(x\in U_1\cap U_2\): interval basis gives small interval; similarly \(y\); product box inside intersection. B2 holds.

**3.13** Irrational-endpoint intervals: B2 via density of irrationals between reals (complement of countable \(\mathbb{Q}\)... density: any interval contains irrational — Vol. 11 density arguments adapted; **sketch flagged** for rationals-inside-irrational-endpoint choice).

**3.14** Ray \((a,\infty)\ni0.5\Rightarrow a<0.5\Rightarrow\) contains \(2\notin(0,1)\). Unions of rays containing \(0.5\) all exceed \((0,1)\). So \((0,1)\) not in generated topology.

**3.15** Each neighbourhood of \(x\) contains an open interval \((x-\delta,x+\delta)\), hence rational interval \((p,q)\ni x\) inside it (choose rationals). Local base property.

**3.16** By construction generated topology = unions of basis elements; basis elements are unions (single) hence open.

**3.17** \(B_1\cap B_2=\bigcup\{B_3: B_3\subseteq B_1\cap B_2\}\) by B2 pointwise coverage; induction for finitely many.

**3.18** Order topology on \(\mathbb{R}\) = usual (intervals (a,b) + rays generate) — **stated** identification, generation argument as in 3.G2.

**3.19** Coarsest (**stated**): any topology containing \(\mathcal B\) contains all unions of \(\mathcal B\), hence contains generated topology. Flagged as stated (proof is one line but presented as remark).

**3.20** Lindelöf (**stated without proof**): second-countable spaces are Lindelöf (every open cover has countable subcover). \(\mathbb{R}\) second-countable \(\Rightarrow\) Lindelöf. Not used as proved lemma later without flag.


---

## Chapter 4



**4.R1** Preimages of opens are open.

**4.R2** Constant map sends open interval to singleton, not open. (Also \(\sin\) image issues.) Correct focus: preimages.

**4.R3** Bijective with both directions continuous.

**4.G1** \(f^{-1}(X\setminus V)=X\setminus f^{-1}(V)\); closed \(F=V^c\): \(f^{-1}(F)=(f^{-1}V)^c\) closed iff \(f^{-1}V\) open.

**4.G2** \(x^3\) continuous (polynomial), bijective, inverse cube root continuous on \(\mathbb{R}\) (Vol. 11 standard: \(t\mapsto t^{1/3}\) continuous **stated**). Homeomorphism.

**4.01** Discrete\(\to\)usual identity: continuous (preimages usual-open \(\subseteq\) all sets). Reverse: preimage \(\{0\}\) not usual-open: discontinuous. Not homeomorphism.

**4.02** \(f^{-1}(V)\) is \(X\) if const value in \(V\), else \(\varnothing\): both open. Always continuous.

**4.03** Preimage of interval \((a,b)\) under \(x^2\) is union of intervals (solve inequalities) — open; basis criterion extends. Or cite Vol. 11 continuity + §4.1 equivalence. **Proved via equivalence** is the honest route here.

**4.04** Inclusion continuous (subspace preimages). Not open map: \([0,b)=[0,1]\cap[0,b)\) open in \([0,1]\) maps to \([0,b)\) not open in \(\mathbb{R}\).

**4.05** If \(x\in\bar A\), every neighbourhood meets \(A\); continuity (closed preimage form) gives \(f(x)\in\overline{f(A)}\). (Proof Ch. 9-style; statement reproduced.)

**4.06** \(\pi_2^{-1}(a,b)=\mathbb{R}\times(a,b)\) open.

**4.07** \((g\circ f)^{-1}(V)=f^{-1}(g^{-1}(V))\): open composed.

**4.08** Any open \(V=\bigcup B_i\) (basis); \(f^{-1}(V)=\bigcup f^{-1}(B_i)\) open if each piece open.

**4.09** Discrete/usual identity ( §4.1) and wrap \([0,2\pi)\to S^1\) (**stated** continuity of exponential wrap from Vol. 14 preview — inverse discontinuous at \((1,0)\) because points approaching from below in angle approach \(0\) preimage vs \(2\pi^-\): sequential form in metric spaces). Both continuous bijections, neither homeomorphism.

**4.10** Constant map refutation as stated; correct preservation is preimages.

**4.11** Need \(f^{-1}\) continuous separately; counterexamples 4.09 show insufficiency.

**4.12** \(f^{-1}=f\), continuous on \(\mathbb{R}\setminus\{0\}\) (Vol. 11), respects domain: homeomorphism of the punctured line to itself.

**4.13** **Stated** standard homeomorphism; topological conclusion \(\mathbb{R}\cong(-\pi/2,\pi/2)\) used in Ch. 1 completeness warning.

**4.14** Components \(t,\ t^2\) continuous \(\Rightarrow F\) continuous into product (§4.2 criterion).

**4.15** §4.1 both directions with balls.

**4.16** Forward proved via closed preimages; converse (\(f(\bar A)\subseteq\overline{f(A)}\ \forall A\Rightarrow\) continuous) **stated** (standard; complements argument omitted — flagged).

**4.17** Continuous on compact \([0,1]\) bounded by EVT (Vol. 11 proved). Topological compactness proof Ch. 9.

**4.18** Metric sequential \(\iff\) continuous (**stated** for metric spaces, first-countability key; general topological spaces sequential continuity weaker — warning).

**4.19** Compactness topological invariant (**preview stated**, proved Ch. 9): \([0,1]\) compact, \([0,1)\) not (open cover by \([0,1-1/n)\)...), hence not homeomorphic. Full proof Ch. 9.

**4.20** Invariance of domain (**stated without proof**): if \(U\subseteq\mathbb{R}^n\) open and \(f:U\to\mathbb{R}^n\) injective continuous, then \(f(U)\) open. Corollary \(\mathbb{R}^n\not\cong\mathbb{R}^m\) for \(n\ne m\) (**stated corollary**, uses homology in standard proofs — flagged deep).


---

## Chapter 5



**5.R1** \(\{U\cap Y\}\).

**5.R2** \(U\times V\), \(U,V\) open in factors.

**5.R3** Yes (§5.2, Ch. 4).

**5.G1** \(\{1/n:n\ge N\}\cup\{0\}=Y\cap(-\delta,1/N+\delta)\) small... it equals \(Y\cap[0,1/N)\) which is \(Y\cap(-1,1/N)\) trace: open in \(Y\). Closed: complement in \(Y\) is finite set of isolated points, open in \(Y\). Both — the set is clopen in \(Y\).

**5.G2** Off-diagonal \((a,b),a<b\): box \((a-\delta,a+\delta)\times(b-\delta,b+\delta)\) with \(\delta<(b-a)/2\) misses diagonal. Complement open \(\Rightarrow\) diagonal closed.

**5.01** As corrected in statement: \([0,1/2)=[0,1]\cap(-1,1/2)\) open in \(Y\), not open in \(\mathbb{R}\) (endpoint \(0\)).

**5.02** Yes, product basis element.

**5.03** Boxes and \(d_\infty\)-balls interlace (Ch. 1): same topology as Euclidean too. **Proved via ball-box inclusions.**

**5.04** \(B_Y(y,r)=\{y'\in Y:d(y',y)<r\}=B_X\cap Y\) by definition.

**5.05** Hausdorff separation (Ch. 11 definition preview): \(x\ne y\) have disjoint \(U,V\); box \(U\times V\) misses diagonal. Complement of diagonal open \(\Rightarrow\) closed. **Statement proved modulo Ch. 11 definition**, flagged forward reference.

**5.06** Discrete subspace: isolate each \(1/n\) with small interval avoiding other points and \(0\) (choose \(\delta<\min(1/n-1/(n+1),1/(n-1)-1/n)\)-type). All singletons open \(\Rightarrow\) discrete.

**5.07** Traces: \(\bigcup(U_i\cap Y)=(\bigcup U_i)\cap Y\); \((U\cap Y)\cap(V\cap Y)=(U\cap V)\cap Y\). Topology axioms inherit.

**5.08** Ch. 4 §4.2: \(f^{-1}(U\times V)=\pi_1^{-1}U\cap\pi_2^{-1}V\) open; components are \(\pi_i\circ f\). Both directions via basis criterion.

**5.09** Discrete\(\times\)discrete: singletons \(\{(x,y)\}=\{x\}\times\{y\}\) open basis \(\Rightarrow\) discrete. If \(Y\) non-discrete: singleton \(\{(x,y)\}\) would need \(V\ni y\) open with... product singleton open iff both singletons open in factors (boxes inside singleton force factors singletons) — hence not discrete. (Argument sketched with box inclusion.)

**5.10** Refutation as stated.

**5.11** Basis boxes require \(U,V\) open in factors; arbitrary subsets \(U\times V\) need not be open (e.g. \(\mathbb{Q}\times\mathbb{R}\)).

**5.12** Components continuous (Vol. 11) \(\Rightarrow\) \(f\) continuous (Prop. §5.2).

**5.13** Trace of open disk/box on axis is interval: usual topology on \(\mathbb{R}\) identified with axis.

**5.14** Graph closed (**sketch**): map \(\Phi(x,y)=(x,f(x))\)... precise: graph \(=F^{-1}(\Delta)\) where \(F:\mathbb{R}^2\to\mathbb{R}^2,\ (x,y)\mapsto(f(x),y)\) continuous (components), \(\Delta\) closed (5.G2), preimage closed. **Proof given; diagonal fact proved here.** Flagged only for forward use.

**5.15** \((U\cap Y)\cap Z=U\cap Z\) traces compose.

**5.16** \((U_1\cap Y_1)\times(U_2\cap Y_2)=(U_1\times U_2)\cap(Y_1\times Y_2)\): bases coincide.

**5.17** \(\pi_1^{-1}(U)=U\times Y\) basis-union open. Open map: \(\pi_1(U\times V)=U\) for nonempty \(V\); general open is union of boxes \(\Rightarrow\) image union of opens. **Proved.**

**5.18** Preimage under restriction = trace intersect preimage in \(X\): open intersect \(Y\).

**5.19** Box vs product (**stated distinction**): box topology on infinite products requires all factors open-nontrivial; product topology only finitely many restrictions. Finite case (this book): identical. Flagged.

**5.20** Tychonoff (**stated without proof**); finite case proved Ch. 9. Infinite case needs choice — do not cite as elementary.


---

## Chapter 6



**6.R1** \(q^{-1}(U)\) open in \(X\).

**6.R2** Continuous by definition of the quotient topology: \(U\) open in \(Y\) iff \(q^{-1}(U)\) open in \(X\), i.e. exactly continuity of \(q\). Open/closed map: not automatic (Ex. 6.01).

**6.R3** Wrap interval ends together.

**6.G1** \(q^{-1}(U)\) is always saturated (union of classes: if \(x\in q^{-1}U\) and \(x\sim y\) then \([y]=[x]\in U\)). Condition restated.

**6.G2** Neighbourhood of wedge point \([p]\): contains \(q\) of neighbourhoods in each circle around chosen points, joined at point; sets away from wedge are intervals in one circle.

**6.01** \(q\) surjective by construction (\(Y\) classes). Open map: generally false — quotient topology only guarantees saturated preimage criterion; images of opens are saturated but need not have open preimage... precise caution: \(q(U)\) open iff \(q^{-1}q(U)\) open; for arbitrary open \(U\) this saturation may fail openness. Stated honestly without false example claim.

**6.02** Yes: every subset's preimage (subset of discrete \(X\)) open \(\Rightarrow\) quotient discrete.

**6.03** Singleton space, only topology.

**6.04** \(q=\mathrm{id}\) essentially: \(q^{-1}(U)=U\): same topology.

**6.05** 6.G2.

**6.06** Yes: same identification \(0\sim1\), rest singleton classes: circle quotient.

**6.07** Preimages preserve \(\varnothing,X\), unions, finite intersections; transfer to \(Y\) via saturated sets.

**6.08** \(f\) continuous \(\iff\) for open \(W\), \(f^{-1}(W)\) open in \(Y\) iff \(q^{-1}f^{-1}(W)=(f\circ q)^{-1}(W)\) open in \(X\) iff \(f\circ q\) continuous.

**6.09** Neighbourhood of glued point contains \((1-\delta,1]\cup[0,\delta)\) pieces: two half-neighbourhoods from opposite ends — invisible in subspace topology of interval alone.

**6.10** Correct criterion §6.1; image condition is strictly stronger/different.

**6.11** One-sidedness: normal direction reverses after loop (identification with twist); path in strip return flipped — argument via gluing rule, picture schematic (§6.2 caption).

**6.12** **Stated identifications**, flagged; not proved here: \(D^2/(\partial D^2\text{ collapsed})\cong S^2\) (pinching the boundary of a disk to a point closes it into a sphere), while the cone on \(S^1\) (cylinder \(S^1\times[0,1]\) with \(S^1\times\{1\}\) collapsed) is \(D^2\).

**6.13** Gluing at matching endpoint with interval topologies agrees with \([0,2]\) subspace topology (neighbourhoods at seam are unions of half-intervals = intervals): **proved by trace/box check sketch**.

**6.14** **Stated without proof** homotopy/quotient identification \(S^2/(N\sim S)\simeq S^2\vee S^1\) in flavour; flagged as named, no proof claimed.

**6.15** Universal property §6.08.

**6.16** Line with two origins (**stated example**, detailed Ch. 11): quotient-type doubling of origin destroys Hausdorffness. Warning: quotients can collapse separation.

**6.17** Complement dual of open criterion: \(q^{-1}(Y\setminus F)=X\setminus q^{-1}(F)\).

**6.18** Saturated open combining ends: \(q^{-1}(U)=(1-\delta,1]\cup[0,\delta)\)-type saturated open set in \([0,1]\) pieces.

**6.19** Classification (**stated**, Ch. 16 full statement).

**6.20** Suspension definition: \((X\times\{0\})/(X\times0\text{ one class})\), similarly top; **stated construction** only.


---

## Chapter 7



**7.R1** §7.1.

**7.R2** No: irrational cut separates (7.14).

**7.R3** §7.1 theorem.

**7.G1** Suppose \(f(X)=U\cup V\) disjoint nonempty opens in \(f(X)\). Preimages \(f^{-1}(U),f^{-1}(V)\) open in \(X\), disjoint, cover \(X\), nonempty (surjectivity onto image). Separation of \(X\), contradiction.

**7.G2** Intersections with \(X\) give disjoint nonempty relatively open pieces covering \(X\).

**7.01** No: \((0,1),(1,2)\) themselves separation.

**7.02** No: singletons open in subspace (discrete 2-point): separation.

**7.03** Yes vacuously: no separation into two nonempty pieces exists (space has \(<2\) points worth of nonempty disjoint opens covering...). Convention standard.

**7.04** Yes: continuous wrap image of interval \([0,1]\) connected (7.G1 + intervals connected via IVT).

**7.05** Nontrivial clopen \(A\): \(A, X\setminus A\) separation. Contrapositive gives claim.

**7.06** Image \(f([0,1])\) connected subset of \(\mathbb{R}\) containing negative and positive values \(\Rightarrow\) contains \(0\) (intervals connected characterisation via IVT, Vol. 11).

**7.07** 7.G1 reproduced.

**7.08** \([0,1]\) is not open in \([0,2]\) (point \(1\) neighbourhood spills), similarly \([1,2]\); separation requires *open* pieces.

**7.09** Connected subsets of \(\mathbb{R}\) are intervals (**stated**): (\(\supseteq\)) intervals connected proved via IVT; (\(\subseteq\)) if \(a,c\) in set, \(b\) between missing \(\Rightarrow\) separation by \((-\infty,b),(b,\infty)\) traces — this direction is actually elementary and given here; combined statement flagged with this proof. (Honest: both directions now available; label upgraded to proved-by-parts.)

**7.10** Correct definition §7.1.

**7.11** Ch. 8 stated counterexample; do not assert proof here.

**7.12** Signs + IVT/connected image.

**7.13** Codomain discrete \(\{0,1\}\): fibres open in \(S^1\) (preimages of open singletons); connected \(\Rightarrow\) one fibre empty... both fibres clopen partition \(\Rightarrow\) constant. **Proved.**

**7.14** Traces of \((-\infty,\sqrt2),(\sqrt2,\infty)\) disjoint open cover \(\mathbb{Q}\) (no rationals equal \(\sqrt2\), Vol. 11 Ex. 2.19).

**7.15** Suppose union \(A\) separated \(U\cup V\); common point \(p\in U\) say; any other set \(A_i\) meets \(U\) (at \(p\)) and is connected, so \(A_i\subseteq U\) (else separation restricts); all points in \(U\), \(V\) empty contradiction.

**7.16** Closure connected (**sketch**): separation of \(\bar A\) by relatively open \(U,V\) restricts to separation of \(A\) (nonempty since \(A\) meets both closures pieces...). Key steps given, density details flagged.

**7.17** §7.1: image connected in \(\mathbb{R}\) = interval; locally constant: image points isolated in image \(\Rightarrow\) interval is point. Formal: if \(f(a)\ne f(b)\), IVT-type intermediate value (image interval) gives value \(w\) between, fibre neighbourhood constant \(w\) near preimage point contradicts intermediate... **Sketch with IVT core proved in Vol. 11.**

**7.18** Both directions §7.05+separation gives clopen piece \(U\) (complement \(V\) open \(\Rightarrow U\) closed, and \(U\) open by separation).

**7.19** Definitions as stated; \(\mathbb{Q}\) totally disconnected (**stated** via irrational cuts everywhere); Cantor set (**stated**, removed intervals separate points — reference Vol. 11 Ch. 7).

**7.20** Components defined; closedness **stated** (via 7.16 closure-connected: component's closure connected containing it must equal it maximality — actually this proves closedness given 7.16; label: proved modulo 7.16 sketch, flagged).


---

## Chapter 8



**8.R1** Continuous \(\gamma:I\to X\), \(\gamma(0)=a,\gamma(1)=b\).

**8.R2** Path image connected containing both points; union over paths from basepoint connected.

**8.R3** \(F\) constant on basepoint \(\times I\) (resp. endpoints).

**8.G1** Segments in convex disk (§8.1).

**8.G2** Points \(e^{i\theta_1},e^{i\theta_2}\): subarc \(t\mapsto e^{i((1-t)\theta_1+t\theta_2)}\) with chosen representatives joins them; continuity **stated** from Vol. 14 exponential. Path-connected.

**8.01** \(\gamma(t)\equiv x_0\).

**8.02** Define \(\gamma(2t)\) first half, \(\gamma(2t-1)\) second; at \(t=1/2\) both equal matching endpoint; continuity at join in metric spaces by \(\varepsilon\)-\(\delta\) gluing (or pasting lemma **stated** 8.17).

**8.03** Composition with \(t\mapsto1-t\) continuous.

**8.04** \(n\ge2\): given \(a,b\ne0\), segment may pass through \(0\) if antipodal; detour via semicircle in plane spanned (or point off line): path-connected (construction sketch; \(n=2\) explicit semicircle argument). \(n=1\): \(\mathbb{R}\setminus0\) disconnected, not path-connected.

**8.05** No: path image in \(X\) connected (Ch. 7) \(\subseteq(0,1)\cup(1,2)\) containing points both sides would be separation... path from left side to right side image connected subset meeting both opens of separation of \(X\) — contradiction.

**8.06** \(F(x,t)\equiv x_0\).

**8.07** §8.1 reproduce.

**8.08** Segment between two points of non-convex set exits set (annulus opposite points segment through hole).

**8.09** Fixed endpoints keep loops loops at basepoint in \(\pi_1\); free homotopy would allow basepoint drift changing group structure (Ch. 14).

**8.10** Sine curve counterexample (**stated** proof omitted §8.2).

**8.11** Matching condition necessary for well-defined join value/continuity statement.

**8.12** Segments from centre \(c\): \(a\to c\to b\) concatenation path-connected.

**8.13** \(S^1\setminus\{p\}\) homeomorphic to open interval flavour (arc): points joined by subarc avoiding \(p\) (choose arc not passing \(p\)). Path-connected.

**8.14** Linear interpolation formula stays in convex disk, continuous (components), endpoints: \(\gamma_0(0)=\gamma_1(0)\), etc., so \(F\) rel endpoints. **Proved here.**

**8.15** \(f\circ\gamma\) path in image.

**8.16** Inclusion: path image connected containing endpoints \(\Rightarrow\) same component (Ch. 7). Strictness sine curve **stated**.

**8.17** Pasting (**stated without proof** in this book; hypotheses: two closed pieces, continuity on each, agreement).

**8.18** Path image connected in discrete space \(\Rightarrow\) singleton (connected subsets of discrete are singletons: separation by singleton traces) \(\Rightarrow\) endpoints equal; \(>1\) point space not path-connected.

**8.19** Contractible def.; \(\mathbb{R}^n\) via \(F(x,t)=(1-t)x\) continuous (polynomial components), \(F(x,0)=x,F(x,1)=0\): identity homotopic to constant. \(S^1\) non-contractible **stated** (Ch. 14 \(\pi_1\) obstruction).

**8.20** Homotopy equivalence definitions as stated; disk/point **proved** by 8.19 pattern (disk convex contraction to centre); \(S^1\) claim **stated**.


---

## Chapter 9



**9.R1** §9.1.

**9.R2** Finite: yes. Infinite discrete: no (singleton cover).

**9.R3** §9.1 theorem.

**9.G1** Given cover \(\mathcal V\) of \(f(X)\), \(\{f^{-1}(V)\}\) covers \(X\); finite subcover \(f^{-1}(V_{i_1}),\dots\); corresponding \(V_{i_k}\) cover \(f(X)\).

**9.G2** Singletons open discrete; finite subfamily covers only finitely many points of infinite set.

**9.01** Yes: for each point choose one cover set containing it; finitely many points \(\Rightarrow\) finite subcover.

**9.02** \([0,1]\) compact (HB \(\mathbb{R}\), sketched status) + continuous wrap (**stated** map) \(\Rightarrow\) \(S^1\) compact.

**9.03** Closed+bounded in \(\mathbb{R}\) \(\Rightarrow\) compact by HB (Vol. 11 sketch).

**9.04** No: not closed in \(\mathbb{R}\) (\(0\) limit point missing); cover as \((0,1)\) argument adapted.

**9.05** Yes both routes (HB directly; closed subset of compact generally).

**9.06** Cover \(\{(-n,n)\}\): any finite subfamily bounded by max \(n\), misses large points.

**9.07** 9.G1.

**9.08** \((0,1)\) open subset of compact \([0,1]\), not compact (Ex. 9.04 pattern).

**9.09** Finite subcover from balls \(B(0,n)\) all \(n\): largest radius bounds set. Converse fails \((0,1)\) open bounded.

**9.10** Quantifier: \(\forall\) covers \(\exists\) finite subcover. One cover insufficient.

**9.11** \((0,1)\) bounded not compact; closed also needed.

**9.12** Homeomorphism preserves compactness both ways (continuous images): would imply \((0,1)\) compact, contradiction.

**9.13** Image of compact \([0,1]\) under continuous \(f\) compact in \(\mathbb{R}\); compact subsets of \(\mathbb{R}\) bounded (9.09) — hence \(f\) bounded. Attainment is EVT Vol. 11.

**9.14** Restrict cover to each piece, finite subcovers union finite.

**9.15** §9.1 sketch reproduced: cover \(\mathcal U\) of closed \(K\subseteq X\) compact; \(\mathcal U\cup\{X\setminus K\}\) covers \(X\); finite subcover; discard \(X\setminus K\) if present (it covers no points of \(K\)).

**9.16** \([0,1]^2\) closed+bounded in \(\mathbb{R}^2\) \(\Rightarrow\) compact by HB \(\mathbb{R}^2\) (**stated**).

**9.17** Coordinate subsequences: BW in each coordinate + diagonal extraction (two-step subsequence) converges in square; limit in square since closed. This proves sequential compactness for this case; general metric equivalence **stated** §9.2.

**9.18** Image \(f(K)\) compact in \(\mathbb{R}\) (Hausdorff) \(\Rightarrow\) closed (Ch. 11 theorem, flagged) \(+\) bounded \(\Rightarrow\) sup of image belongs to image (closed set containing... sup is limit of image points, closed \(\Rightarrow\) in image — sequential argument in \(\mathbb{R}\)). Attainment **proved modulo flagged Ch. 11 fact**.

**9.19** Tube lemma (**stated sketch**): if \(N\) open in \(X\times Y\), \(X\) compact, \(X\times\{y_0\}\subseteq N\), then \(\exists\) neighbourhood \(V\) of \(y_0\) with \(X\times V\subseteq N\). Proof omitted (flagged); finite-product compactness general case uses it.

**9.20** One-point compactification (**stated**): \(\mathbb{R}\cup\{\infty\}\) with neighbourhoods of \(\infty\) = complements of compact sets is compact Hausdorff \(\cong S^1\) via explicit angle map (**stated homeomorphism**, construction 1-point flavour named).


---

## Chapter 10



**10.R1** Every sequence has subsequence converging in space.

**10.R2** Finite \(\varepsilon\)-ball covers for all \(\varepsilon>0\).

**10.R3** All three yes in \(\mathbb{R}\).

**10.G1** Intervals of length \(<\varepsilon\) finite cover \([0,1]\); closed in complete \(\mathbb{R}\) \(\Rightarrow\) complete (**stated** closed-subset fact).

**10.G2** Bounded interval cover argument; Cauchy rationals to irrational: not complete; hence not compact by stated criteria / HB (not closed in \(\mathbb{R}\)).

**10.01** Finite metric: balls of any \(\varepsilon\) — finitely many singletons cover (balls radius small are singletons or finite cover trivially): totally bounded; complete (Cauchy eventually constant? In finite metric min distance \(>0\) off diagonal \(\Rightarrow\) Cauchy eventually constant \(\Rightarrow\) converges): compact.

**10.02** Totally bounded (subset of \([0,1]\) cover traces); not complete (\(1/n\) Cauchy \(\to0\notin\)); not compact.

**10.03** Open balls of radius \(0.1\) are intervals of radius \(0.1\) (length \(0.2\)), so centres must be spaced \(<0.2\) apart: e.g. centres \(0.05,0.24,0.43,0.62,0.81,0.98\) — six open balls \((-0.05,0.15),(0.14,0.34),(0.33,0.53),(0.52,0.72),(0.71,0.91),(0.88,1.08)\) cover \([0,1]\) (overlaps are essential: spacing exactly \(0.2\) would leave the shared endpoints uncovered, since balls are open).

**10.04** Segment \([a,b]\) cover by \(n\) intervals length \(<\varepsilon\) for \(n>(b-a)/\varepsilon\).

**10.05** §10.1 diagonal reproduced for \(\mathbb{R}^2\); \(\mathbb{R}^n\) iterate.

**10.06** Compact \(\Rightarrow\) subsequence \(\to L\); Cauchy + subsequence \(\Rightarrow\) whole \(\to L\) (Vol. 11 pattern: \(|x_n-L|\le|x_n-x_{n_k}|+|x_{n_k}-L|\)). **Sketch given; standard.**

**10.07** \(\mathbb{Q}\cap[0,1]\) example.

**10.08** \(\mathbb{R}\) example: balls radius \(1\) centres must be \(1\)-separated infinitely many points needed.

**10.09** Subsequence of convergent sequence converges same limit (Vol. 11 Ch. 5 proved).

**10.10** Status correction §10.1.

**10.11** \(\mathbb{Q}\cap[0,1]\) refutation.

**10.12** Diagonal limit \(L\) with \(\|L\|=\lim\|p_{n_k}\|=1\) (norm continuity **stated** standard): \(L\in S^1\) closed anyway.

**10.13** \(\varepsilon=1/2\) balls are singletons; infinite space needs infinitely many.

**10.14** Closed in \(\mathbb{R}\) complete; points \(n\in\mathbb{N}\) pairwise distance \(\ge1\): \(\varepsilon=1/2\) balls need infinitely many centres essentially (each ball contains at most one integer): not TB.

**10.15** 10.04 argument (segment).

**10.16** \(\mathbb{R}\) usual not TB (10.14 pattern on whole line); \((0,1)\) TB and homeomorphic (tan, **stated** Ch. 4): TB not homeomorphism-invariant. Completeness likewise (Ch. 1).

**10.17** Restated (**stated** equivalence §10.1).

**10.18** Cantor set closed bounded in \(\mathbb{R}\) \(\Rightarrow\) compact HB (Vol. 11 status); TB via interval covers.

**10.19** Arzelà–Ascoli (**stated without proof**): \(f_n\) on compact interval, pointwise bounded, equicontinuous \(\Rightarrow\) uniformly convergent subsequence. Hypotheses must be checked before citing; proof beyond scope flagged.

**10.20** Space of \([0,1]\)-valued functions sup metric not compact: \(f_n(x)=x^n\) has no uniform convergent subsequence (any uniform limit continuous; pointwise limit discontinuous on \([0,1]\); uniform subsequence would force...). Equicontinuity fails near \(1\). Analysis uses Ch. 15 Vol. 11 facts + stated AA contrapositive flavour — flagged as application sketch.


---

## Chapter 11



**11.R1** Disjoint neighbourhoods.

**11.R2** Yes: balls radius \(d/3\).

**11.R3** \(T_1\): each point has neighbourhood missing given other; \(T_2\): simultaneous disjoint neighbourhoods.

**11.G1** Singletons closed in cofinite (\(T_1\) by §11.1 criterion). Two nonempty opens \(U,V\): complements finite \(\Rightarrow X\setminus(U\cap V)\) finite; if intersection empty then \(X\) finite union of two finites, contradiction infinite. Not Hausdorff.

**11.G2** Distinct points: only neighbourhood \(X\) contains both; no neighbourhood of one excludes other.

**11.01** Yes: \(\{x\},\{y\}\) disjoint opens.

**11.02** Particular point topology (\(p\) distinguished; nonempty opens are exactly sets containing \(p\)). \(T_0\): for distinct \(x,y\ne p\), the open \(\{p,x\}\) contains \(x\) but not \(y\); for the pair \((p,x)\), the open \(\{p\}\) contains \(p\) but not \(x\). Hence \(T_0\). Not \(T_1\): \(\{p\}\) is not closed, since its complement \(X\setminus\{p\}\) is nonempty and does not contain \(p\), so is not open. (For \(x\ne p\), \(\{x\}\) *is* closed: its complement contains \(p\), hence is open.) Result: \(T_0\) but not \(T_1\).

**11.03** As stated: \(\{0\}\) closed because complement \(\{1\}\) open; \(\{1\}\) complement \(\{0\}\) not open: not all singletons closed, not \(T_1\) by criterion. \(T_0\): open \(\{1\}\) contains \(1\) not \(0\). Sierpiński \(T_0\setminus T_1\).

**11.04** \(B(x,d/3),B(y,d/3)\) disjoint: common point \(z\) gives \(d(x,y)\le d(x,z)+d(z,y)<2d/3\), contradiction.

**11.05** Intersect disjoint ambient neighbourhoods with subspace.

**11.06** Boxes \(U_1\times V_1, U_2\times V_2\) shrink factors separately via Hausdorff in each coordinate: choose \(U_i\) disjoint around differing first coordinates or second... if points differ in a coordinate separate there, other factor \(X\). Disjoint boxes.

**11.07** §11.2.

**11.08** Tail in disjoint neighbourhoods of distinct limits impossible (tail nonempty).

**11.09** 11.G1.

**11.10** Cofinite refutation.

**11.11** Sierpiński \(\{1\}\): finite hence compact; not closed. Compact\(\Rightarrow\)closed needs Hausdorff.

**11.12** \(h=f-g\) continuous into \(\mathbb{R}\); \(\{0\}\) closed; preimage closed (Ch. 4 criterion).

**11.13** Cofinite convergence to all points: injective sequence \((x_n)\): neighbourhood \(U\) cofinite complement \(F\) finite; indices with \(x_n\in F\) finite (injectivity: each value once, finitely many values); beyond max such index all terms in \(U\). Hence converges to every \(x\). Non-uniqueness without Hausdorff exhibited.

**11.14** Direct HB/T2 facts consistent.

**11.15** \(T_2\): disjoint \(U\ni x,V\ni y\): \(U\) neighbourhood of \(x\) missing \(y\): \(T_1\). \(T_1\Rightarrow T_0\): neighbourhood of \(x\) missing \(y\) separates pair one-way.

**11.16** Transport neighbourhoods via homeomorphism both ways.

**11.17** Closed \(C\subseteq X\) compact domain \(\Rightarrow C\) compact (9.15) \(\Rightarrow f(C)\) compact in Hausdorff \(Y\) \(\Rightarrow\) closed (§11.2). Bijective closed map: \((f^{-1})^{-1}(C)=f(C)\) closed for all closed \(C\) \(\Rightarrow f^{-1}\) continuous (closed-preimage criterion Ch. 4). **Proved here.**

**11.18** Regular defined; metric regular **sketch**: \(p\notin F\) closed: \(r=d(p,F)>0\) (positive since complement open ball... infimum of distances \(>0\) because ball around \(p\) lies in open complement) — disjoint balls separate. Flagged infimum detail.

**11.19** Normal defined; metric normal **proved** by Urysohn distance formula: \(u(x)=d(x,A)/(d(x,A)+d(x,B))\) continuous (distances to sets continuous **stated standard** — \(|d(x,A)-d(y,A)|\le d(x,y)\) Lipschitz, proof one line), \(u=0\) on \(A\), \(1\) on \(B\); preimages of disjoint intervals separate. Denominator \(>0\) by disjoint closed. **Metric case proved modulo stated Lipschitz-of-distance fact.**

**11.20** Line with two origins (**stated construction**, §11.2 figure): neighbourhood of either origin contains \((-\delta,0)\cup(0,\delta)\)-identified punctured pieces from both copies, intersects every neighbourhood of other origin. Separation argument from construction description — flagged **stated example**.


---

## Chapter 12



**12.R1** \(\sup_x|f(x)-g(x)|\).

**12.R2** Yes (Vol. 11 §15.1).

**12.R3** Finite coordinate constraints (product subbasis).

**12.G1** \(|f(x)-h(x)|\le|f-g|+|g-h|\le d(f,g)+d(g,h)\) pointwise; sup LHS \(\le\) RHS. Definiteness/symmetry routine.

**12.G2** Any subsequence \(x^{n_k}\) pointwise \(\to0\) (\(x<1\)), \(1\) at \(1\); uniform limit must equal pointwise limit (uniform \(\Rightarrow\) pointwise), discontinuous, contradicting continuity of uniform limit of continuous (Vol. 11 15.07). Hence no uniformly convergent subsequence.

**12.01** \(d_\infty\le0.15\sup|\sin3x|\le0.15\).

**12.02** **Stated/sketch**: sup-Cauchy \((f_n)\) pointwise Cauchy \(\to f(x)\); uniformity from Cauchy sup bounds (Vol. 11 uniform Cauchy pattern 15.17); \(f\) bounded by \(|f|\le|f_1|+d_\infty\). Completeness claimed with sketched argument flagged.

**12.03** \(|\mathrm{ev}(f)-\mathrm{ev}(g)|\le d_\infty(f,g)\): Lipschitz \(\Rightarrow\) continuous (metric Ch. 4 equivalence).

**12.04** In product/pointwise topology \(x^n\to\) indicator of \(\{1\}\) pointwise by definition of product convergence (finite coordinates eventually... pointwise each \(x\)).

**12.05** Uniform limits continuous (Vol. 11 proved): sup-limit of continuous sequence has continuous limit function pointwise equal to limit; closedness in metric spaces sequential (**stated** metric closed \(\iff\) sequential, Ch. 10 flavour).

**12.06** Weierstrass approximation (**stated without proof**): polynomials uniformly dense in \(C([0,1])\). Flagged carried statement.

**12.07** Vol. 11 §15.1 sup criterion.

**12.08** Pointwise-without-control integral failure: moving tents (Vol. 11 Ex. 15.10) have integrals \(=1\not\to0\) while tending pointwise to \(0\). Dominated convergence is measure theory (**named**, beyond Riemann scope).

**12.09** Equicontinuity at \(1\) would force uniform closeness near \(1\) uniformly in \(n\); \(x^n\) slopes/value-gaps near \(1\) violate for fixed \(\varepsilon\) (pairs \(x=1-1/n\)...). Qualitative statement; formal AA proof **stated**.

**12.10** \(x^n\) refutation (12.G2).

**12.11** Correction §12.1 bounded restriction (extended metrics exist — flagged choice).

**12.12** \(d_\infty(\sin(nx)/n,0)\le1/n\to0\).

**12.13** \(d_\infty=1\) all \(n\) (peak): no convergence to \(0\).

**12.14** Triangle split as stated; given \((f_0,x_0)\), choose sup-ball radius \(\varepsilon/2\) and \(|x-x_0|\) small for \(f_0\) within \(\varepsilon/2\) by continuity of \(f_0\). **Proved for sup topology.**

**12.15** 12.G1.

**12.16** **Stated flavour** equivalence; joint evaluation (12.14) gives one direction sketch-flagged.

**12.17** Compact-open (**named only**), precision flagged; not used.

**12.18** No convergent subsequence (12.G2) + metric sequential compactness equivalence (**stated** Ch. 10) \(\Rightarrow\) not compact.

**12.19** Arzelà–Ascoli (**stated without proof**, Ch. 10 Ex. 10.19 restated).

**12.20** Banach preview named; completeness in metric language stated 12.02.


---

## Chapter 13



**13.R1** \(F:X\times I\to Y\), \(F_0=f,F_1=g\).

**13.R2** Yes null-homotopic into \(\mathbb{R}\): \(F(z,t)=(1-t)f(z)\) (convex target). **Proved.**

**13.R3** Freely contractible (basepoint moves to centre); pointed contraction to centre point as basepoint works with \(F(0,t)=0\): both flavours here since centre fixed. **Proved.**

**13.G1** Reflexive/symmetric immediate; transitivity paste halves (**stated** pasting Ch. 8).

**13.G2** Convex formula \((1-t)f(x)\): \(F_1=0\) constant. Interval identity same.

**13.01** \(f\) to itself.

**13.02** Components polynomial in \(t\) and continuous functions \(f_i,g_i\): continuous into product (§5.2, Ch. 4).

**13.03** No (**stated** forward claim; Ch. 14-15 obstruction).

**13.04** \(F(x_0,t)\equiv y_0\).

**13.05** \(F(\gamma,t)=(1-t)\gamma_0+t\gamma_1\) values in disk convex, endpoints fixed since \(\gamma_0,\gamma_1\) share endpoints.

**13.06** \((k\circ F), (F\circ h)\) homotopies by composing continuous maps.

**13.07** Full: reflexive \(F(x,t)=f(x)\); symmetric \(F(x,1-t)\); transitive paste (flagged lemma).

**13.08** Join at \(t=\tfrac12\) needs pasting lemma for \(X\times I\) closed halves.

**13.09** Free contraction moves basepoint along \(F(x_0,t)\); \(\pi_1\) pointed classes need rel basepoint homotopies — contractible pointed spaces (disk centre) fine; general pointed care flagged (Ch. 14 definitions handle).

**13.10** Interval identity vs constant homotopic, images \([0,1]\) vs point.

**13.11** Correction: codomain \(S^1\) constraint; shrinking leaves circle. Winding obstruction **stated** Ch. 14-15.

**13.12** \(F(x,t)=(1-t)x\) deformation retraction to \(\{0\}\).

**13.13** Short/long arcs not rel-homotopic in \(S^1\) (**stated**, lifting distinguishes Ch. 15).

**13.14** Homotopy extension (**named only**): extensions from subspaces need hypotheses (cofibrations/NDR pairs) — flagged, unused.

**13.15** 13.06.

**13.16** Path \(t\mapsto F(x_0,t)\) joins \(f(x_0),g(x_0)\) in \(Y\): same path component. **Proved.**

**13.17** \(F(x,t)=(1-t)x+tc\) stays in convex set, contracts to \(c\). **Proved.**

**13.18** Inclusion \(i:S^1\hookrightarrow\mathbb{R}^2\) null-homotopic in \(\mathbb{R}^2\) (convex target) while \(\mathrm{id}_{S^1}\) (codomain \(S^1\)) is not (**stated** latter). Codomain-dependence established here for inclusion part.

**13.19** Definitions; claims as flagged.

**13.20** Named only.


---

## Chapter 14



**14.R1** Loop definition.

**14.R2** \(\gamma(1)=x_0=\delta(0)\) matching.

**14.R3** Yes constant class identity (modulo pasting-sketch group structure).

**14.G1** Pause homotopy: reparametrise \(\gamma\) toinsert constant-speed wait; endpoints fixed; **sketch flagged routine**.

**14.G2** \(\gamma_n*\gamma_m\) traverses angles \(2\pi n\) then \(2\pi m\): reparametrisation of \(\gamma_{n+m}\) (angle linear total): explicitly homotopic via monotone reparametrisations rel endpoints (**sketch** with formulas).

**14.01** Backtrack \(\gamma*\bar\gamma\) cancels: homotopy contracting traversed segment tip (**sketch standard**).

**14.02** Degree/lift endpoint \(0\): constant lift ends \(0\).

**14.03** Class \(2\) by degree definition (**sketched** §14.2 framework).

**14.04** One loop class (all loops constant point... loops in point are constant loop only map): trivial.

**14.05** Speed doubled on each lap reparametrisation.

**14.06** **Stated** basepoint-change isomorphism §14.1 for path-connected spaces.

**14.07** Concatenation of homotopies (well-defined), triple reparametrisation (associativity) — both pasting-dependent.

**14.08** Concatenation requires loops based at same point with fixed endpoints throughout homotopy; free drift breaks composition law.

**14.09** Lift endpoint adds integers under concatenation of lifted paths (sketch §14.2).

**14.10** Status correction: sketched + stated lifting lemma.

**14.11** Wedge free group (**stated**) nonabelian: going around left then right \(\ne\) right then left (**stated** word distinction).

**14.12** \(f_*\) defined; identity induces id on \(\mathbb{Z}\) (**sketched** degree), constant induces \(0\): distinct, hence \(\mathrm{id}\not\simeq\) const (modulo sketch status).

**14.13** Contractible examples proved (interval/disk/ \(\mathbb{R}^n\) pointed contractions centre-fixed); general pointed contractible \(\Rightarrow\) trivial **stated with care**.

**14.14** Degrees \(1+(-1)=0\) additive sketch.

**14.15** **Stated** reparametrisation invariance; monotone \(\varphi\) homotopic to identity rel endpoints via linear interpolation of \(\varphi\) — sketch.

**14.16** Definition + homomorphism modulo pasting flagged.

**14.17** \(\pi_1\) per path component; disjoint union has separate groups per component (**stated** definition extension).

**14.18** Simply connected defined; examples: \(\mathbb{R}^n\) (14 worked), disk.

**14.19** Van Kampen (**stated without proof**): open cover \(X=U\cup V\), \(U,V,U\cap V\) path-connected \(\Rightarrow\pi_1(X)\) is pushout amalgam of \(\pi_1(U),\pi_1(V)\) over \(\pi_1(U\cap V)\). Wedge computation is corollary (**stated**).

**14.20** Named only.


---

## Chapter 15



**15.R1** §15.1.

**15.R2** \(\mathbb{Z}\) over \(1\); \(\theta+\mathbb{Z}\) general.

**15.R3** \(\tilde\gamma\) with \(p\circ\tilde\gamma=\gamma\), prescribed start in fibre.

**15.G1** \(e^{2\pi it}=e^{2\pi i\theta}\iff t-\theta\in\mathbb{Z}\) (exponential properties **stated** Vol. 14).

**15.G2** \(p(t)=e^{2\pi it}\) checks; uniqueness (lemma) identifies lift; endpoint-start \(=1\).

**15.01** \(\mathbb{Z}\).

**15.02** Yes: \(U\) preimage \(U\) one sheet homeomorphic.

**15.03** Not covering: \(U\) not containing value: preimage empty (disjoint union empty ok?) — evenly covered requires sheets map homeomorphically *onto* \(U\); for \(U\ni\) value, preimage \(S^1\) constants not homeomorphism onto \(U\) (cardinality argument: homeomorphism bijective, constant map not injective unless \(S^1\) singleton). Choose \(U\) neighbourhood of value: fails. Hence not covering.

**15.04** \(\{1,-1\}\) (solve \(z^2=1\) on \(S^1\)).

**15.05** Constant lift \(0\) (lemma uniqueness); endpoint \(0\).

**15.06** Arc \(U=S^1\setminus\{-1\}\): preimage \(\bigcup_k( k-\tfrac12,k+\tfrac12)\) intervals each wrapping homeomorphically (**sketch** angle chart).

**15.07** §15.2 statement.

**15.08** Homotopy lift \(\tilde F\) endpoints in discrete \(\mathbb{Z}\): \(t\mapsto\) endpoint continuous \(\mathbb{R}\)-valued with values in \(\mathbb{Z}\) (discrete subset of \(\mathbb{R}\)) \(\Rightarrow\) constant (connectedness of \(t\)-interval, Ch. 7). **Sketched using stated homotopy lifting.**

**15.09** Sheets are open homeomorphisms by definition of evenly covered.

**15.10** Warning as stated; evenly-covered is stronger global condition. Counterexample detail flagged **stated warning**.

**15.11** Degree relative: endpoint-start invariant under fibre shift \(k\).

**15.12** Lift \(nt\) endpoint \(n\) from \(0\).

**15.13** **Stated** \(p_n\) covering; fibres roots of unity times ( \(z^n=b\) \(n\) solutions on \(S^1\) — algebra Vol. 14).

**15.14** No section: **stated** impossibility (degree argument sketch: section would lift identity loop to loop in \(\mathbb{R}\), endpoint=start, degree \(0\ne1\) — using stated lifting).

**15.15** Uniqueness is part of stated lemma; no injectivity claim made (honest restriction).

**15.16** Deck defined; translations \(t\mapsto t+k\) satisfy \(p\circ h=p\), homeomorphisms: deck group \(\cong\mathbb{Z}\) (**stated** identification in this example, direct check).

**15.17** Homotopy lifting (**stated**): \(H:I\times I\to B\), start lift \(\tilde H(s,0)\)... precise: given lift of \(H(\cdot,0)\) extending... standard form stated in textbooks; here: lifts \(\tilde H\) with \(p\circ\tilde H=H\) and prescribed lift on \(I\times\{0\}\) exist uniquely. Flagged **stated**.

**15.18** \(\mathbb{R}^2\to T^2\) (**stated** covering by product of exponential covers §15.1, product of coverings flavour — flagged stated).

**15.19** Classification (**stated without proof**): pointed connected coverings \(\leftrightarrow\) conjugacy classes... precise pointed version: conjugacy classes of subgroups? Pointed covers correspond to subgroups (not just classes) with basepoint choices; unpointed to conjugacy classes. Stated with that precision; proof beyond scope.

**15.20** Universal cover defined; \(S^2\) simply connected **stated** (flagged deep-ish; Van Kampen would prove).


---

## Chapter 16



**16.R1** Compact surface without boundary (locally disk-like — manifold definition named).

**16.R2** Yes flavour: \(\pi_1(S^2)\) trivial (**stated** Ex. 15.20), torus \(\mathbb{Z}^2\) (**stated** via Van Kampen flavour Ch. 14).

**16.R3** Topologist's sine curve closure Ch. 8.

**16.G1** Counts as stated.

**16.G2** Square \(aba^{-1}b\) word: one pair reversed \(\Rightarrow\) Möbius loop exists \(\Rightarrow\) nonorientable (**stated criterion**).

**16.01** \(4-6+4=2\).

**16.02** \(1-2+1=0\).

**16.03** **Stated** classification consequence (sphere connected sum sphere = sphere; gluing picture tube between spheres with disks removed is topologically sphere — boundary gluing check is the content, flagged).

**16.04** Construction **stated**: closed disk, \(x\sim -x\) on boundary circle. Non-embedding in \(\mathbb{R}^3\) **stated** (needs immersion with self-intersection in usual models).

**16.05** No: Möbius band one-sided (**stated** via twisted gluing Ch. 6).

**16.06** Yes: opposite edges same direction; normal returns consistently (**stated criterion**).

**16.07** §16.1 status explanation.

**16.08** Formula **stated**; arithmetic checks \(2,0\) given.

**16.09** Status recall: sine curve non-path-connected **stated**; cofinite/Hausdorff failures **proved** Ch. 11; Sorgenfrey non-metrisable **stated**; Hawaiian \(\pi_1\) **stated**.

**16.10** Correction §16.1.

**16.11** Cell-structure requirement §16.1.

**16.12** Jordan (**stated without proof**): embedding \(S^1\hookrightarrow\mathbb{R}^2\) simple closed curve, complement has exactly two components (bounded/unbounded), curve is boundary of each. Precise statement only.

**16.13** Brouwer (**stated**): every continuous \(f:D^2\to D^2\) has fixed point. Retraction equivalence: retraction \(r:D^2\to S^1\) would give \(\pi_1\) factorisation \(\mathbb{Z}\to0\to\mathbb{Z}\) contradictory identity (functoriality sketched Ch. 14, \(\pi_1(S^1)\) sketched — hence Brouwer here is **stated modulo sketched \(\pi_1\)**, flagged honestly, not fully proved).

**16.14** Informal **stated** cup-handle torus intuition; precise solid modelling beyond scope flagged.

**16.15** Formula **stated** from classification; torus check.

**16.16** Formula **stated**; projective/Klein checks.

**16.17** Hawaiian earring \(\pi_1\) (**stated** enormous, Ch. 14 wedge finite case contrasts).

**16.18** Synthesis: Ch1 same-topology metrics proved example; Ch2 topology axioms proved; Ch3 bases proved; Ch4 continuity/homeomorphism proved + invariance domain stated; Ch5 subspace/product proved; Ch6 quotient proved universals, gluings stated homeos; Ch7 connected proved; Ch8 path\(\Rightarrow\)connected proved, sine curve stated; Ch9 compactness proved invariance, HB \(\mathbb{R}^n\) stated; Ch10 metric criteria stated generally, \(\mathbb{R}^n\) sequential proved; Ch11 Hausdorff consequences proved; Ch12 function spaces proved basics, AA stated; Ch13 homotopy proved basics (pasting stated); Ch14 \(\pi_1\) group modulo pasting, circle sketched, wedge/Van Kampen stated; Ch15 coverings sketched, lifting stated; Ch16 classification/Jordan/Brouwer stated, \(\chi\) counts proved.

**16.19** Poincaré (**named landmark stated**): closed simply connected 3-manifold homeomorphic to \(S^3\) (Perelman proof, beyond scope).

**16.20** Next directions named only.
