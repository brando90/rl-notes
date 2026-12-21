"""Check exercise order, citations, build diagnostics and actual PDF hyperlinks."""
from collections import Counter
from pathlib import Path
import re
from pypdf import PdfReader

BOOK = Path("paper_latex_and_notes/rl_notes")


def require(ok: bool, detail: str) -> None:
    if not ok:
        raise SystemExit(detail)


def keys(folder: str, macro: str) -> list[str]:
    result: list[str] = []
    order = re.findall(r"\\input\{([^}]+)\}", (BOOK / "00_main.tex").read_text())
    included = [BOOK / (name + ".tex") for name in order if name.startswith(folder + "/")]
    require(set(included) == set((BOOK / folder).glob("*.tex")),
            f"Missing chapter or solution file in {folder}")
    for path in included:
        result.extend(re.findall(r"^\\" + macro + r"\{([\w-]+)\}", path.read_text(), re.M))
    return result


def check() -> None:
    exercises = keys("chapters", "exercise")
    answers = keys("solutions", "answer")
    require(bool(exercises), "No exercises")
    require(len(set(exercises)) == len(exercises), f"Duplicate exercises: {Counter(exercises)}")
    require(exercises == answers, f"Solution names or order differ: {exercises} versus {answers}")
    require({"step-45", "anarres-reset", "mixed-signal"}.issubset(exercises),
            "Missing a core reading exercise")
    main = (BOOK / "00_main.tex").read_text()
    require(main.index(r"\bibliography{") < main.index("Solutions to All Exercises"),
            "References belong before the final solutions")
    log = Path("build/00_main.log").read_text(errors="replace")
    for bad in (r"Overfull \\[hv]box", "undefined references", "multiply defined",
                "multiply-defined", "destination with the same identifier", "Missing character:",
                r"Warning: (Citation|Reference|Hyper reference)", "Rerun to get", "undefined citations"):
        require(not re.search(bad, log, re.I), f"Review LaTeX log for {bad}")
    blg = Path("build/00_main.blg").read_text(errors="replace")
    require("Warning--" not in blg and "error message" not in blg, "Review BibTeX log")
    aux = Path("build/00_main.aux").read_text()
    labels = dict(re.findall(r"\\newlabel\{([^}]+)\}\{.*\}\{([^{}]+)\}\{\}\}", aux))
    pdf = PdfReader("rl-notes.pdf")
    names = pdf.named_destinations
    edges = set()
    for index, page in enumerate(pdf.pages):
        for ref in page.get("/Annots", []):
            action = ref.get_object().get("/A", {})
            if action.get("/S") == "/GoTo":
                name = action["/D"]
                require(name in names, f"Broken PDF destination {name}")
                edges.add((index, name))

    def page_of(label: str) -> int:
        name = labels[label]
        require(name in names, f"No destination for {label}")
        i = pdf.get_destination_page_number(names[name])
        require(i >= 0, f"No page for {label}")
        return i

    first_solution = page_of("solutions")
    anchors = [labels[prefix + k] for prefix in ("ex:", "sol:") for k in exercises]
    require(len(set(anchors)) == len(anchors), "A PDF anchor was reused")
    for k in exercises:
        ex, sol = "ex:" + k, "sol:" + k
        i, j = page_of(ex), page_of(sol)
        require(i < first_solution <= j, f"Bad location for {k}")
        require((i, labels[sol]) in edges and (j, labels[ex]) in edges, f"Broken round trip for {k}")
    for step in ("eq:four", "eq:half", "eq:five", "eq:six"):
        page_of(step)
    require(page_of("eq:four") == page_of("eq:half") == page_of("eq:five"),
            "Keep the substitution on one page")
    require(Path("rl-notes.pdf").read_bytes() == Path("build/00_main.pdf").read_bytes(),
            "Refresh the reading copy")
    print(f"{len(pdf.pages)} pages, {len(exercises)} exercises and {len(answers)} ordered solutions")
    print(f"Verified {2 * len(exercises)} exercise/solution links and all named internal destinations.")
    print(f"Step 4.5 on PDF page {page_of('eq:half') + 1}, exercise on {page_of('ex:step-45') + 1}, "
          f"solution on {page_of('sol:step-45') + 1}.")


if __name__ == "__main__":
    check()
