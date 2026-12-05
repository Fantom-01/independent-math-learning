# Initial publication record

Prepared for publication on **5 December 2026**.

## Scope

This repository publishes the five completed foundation volumes. Unwritten foundation and exploration titles appear only as roadmaps.

The publication copies preserve the original PDFs and chapter-source bytes. The original local authoring directories were not moved, renamed, or modified.

Repository READMEs were updated for the public layout and licensing. Volume 1's npm scripts were standardised to use its virtual environment, and the obsolete pilot-import npm command was removed.

## Verification

- Every copied chapter matched the SHA-256 hash in its volume's mathematical audit.
- Each PDF matched the original file byte for byte.
- Mathematical checking scripts passed for all five volumes from their new directories.
- PDF inspection scripts passed for all five PDFs from their new directories.
- Relative Markdown links were checked.
- Publication text files were scanned for machine-local paths, common credential patterns, private-key markers, and email addresses.
- PDF metadata and external links were checked for machine-local file references.

The mathematical and PDF checks used an existing local Python environment with the required packages. This publication check was not a clean build of all five books on a second operating system.

## Exclusions

The publication excludes installed dependencies, Python virtual environments, rendering-review images, local generated HTML with machine-specific font URLs, and historical one-time scaffold/pilot-import scripts. These are not required to read or rebuild the completed books.

Quality-control records retain their edition-preparation context. No claim of external peer review is made.

## Licences

Original educational content and diagrams are CC BY 4.0. Production/checking software is MIT. Third-party notices and the applicable licence texts are included; see `LICENSE.md`.
