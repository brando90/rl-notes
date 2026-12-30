"""Exact checks for the standalone Chapter 8 companion."""
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "experiments/08_anarres_verifier_denominators_start_30Dec2026/expt_v1"
spec = spec_from_file_location("verifier_audit", AUDIT / "verify_numbers.py")
audit = module_from_spec(spec)
spec.loader.exec_module(audit)


class VerifierTests(unittest.TestCase):
    def test_released_lean_foundations(self):
        row = json.loads(audit.SNAPSHOT.read_text())["Goedel Foundations"]
        tasks = [(k, n) for k, n, count in row["histogram"] for _ in range(count)]
        self.assertEqual(sorted((k, n) for k, n in tasks if n != 8), [(0, 7), (2, 4), (6, 7)])
        self.assertEqual(audit.rates(tasks),
                         (F(1903, 2688), F(269, 378), F(269, 384), F(275, 384)))
        self.assertEqual((F(261, 8) + F(6, 7) + F(2, 4)) / 48, F(1903, 2688))

    def test_no_scores_and_invalid_counts(self):
        self.assertEqual(audit.rates([(0, 0)]), (None, None, 0, 1))
        self.assertEqual(audit.rates([(0, 0), (8, 8)]), (1, 1, F(1, 2), 1))
        for case in ([], [(-1, 1)], [(2, 1)], [(1, 9)], [(0.5, 1)]):
            with self.assertRaises(ValueError):
                audit.rates(case)

    def test_missing_grade_bounds(self):
        task, pool, lo, hi = audit.rates([(1, 1), (1, 3)], 3)
        self.assertEqual((task, pool), (F(2, 3), F(1, 2)))
        filled = [audit.rates([(1 + x + y, 3), (1, 3)], 3) for x, y in product((0, 1), repeat=2)]
        self.assertEqual({row[0] for row in filled}, {F(1, 3), F(1, 2), F(2, 3)})
        self.assertEqual((lo, hi), (min(row[0] for row in filled), max(row[0] for row in filled)))
        self.assertTrue(all(len(set(row)) == 1 for row in filled))

    def test_covariance_identity(self):
        options = [(k, n) for n in range(1, 5) for k in range(n + 1)]
        for pair in product(options, repeat=2):
            task, pool, _, _ = audit.rates(pair, 4)
            mean_n = F(sum(n for k, n in pair), 2)
            covariance = sum((n - mean_n) * (F(k, n) - task) for k, n in pair) / 2
            self.assertEqual(pool - task, covariance / mean_n)

    def test_selection_reverses_the_gradient(self):
        # (pass recorded, fail recorded, grade missing); all missing outcomes are failures.
        x = (F(1, 4), F(3, 4) * F(1, 9), F(3, 4) * F(8, 9))
        y = (F(1, 2), F(1, 2), F(0))
        self.assertEqual((sum(x), sum(y)), (1, 1))
        for i in range(9):
            theta = F(i, 8)
            win, fail, missing = (theta * a + (1 - theta) * b for a, b in zip(x, y))
            observed = win + fail
            self.assertEqual(observed, 1 - missing)
            self.assertEqual(win / observed, (2 - theta) / (4 * (1 - 2 * theta / 3)))
            d_win = x[0] - y[0]
            d_obs = y[2] - x[2]
            self.assertEqual(d_win, F(-1, 4))
            self.assertEqual((d_win * observed - win * d_obs) / observed**2,
                             1 / (12 * observed**2))
            if i == 4:
                self.assertEqual((win, win / observed), (F(3, 8), F(9, 16)))
