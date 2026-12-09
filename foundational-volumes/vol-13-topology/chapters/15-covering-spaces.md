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

<!-- SOLUTIONS -->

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
