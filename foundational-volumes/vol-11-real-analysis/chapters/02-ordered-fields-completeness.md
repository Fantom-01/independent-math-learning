# 2. Ordered Fields, Absolute Value, and Completeness

**Starting point:** Field operations on \(\mathbb{Q}\) and \(\mathbb{R}\) (Volume 2); quantifiers (Chapter 1).

**Destination:** State the field, order, and completeness axioms; use absolute-value algebra; exhibit why \(\mathbb{Q}\) fails completeness while \(\mathbb{R}\) does not.

## Readiness check

- **2.R1:** List the field axioms you use when solving \(2x+3=7\).
- **2.R2:** Show \(|a+b|\le|a|+|b|\) fails to be an equality in general by an example.
- **2.R3:** Is \(\{x\in\mathbb{Q}:x^2<2\}\) bounded above in \(\mathbb{Q}\)? Does it have a least upper bound in \(\mathbb{Q}\)?

## 2.1 Field axioms (stated)

A **field** is a set with \(+,\cdot\) satisfying: associativity and commutativity of each; distributivity \(a(b+c)=ab+ac\); identities \(0,1\) (\(1\ne0\)); additive inverses; multiplicative inverses for \(a\ne0\). \(\mathbb{Q}\) and \(\mathbb{R}\) are fields. No order information yet: the same field axioms hold in \(\mathbb{C}\), where no compatible order exists (Ch. 14, Vol. 14 context).

## 2.2 Order axioms and absolute value

An **ordered field** adds a total order \(<\) compatible with \(+\): \(a<b\Rightarrow a+c<b+c\); and with \(\cdot\): \(0<a\) and \(0<b\Rightarrow 0<ab\). Consequences proved from these: \(0<1\); squares are \(\ge0\); trichotomy; transitivity. Absolute value: \(|x|=x\) if \(x\ge0\), \(-x\) if \(x<0\).

Key facts (each a short case proof): \(||a|-|b||\le|a-b|\le|a|+|b|\); \(|ab|=|a||b|\); \(|a|<|b|\Rightarrow\) bounds; \(|x|<\varepsilon\iff-\varepsilon<x<\varepsilon\).

### Worked example: reverse triangle inequality

\(|a|=|(a-b)+b|\le|a-b|+|b|\), so \(|a|-|b|\le|a-b|\); swapping \(a,b\) gives \(|b|-|a|\le|a-b|\); combine: \(\bigl||a|-|b|\bigr|\le|a-b|\). This is used constantly to transfer closeness of numbers to closeness of their absolute values.

## 2.3 Completeness: the axiom that defines \(\mathbb{R}\)

**Completeness axiom.** Every nonempty subset of \(\mathbb{R}\) bounded above has a least upper bound (supremum) in \(\mathbb{R}\).

\(\mathbb{Q}\) satisfies field and order axioms but **not** completeness: \(S=\{x\in\mathbb{Q}:x>0,\ x^2<2\}\) is bounded above (by \(2\)) in \(\mathbb{Q}\), but has no least upper bound in \(\mathbb{Q}\) — any rational upper bound \(> \sqrt2\) can be lowered to another rational upper bound still \(>\sqrt2\) (density, Ch. 3), and any rational \(\le\sqrt2\) fails by being \(\le\) some element of \(S\) after squaring argument. The "gap" at \(\sqrt2\) is filled only in \(\mathbb{R}\).

:::figure nested-intervals
Nested rational intervals \([1,2]\supset[1,1.5]\supset[1.25,1.5]\supset\cdots\) with lengths halving have intersection \(\{\sqrt2\}\) in \(\mathbb{R}\) but empty intersection in \(\mathbb{Q}\). Completeness (equivalent forms, Ch. 3) is what forces a common point.
:::

**Equivalent formulations (stated; proofs sketched in Ch. 3):** Archimedean property; nested interval property; monotone convergence; Cauchy completeness of \(\mathbb{R}\); Heine–Borel compactness of \([a,b]\). In this book completeness is taken as the supremum axiom; the others are derived.

### Boundary cases and a second worked example

**Second worked example (absolute value estimate).** Show \(|x-y|\le|x|+|y|\) with equality cases: if \(xy\ge0\) (same sign or zero) equality holds after cases on signs; if \(xy<0\) the inequality is strict unless one is zero. Proof by four sign cases using \(|x|=\pm x\) accordingly — the template for every absolute-value manipulation in Chs. 4–6. Boundary case \(x=0\) belongs to both sign conventions and checks both formulas give \(0\).

