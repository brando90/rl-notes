"""Check the public reading paths, experiment records and prompt attachments."""
import hashlib
from pathlib import Path
import re
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
PROJECT = "https://github.com/brando90/rl-notes/blob/main/"


class PublicationTests(unittest.TestCase):
    def test_local_links(self) -> None:
        paths = [*ROOT.glob("*.md"), *ROOT.glob(".cursor/rules/*.mdc")]
        for folder in ("book", "experiments", "paper_latex_and_notes"):
            paths.extend((ROOT / folder).rglob("*.md"))
        for file in paths:
            for raw in re.findall(r"\]\(([^)\n]+)\)", file.read_text()):
                target = unquote(raw.split("#", 1)[0])
                if target.startswith(PROJECT):
                    path = ROOT / target.removeprefix(PROJECT)
                elif not target or "://" in target or target.startswith("mailto:"):
                    continue
                else:
                    path = file.parent / target
                with self.subTest(file=file.relative_to(ROOT), target=target):
                    self.assertTrue(path.resolve().is_relative_to(ROOT))
                    self.assertTrue(path.exists())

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
                        if "SHA-256" in sidecar:
                            self.assertIn(hashlib.sha256(image.read_bytes()).hexdigest(), sidecar)
                        prompts = folder.glob("expt_v*/**/*.md")
                        self.assertTrue(any(image.name in f.read_text() for f in prompts), image.name)
