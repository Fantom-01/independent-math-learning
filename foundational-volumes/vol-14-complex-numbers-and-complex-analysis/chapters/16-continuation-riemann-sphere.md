# 16. Analytic Continuation, Riemann Sphere, Synthesis

**Starting point:** Taylor/Laurent (Chs. 9–10), Möbius/sphere (Ch. 14), residues (Ch. 11).

**Destination:** Continue functions along paths via Taylor discs, prove uniqueness via identity theorem (**stated** form with sketched proof), work on Riemann sphere, and synthesise the volume's proof dependencies.

## Readiness check

- **16.R1:** \(\log(1+z)\) series continuation beyond disc \(|z|<1\) via \(\log\) branches meaning?
- **16.R2:** Identity theorem statement.
- **16.R3:** \(1/z\) on sphere: pole at \(0\), zero at \(\infty\)?

## 16.1 Analytic continuation (disc chains, proved uniqueness modulo stated identity)

Given \(f\) analytic near \(a\) with Taylor disc, germs at overlapping discs matching on overlaps chain along polygonal paths. **Monodromy examples:** \(\log\) continuing around \(0\) adds \(2\pi i\) per loop (branches Ch. 4); \(z^{1/2}\) around \(0\) flips sign (two loops return). Continuation along different paths may disagree (multivalued functions: Riemann surfaces **named** as bookkeeping device).

**Identity theorem (stated precisely; proof sketched).** If \(f,g\) analytic on connected open \(\Omega\) and \(f=g\) on a set with limit point in \(\Omega\) (e.g. convergent sequence of distinct points), then \(f\equiv g\) on \(\Omega\). *Sketch:* set where all derivatives agree... Taylor coefficients at limit point vanish by continuity of derivatives (sequence of zeros \(\Rightarrow\) derivatives zero at limit via repeated differentiation/Rolle flavour — **sketched**, full proof omitted flagged), then connectedness propagates disc-by-disc (**sketched** open/closed argument). Uniqueness of continuation: two continuations along same path agreeing initially agree everywhere by identity theorem on tube domain — **stated corollary** dependency flagged.

## 16.2 Riemann sphere and meromorphic on sphere

Sphere \(\hat{\mathbb{C}}=\mathbb{C}\cup\{\infty\}\) via stereography (Vol. 13 Ch. 9 Ex. 9.20 compactification; Fig. Ch. 14). Rational functions extend meromorphic on sphere (pole at \(\infty\) if \(\deg\) numerator \(\ge\) denominator... order at \(\infty\) via \(w=1/z\) substitution (**proved** coordinate computation)). Residue at \(\infty\) convention Ch. 11 (**stated** sum-zero rule). \(\exp\) has essential singularity at \(\infty\) (Laurent in \(1/z\) infinite principal \(e^{1/w}\) at \(w=0\) — **proved** substitution Ch. 10 pattern).

:::figure sphere-chart
Riemann sphere with north pole \(\infty\) (schematic projection, identification exact as captioned Ch. 14). Functions analytic at \(\infty\) = analytic in \(1/z\) coordinate at \(0\).
:::

### Worked example: \(f(z)=z/(z^2+1)\) at \(\infty\)

\(g(w)=f(1/w)=\frac{1/w}{1/w^2+1}=\frac{w}{1+w^2}\): \(g(0)=0\) removable/zero at \(\infty\) order \(1\) (**proved** substitution). Finite residues: at \(\pm i\): \(\lim (z\mp i)f\): at \(i\): \(i/(2i)=1/2\); at \(-i\): \(-i/(-2i)=1/2\); Res\(_\infty\) via \(w\): \(g(w)/w^2\)... sum-zero **stated** rule: Res\(_\infty=-(1/2+1/2)=-1\) check via definition coeff: \(f(1/w)(-1/w^2)= -\frac{1}{w(1+w^2)}=-\sum(-1)^kw^{2k-1}\): coeff \(w^{-1}\) is \(-1\) \(\Rightarrow\) Res\(_\infty=-1\) by Ch. 11 convention definition — consistent (**stated rule**, computation here).

### Boundary cases and a second worked example

