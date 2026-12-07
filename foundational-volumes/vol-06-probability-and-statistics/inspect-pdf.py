"""Inspect PDF destinations, reciprocal links, bookmarks, and text bounds."""
import json
import sys
from pathlib import Path
import pymupdf

doc = pymupdf.open(sys.argv[-1])
names = doc.resolve_names()
page_map = {name: data["page"] + 1 for name, data in names.items() if data.get("page", -1) >= 0}
if "--map" in sys.argv:
    print(json.dumps(page_map))
    raise SystemExit

links = [link for page in doc for link in page.get_links()]
questions = {name for name in names if name.startswith("question-")}
answers = {name for name in names if name.startswith("answer-")}
assert len(questions) == len(answers) == 400, (len(questions), len(answers))
for q in questions:
    a = q.replace("question-", "answer-", 1)
    assert a in answers, q
    assert any(link.get("nameddest") == a for link in doc[names[q]["page"]].get_links()), (q, "outbound solution link")
    assert any(link.get("nameddest") == q for link in doc[names[a]["page"]].get_links()), (a, "return link")
    for name in (q, a):
        assert any(link.get("nameddest") == name for link in links), name
        assert 0 <= names[name]["page"] < len(doc), name
        label = name.split("-", 1)[1].replace("-", ".")
        assert label in doc[names[name]["page"]].get_text(), name

for number in range(1, 17):
    assert f"chapter-{number}" in names, number
    assert f"solutions-{number}" in names, number
assert "how-to-use" in names and "quick-reference" in names and "worked-solutions" in names
assert names["chapter-1"]["page"] < names["chapter-16"]["page"] < names["worked-solutions"]["page"]

text = "\n".join(page.get_text() for page in doc)
assert "\\frac" not in text
assert "**" not in text
assert ":::figure" not in text
assert "\ufffd" not in text
assert len(doc.get_toc()) > 70, len(doc.get_toc())

# Check that body text is inside the page; headings, links and formulas are included.
outside = []
for i, page in enumerate(doc):
    for block in page.get_text("dict")["blocks"]:
        if "lines" not in block:
            continue
        for line in block["lines"]:
            for span in line["spans"]:
                x0, y0, x1, y1 = span["bbox"]
                if x0 < -1 or y0 < -1 or x1 > page.rect.width + 1 or y1 > page.rect.height + 1:
                    outside.append({"page": i + 1, "text": span["text"], "bbox": span["bbox"]})
assert not outside, outside[:5]

figure_captions = sum(1 for page in doc for match in [page.get_text()] if "Figure " in match)
report = {
    "pages": len(doc),
    "questions": len(questions),
    "solutions": len(answers),
    "pdf_links": len(links),
    "bookmarks": len(doc.get_toc()),
    "all_reciprocal_destinations_valid": True,
    "raw_markup_found": False,
    "text_outside_page": len(outside),
}
output = Path(sys.argv[-1]).parent
(output / "pdf-audit.json").write_text(json.dumps(report, indent=2))
review = output / "review"
review.mkdir(exist_ok=True)
sample_pages = {0, 1, 2}
for anchor in ["how-to-use", "chapter-1", "chapter-3", "chapter-5", "chapter-8",
               "chapter-10", "chapter-12", "chapter-14", "chapter-16",
               "quick-reference", "worked-solutions"]:
    sample_pages.add(names[anchor]["page"])
for needle in ["A histogram", "The 95% interval", "Simpson's paradox", "The standard normal",
               "Randomisation", "Bayes", "sampling distribution"]:
    for i, page in enumerate(doc):
        if needle.lower() in page.get_text().replace("\n", " ").lower():
            sample_pages.add(i)
            break
for i in sorted(sample_pages):
    if 0 <= i < len(doc):
        doc[i].get_pixmap(matrix=pymupdf.Matrix(1.1, 1.1)).save(review / f"page-{i+1:03}.png")
print(json.dumps(report, indent=2))
