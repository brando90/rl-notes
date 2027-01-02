"""Verify the rendered navigation and preserve the earlier source evidence."""
import hashlib
import json
from pathlib import Path
import sys
from pypdf import PdfReader

HERE = Path(__file__).resolve().parents[1]
SOURCE = HERE.parent / "06_author_note_start_29Dec2026"


def check(pdf):
    doc = PdfReader(pdf)
    assert len(doc.pages) == 8
    targets = doc.named_destinations
    links = set()
    urls = set()
    for i, page in enumerate(doc.pages, 1):
        for annot in page.get("/Annots", []):
            action = annot.get_object().get("/A", {})
            if "/URI" in action:
                urls.add(action["/URI"])
            if "/D" in action:
                key = action["/D"]
                j = doc.get_destination_page_number(targets[key]) + 1
                links.add((i, key, j))
    for key, solution in (("var", 7), ("pair", 7), ("units", 8), ("tokens", 8)):
        assert (6, "sol:" + key, solution) in links, key
        assert (solution, "ex:" + key, 6) in links, key
    assert (2, "ex:var", 6) in links
    assert len(urls) == 8 and all(u.startswith("https://") for u in urls)
    print("8 pages, 4 exercise round trips, 1 inline link, 8 distinct source URLs")
    manifest = json.loads((SOURCE / "source_manifest.json").read_text())
    for item in manifest["supporting_captures"]:
        path = SOURCE / item["path"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == item["sha256"], path
        assert path.stat().st_size == item["size_bytes"], path
        assert (SOURCE / item["transcription"]).is_file()
        if "page_count" in item:
            assert len(PdfReader(path).pages) == item["page_count"]
    print("Experiment 06 supporting capture hashes, sizes, PDF counts and sidecars verified")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "advantage_01-02-2027.pdf")
