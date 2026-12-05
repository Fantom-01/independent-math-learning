# Volume 1 — quality-control record

## Edition checked

**Numbers and Mathematical Thinking — Volume 1**  
First study edition, 2026 · 107 PDF pages

This is an internally authored and checked self-study edition. It has not
been externally peer-reviewed or classroom-tested. These checks reduce the
risk of errors; they do not make the book infallible.

## Contents and teaching structure

- All 12 planned chapters are present in prerequisite order.
- Each chapter states its starting point and destination.
- There are **37 readiness questions**, **26 guided-practice questions**,
  and **250 independent exercises**: **313 questions in total**.
- Every chapter includes explanation, worked examples, a summary, and the
  six agreed independent-exercise categories.
- Every labelled question has a worked solution; solutions are collected
  after the quick reference, at the end of the book.
- Chapters revisit earlier skills through cumulative questions.
- A cover, linked contents with page numbers, study guide, glossary, symbol
  reference, and complete multiplication table are included.
- No foreword, preface, or full subject index has been added.

## Mathematical checks

`qc-mathematics.py` passed:

- **299 checks on indexed answers**, using exact fractions and decimal
  arithmetic where needed.
- **27 additional worked-example checks.**
- **144 multiplication-table entries checked.**
- Matching, unique question/solution identifiers and balanced mathematical
  delimiters in all chapter sources.

The check script independently recomputes the recorded results. It does
not automatically read and prove every sentence or parse every printed
equation. Conceptual material was reviewed separately during the editorial
pass, including:

- Zero denominators and the distinction between zero divided by a nonzero
  number and division by zero.
- Reference wholes, equivalent fractions, and preservation of value.
- Remainders and practical rounding up versus complete groups.
- The status of zero and one in parity and prime-number definitions.
- Order versus absolute value; signed subtraction and sign-rule conditions.
- Nonzero-base restrictions for zero and negative exponents.
- The nonnegative square-root convention and left-to-right equal priorities.
- Constant-rate and idealised worker assumptions in proportion.
- Original versus updated bases for percentages, successive changes, and
  percentage points.
- Dimensional conversion factors, rounded measurement bounds, and units.
- The scope of a counterexample versus an argument covering every case.

Source hashes are recorded in `mathematics-audit.json` so that later edits
can be distinguished from this checked edition.

## Figures and typesetting

- **21 original vector diagrams** were drawn for this volume.
- Fraction strips use equal-sized wholes; subdivided strips preserve the
  shaded amount.
- Pie sectors, grids, arrays, group counts, and labelled dimensions were
  compared with the accompanying examples.
- Meaning is not conveyed by colour alone: outlines, positions, counts,
  labels, and captions also distinguish the quantities.
- **970 mathematical expressions** rendered without strict-mode errors.
- All worked-example headings use the same style.
- Currency calculations use NGN where the mathematics font lacks the
  naira glyph; the equivalence to ₦ is explained in the reference.

## Actual PDF checks

`inspect-pdf.py` passed against the delivered PDF:

- **107 pages.**
- **653 internal links:** 626 reciprocal question/solution links and
  27 contents links.
- Every question and answer destination exists, points to a valid page,
  and has the expected label on that page.
- **318 PDF bookmarks.**
- No raw `\frac` commands, Markdown bold markers, figure placeholders, or
  replacement characters found in the extracted PDF text.
- No extracted text extends outside a page.

The browser build also checked for duplicate IDs, missing link targets,
and overflowing display equations. All passed.

Contents numbers were resolved from the generated PDF, then the book was
rendered again until those page references stabilised.

## Layout review

All pages were reviewed as rendered contact sheets, with enlarged samples
of the cover, contents, chapter openings, fraction explanations and
diagrams, and solutions. This was a layout review, not a claim that every
page received an independent human proofread.

Corrections included:

- Preventing the contents note from spilling onto a separate page.
- Moving a repeated study instruction into the book-wide guide instead
  of leaving a one-paragraph page after the fractions chapter.
- Keeping the multiplication table together on its own reference page.
- Keeping individual questions and worked solutions together where they
  fit on one page, and avoiding detached heading labels.

## Remaining validation

The most valuable next check is a learner working through the book without
additional teaching. Note any unexplained step, ambiguous question,
misleading diagram, or incorrect result by its section or question label.
Those observations can drive a corrected edition without renumbering the
exercises.
