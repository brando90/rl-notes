"""Assemble the tutorial without modifying the three independent publications."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from shutil import copyfile

from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, NameObject, TextStringObject

ROOT = Path(__file__).resolve().parents[2]
PAPER = ROOT / "paper_latex_and_notes"
BUILD = ROOT / "build/tutorial"
OUTPUT = ROOT / "book/one-reward.pdf"
MANIFEST = OUTPUT.with_suffix(".json")
SOURCES = {
    "author": ROOT / "book/rl-notes-author-edition.pdf",
    "book": ROOT / "rl-notes.pdf",
    "checker": ROOT / "book/verifier-denominators.pdf",
}
# Ranges are inclusive PDF pages, counted from one, as in the reading guide.
PARTS = [
    ("guide", 1, 2), ("author", 1, 8), ("book", 1, 34), ("checker", 1, 3),
    ("guide", 3, 3), ("book", 35, 35), ("author", 9, 14), ("book", 36, 46),
    ("checker", 4, 4), ("guide", 4, 4),
]
ORDER = [(tag, i) for tag, first, last in PARTS for i in range(first, last + 1)]
# Both printed ranges and link targets refer to the assembled PDF.
ROUTES = {
    "map": (2, "Follow one payment"),
    "notation": (3, "0  Notation"),
    "indices": (8, "Exercise 0.7"),
    "preface": (11, "Reading edition"),
    "laws": (15, "1  What is random in one step?"),
    "values": (17, "2  From a return to a value"),
    "planning": (19, "3  Evaluation and improvement"),
    "learning": (21, "4  Learning from transitions"),
    "paths": (23, "5  Policy gradients from trajectories"),
    "critics": (29, "6  Critics and policy changes"),
    "recurrence": (31, "7  What exactly is being unrolled?"),
    "payment": (33, "Exercise 7.1"),
    "language": (35, "8  Where is the environment when a language model writes?"),
    "grades": (45, "Why isn’t the pass rate 269 out of 378?"),
    "selection": (47, "D2  Can a better score hide a worse policy?"),
    "ex:credit": (48, "Can the right slope hide the wrong credit?"),
    "references": (49, "References"),
    "author-answers": (50, "Solutions to Chapter 0"),
    "answers": (56, "Solutions to Chapters 1–8"),
    "grade-answers": (67, "Solutions to both exercises"),
    "sol:credit": (68, "Change one decision at a time"),
}


def actions(page):
    for ref in page.get("/Annots", []):
        yield ref.get_object()["/A"]


def target(tag, action):
    if action["/S"] == "/GoTo":
        return tag + "/" + action["/D"]
    if action["/S"] == "/URI":
        return action["/URI"]
    raise ValueError(f"Unexpected action in {tag}")


def assemble(sources, path):
    writer = PdfWriter()
    writer.add_metadata({"/Title": "One reward, two decisions | Reinforcement learning",
                         "/Author": "Brando Miranda"})
    for tag, number in ORDER:
        page = writer.add_page(sources[tag].pages[number - 1])
        for action in actions(page):
            name = target(tag, action)
            if action["/S"] == "/GoTo" or name.startswith("route:"):
                action.clear()
                action[NameObject("/S")] = NameObject("/GoTo")
                action[NameObject("/D")] = TextStringObject(name)

    # Identical TeX anchors (e.g. problem.10) can mean different exercises.
    # Retain the position within the page as well as the new page reference.
    for tag, pdf in sources.items():
        for name, dest in pdf.named_destinations.items():
            original = pdf.get_destination_page_number(dest) + 1
            page = writer.pages[ORDER.index((tag, original))]
            writer.add_named_destination_array(TextStringObject(tag + "/" + name),
                ArrayObject([page.indirect_reference, *dest.dest_array[1:]]))
    for key, (number, title) in ROUTES.items():
        page = writer.pages[number - 1]
        writer.add_named_destination_array(TextStringObject("route:" + key),
            ArrayObject([page.indirect_reference, NameObject("/Fit")]))
        writer.add_outline_item(title, number - 1)
    writer.write(path)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_links(pdf, sources):
    names = pdf.named_destinations

    def at(name):
        require(name in names, f"Missing destination {name}")
        return pdf.get_destination_page_number(names[name]) + 1

    require(len(pdf.pages) == len(ORDER) == 68, "Wrong length")
    outline = [(pdf.get_destination_page_number(d) + 1, d.title) for d in pdf.outline]
    require(outline == list(ROUTES.values()), "Wrong bookmarks")
    for tag, source in sources.items():
        pages = [n for part, n in ORDER if part == tag]
        require(pages == list(range(1, len(source.pages) + 1)), f"Incomplete {tag}")
        for name, dest in source.named_destinations.items():
            key = tag + "/" + name
            original = source.get_destination_page_number(dest) + 1
            require(at(key) == ORDER.index((tag, original)) + 1, f"Misplaced {key}")
            require(names[key].dest_array[1:] == dest.dest_array[1:], f"Shifted {key}")

    links = page_links(pdf, sources, at)
    check_routes(pdf, links, at)
    check_exercises(links)
    print(f"68 pages, 51 pairs, 102 exercise links, {len(links)} internal links, "
          f"{len(ROUTES)} bookmarks verified.")


def page_links(pdf, sources, at):
    links = []
    for number, ((tag, old), page) in enumerate(zip(ORDER, pdf.pages), 1):
        actual = []
        for a in actions(page):
            if a["/S"] == "/GoTo":
                name = a["/D"]
                links.append((number, name, at(name)))
                actual.append(name)
            else:
                require(a["/S"] == "/URI" and tag != "guide", "Unresolved tutorial route")
                actual.append(a["/URI"])
        if tag in sources:
            origin = sources[tag].pages[old - 1]
            require(page.get_contents().get_data() == origin.get_contents().get_data(),
                    f"Changed page {number}")
            require(actual == [target(tag, a) for a in actions(origin)], f"Wrong links on {number}")
            for original, copied in zip(origin.get("/Annots", []), page.get("/Annots", [])):
                require(original.get_object()["/Rect"] == copied.get_object()["/Rect"],
                        f"Moved link on {number}")
    return links


def check_routes(pdf, links, at):
    def clean(text):
        return re.sub(r"[^a-z0-9]", "", text.lower())

    for key, (number, title) in ROUTES.items():
        name = "route:" + key
        require(at(name) == number and any(n == name for _, n, _ in links), f"Bad route {key}")
        # Catch a guide pointing at the wrong chapter even if the page exists.
        cue = "Solutions to All Exercises" if key in {"author-answers", "answers"} else title
        require(clean(cue) in clean(pdf.pages[number - 1].extract_text()), f"Missing {cue}")



def check_exercises(links):
    require((48, "route:sol:credit", 68) in links and (68, "route:ex:credit", 48) in links,
            "Broken T1 round trip")
    for tag, count in (("author", 10), ("book", 38), ("checker", 2), ("guide", 1)):
        edges = [(p, name, q) for p, name, q in links if ORDER[p - 1][0] == tag]
        forward = [(p, name, q) for p, name, q in edges if p < 49 < q and
                   (name.startswith(tag + "/section*.") or name.startswith("checker/sol:")
                    or (p == 48 and name == "route:sol:credit"))]
        back = [(q, name, p) for p, name, q in edges if q < 49 < p and
                (name.startswith(tag + "/problem.") or name.startswith("checker/ex:")
                 or (p == 68 and name == "route:ex:credit"))]
        for group in (forward, back):
            require(len(group) == len({name for _, name, _ in group}) == count,
                    f"Missing or duplicate {tag} exercise link")
        require([(p, q) for p, _, q in forward] == [(p, q) for p, _, q in back],
                f"Broken {tag} round trip")


def fingerprint():
    files = [*SOURCES.values(), PAPER / "notes/one-reward.tex", PAPER / "rl_notes/preamble.tex",
             Path(__file__).resolve(), OUTPUT]
    return {p.relative_to(ROOT).as_posix(): sha256(p.read_bytes()).hexdigest() for p in files}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--publish", action="store_true")
    mode.add_argument("--built", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    sources = {tag: PdfReader(path) for tag, path in SOURCES.items()}
    if args.check:
        require(json.loads(MANIFEST.read_text()) == fingerprint(), "Stale tutorial. Run make tutorial.")
        check_links(PdfReader(OUTPUT), sources)
        return

    guide = BUILD / "one-reward.pdf"
    log = guide.with_suffix(".log").read_text(errors="replace")
    require(not re.search(r"Overfull \\[hv]box|LaTeX Warning|undefined references|Missing character:", log),
            "Review the tutorial LaTeX log")
    sources["guide"] = PdfReader(guide)
    path = BUILD / "combined.pdf"
    assemble(sources, path)
    check_links(PdfReader(path), sources)
    if args.publish:
        copyfile(path, OUTPUT)
        MANIFEST.write_text(json.dumps(fingerprint(), indent=2) + "\n")


if __name__ == "__main__":
    main()
