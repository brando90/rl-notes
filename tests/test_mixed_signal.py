import unittest
from fractions import Fraction

from src.examples.mixed_signal import (
    centered_mass,
    expected_centered_update,
    expected_grade,
    expected_score_gradient,
    group_mean_update,
    homogeneous_update_is_zero,
    law_mixed_probability,
    mixed_probability,
    summary,
)


class TestMixedSignal(unittest.TestCase):
    def test_centered_update_is_scaled_gradient(self) -> None:
        for law in ("d1", "d2"):
            for group in (2, 3, 4):
                self.assertEqual(
                    expected_centered_update(law, group),
                    (1 - Fraction(1, group)) * expected_score_gradient(law),
                )

    def test_shared_objective_and_grader_split(self) -> None:
        self.assertEqual(expected_grade("d1"), Fraction(1, 2))
        self.assertEqual(expected_grade("d2"), Fraction(1, 2))
        self.assertTrue(homogeneous_update_is_zero())
        self.assertEqual(group_mean_update((1, 0), Fraction(1, 2)), Fraction(1, 4))
        self.assertEqual(group_mean_update((0, 1), Fraction(9, 10)), Fraction(1, 4))

    def test_mixed_groups_and_centered_signal(self) -> None:
        self.assertEqual(mixed_probability(Fraction(1, 2), 2), Fraction(1, 2))
        self.assertEqual(law_mixed_probability("d1", 2), Fraction(1, 2))
        self.assertEqual(law_mixed_probability("d2", 2), Fraction(9, 50))
        self.assertEqual(law_mixed_probability("d1", 8), Fraction(127, 128))
        self.assertEqual(expected_centered_update("d1"), Fraction(1, 8))
        self.assertEqual(expected_centered_update("d2"), Fraction(9, 200))
        self.assertEqual(centered_mass("d1"), Fraction(1, 4))
        self.assertEqual(centered_mass("d2"), Fraction(9, 100))
        self.assertGreater(expected_centered_update("d1"), expected_centered_update("d2"))

    def test_uncentered_gradient_can_also_differ(self) -> None:
        self.assertEqual(expected_score_gradient("d1"), Fraction(1, 4))
        self.assertEqual(expected_score_gradient("d2"), Fraction(9, 100))
        values = summary()
        self.assertEqual(values["J_d1"], values["J_d2"])
        self.assertNotEqual(values["update_d1"], values["update_d2"])
