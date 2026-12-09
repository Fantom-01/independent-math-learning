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

<!-- SOLUTIONS -->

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
