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

<!-- SOLUTIONS -->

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
