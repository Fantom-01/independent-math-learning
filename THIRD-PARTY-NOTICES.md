# Third-party notices

The educational prose and illustrations are original project content, subject to the scope in `LICENSE.md`. Building the books also uses third-party software.

## KaTeX

The books contain mathematics rendered using KaTeX. The PDFs may embed KaTeX font resources. KaTeX's licence notice is reproduced in `LICENSES/KaTeX-MIT.txt`; it is not replaced by the project's content licence.

## Other build dependencies

The JavaScript build uses Markdown-it and Playwright Core in addition to KaTeX. Python checking and PDF inspection use packages listed in each volume's `requirements.txt`, including SymPy and PyMuPDF. Chrome/Chromium is installed separately.

These tools are not vendored in this repository. Their own licences continue to apply when you install, use, or redistribute them. In particular, do not assume every dependency has the same licence as this project's MIT build scripts; consult the installed packages and upstream terms, including PyMuPDF's licensing options.

Generated PDFs also use fonts available to the rendering system. This notice does not grant rights to redistribute third-party font files separately.
