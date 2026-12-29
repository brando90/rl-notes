"""Publish or verify the author edition, its worked examples and its PDF links."""
import argparse
from hashlib import sha256
import json
from math import exp, isclose
import shutil
import re
from collections.abc import Callable
from fractions import Fraction as F
from pathlib import Path

from pypdf import PdfReader

if not __debug__:
    raise RuntimeError("Run Python with assertions enabled.")

BOOK = Path("paper_latex_and_notes/author_edition")
BUILD = Path("build/author")
CELLS = ((0, "u", F(1, 8)), (0, "v", F(3, 8)), (4, "u", F(2, 8)), (4, "v", F(2, 8)))


def mean(f: Callable[[int, str], int | F]) -> F:
    return sum((p * f(r, x) for r, x, p in CELLS), F(0))


def check_values() -> None:
    assert mean(lambda r, x: 1) == 1
    pu = mean(lambda r, x: x == "u")
    assert pu == F(3, 8)
    assert sum(p / pu for _, x, p in CELLS if x == "u") == 1
    assert mean(lambda r, x: x == "w") == 0
    reward = mean(lambda r, x: r)
    marginal = sum(y * sum(p for r, _, p in CELLS if r == y) for y in {0, 4})
    assert reward == marginal == 2
    assert mean(lambda r, x: r * (x == "u")) / pu == F(8, 3)
    continuation = {"u": 4, "v": 0}

    def target(r: int | F, x: str) -> F:
        return r + F(1, 2) * continuation[x]

    def update(r: int | F, x: str) -> F:
        return 1 + F(1, 4) * (target(r, x) - 1)

    qa, qb = mean(target), target(0, "v")
    split = reward + F(1, 2) * (pu * continuation["u"] + (1 - pu) * continuation["v"])
    assert qa == split == F(11, 4)
    assert qb == 0 and (qa + qb) / 2 == F(11, 8) and max(qa, qb) == F(11, 4)
    assert (update(4, "u"), update(reward, "u")) == (F(9, 4), F(7, 4))
    assert mean(update) == mean(lambda r, x: update(reward, x)) == F(23, 16)
    assert mean(lambda r, x: (x == "u") * update(r, x)) / pu != update(reward, "u")
    dist = {state: (mean(lambda r, x: x == state) + (state == "v")) / 2
            for state in ("u", "v")}
    assert dist == {"u": F(3, 16), "v": F(13, 16)} and sum(dist.values()) == 1
    assert qb < (qa + qb) / 2 < max(qa, qb)
    print("Exact arithmetic verified over all four cells, policy average, maximum and state law.")


def check_scores() -> None:
    """Compare a joint simulator, independent marginals and two score estimators."""
    pu = mean(lambda r, x: x == "u")
    pr = mean(lambda r, x: r == 4)
    joint = mean(lambda r, x: r == 4 and x == "u")
    assert joint == F(1, 4) and pr * pu == F(3, 16) and joint / pr == F(1, 2)
    for gamma, expected in ((F(1), F(7, 8)), (F(1, 2), F(11, 16))):
        # At the second step there is one possible action, whose score is zero.
        qa = mean(lambda r, x: r + gamma * 4 * (x == "u"))
        for p in (F(1, 5), F(1, 2), F(4, 5)):
            paths = [(p * w, 1 - p, r, 2, x) for r, x, w in CELLS]
            paths.append((1 - p, -p, 0, 0, "v"))
            assert sum(w for w, *_ in paths) == 1
            sampled = sum(w * g * (r + gamma * 4 * (x == "u"))
                          for w, g, r, _, x in paths)
            replaced = sum(w * g * (m + gamma * 4 * (x == "u"))
                           for w, g, _, m, x in paths)
            assert sampled == replaced == p * (1 - p) * qa
            if p == F(1, 2):
                assert sampled == expected
                assert (1 - p) * ((4 + gamma * 4) - (2 + gamma * 4)) == 1

        def objective(theta: float) -> float:
            return float(qa) / (1 + exp(-theta))

        h = 1e-5
        numeric = (objective(h) - objective(-h)) / (2 * h)
        assert isclose(numeric, float(expected), rel_tol=1e-9)
        print(f"gamma={gamma}  exact={expected}  central difference={numeric:.11f}")


