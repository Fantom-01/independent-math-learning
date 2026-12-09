# Volume 8 · independent review

**Volume:** 8 · Abstract Algebra: Groups, Rings, and Fields
**Reviewer:** Muse Ember 1.1 Free, separate worker/pass (not external peer review)
**Author worker:** Muse Ember 1.1 Free (delegated author role, separate worker)
**Intake PDF SHA-256:** `fb3f20af…1125` · **Post-correction:** `48803de810c30639858bd5b6904964c553ccaeb6e88494156569cfbff60ffb6d`
**Artifacts:** PDF, all 16 chapters, front matter, reference, `figures.mjs`, build/QC scripts, both author suites, every figure page at full size. Full record: `production-review/findings/vol-08-review.md`.

## Verdict

**Acceptable-with-minor-fixes after correction.** Separate-worker Muse Ember pass, not external peer review, not a release approval.

## Coverage

Reviewer suite: 193 checks / 118 labels computationally (186/193 pre-correction — failures were the defects below), whole-class brute force (group/ring/field axioms, A₄ enumeration, cosets/normality, Burnside by enumeration, F₄/F₈ fields, RSA/DH round-trips), SymPy polynomial/minimal-polynomial verification. Figure regression 31/31. Remaining labels manually read/verified (~282); finite checks do not prove theorems.

## Findings (all corrected)

| ID | Severity | Defect → correction |
|---|---|---|
| V8-001 | major | 6.G2 printed (132) with faulty tracking → correct (13), tracking rewritten |
| V8-002 | major (layout) | Contents/bookmarks showed raw `\(mathbb Q\)`/`\(mathbb F_4\)` for Ch.11/13 titles → unicode ℚ/𝔽₄/𝔽₈ titles; contents clean |
| V8-003 | major (figure) | Fig. 5.1 false "G ≅ G/N ⇔…" text → first isomorphism theorem statement |
| V8-004 | major (figure) | Fig. 1.2 showed 3 classes for mod 4 → four classes incl. [3] |
| V8-005 | major (figure) | Fig. 6.1 single 6-ring labelled (123)(456) → two rings with closing arrows 3→1, 6→4 |
| V8-006/007 | minor (figure) | Fig. 4.1 lattice missing cover edges 4<12, 6<12 → routed edges added; Fig. 4.2 third box relabelled union |
| V8-008 | minor (figure) | Fig. 13.2 two labelled words were not Hamming codewords → replaced with genuine codewords (all syndrome-0, distance ≥3 verified) |
| V8-009 | minor (figure) | Fig. 11.1 tree sibling error; Ch.8 caption factor order; dihedral nodes off corners → all fixed |
| V8-010/011 | minor (text) | Garbled/drafting texts (§2.4, §4.4, 2.13, 11.16/17/20, §11.3, §12.6, 12.19 circular argument, 15.08/15.15/15.19, §15.3, 10.14, 9.14) → rewritten; all final answers except 6.G2 were correct |
| V8-012 | major (QC) | Author qc tautologies (9.12 identical literal via dead branch, 2.15 vacuous, 7.13 literal sum, 8.13 hand-listed types, 12.19/12.04 identities) → replaced by derivations/brute force; suite now 376 assertions / 113 labels, all substantive |
| V8-013 | nit | Dead figure code (`homomorphism-kernel` case, unused vars) → tower dead var removed; rest harmless, noted |

Author's disclosed production catches (order-12 abelian count = 2, 15.19 premise, mod-p heading, 6.18 existence rewording, cover volume number) independently confirmed. Stray-root-directory disclosure verified clean (no stray directory; git status shows only untracked vol-08/vol-09).

## Hardening

`qc-mathematics.py` hardened as above. This `verification/` suite supersedes the author's 39-check suite (whose core — independent A₄ enumeration, list-based F₂[x] arithmetic — was sound; its `grp_ok` used one-sided inverses). Volume `QUALITY-CONTROL.md` / `PRODUCTION-STATUS.md` / `README.md` updated with verdict, honest coverage, and final hash.

## Correction log

V8-001…V8-012 applied 2026-12-09 in this volume only; full rebuild (`npm run build` 400/400, 0 overflow), author `inspect-pdf.py` clean, reviewer PDF audit 0/0, affected pages re-inspected full-size. Post-correction SHA-256 above.
