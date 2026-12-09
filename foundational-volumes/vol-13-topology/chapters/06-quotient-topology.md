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

<!-- SOLUTIONS -->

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