**Second worked example (continuation of \(\sum z^n\) disc chain).** \(f(z)=1/(1-z)\) Taylor discs: centre \(0\) radius \(1\); centre \(1/2\) radius \(1/2\)... chain along upper semicircle to centre \(2\) (disc radius \(1\), distance to pole \(1\)) reaching values at \(z=2\): \(1/(1-2)=-1\) via Taylor at \(2\): \(-\sum(z-2)^n\) evaluated \(z=2\) gives \(-1\) ✓ continuation agrees with rational formula (uniqueness via identity theorem **stated**: both analytic on \(\mathbb{C}\setminus\{1\}\) connected agreeing near \(0\) \(\Rightarrow\) agree on overlaps along path — **stated corollary** §16.1). Lower semicircle chain gives same values (rational single-valued; contrast log monodromy).

**Boundary cases.** (i) Continuation across pole disc fails (radius shrinks to \(0\) approaching pole from disc centres — chain cannot cross). (ii) Identity theorem disconnected counterexample (Ex. 16.07). (iii) Essential singularity at \(\infty\) for \(e^z\): no continuation issue in plane, sphere chart essential (Ex. 16.04 **proved** substitution). (iv) Monodromy: log \(+2\pi i\) per loop vs rational \(0\) — path dependence is function-dependent (named monodromy theorem Ex. 16.08 for simply connected domains **stated**).

### Guided practice

- **16.G1:** Identity theorem application: \(e^z\) series vs \(\cos/\sin\) combos agreeing on real points (set with limit point) \(\Rightarrow\) analytic identity on \(\mathbb{C}\) (Euler formula extension — values on \(\mathbb{R}\) matched by real exp trig series **stated** Vol. 7; conclusion via **stated** identity theorem).
- **16.G2:** \(\sqrt{z}\) continuation sign flip around circle \(|z|=1\) once: argument increases \(2\pi\), half-angle \(+\pi\) \(\Rightarrow\) negative (**proved** polar/branch computation along path).

## Chapter summary

Continuation = overlapping Taylor discs; uniqueness by identity theorem (**stated**, sketched proof). Sphere adjoins \(\infty\) with \(1/z\) chart; rational functions meromorphic on sphere (proved substitution). Monodromy (log, roots) shows path dependence — Riemann surfaces named as resolution bookkeeping.

## Independent exercises

### A. Fluency

- **16.01:** \(1/(1-z)\) continuation along real axis past \(z=1\)? (Pole blocks: discs cannot cross pole; continuation around via complex path to \(z>1\) values via formula \(1/(1-z)\) rational — disc chain around pole in plane works, series at \(2\) Taylor \(\sum(z-2)^n/(-1)^{n+1}\)... state disc centre \(2\) radius \(1\).)
- **16.02:** \(\log\) continuation around unit circle once: \(+2\pi i\).
- **16.03:** \(z^{-1}\) at \(\infty\) on sphere: zero order \(1\) (\(g(w)=w\)).
- **16.04:** \(e^z\) at \(\infty\): essential (substitution).
- **16.05:** Constant function continuations trivial uniqueness.
- **16.06:** \(f\) analytic sphere \(\Rightarrow\) rational (**stated** Liouville corollary: entire + pole at \(\infty\) only... precise: analytic on sphere \(\Rightarrow\) constant (compact \(\Rightarrow\) max modulus); meromorphic on sphere \(\Rightarrow\) rational — **stated** form with Liouville dependency flagged).

### B. Understanding

- **16.07:** Identity theorem hypotheses: connected domain essential (disjoint discs counterexample flavour: \(0\) on one disc, \(1\) on other analytic disconnected domain).
- **16.08:** Continuation along path vs arbitrary: monodromy theorem (**named**: simply connected domain \(\Rightarrow\) path-independent — **stated named**, proof beyond).
- **16.09:** Sphere chart overlap \(z\leftrightarrow1/z\) transition (**proved** Möbius Ch. 14).

### C. Error analysis

- **16.10:** Student: analytic on disconnected open, agreement on one component \(\Rightarrow\) agreement everywhere. Correct: connectedness needed identity theorem.
- **16.11:** Student: continuation unique even across pole. Correct: poles/essential block or branch ambiguity; identity theorem domain must be common connected domain of both continuations.

### D. Applications

- **16.12:** \(\Gamma\)-flavour named: functional equation continuation — named only (Gamma from Ch. 5 Ex. 5.19 named).
- **16.13:** \(\zeta\) flavour named: Riemann zeta continuation to \(\Re s>1\)... named landmark only.
- **16.14:** Schwarz reflection (**named** Ch. 13): real-symmetric continuation across real segment — named.

### E. Transfer and review

