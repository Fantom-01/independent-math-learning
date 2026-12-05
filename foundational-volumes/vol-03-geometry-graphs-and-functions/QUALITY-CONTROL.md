# Volume 3 — quality-control record

**Geometry, Graphs, and Functions** · First study edition, 2026  
**112 PDF pages · 14 chapters · 33 diagrams · 350 questions**

This edition was internally authored and checked. It has not been
externally peer-reviewed or classroom-tested. Computation and visual
review reduce errors but do not establish that every sentence is
infallible.

## Structure and continuity

- Prerequisites are the arithmetic and algebra of Volumes 1–2.
- Trigonometry is deliberately staged: right triangles first, then the
  unit circle and general triangles.
- Every chapter has a starting point, destination, readiness check,
  explanations, worked examples, guided practice, summary, and the six
  agreed independent-exercise categories.
- **42 readiness questions**, **28 guided-practice questions**, and
  **280 independent exercises** make **350 indexed questions**.
- Every label has a matching worked solution. Solutions appear after
  the reference, at the end of the book.
- The cover, linked contents with page numbers, study guide, glossary,
  notation reference, and formula reference are included.

## Computational checks

`qc-mathematics.py` passed:

- **296 indexed checks covering 292 distinct question labels.**
  These recompute exact arithmetic, trigonometric values, rounded angles,
  geometric lengths and areas, vectors, line equations, function domains
  and ranges, inverse identities, and equation or inequality solution sets.
- **30 additional worked-example checks.**
- **15 additional geometric identity and coordinate checks**, including
  the cosine-rule construction, the two SSA placements, and square areas
  on a right triangle.
- Matching unique question/solution labels, balanced mathematics
  delimiters, and closed figure blocks.

These are checks of recorded mathematical results, not an automatic
proofreader for every printed equation or sentence. Conceptual questions,
proofs, and model assumptions were reviewed editorially. Source hashes
are recorded in `mathematics-audit.json`.

## Editorial mathematical review

The review checked in particular:

- Flat-plane assumptions for angle and polygon facts.
- Angle vertices, correspondence, included-angle conditions, and the
  difference between congruence and similarity.
- Strict triangle inequalities and nondegenerate lengths.
- Squared and cubed scale factors; hypotenuse identification and the
  converse of Pythagoras.
- Radius versus diameter; exact π; sector angle units and boundary edges.
- Circle-angle arc correspondence, tangent perpendicularity, and cyclic
  angle conditions.
- Curved versus total surface area, slant versus perpendicular height,
  and formulas supplied without pretending to have proved them.
- Reference-angle side labels, inverse-trig meaning, calculator modes,
  eye heights, and horizontal-distance assumptions.
- Positions versus displacements, transformation centres, zero-vector
  direction, and noncommuting transformations.
- Vertical-line gradients, horizontal/vertical perpendicular cases,
  and slope units.
- Domain/codomain/range distinctions; intermediate composition domains;
  inverse branches and one-to-one restrictions.
- Inside graph shifts, reciprocal horizontal scales, quadratic
  inequalities, and feasible-domain optimisation.
- Root multiplicities, cancelled holes versus asymptotes, and sign
  analysis across denominator exclusions.
- Exponential monotonicity, log-axis interpretation, and discrete versus
  continuous time.
- Radian formulas, quadrant signs, trig periods, principal inverse
  branches, and interval endpoints.
- Sine-rule ambiguity, triangle-angle sums, cosine-rule signs, and
  nonzero-vector restrictions in the dot-product angle formula.
- The distinction between a general proof, an approximation, and
  numerical or measured evidence.

## Figures and visual review

All **33 individual diagrams** were rendered and reviewed in contact
sheets. Selected PDF pages were enlarged to check the circle-angle
theorem, tangent geometry, ambiguous triangles, inverse-branch table,
and contents page.

The full PDF was also examined in page contact sheets. Refinements included:

- Moving a diagram label to avoid crowding another label.
- Using a two-column solutions subsection within the contents so the
  navigation does not spill just two entries onto another page.
- Consolidating a repetitive closing passage so the final challenge is
  not isolated on a near-empty page.

Drawings were compared with their labels and stated relationships:
corresponding side marks, right-angle markers, square side proportions,
circle endpoints, ray directions, function mappings, excluded points,
asymptote-separated branches, and the two SSA triangle placements.

Diagrams are illustrations, not instructions to measure the page.
Sampled curves are visual aids; exact algebra supplies the corresponding
roots, domains, and identities.

## Rendering and actual PDF checks

The final browser build passed with:

- **1,626 mathematics expressions** rendered in strict mode.
- All **33 figures** and unique IDs present.
- No missing internal targets, duplicate IDs, overflowing display
  equations, raw fraction commands, or raw Markdown bold markers.

The actual PDF inspection passed with:

- **112 pages**.
- **731 internal links**: 700 reciprocal question/solution links and
  31 contents links.
- Every reciprocal target present, on a valid page containing the
  expected question or answer label.
- **342 PDF bookmarks**.
- No raw figure placeholders or replacement characters in extracted text.
- No extracted text extending outside a page.

Contents numbers were re-rendered until their page references stabilised.
The final short-page scan found no accidental near-empty pages beyond
the intentionally sparse cover.

## Remaining validation

Learner use is the next important test. Report unclear explanations,
ambiguous conditions, or suspected errors by section or question label.
The labels can remain stable while pagination changes in a corrected
edition.
