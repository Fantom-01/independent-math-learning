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

<!-- SOLUTIONS -->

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