**Boundary cases.** (i) \(|x|<\varepsilon\) with \(\varepsilon<0\) has no solutions; with \(\varepsilon=0\) only \(x=0\) fails \(<0\) — vacuous/empty, never used since \(\varepsilon>0\) always. (ii) Bernoulli \((1+x)^n\ge1+nx\) needs \(x>-1\) for the induction step \((1+x)>0\); at \(x=-1\) it reads \(0\ge1-n\), true but the induction breaks — hypothesis scope matters even when conclusion survives. (iii) Trichotomy excludes \(x\ne0\) and \(x<0\) simultaneously; squares of negative numbers are positive via \((-x)^2\).

### Guided practice

- **2.G1:** Prove: if \(0\le a<b\) then \(a^2<b^2\), and conversely for \(a,b\ge0\).
- **2.G2:** Show there is no ordered-field structure on \(\mathbb{C}\) compatible with the axioms above (hint: \(i^2=-1<0\) contradicts squares \(\ge0\)).

## Chapter summary

\(\mathbb{R}\) = field + compatible order + completeness. Absolute-value inequalities are case algebra from the order axioms. \(\mathbb{Q}\) fails only completeness, and the failure is concrete: bounded sets with no rational supremum, Cauchy sequences with no rational limit, nested intervals with empty rational intersection.

## Independent exercises

### A. Fluency

- **2.01:** From order axioms, show \(a<b\Rightarrow -b<-a\).
- **2.02:** Evaluate: if \(|x-3|<0.5\) what interval must \(x\) lie in?
- **2.03:** Prove \(| -a|=|a|\) by cases.
- **2.04:** Give \(a,b\) with \(|a+b|<|a|+|b|\) strict, and \(a,b\) with equality.
- **2.05:** Show \(x^2\ge0\) for all real \(x\) using trichotomy.
- **2.06:** State completeness precisely, including "nonempty" and "bounded above".

### B. Understanding

- **2.07:** Why does \(\mathbb{C}\) having field axioms not make it an ordered field?
- **2.08:** Explain in one paragraph why \(S=\{x\in\mathbb{Q}:x^2<2,x>0\}\) has no supremum in \(\mathbb{Q}\), citing density of \(\mathbb{Q}\) in \(\mathbb{R}\) as the lowering/argument step.
- **2.09:** Which axiom fails if we remove completeness from \(\mathbb{R}\)'s definition, and what pathological sets appear?

### C. Error analysis

- **2.10:** A student claims \(|a-b|=|a|-|b|\). Disprove with numbers and state the correct inequality.
- **2.11:** A student claims order follows from field axioms alone. Refute by naming a field with no compatible order.

### D. Applications

- **2.12:** Use reverse triangle inequality to show: \(||x|-|3||<0.1\) if \(|x-3|<0.1\).
- **2.13:** Show the set \(\{x\in\mathbb{Q}:x^2<2\}\) is bounded above by \(3/2\) in \(\mathbb{Q}\) but its rational "supremum" would have to square to \(2\).
- **2.14:** Prove: \(|a|< \varepsilon\) and \(|b|<\delta\) imply \(|a+b|<\varepsilon+\delta\).

### E. Transfer and review

- **2.15:** Prove \(\bigl||a|-|b|\bigr|\le|a-b|\) (given in §2.2; reproduce).
- **2.16:** Show that in an ordered field, \(1>0\) (hint: \(1=1^2\ge0\) and \(1\ne0\)).
- **2.17:** Give decimal approximations to \(\sqrt2\) from nested intervals to width \(<0.01\), stating the bracket.
- **2.18:** Prove: if \(x>0\) then \(1/x>0\).

### F. Optional challenge

- **2.19:** \((\star)\) Prove there is no rational with square \(2\): if \((p/q)^2=2\) in lowest terms, \(p,q\) both even, contradiction.
- **2.20:** Show \(\mathbb{Q}\) is not Cauchy-complete by exhibiting a rational Cauchy sequence with no rational limit (e.g. decimal approximations to \(\sqrt2\)) and proving any rational limit would square to \(2\).

<!-- SOLUTIONS -->

**2.R1** Associativity/commutativity to regroup, distributivity is not needed, additive inverse to isolate \(2x\), multiplicative inverse of \(2\) to divide.

**2.R2** \(a=1,b=-1\): \(|a+b|=0<2=|a|+|b|\). Equality fails in general; only \(\le\) holds.

**2.R3** Yes, bounded by \(2\). No least upper bound in \(\mathbb{Q}\) (see §2.3).

