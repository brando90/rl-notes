"""Check the public reading paths, experiment records, mega report and prompt attachments."""
import hashlib
import importlib.util
from pathlib import Path
import re
import unittest
from urllib.parse import unquote

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
PROJECT = "https://github.com/brando90/rl-notes/blob/main/"
MEGA_SCRIPT = ROOT / "paper_latex_and_notes/support/check_mega_report.py"
MEGA_SPEC = importlib.util.spec_from_file_location("check_mega_report", MEGA_SCRIPT)
check_mega_report = importlib.util.module_from_spec(MEGA_SPEC)
assert MEGA_SPEC is not None and MEGA_SPEC.loader is not None
MEGA_SPEC.loader.exec_module(check_mega_report)


class PublicationTests(unittest.TestCase):
    def test_local_links(self) -> None:
        paths = [*ROOT.glob("*.md"), *ROOT.glob(".cursor/rules/*.mdc")]
        for folder in ("book", "experiments", "paper_latex_and_notes"):
            paths.extend((ROOT / folder).rglob("*.md"))
        page_counts: dict[Path, int] = {}
        for file in paths:
            raw_text = file.read_text()
            # Strip fenced code blocks and inline code spans so literal syntax examples are not parsed as links.
            text = re.sub(r"```.*?```|~~~.*?~~~|`[^`\n]+`", "", raw_text, flags=re.S)
            links = [*re.findall(r"\]\(([^)\n]+)\)", text), *re.findall(r"<(https?://[^>\s]+)>", text)]
            for raw in links:
                base_part, *frag = raw.split("#", 1)
                target = unquote(base_part)
                if target.startswith(PROJECT):
                    path = ROOT / target.removeprefix(PROJECT)
                elif not target or "://" in target or target.startswith("mailto:"):
                    continue
                else:
                    path = file.parent / target
                with self.subTest(file=file.relative_to(ROOT), target=raw):
                    resolved = path.resolve()
                    self.assertTrue(resolved.is_relative_to(ROOT))
                    self.assertTrue(resolved.exists())
                    if frag and frag[0].startswith("page=") and resolved.suffix.lower() == ".pdf":
                        page_num = int(frag[0].removeprefix("page="))
                        total = page_counts.setdefault(resolved, len(PdfReader(resolved).pages))
                        self.assertTrue(1 <= page_num <= total, f"Page {page_num} out of 1..{total}")

    def test_experiment_records(self) -> None:
        root = ROOT / "experiments"
        for base in (root, root / "archive"):
            index = (base / "README.md").read_text()
            for folder in base.glob("[0-9][0-9]_*"):
                with self.subTest(experiment=folder.name):
                    self.assertIn(folder.name, index)
                    for name in ("README.md", "PROTOCOL.md", "results.md"):
                        self.assertTrue((folder / name).is_file(), name)
                    self.assertTrue(list(folder.glob("expt_v*/*.md")))
                    for image in (folder / "assets").glob("*"):
                        if image.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp", ".heic", ".pdf"):
                            continue
                        sidecar = image.with_suffix(".md").read_text()
                        self.assertIn(image.name, sidecar)
                        if "sha-256" in sidecar.lower() or "sha256" in sidecar.lower():
                            self.assertIn(hashlib.sha256(image.read_bytes()).hexdigest(), sidecar.lower())
                        prompts = folder.glob("expt_v*/**/*.md")
                        self.assertTrue(any(image.name in f.read_text() for f in prompts), image.name)

    def test_mega_tech_report_freshness(self) -> None:
        check_mega_report.check_freshness()
        original_render = check_mega_report.render_results
        try:
            check_mega_report.render_results = lambda rows: original_render(rows) + "\n% stale-fragment"
            with self.assertRaises(AssertionError):
                check_mega_report.check_freshness()
        finally:
            check_mega_report.render_results = original_render
