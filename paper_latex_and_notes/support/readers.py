"""Build GitHub reading copies from one LaTeX run, or check the committed set."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil

from pypdf import PdfReader, PdfWriter
from pypdf.generic import DictionaryObject, NameObject, TextStringObject

BOOK = Path("paper_latex_and_notes/rl_notes")
INPUT = Path("build/00_main.pdf")
COPIES = [BOOK / "00_main.pdf", Path("rl-notes.pdf"), Path("book/rl-notes.pdf")]
ANSWERS = BOOK / "solutions/solutions.pdf"
ANARRES = Path("book/anarres.pdf")
MANIFEST = BOOK / "readers.json"
FULL = "https://github.com/brando90/rl-notes/blob/main/rl-notes.pdf"


def chapters() -> list[Path]:
    order = re.findall(r"\\input\{(chapters/[^}]+)\}", (BOOK / "00_main.tex").read_text())
    return [BOOK / f"{item}.tex" for item in order]


def fingerprint(files: list[Path]) -> dict[str, str]:
    return {p.as_posix(): sha256(p.read_bytes()).hexdigest() for p in sorted(files)}


def manifest() -> str:
    sources = [*BOOK.rglob("*.tex"), *BOOK.rglob("*.bib"),
               Path("paper_latex_and_notes/support/readers.py")]
    documents = COPIES + [p.with_suffix(".pdf") for p in chapters()] + [ANSWERS, ANARRES]
    pdfs = fingerprint(documents)
    if len({pdfs[p.as_posix()] for p in COPIES}) != 1:
        raise SystemExit("Full PDF copies differ. Run make book.")
    if set(BOOK.glob("chapters/*.pdf")) != {p.with_suffix(".pdf") for p in chapters()}:
        raise SystemExit("Chapter PDF list differs from the manuscript. Check for obsolete copies.")
    return json.dumps({"sources": fingerprint(sources), "pdfs": pdfs}, indent=2) + "\n"


def extract(path: Path, sections: list[tuple[str, range]]) -> None:
    """Retain in-file jumps. Send references outside this excerpt to the full book."""
    source = PdfReader(INPUT)
    selected = [page for _, pages in sections for page in pages]
    if not selected or len(set(selected)) != len(selected):
        raise ValueError(f"Empty or overlapping sections for {path}")
    names = source.named_destinations
    links = 0
    for i in selected:
        for ref in source.pages[i].get("/Annots", []):
            annot = ref.get_object()
            action = annot.get("/A", {})
            if not action:
                continue
            links += 1
            if action.get("/S") == "/GoTo":
                target = source.get_destination_page_number(names[action["/D"]])
                if target not in selected:
                    annot[NameObject("/A")] = DictionaryObject({
                        NameObject("/S"): NameObject("/URI"),
                        NameObject("/URI"): TextStringObject(f"{FULL}#page={target + 1}"),
                    })
    writer = PdfWriter()
    writer.append(source, pages=selected, import_outline=False)
    writer.add_metadata({"/Title": sections[0][0], "/Author": "Brando Miranda"})
    for title, pages in sections:
        writer.add_outline_item(title, selected.index(pages.start))
    writer.write(path)
    reader = PdfReader(path)
    destinations = reader.named_destinations
    for page in reader.pages:
        for ref in page.get("/Annots", []):
            action = ref.get_object().get("/A", {})
            if action:
                links -= 1
            if action.get("/S") == "/GoTo":
                dest = destinations[action["/D"]]
                if reader.get_destination_page_number(dest) < 0:
                    raise ValueError(f"Invalid destination in {path}")
    if links or len(reader.pages) != len(selected):
        raise ValueError(f"Lost pages or links in {path}")
    print(f"{path} from book pages", ", ".join(f"{p + 1}" for p in selected))


def build() -> None:
    pdf = PdfReader(INPUT)
    names = pdf.named_destinations
    labels = dict(re.findall(r"\\newlabel\{([^}]+)\}\{.*\}\{([^{}]+)\}\{\}\}",
                             Path("build/00_main.aux").read_text()))

    def page(label: str) -> int:
        return pdf.get_destination_page_number(names[labels[label]])

    for path in COPIES:
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(INPUT, path)
    outline = {entry.title: pdf.get_destination_page_number(entry)
               for entry in pdf.outline if not isinstance(entry, list)}
    refs = outline["References"]
    solutions = page("solutions")
    titles = [title for title in outline if re.match(r"^\d+ ", title)]
    files = chapters()
    if len(titles) != len(files):
        raise ValueError("Chapter headings and source files disagree")
    starts = [outline[t] for t in titles] + [refs]
    exercises = [re.findall(r"^\\exercise\{([\w-]+)\}", p.read_text(), re.M) for p in files]
    keys = [page("sol:" + group[0]) for group in exercises] + [len(pdf.pages)]
    for i, path in enumerate(files):
        if any(not keys[i] <= page("sol:" + k) < keys[i+1] for k in exercises[i]):
            raise ValueError(f"Start each chapter's answers on a fresh page: {path}")
        extract(path.with_suffix(".pdf"), [
            (titles[i], range(starts[i], starts[i+1])), ("References", range(refs, solutions)),
            (f"Solutions to Chapter {i+1}", range(keys[i], keys[i+1]))])
    extract(ANSWERS, [(f"Solutions to {title}", range(keys[i], keys[i+1]))
                      for i, title in enumerate(titles)])
    # Keep the mixture example and both of its related solutions with the case study.
    extract(ANARRES, [
        ("Anarres and the reset law", range(page("ex:environment-mixture"), page("sec:anarres"))),
        ("The OpenR1-Math comparison", range(page("sec:anarres"), page("ex:mixed-signal") + 1)),
        ("Worked solutions", range(page("sol:environment-mixture"), page("sol:mixed-signal") + 1))])
    MANIFEST.write_text(manifest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check freshness without building")
    if parser.parse_args().check:
        if MANIFEST.read_text() != manifest():
            raise SystemExit("Sources or readers changed. Run make book and commit the PDFs and readers.json.")
        print("Reading copies match the recorded source and PDF hashes.")
    else:
        build()