**2.G1** \(b^2-a^2=(b-a)(b+a)>0\): \(b-a>0\) by hypothesis, and \(b+a>0\) since \(b>a\ge0\) gives \(b>0\), hence \(b+a\ge b>0\) (also handles \(a=0\)). Converse: if \(a\ge0\), \(b\ge0\) and \(b^2>a^2\), then \(b\le a\) would give \(b^2\le a^2\) by the forward direction, contradiction; hence \(b>a\).

**2.G2** In any ordered field squares are \(\ge0\). In \(\mathbb{C}\), \(i^2=-1<0\) in the real ordering, contradiction; more generally any purported order on \(\mathbb{C}\) gives \(-1=i^2\ge0\) but also \(-1<0\) since \(1>0\). Hence no compatible order.

**2.01** Add \(-a-b\) to both sides of \(a<b\): \(a+(-a-b)<b+(-a-b)\), i.e. \(-b<-a\).

**2.02** \(2.5<x<3.5\).

**2.03** Cases: if \(a\ge0\), \(|-a|=-a\)'s absolute: \(-a\le0\) so \(|-a|=a=|a|\). If \(a<0\), \(|-a|=-a=|a|\).

**2.04** Strict: \(a=1,b=-1\). Equality: \(a=2,b=3\) (same sign, both \(\ge0\)).

**2.05** Trichotomy: \(x>0\Rightarrow x^2>0\) (product of positives); \(x<0\Rightarrow -x>0\Rightarrow x^2=(-x)^2>0\); \(x=0\Rightarrow0\).

**2.06** Every nonempty \(S\subseteq\mathbb{R}\) bounded above has \(\sup S\in\mathbb{R}\) which is \(\ge\) every element and \(\le\) every upper bound.

**2.07** Compatibility requires squares \(\ge0\); \(-1=i^2\) would be both \(\ge0\) and \(<0\). Field axioms alone do not determine order.

**2.08** Any rational upper bound \(u\) has \(u^2\ne2\) (Ex. 2.19). If \(u^2<2\) then \(u\notin\) bound (density gives larger element); if \(u^2>2\) then by density of \(\mathbb{Q}\) in \(\mathbb{R}\) there is rational \(u'\) with \(\sqrt2<u'<u\), still an upper bound but smaller. So no least upper bound in \(\mathbb{Q}\).

**2.09** Completeness. Without it, Dedekind gaps like \(\sqrt2\) in \(\mathbb{Q}\) exist inside the number system; bounded sets lack suprema, Cauchy sequences lack limits.

**2.10** Counterexample \(a=1,b=-2\): \(|a-b|=3\), \(|a|-|b|=-1\). Correct: \(\bigl||a|-|b|\bigr|\le|a-b|\).

**2.11** \(\mathbb{C}\) is a field with no compatible order (2.G2). Hence order is extra structure.

**2.12** By reverse triangle: \(\bigl||x|-|3|\bigr|\le|x-3|<0.1\). (Note \(|3|=3\).)

**2.13** If \(x^2<2\) and \(x>0\) rational then \(x<3/2\) since \((3/2)^2=9/4>2\). A rational supremum \(s\) would satisfy \(s^2=2\) by density squeeze — impossible by 2.19.

**2.14** \(|a+b|\le|a|+|b|<\varepsilon+\delta\) by triangle inequality.

**2.15** As in Worked example §2.2: \(|a|\le|a-b|+|b|\) gives \(|a|-|b|\le|a-b|\); swap for the other side.

**2.16** \(1=1\cdot1\); \(1\ne0\); if \(1<0\) then \(-1>0\) and \((-1)(-1)=1>0\) contradiction. Trichotomy gives \(1>0\).

**2.17** \([1,2]\to[1,1.5]\to[1.25,1.5]\to[1.375,1.5]\to[1.375,1.4375]\to[1.40625,1.4375]\to[1.40625,1.421875]\to[1.4140625,1.421875]\): width \(0.0078125<0.01\). So \(\sqrt2\) lies in \([1.4140625,1.421875]\) (check: \(1.4140625^2\approx1.9996<2<1.421875^2\approx2.0217\)).

**2.18** \(x>0\Rightarrow 1/x\ne0\); if \(1/x<0\) then \(x\cdot(1/x)=1<0\) as product of positive and negative, contradicting \(1>0\).

**2.19** \(p^2=2q^2\) forces \(p\) even, \(p=2r\Rightarrow 4r^2=2q^2\Rightarrow q^2=2r^2\), \(q\) even — contradicts lowest terms.

**2.20** Decimal truncations of \(\sqrt2\) are rational Cauchy (differences \(<10^{-k}\) eventually). If limit \(q\in\mathbb{Q}\), continuity of squaring (proved Ch. 8; elementary squeeze here) gives \(q^2=2\), impossible by 2.19.