READERS = [BOOK / "00_main.pdf", Path("book/rl-notes-author-edition.pdf")]
MANIFEST = BOOK / "readers.json"
INTAKE = Path("experiments/04_handwritten_author_textbook_start_21Dec2026")


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def reader_manifest() -> str:
    sources = sorted([*BOOK.rglob("*.tex"), BOOK.parent / "rl_notes/preamble.tex"])
    assert len({digest(p) for p in READERS}) == 1, "Author reading copies differ"
    data = {"sources": {p.as_posix(): digest(p) for p in sources},
            "pdfs": {p.as_posix(): digest(p) for p in READERS}}
    return json.dumps(data, indent=2) + "\n"


def check_readers() -> None:
    assert MANIFEST.read_text() == reader_manifest(), "Run make author-edition"
    assets = json.loads((INTAKE / "source_manifest.json").read_text())["assets"]
    assert {"N1", "N1F", "N2", "N3"} <= {item["source_id"] for item in assets}
    for item in assets:
        image = INTAKE / item["path"]
        assert digest(image) == item["sha256"] and image.stat().st_size == item["size_bytes"]
        assert image.with_suffix(".md") == INTAKE / item["transcription"]
        assert image.with_suffix(".md").is_file()
        if image.suffix == ".pdf":
            assert len(PdfReader(image).pages) == item["page_count"]
    print(f"Verified manuscript hashes, identical PDFs and {len(assets)} source files.")


def check_pdf() -> None:
    log = (BUILD / "00_main.log").read_text(errors="replace")
    issues = (r"Overfull \\[hv]box|undefined references|multiply.defined|Missing character:"
              r"|destination with the same identifier|LaTeX Warning|Hyper reference.*undefined")
    assert not re.search(issues, log, re.I), "Review the LaTeX log"
    assert (BOOK / "00_main.pdf").read_bytes() == (BUILD / "00_main.pdf").read_bytes()
    pdf = PdfReader(BOOK / "00_main.pdf")
    assert all(page.extract_text().strip() for page in pdf.pages)
    assert [item.title for item in pdf.outline] == ["0 Notation", "Solutions to All Exercises"]
    chapter = (BOOK / "chapters/00-notation.tex").read_text()
    answers = (BOOK / "solutions/00-notation.tex").read_text()
    keys = re.findall(r"^\\exercise\{([\w-]+)\}", chapter, re.M)
    assert len(keys) == len(set(keys)) == 10
    assert keys == re.findall(r"^\\answer\{([\w-]+)\}", answers, re.M)
    assert all(part.count(r"\uses{") == 1 for part in chapter.split(r"\exercise{")[1:])
    aux = (BUILD / "00_main.aux").read_text()
    pattern = r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{.*\}\{([^{}]+)\}\{\}\}"
    labels = {key: (number, dest) for key, number, dest in re.findall(pattern, aux)}
    destinations = pdf.named_destinations

    def page(key: str) -> int:
        return pdf.get_destination_page_number(destinations[labels[key][1]])

    edges = set()
    for index, sheet in enumerate(pdf.pages):
        for link in sheet.get("/Annots", []):
            action = link.get_object().get("/A", {})
            if not action:
                continue
            if action.get("/S") == "/URI":
                base = "https://github.com/brando90/rl-notes/blob/main/"
                assert action["/URI"] == f"{base}{INTAKE.as_posix()}/source_map.md"
                continue
            assert action.get("/S") == "/GoTo"
            assert 0 <= pdf.get_destination_page_number(destinations[action["/D"]]) < len(pdf.pages)
            edges.add((index, action["/D"]))
    anchors = {labels[prefix + key][1] for key in keys for prefix in ("ex:", "sol:")}
    assert len(anchors) == 2 * len(keys)
    for i, key in enumerate(keys, start=1):
        ex, sol = "ex:" + key, "sol:" + key
        assert labels[ex][0] == f"0.{i}"
        assert page(ex) < page("solutions") <= page(sol)
        assert (page(ex), labels[sol][1]) in edges and (page(sol), labels[ex][1]) in edges
    print(f"{len(pdf.pages)} pages, {len(keys)} ordered solutions and cues, {len(anchors)} exercise links verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--publish", action="store_true")
    mode.add_argument("--check-readers", action="store_true")
    mode.add_argument("--check-math", action="store_true")
    args = parser.parse_args()
    if args.publish:
        for target in READERS:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(BUILD / "00_main.pdf", target)
        MANIFEST.write_text(reader_manifest())
    if args.check_math:
        check_values()
        check_scores()
    else:
        check_readers()
        if not args.publish and not args.check_readers:
            check_values()
            check_scores()
            check_pdf()
