"""Verify both directions of the standalone exercises and the published hashes."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from shutil import copyfile

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "paper_latex_and_notes/notes/verifier-denominators.tex"
READER = ROOT / "book/verifier-denominators.pdf"
BUILT = ROOT / "build/companion" / READER.name
MANIFEST = READER.with_suffix(".json")


def verify(path):
    pdf = PdfReader(path)
    if len(pdf.pages) != 4:
        raise ValueError("Companion should have four pages")
    names = pdf.named_destinations
    links = set()
    for page_number, page in enumerate(pdf.pages):
        for annotation in page.get("/Annots", []):
            action = annotation.get_object().get("/A", {})
            if action.get("/S") == "/GoTo":
                target = action["/D"]
                links.add((page_number, target, pdf.get_destination_page_number(names[target])))
    expected = {(p, prefix + key, 5 - p) for p, prefix in ((2, "sol:"), (3, "ex:"))
                for key in ("unit", "selection")}
    if links != expected:
        raise ValueError(f"Companion link mismatch: {links ^ expected}")
    print(f"{path.name}: 4 pages, 2 exercises, 4 verified links.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--publish", action="store_true")
    mode.add_argument("--built", action="store_true")
    args = parser.parse_args()
    if args.built or args.publish:
        log = BUILT.with_suffix(".log").read_text(errors="replace")
        if re.search(r"Overfull \\[hv]box|LaTeX Warning|undefined references|Missing character:", log):
            raise ValueError("Review companion LaTeX log")
        verify(BUILT)
        if args.built:
            return
        copyfile(BUILT, READER)
    verify(READER)
    hashes = {str(p.relative_to(ROOT).as_posix()): sha256(p.read_bytes()).hexdigest()
              for p in (SOURCE, READER)}
    if args.publish:
        MANIFEST.write_text(json.dumps(hashes, indent=2) + "\n")
    elif json.loads(MANIFEST.read_text()) != hashes:
        raise ValueError("Stale verifier companion. Run make companion.")


if __name__ == "__main__":
    main()
