# Independent Math Learning

A progressive self-study mathematics series for independent learners: start with numbers, build careful reasoning, and connect the mathematics to programming and useful applications.

The series has two tracks:

- **Foundational volumes:** systematic explanations, worked examples, readiness checks, guided practice, varied exercises, and complete worked solutions.
- **Exploration volumes:** future problem- and object-led journeys that use the foundations to investigate interesting mathematics.

## Read the completed books

The PDFs are self-contained. Each has a cover, clickable contents, bookmarks, and question-to-solution links with return links. All solutions are collected at the back.

| Volume | Book | PDF | Pages | Indexed questions |
|---|---|---|---:|---:|
| 01 | [Numbers and Mathematical Thinking](foundational-volumes/vol-01-numbers-and-mathematical-thinking/) | [Read / download](foundational-volumes/vol-01-numbers-and-mathematical-thinking/numbers-and-mathematical-thinking.pdf) | 107 | 313 |
| 02 | [Algebra Foundations](foundational-volumes/vol-02-algebra-foundations/) | [Read / download](foundational-volumes/vol-02-algebra-foundations/algebra-foundations.pdf) | 96 | 300 |
| 03 | [Geometry, Graphs, and Functions](foundational-volumes/vol-03-geometry-graphs-and-functions/) | [Read / download](foundational-volumes/vol-03-geometry-graphs-and-functions/geometry-graphs-and-functions.pdf) | 112 | 350 |
| 04 | [Logic, Proof, and Discrete Mathematics](foundational-volumes/vol-04-logic-proof-and-discrete-mathematics/) | [Read / download](foundational-volumes/vol-04-logic-proof-and-discrete-mathematics/logic-proof-and-discrete-mathematics.pdf) | 119 | 400 |
| 05 | [Linear Algebra](foundational-volumes/vol-05-linear-algebra/) | [Read / download](foundational-volumes/vol-05-linear-algebra/linear-algebra.pdf) | 121 | 400 |
| 06 | [Probability and Statistics](foundational-volumes/vol-06-probability-and-statistics/) | [Read / download](foundational-volumes/vol-06-probability-and-statistics/probability-and-statistics.pdf) | 110 | 400 |
| 07 | [Calculus](foundational-volumes/vol-07-calculus/) | [Read / download](foundational-volumes/vol-07-calculus/calculus.pdf) | 130 | 400 |
| 08 | [Abstract Algebra: Groups, Rings, and Fields](foundational-volumes/vol-08-abstract-algebra/) | [Read / download](foundational-volumes/vol-08-abstract-algebra/abstract-algebra.pdf) | 110 | 400 |
| 09 | [Numerical Methods and Optimisation](foundational-volumes/vol-09-numerical-methods-and-optimisation/) | [Read / download](foundational-volumes/vol-09-numerical-methods-and-optimisation/numerical-methods.pdf) | 111 | 400 |

A multipart exercise counts as one indexed question. See each volume's `QUALITY-CONTROL.md` for its checks and limitations.

## Planned foundation volumes

| Volume | Working title |
|---|---|
| 10 | Multivariable Calculus and Differential Equations |
| 11 | Real Analysis |
| 12 | Advanced Linear Algebra and Geometry |
| 13 | Topology |
| 14 | Complex Numbers and Complex Analysis |

Later titles, numbering, and boundaries are provisional. This is a teaching route, not a strict prerequisite chain: some subjects can be studied in parallel, and complex arithmetic can be introduced before a full complex-analysis course.

Planned books are listed here rather than represented by empty folders. Only Volumes 01–09 currently exist.

## Exploration track

The [exploration roadmap](exploration-volumes/README.md) includes symmetry, networks, fractals, surfaces, quaternions, lattices, and exceptional symmetry. These are optional explorations, not a second compulsory checklist.

## Repository structure

```text
independent-math-learning/
├── README.md
├── LICENSE.md
├── LICENSES/
├── foundational-volumes/
│   ├── vol-01-numbers-and-mathematical-thinking/
│   ├── vol-02-algebra-foundations/
│   ├── vol-03-geometry-graphs-and-functions/
│   ├── vol-04-logic-proof-and-discrete-mathematics/
│   ├── vol-05-linear-algebra/
│   ├── vol-06-probability-and-statistics/
│   ├── vol-07-calculus/
│   ├── vol-08-abstract-algebra/
│   └── vol-09-numerical-methods-and-optimisation/
└── exploration-volumes/
    └── README.md
```

Each completed volume keeps its PDF, editable chapter sources, combined manuscript, original diagram generator, build scripts, dependency manifests, and audit records together. Dependencies, virtual environments, rendered review images, and machine-specific generated HTML are not committed.

## Build a volume

You only need the PDF to read. To rebuild, enter a volume directory and follow its README. The common setup is:

```sh
npm ci
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
npm run check:math
npm run build
```

The scripts require Node.js, Python 3, and Chrome/Chromium. Set `CHROME_PATH` if its executable differs from the default macOS Chrome path. `PYTHON` overrides the build's Python executable. The checked commands use POSIX paths; Windows users must adapt virtual-environment paths.

Run the volume's PDF inspection command after building. Generated HTML uses locally installed KaTeX assets and is intended for local reading, not deployment unchanged to GitHub Pages.

Historical one-time scaffold and pilot-import scripts are intentionally omitted: they are not needed to rebuild a completed book and could overwrite edited production files.

## Status, authorship, and corrections

These are **AI-assisted first study editions**, developed through an iterative authoring process and internally checked. They have not been independently peer-reviewed or classroom-tested. Finite computational tests are not proofs of every general claim, and passing a rendering check does not establish mathematical correctness.

The retained audit files and quality-control notes describe the checks at each edition's preparation time; they are not continuously updated CI results. Statements about local-only work in those historical notes refer to the original authoring stage, before this repository was published.

Corrections are welcome through issues or pull requests. Please identify the volume, chapter/question label or PDF page, and the proposed correction with reasoning. Contributions should use the applicable licence described below.

## Licence and attribution

- **Books, exercises, solutions, documentation, and original diagrams:** [CC BY 4.0](LICENSES/CC-BY-4.0.txt).
- **Build and checking code, stylesheets, and configuration:** [MIT](LICENSES/MIT.txt).

See [LICENSE.md](LICENSE.md) for the scope and an attribution example. Third-party materials retain their own licences; see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
