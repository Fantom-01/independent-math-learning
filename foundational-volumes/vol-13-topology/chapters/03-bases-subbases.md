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

<!-- SOLUTIONS -->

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
