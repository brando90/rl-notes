"""Exercise the combined reader's failure paths without touching published files."""
import unittest

from pypdf import PdfReader
from pypdf.generic import NameObject, TextStringObject

from paper_latex_and_notes.support import tutorial


class TutorialTests(unittest.TestCase):
    def test_exercise_round_trips_in_published_reader(self):
        # The two source editions may already have been freshly typeset in CI.
        # Source-by-source comparisons run separately in make check-tutorial.
        tutorial.check_links(PdfReader(tutorial.OUTPUT), {})

    def test_valid_page_is_not_enough(self):
        pdf = PdfReader(tutorial.OUTPUT)
        link = next(a for a in tutorial.actions(pdf.pages[47]) if a["/D"] == "route:sol:credit")
        link[NameObject("/D")] = TextStringObject("route:grade-answers")
        with self.assertRaisesRegex(ValueError, "Broken T1 round trip"):
            tutorial.check_links(pdf, {})

    def test_duplicate_anchor_in_another_edition(self):
        pdf = PdfReader(tutorial.OUTPUT)
        self.assertIn("book/problem.10", pdf.named_destinations)
        link = next(a for p in pdf.pages for a in tutorial.actions(p)
                    if a.get("/D") == "author/problem.10")
        link[NameObject("/D")] = TextStringObject("book/problem.10")
        with self.assertRaisesRegex(ValueError, "author exercise link"):
            tutorial.check_links(pdf, {})

    def test_missing_destination(self):
        pdf = PdfReader(tutorial.OUTPUT)
        link = next(tutorial.actions(pdf.pages[0]))
        link[NameObject("/D")] = TextStringObject("route:missing")
        with self.assertRaisesRegex(ValueError, "Missing destination"):
            tutorial.check_links(pdf, {})
