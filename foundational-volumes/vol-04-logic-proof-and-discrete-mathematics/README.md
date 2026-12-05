# Volume 4 · Logic, Proof, and Discrete Mathematics

Fourth foundation volume in **Mathematics for Independent Learners**.

## Read

- `logic-proof-and-discrete-mathematics.pdf` — primary reading edition.
- `logic-proof-and-discrete-mathematics.html` — linked HTML companion, generated locally by the build and not committed.
- `complete-manuscript.md` — combined editable text, with solutions at the end.
- `chapters/` — authoritative individual chapter sources, with a solution marker separating each chapter's answers.
- `QUALITY-CONTROL.md` — checks performed and limitations.

The prerequisite is arithmetic/algebra from Volumes 1–2 and function language from Volume 3. Calculus and programming experience are not required.

## Chapters

1. Statements, Connectives, and Truth Tables
2. Implication, Equivalence, and Valid Arguments
3. Predicates, Quantifiers, and Precise Negation
4. Sets, Membership, and Set Algebra
5. Relations, Equivalence, Order, and Functions
6. Building Proofs and Finding Counterexamples
7. Induction, Well-Ordering, and Invariants
8. Counting Choices, Orders, and Subsets
9. Binomial Counting, Inclusion–Exclusion, and Pigeonholes
10. Divisibility, Primes, and the Euclidean Algorithm
11. Modular Arithmetic and Finite Encodings
12. Graphs, Paths, and Connectivity
13. Trees, Hierarchies, and Spanning Connections
14. Recursive Definitions and Recurrences
15. Algorithms, Growth, and Efficiency
16. Algorithm Correctness and Mathematical Problem-Solving

Every chapter contains three readiness questions, two guided-practice questions, and twenty independent exercises across the six agreed categories: **400 indexed questions total**. A multipart question counts as one indexed question.

All solutions are placed in the final part. Question labels link to solutions; solution labels link back. Contents show actual PDF page numbers, and the PDF includes bookmarks.

## Rebuild

Requirements: Node.js, Python 3, and Google Chrome. From this directory:

```sh
npm ci
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
npm run check:math
npm run build
.venv/bin/python inspect-pdf.py logic-proof-and-discrete-mathematics.pdf
.venv/bin/python review-layout.py
```

`CHROME_PATH` can select a Chrome executable; `PYTHON` can select an alternative Python with PyMuPDF installed.

`build-book.mjs` renders Markdown, KaTeX mathematics, and original SVG diagrams; stabilises the contents page map; and audits HTML links and maths overflow. `inspect-pdf.py` checks actual PDF destinations, text bounds, and bookmarks. `review-layout.py` exports contact sheets and every diagram page.

Historical scaffold-creation tooling is omitted from this publication and is not needed for rebuilding.

All diagrams are original generated SVG. No stock imagery, external visual assets, external contributors, or subagents were used in the initial authoring.

## Licensing

Book content and original diagrams: **CC BY 4.0**. Production/checking code and stylesheets: **MIT**. See the repository's [licensing guide](../../LICENSE.md).
