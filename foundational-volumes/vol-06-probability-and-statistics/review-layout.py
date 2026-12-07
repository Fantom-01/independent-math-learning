"""Export contact sheets and every diagram page for human visual review."""
from pathlib import Path
import pymupdf as fitz
import re
root = Path(__file__).parent
doc = fitz.open(root / "probability-and-statistics.pdf")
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
for i in figure_pages:
    doc[i].get_pixmap(matrix=fitz.Matrix(1.3, 1.3)).save(out / f"diagram-page-{i + 1:03}.png")
print({"contact_sheets": (len(doc) + 15) // 16, "diagram_pages": len(figure_pages)})
