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

<!-- SOLUTIONS -->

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
