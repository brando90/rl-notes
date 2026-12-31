"""Optional second PDF engine. Run with PyMuPDF installed from the repository root."""
from collections import Counter
from pathlib import Path
import sys

import pymupdf

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from paper_latex_and_notes.support.tutorial import ORDER, OUTPUT, SOURCES


def compare():
    combined = pymupdf.open(OUTPUT)
    inputs = {tag: pymupdf.open(path) for tag, path in SOURCES.items()}
    checked = 0
    kinds = Counter()
    for page, (tag, i) in zip(combined, ORDER, strict=True):
        links = page.get_links()
        for link in links:
            if not link["from"].intersects(page.rect):
                raise ValueError(f"Link off page {page.number + 1}")
            if "uri" in link:
                kinds["external"] += 1
            elif 0 <= link.get("page", -1) < len(combined):
                kinds["internal"] += 1
            else:
                raise ValueError(f"Unresolved link on page {page.number + 1}")
        if tag == "guide":
            continue
        original = inputs[tag][i - 1]
        left, right = original.get_pixmap(dpi=110), page.get_pixmap(dpi=110)
        if left.irect != right.irect or left.samples != right.samples:
            raise ValueError(f"Different rendering on {tag} page {i}")
        for old, new in zip(original.get_links(), links, strict=True):
            if "uri" in old:
                same = old["uri"] == new.get("uri")
            else:
                same = (ORDER[new["page"]] == (tag, old["page"] + 1)
                        and new.get("to") == old.get("to"))
            if not same or old["from"] != new["from"]:
                raise ValueError(f"Changed link on {tag} page {i}")
        checked += 1
    if checked != 64 or kinds != {"external": 31, "internal": 203}:
        raise ValueError((checked, kinds))
    print(f"PyMuPDF {pymupdf.VersionBind}: {checked}/64 pages identical at 110 dpi. "
          f"{kinds['internal']} internal links resolved, {kinds['external']} source URLs retained.")


if __name__ == "__main__":
    compare()
