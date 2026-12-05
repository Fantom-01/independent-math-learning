# Volume 5 — quality-control record

**Linear Algebra** · First study edition, 2026  
**121 PDF pages · 16 chapters · 26 teaching diagrams · 400 indexed questions**

This edition was internally authored and checked by the main model alone. It has not been independently peer-reviewed or classroom-tested. Exact computation, editorial review, and visual checks reduce errors; they do not establish that every printed sentence is infallible.

## Structure and continuity

- Prerequisites are arithmetic/algebra, coordinates/functions, and elementary proof language from Volumes 1–4. No calculus or programming experience is assumed.
- Concrete vectors and systems precede abstract spaces and bases.
- Every chapter has a starting point, destination, readiness check, worked explanations, guided practice, summary, and the six agreed independent-exercise categories.
- **48 readiness questions + 32 guided questions + 320 independent exercises = 400 indexed questions.** Multipart questions count as one label.
- Every question has a matching solution; all solutions appear after the chapters and reference.
- Cover, clickable contents with actual page numbers, study guidance, notation/glossary reference, bookmarks, and reciprocal question/solution navigation are included.
- All 26 teaching diagrams and the cover artwork are original generated SVG; no external visual assets or licences are required.

## Computational mathematical checks

`npm run check:math` passes **1,123 assertions**, recorded in `mathematics-audit.json`:

- **245 indexed assertions covering 219 distinct question labels.** These recompute selected vector operations, projections, systems, row reductions, matrix products and inverses, basis coordinates, ranks and null spaces, determinants, eigenpairs and powers, QR identities, least-squares fits and residuals, quadratic forms, singular values, approximation errors, and minimum-norm solutions.
- **54 further worked-example, geometry, and repeated-update checks**, including the three-equation elimination example, polynomial evaluation, rectangular multiplication, projection, four fundamental subspaces, spectral reconstruction, SVD reconstruction, signed area, and the ellipse's eigen-directions.
- **615 finite structural assertions** on all 81 real 2-by-2 matrices with entries in {−1,0,1}: rank–nullity, transpose determinants, Gram-matrix kernels, inverse reconstruction where invertible, and squared-norm identities for selected inputs.
- **209 structural assertions** covering label matching, uniqueness, chapter membership, required teaching sections, balanced mathematical delimiters, and closed figure blocks.

These counts refer to assertions, not automatically verified complete solutions. Multiple assertions may concern one question, and a finite family is not a proof of an unbounded theorem. Conceptual answers and prose proofs were reviewed editorially, not by a theorem prover.

SHA-256 hashes of all sixteen chapter files are recorded in the mathematical audit.

## Editorial mathematical review

The review checked especially:

- Positions versus displacements; component order, units, negative scaling, and the zero vector.
- Norm versus squared norm; projection coefficient versus vector; nonzero denominators; undefined zero-vector angles.
- Linear equations versus nonlinear restrictions; degenerate equations, consistency, and full parameter families.
- Reversible row operations, augmented entries, pivot columns, and parameter values requiring separate cases.
- Matrix multiplication dimensions and order; transpose reversal; invalid cancellation and zero-product assumptions.
- Linear versus affine maps, fixing zero as necessary but insufficient, and homogeneous coordinates.
- Two-sided versus one-sided inverses; square versus rectangular uniqueness/reachability.
- Span versus practical nonnegative combinations; subspace closure, empty spans, polynomial and matrix examples.
- Independence, basis uniqueness, original pivot columns versus reduced columns, and coordinate-change conventions.
- Kernel/image ambient spaces; rank–nullity; row space and left null space; affine solution families.
- Determinant sign versus absolute volume; row scaling versus whole-matrix scaling; determinant magnitude versus conditioning.
- Nonzero eigenvectors, zero eigenvalues, repeated-root multiplicity versus eigenspace dimension, and the absence of a real eigenbasis.
- Column-stochastic update conventions, stationary components, decaying deviations, and oscillation counterexamples.
- Orthogonal versus orthonormal lists; tall versus square Q; zero Gram–Schmidt residuals; projection uniqueness.
- Least-squares coefficient versus output uniqueness, vertical residuals in line fitting, rank deficiency, and QR computation.
- Symmetric quadratic forms, off-diagonal factors of two, semidefinite boundary cases, centring, and feature scaling.
- Rectangular SVD dimensions, nonnegative singular values, rank-one reconstruction, norm conventions, minimum-norm fitting, and sensitivity.

### Explicit proof-status boundaries

- Full existence in the real spectral theorem is stated and used without a complete proof.
- General truncated-SVD best-approximation optimality is likewise explicitly used without a complete proof.
- The SVD construction is derived from the stated spectral theorem and orthonormal basis extension.
- General determinant product/transposition identities are stated with their multilinearity basis, without a full derivation.
- Numerical computation recommendations are guidance, not a completed course in numerical stability.

The volume does not claim to be a graduate treatment, a full complex theory, or a formal proof certification.

## Build and PDF checks

`npm run build` passes:

- **400 question labels and 400 solution labels**.
- **699 rendered mathematical expressions** and **26 figures**.
- No broken HTML fragment links, duplicate IDs, detected display-math overflow, raw fraction commands, or leftover bold markup.
- Contents pagination stabilises before the final PDF is accepted.

`inspect-pdf.py` passes on the final PDF:

- **121 pages · 835 links · 362 bookmarks**.
- Every question and solution has a valid named destination containing the expected label.
- For each question, an outbound solution link exists on its actual PDF page; a corresponding return link exists on the solution page.
- No detected raw figure markup, replacement characters, or text spans outside page boundaries.

The link audit checks PDF annotations and destinations. It is not a simulation of every PDF reader.

## Visual review

- Contact sheets of the complete book were reviewed for pagination, unexpected blank pages, formula/table layout, and solution continuity.
- Selected full-size pages were reviewed, including vector addition, projection, the four-subspace diagram, the ellipse, SVD, the schematic plane projection, and the contents.
- All 26 diagram pages are exported by `review-layout.py` for further inspection.
- Plane-coordinate diagrams use equal x/y unit scales. The mixing time-series chart intentionally uses different axis scales. The three-dimensional projection and dimension strips are explicitly schematic.
- Layout corrections included compacting a front-matter spillover, keeping short tables together, grouping the later reference material on its own page, and balancing Chapter 10's exercise continuation.
- Chapters and chapter-specific answer groups begin on fresh pages. Their final pages may intentionally contain white space.
- No teaching material was deleted to force a target page count.

## Reproducibility and files

Editable chapter sources, the combined manuscript, HTML companion, SVG generator, stylesheet, build scripts, package lock, Python requirements, JSON audits, and visual-review exports are retained locally. See `README.md` for commands.

No subagents, external contributors, commits, or pushes were used. No later volume was started.
