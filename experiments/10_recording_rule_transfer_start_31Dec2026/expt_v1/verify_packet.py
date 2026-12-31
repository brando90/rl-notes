"""Build and check the offline reader and reviewer PDFs."""
import argparse
from io import BytesIO
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from pypdf.generic import DictionaryObject, NameObject


ROOT = Path(__file__).resolve().parents[1]
COPIES = ("reader", "reviewer")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_reader(pdf, approved_page):
    require(len(pdf.pages) == 1, "Expected one reader page")
    page = pdf.pages[0]
    require("/Annots" not in page, "Reader has annotations or links")
    require("/Outlines" not in pdf.root_object, "Reader has bookmarks")
    # A plain pdfLaTeX catalog needs only the page tree and optional TeX extensions.
    # Reject additional entries, including Names, Dests, OpenAction and AcroForm.
    require(set(pdf.root_object) <= {"/Type", "/Pages", "/Extensions"},
            "Reader has extra catalog entries")
    require(set(page) <= {"/Type", "/Parent", "/MediaBox", "/Resources", "/Contents"},
            "Reader has extra page entries")
    require(set(pdf.metadata or {}) <= {
        "/Creator", "/Producer", "/CreationDate", "/ModDate", "/Trapped", "/PTEX.Fullbanner",
    }, "Reader has extra document metadata")
    require(page.extract_text() == approved_page.extract_text(),
            "Reader text differs from the handout")
    require(page.get_contents().get_data() == approved_page.get_contents().get_data(),
            "Reader page content differs from the handout")


def negative_controls(reader, reviewer):
    def add_open_action(writer):
        writer.root_object[NameObject("/OpenAction")] = DictionaryObject()

    def add_reviewer_content(writer):
        writer.pages[0].merge_page(reviewer.pages[0])

    faults = (
        ("external link", "annotations or links", lambda w: w.add_annotation(
            0, Link(rect=(0, 0, 20, 20), url="https://example.invalid/reviewer.pdf"))),
        ("local link", "annotations or links", lambda w: w.add_annotation(
            0, Link(rect=(0, 0, 20, 20), target_page_index=0))),
        ("answer bookmark", "bookmarks", lambda w: w.add_outline_item("Answer", 0)),
        ("answer destination", "catalog entries", lambda w: w.add_named_destination("Answer", 0)),
        ("answer attachment", "catalog entries", lambda w: w.add_attachment(
            "answer.txt", b"A separate answer fixture")),
        ("open action", "catalog entries", add_open_action),
        ("answer metadata", "document metadata", lambda w: w.add_metadata(
            {"/Subject": "Answer in document metadata"})),
        ("answer on the reader page", "text differs", add_reviewer_content),
        ("answer page appended", "one reader page", lambda w: w.add_page(reviewer.pages[0])),
    )
    for label, expected, inject in faults:
        writer = PdfWriter(clone_from=reader)
        inject(writer)
        output = BytesIO()
        writer.write(output)
        output.seek(0)
        try:
            verify_reader(PdfReader(output, strict=True), reader.pages[0])
        except ValueError as error:
            if expected not in str(error):
                raise ValueError(f"{label} failed for the wrong reason: {error}") from error
        else:
            raise ValueError(f"Reader checker accepted {label}")
    return len(faults)


def compile_copy(name, output_dir):
    env = dict(os.environ, SOURCE_DATE_EPOCH="1798675200", FORCE_SOURCE_DATE="1")
    result = subprocess.run(
        ["pdflatex", "-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode",
         f"-output-directory={output_dir}", f"{name}.tex"],
        cwd=ROOT, env=env, capture_output=True, text=True,
    )
    if result.returncode or "Overfull" in result.stdout or "LaTeX Warning:" in result.stdout:
        raise ValueError(result.stdout)
    return (output_dir / f"{name}.pdf").read_bytes()


def verify(build=False):
    with TemporaryDirectory(dir=ROOT) as temp:
        rendered = {name: compile_copy(name, Path(temp)) for name in COPIES}
    rebuilt = {name: PdfReader(BytesIO(data), strict=True) for name, data in rendered.items()}
    reader, reviewer = (rebuilt[name] for name in COPIES)
    require(len(reviewer.pages) == 1, "Expected one reviewer page")
    require("REVIEWER COPY T2" in reviewer.pages[0].extract_text(),
            "Reviewer label missing")
    verify_reader(reader, reader.pages[0])
    count = negative_controls(reader, reviewer)
    if build:
        for name, data in rendered.items():
            (ROOT / f"{name}.pdf").write_bytes(data)

    published = {name: PdfReader(ROOT / f"{name}.pdf", strict=True) for name in COPIES}
    verify_reader(published["reader"], reader.pages[0])
    other = published["reviewer"]
    require(len(other.pages) == 1
            and other.pages[0].extract_text() == reviewer.pages[0].extract_text()
            and other.pages[0].get_contents().get_data()
            == reviewer.pages[0].get_contents().get_data(),
            "Reviewer PDF differs from source")
    print("2/2 one-page PDFs match rebuilt text and page content.")
    print(f"{count}/{count} injected reader leaks rejected.")
    print("Reader PDF: zero links, bookmarks, named destinations, attachments or actions.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="replace both PDFs from source")
    verify(parser.parse_args().build)
