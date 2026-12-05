# Volume 4 — quality-control record

**Logic, Proof, and Discrete Mathematics** · First study edition, 2026  
**119 PDF pages · 16 chapters · 27 teaching diagrams · 400 indexed questions**

Internally authored and checked by the main model, without subagents or external contributors. This edition has not been independently peer-reviewed or classroom-tested. The checks below reduce errors; they do not guarantee an infallible textbook.

## Structure and continuity

- Accessible prerequisites: arithmetic, algebra, and elementary function language from Volumes 1–3. No calculus or programming experience required.
- Every chapter has a starting point, destination, readiness check, worked teaching examples, guided practice, summary, and six independent exercise categories.
- **48 readiness questions + 32 guided questions + 320 independent exercises = 400 indexed questions.**
- Each question has a matching solution. Multipart exercises count as one indexed question.
- The complete solution section follows all chapters and the reference, at the end of the book.
- Clickable contents with stabilised PDF page numbers, PDF bookmarks, reciprocal question/solution links, cover, study guidance, and a notation/glossary reference.
- All 27 teaching diagrams and the cover artwork are original generated SVG, requiring no external asset licences.

## Computational mathematical checks

`npm run check:math` passes **37,822 assertions**, recorded in `mathematics-audit.json`.

These assertions include:

- Unique matching labels, required teaching sections, balanced mathematics delimiters, and figure-block closure.
- Exhaustive truth assignments for the recorded logical identities and inference chain.
- Exhaustive checks of three set identities on all subsets of a four-element universe.
- Selected symbolic algebra identities and 23 recorded numerical results.
- Modular inverse existence tests for moduli 2–29 and integer representatives −30 through 30; selected modular-equation solution sets.
- Euclid's result, gcd invariant, and decreasing remainder for nonnegative input pairs through 30, excluding (0,0).
- Sum and maximum implementations on every list of length 0–6 over {−2,0,3}, with prefix-invariant checks.
- **1,099 labelled simple graphs** on one through five vertices: handshaking, degree parity, repeated degrees where applicable, and selected tree-bridge checks.
- Finite samples of counting identities, summation formulas, induction inequalities, and asymptotic witnesses.

**Important limitation:** thousands of assertions are individual finite cases, not thousands of independently verified textbook answers. The script does not parse and prove every prose solution. Finite samples do not establish unbounded theorems. Symbolic checks, finite tests, and editorial review have different roles.

Source hashes for all sixteen chapter files are recorded in the mathematical audit.

## Editorial mathematical review

The review focused on:

- Material implication versus causation; validity versus soundness.
- Converse, inverse, and contrapositive directions; necessary and sufficient conditions.
- Quantifier order and dependent witnesses; free variables; empty-domain truth; existence versus uniqueness.
- Element/subset distinctions, complement universes, and finite/infinite function differences.
- Integer witnesses, nonzero divisors, proof cases, and both directions of equivalences.
- Induction bases, successor versus two-step propagation, and prime-factorisation existence versus uniqueness.
- Equal counting multiplicities, leading zeros, repetition, overlaps, and deterministic guarantees versus probability.
- Negative dividends, positive remainder convention, gcd domain, Bézout, and the prime hypothesis in Euclid's lemma.
- Modular inverse/cancellation conditions, solution moduli, constructive Chinese remainder existence, and compatibility for non-coprime moduli.
- Affine-cipher reversibility explicitly distinguished from modern security.
- Graph conventions, isolated vertices, Euler connectivity conditions, and Euler versus Hamilton routes.
- Tree singleton cases, full versus arbitrary binary trees, height measured in edges, and spanning versus minimum-cost trees.
- Recursive bases/indexing, evaluation versus definition, repeated work, and powers-of-two recurrence restrictions.
- Input size, arithmetic cost models, tight versus loose asymptotic bounds, and sorting prerequisites.
- Partial versus total correctness, invariant initialisation/maintenance/exit, decreasing measures, empty inputs, all-negative maxima, overflow, and reachability versus shortest paths.

Proofs are reviewed internally, not certified by a theorem prover.

## Build and actual PDF checks

`npm run build` passes:

- **400 question links and 400 solution links**.
- **927 rendered mathematical expressions** and **27 figures**.
- No broken fragment links, duplicate IDs, detected display-math overflow, raw LaTeX, or leftover bold markup.
- Contents pagination reaches a stable page map.

`inspect-pdf.py` passes on the final PDF:

- **119 pages**, **835 PDF links**, and **386 bookmarks**.
- All 400 question destinations have matching solution destinations and incoming PDF links in both directions.
- Destination pages exist and contain their expected labels.
- No detected raw figure markup, replacement characters, or text spans outside page boundaries.

The destination audit validates existence and labels; it is not a simulation of every PDF reader's interaction.

## Visual review

- Contact sheets of the complete PDF were reviewed for overall pagination, unexpected blank pages, cramped layouts, and solution-section continuity.
- Full-size selected pages were reviewed, including the cover, relation diagram, choice tree, and summation invariant.
- All 27 diagram pages are exported by `review-layout.py` for further inspection.
- Corrections included separating crowded choice-tree nodes, keeping short tables together, compacting exercise spillovers without deleting teaching content, and reducing an almost-empty reference spillover.
- Tables, diagrams, mathematical blocks, and individual solutions are protected from internal page breaks where feasible.
- Solutions intentionally begin each chapter's answer group on a new page; some answer-group ending pages consequently have substantial white space.

## Reproducibility

The editable manuscript, per-chapter sources, SVG generator, stylesheet, build script, package lock, Python requirements, check scripts, and JSON audit records are retained locally. See `README.md` for build commands.

No commits or pushes were made. No later volume was started.
