"""Deterministic unit tests for Author's Edition Chapter 0 rational arithmetic and manifests."""
import contextlib
import importlib.util
import io
import os
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "paper_latex_and_notes/support/check_notation.py"
SPEC = importlib.util.spec_from_file_location("check_notation", SCRIPT)
check_notation = importlib.util.module_from_spec(SPEC)
assert SPEC is not None and SPEC.loader is not None
SPEC.loader.exec_module(check_notation)


class TestAuthorNotation(unittest.TestCase):
    def test_chapter_zero_exact_values(self) -> None:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            check_notation.check_values()
        self.assertIn("Exact arithmetic verified", buf.getvalue())

    def test_chapter_zero_trajectory_scores_and_finite_differences(self) -> None:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            check_notation.check_scores()
        out = buf.getvalue()
        self.assertIn("gamma=1  exact=7/8", out)
        self.assertIn("gamma=1/2  exact=11/16", out)

    def test_author_readers_source_assets_and_posix_manifest(self) -> None:
        buf = io.StringIO()
        prev = Path.cwd()
        try:
            os.chdir(ROOT)
            with contextlib.redirect_stdout(buf):
                check_notation.check_readers()
            rendered = check_notation.json.loads(check_notation.reader_manifest())
            for group in ("sources", "pdfs"):
                for key in rendered[group]:
                    self.assertNotIn("\\", key)
        finally:
            os.chdir(prev)
        self.assertIn("Verified manuscript hashes, identical PDFs and 4 source files.", buf.getvalue())
