"""Export contact sheets and every diagram page for human visual review,
and run an automated ink/bounding-box audit on each diagram page.
"""
from pathlib import Path
import json
import re
import pymupdf as fitz

root = Path(__file__).parent
doc = fitz.open(root / "advanced-linear-algebra.pdf")
out = root / "review"
out.mkdir(exist_ok=True)

for start in range(0, len(doc), 16):
    sheet = fitz.open()
    page = sheet.new_page(width=840, height=1188)
    for slot, i in enumerate(range(start, min(start + 16, len(doc)))):
        x, y = (slot % 4) * 210, (slot // 4) * 297
        page.show_pdf_page(fitz.Rect(x + 5, y + 15, x + 205, y + 292), doc, i)
        page.insert_text((x + 10, y + 12), str(i + 1), fontsize=10)
    page.get_pixmap().save(out / f"contact-{start + 1:03}.png")
    sheet.close()

figure_pages = [i for i, p in enumerate(doc) if re.search(r"Figure \d+\.\d+\.", p.get_text())]
caption_numbers = []
audit = []
issues = []
for i in figure_pages:
    page = doc[i]
    doc[i].get_pixmap(matrix=fitz.Matrix(1.3, 1.3)).save(out / f"diagram-page-{i + 1:03}.png")
    captions = re.findall(r"Figure (\d+)\.(\d+)\.", page.get_text())
    caption_numbers += [f"{a}.{b}" for a, b in captions]
    pix = page.get_pixmap(colorspace=fitz.csGRAY, alpha=False)
    w, h, stride = pix.width, pix.height, pix.stride
    data = pix.samples
    ink = 0
    minx, miny, maxx, maxy = w, h, -1, -1
    for yy in range(h):
        row = yy * stride
        for xx in range(w):
            if data[row + xx] < 245:
                ink += 1
                if xx < minx: minx = xx
                if xx > maxx: maxx = xx
                if yy < miny: miny = yy
                if yy > maxy: maxy = yy
    fraction = ink / (w * h)
    # 1 pt margin at 72 dpi; pixmap is 72 dpi by default
    edge_ok = minx >= 10 and miny >= 10 and maxx <= w - 10 and maxy <= h - 10
    drawings = len(page.get_drawings())
    record = {
        "page": i + 1,
        "captions": [f"{a}.{b}" for a, b in captions],
        "ink_fraction": round(fraction, 4),
        "content_bbox": [minx, miny, maxx, maxy],
        "inside_margins": edge_ok,
        "vector_drawings": drawings,
    }
    audit.append(record)
    if not edge_ok:
        issues.append(f"page {i + 1}: ink reaches page edge")
    if fraction < 0.005:
        issues.append(f"page {i + 1}: figure page nearly blank (ink {fraction:.4f})")
    if drawings == 0:
        issues.append(f"page {i + 1}: no vector drawing on figure page")
    if not captions:
        issues.append(f"page {i + 1}: figure caption not matched")

dupes = sorted({c for c in caption_numbers if caption_numbers.count(c) > 1})
if dupes:
    issues.append(f"duplicate figure numbers: {dupes}")

summary = {
    "contact_sheets": (len(doc) + 15) // 16,
    "diagram_pages": len(figure_pages),
    "distinct_figure_numbers": len(set(caption_numbers)),
    "duplicate_figure_numbers": dupes,
    "min_ink_fraction": min((r["ink_fraction"] for r in audit), default=None),
    "max_ink_fraction": max((r["ink_fraction"] for r in audit), default=None),
    "issues": issues,
}
(out / "diagram-audit.json").write_text(json.dumps({"summary": summary, "pages": audit}, indent=2) + "\n")
print(json.dumps(summary, indent=2))