- **16.15:** Taylor disc chain for \(\log(1+z)\) from \(0\) to \(2\) going above \(-1\) pole of derivative... discs centred along upper semicircle radius \(<\text{distance to }-1\) — construction sketch (**stated** disc chaining; branch value upper side).
- **16.16:** Rational on sphere classification (**stated** 16.06): poles finite + \(\infty\).
- **16.17:** \(f(z)=1/(z^2+1)\) Res\(_\infty\): Laurent \(z^{-2}-z^{-4}+\cdots\) no \(z^{-1}\) in \(1/z\) expansion... coeff check Res\(_\infty=0\) consistent sum-zero (finite \(\mp i/2\)).
- **16.18:** Synthesis dependency list (reproduce reference proof-status with chapter pointers).

### F. Optional challenge

- **16.19:** Riemann surfaces (**named**): branched coverings resolving multivaluedness (log surface infinite helicoid flavour) — named only.
- **16.20:** Picard theorems as **named landmarks** (little Picard: a nonconstant entire function omits at most one complex value; great Picard: in every punctured neighbourhood of an essential singularity the function takes every complex value infinitely often, with at most one exception). State precisely; no proof given.

<!-- SOLUTIONS -->

**16.R1** Branch/path matters; continuation around branch point changes value (monodromy).

**16.R2** §16.1 statement.

**16.R3** Pole order \(1\) at \(0\); zero at \(\infty\) (\(g(w)=w\)).

**16.G1** Identity on \(\mathbb{R}\) (limit point set) \(\Rightarrow\) on \(\mathbb{C}\) by **stated** identity theorem.

**16.G2** Sign flip computation as stated (continuous argument along path).

**16.01** Disc at \(2\) radius \(1\) (distance to pole \(1\)) expansion of rational formula (**proved** by Taylor at \(2\) of \(1/(1-z)\), pole distance Ch. 9 **stated** radius principle).

**16.02** \(+2\pi i\) (argument increases \(2\pi\) once around).

**16.03** \(g(w)=w\) zero order \(1\) at \(w=0\).

**16.04** \(e^{1/w}\) essential at \(w=0\) (Ch. 10 Laurent infinite).

**16.05** Constant germs match trivially everywhere.

**16.06** Sphere statements **stated** (Liouville/max dependencies flagged): analytic on sphere constant; meromorphic \(\Rightarrow\) rational **stated**.

**16.07** Disconnected counterexample: domain two discs, \(f\equiv0\) disc1, \(f\equiv1\) disc2 analytic on union, agrees with \(0\) on disc1 (limit points) not everywhere.

**16.08** Monodromy theorem **named statement**: continuation in simply connected domain path-independent (proof omitted).

**16.09** Transition \(1/z\) Möbius (Ch. 14 proved algebra).

**16.10** Connectedness correction.

**16.11** Common connected domain + agreement set with limit point required; poles break domain.

**16.12** Gamma named only.

**16.13** Zeta named only.

**16.14** Reflection named only.

**16.15** Disc chain sketch as stated (upper branch values; lower path gives values differing \(2\pi i\) — monodromy).

**16.16** Rational classification **stated** 16.06.

**16.17** Res\(_\infty=0\) check (**stated** sum-zero consistency with Ch. 11 convention computation).

**16.18** Synthesis: Ch1-3 arithmetic/polar/transformations proved (trig addition **stated** inputs); Ch4 exp/log principal proved (log no-global **stated**); Ch5 trig/powers proved formulas; Ch6 CR proved under \(C^1\) (Looman **stated**); Ch7 contours proved computations (reparametrisation **stated**); Ch8 Cauchy Goursat **stated**, formula/estimates sketched-proved from it; Ch9 Taylor sketched from formula, radius principle **stated**; Ch10 Laurent **stated** (sketch idea); Ch11 residues circle proved, general **stated**, Casorati **stated**; Ch12 real integrals modulo **stated** Jordan/keyhole/indentation estimates; Ch13 max/Liouville/FTA proved (mean-value coefficient step sketched, open mapping **stated**); Ch14 conformal angle **stated**, Möbius algebra proved/circles sketched, classification/Riemann **stated/named**; Ch15 argument principle **stated**, Rouché proved-from-stated; Ch16 continuation uniqueness via identity **stated**, sphere rational **stated**.

**16.19** Riemann surfaces named only.

**16.20** Picard named landmarks as stated (little/great forms distinguished).
