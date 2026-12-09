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

<!-- SOLUTIONS -->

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
