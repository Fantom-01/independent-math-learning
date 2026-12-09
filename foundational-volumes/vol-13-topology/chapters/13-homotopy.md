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

<!-- SOLUTIONS -->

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
