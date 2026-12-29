import unittest
from fractions import Fraction
from math import exp, fsum, log, prod

from src.examples.language_environment import (
    anarres_grade_kernel,
    anarres_reset_law,
    anarres_reset_mass,
    append_or_grade,
    expected_return,
    mixture,
    token_law,
    tool_law,
)


class TestLanguageEnvironment(unittest.TestCase):
    def test_append_given_action_vs_state_probability(self) -> None:
        law = token_law()
        self.assertEqual(append_or_grade(("exact",), "h"), {(0, ("exact", "h")): 1})
        prefix = fsum(t.probability() for t in law if t.actions[0] == "exact")
        valid = fsum(t.probability() for t in law if t.actions[:2] == ("exact", "h"))
        self.assertAlmostEqual(prefix, 0.6)
        self.assertAlmostEqual(valid / prefix, 0.75)
        self.assertAlmostEqual(valid, 0.45)
        self.assertEqual(len(law), 3)

    def test_response_law_and_clock(self) -> None:
        law = token_law()
        expected = {("EOS",): .4, ("exact", "z", "EOS"): .15, ("exact", "h", "EOS"): .45}
        for path in law:
            self.assertAlmostEqual(prod(path.policy_factors), expected[path.actions])
        self.assertAlmostEqual(expected_return(law, .9), .3645)
        for gamma in (.7, .9, 1.):
            collapsed = fsum(prob * gamma**(len(a)-1) * (a[1:2] == ("h",))
                             for a, prob in expected.items())
            self.assertAlmostEqual(expected_return(law, gamma), collapsed)

    def test_two_ways_to_change_one_payment(self) -> None:
        def objective(alpha: float, beta: float) -> float:
            return expected_return(token_law(1/(1+exp(-alpha)), 1/(1+exp(-beta))))

        a, b, h = log(1.5), log(3), 1e-5
        for i, result in enumerate((.18, .1125)):
            da, db = (h, 0.) if i == 0 else (0., h)
            estimate = (objective(a+da, b+db) - objective(a-da, b-db))/(2*h)
            self.assertAlmostEqual(estimate, result, places=8)
        passing = next(t for t in token_law() if t.rewards[-1])
        for score, result in zip((1-.6, 1-.75), (.18, .1125)):
            self.assertAlmostEqual(passing.probability() * score, result)

    def test_tool_is_an_observation(self) -> None:
        law = tool_law()
        self.assertEqual(len(law), 5)
        self.assertAlmostEqual(expected_return(law), .26)
        self.assertAlmostEqual(expected_return(tool_law(0)), .10)
        for path in law:
            self.assertTrue(all(a.startswith(("Check", "Submit")) for a in path.actions))
        passing = [t for t in law if t.rewards[-1]]
        self.assertEqual(len({t.actions for t in passing}), 1)
        self.assertEqual({t.successors[0][-1] for t in passing if t.successors[0]},
                         {"diagnostic", "timeout"})
        successful = sorted(t.probability() for t in passing)
        self.assertEqual(len(successful), 2)
        for observed, expected in zip(successful, (.02, .24)):
            self.assertAlmostEqual(observed, expected)

    def test_hidden_bit_persistence(self) -> None:
        for redraw in (False, True):
            pairs = [(x, y) for x in range(2) for y in range(2) if redraw or x == y]
            conditional = [y for x, y in pairs if x != 0]
            self.assertEqual(conditional.count(1) / len(conditional), .5 if redraw else 1.)

    def test_prompt_mix(self) -> None:
        a, b = (.45, .05), (.4, .25)
        self.assertAlmostEqual(mixture(.25, a), .15)
        self.assertAlmostEqual(mixture(.75, a), .35)
        self.assertAlmostEqual(mixture(.25, b), .2875)
        self.assertAlmostEqual(mixture(.50, b), .325)
        self.assertAlmostEqual(mixture(.50, a), .25)
        self.assertGreater(mixture(.75, a), mixture(.25, b))
        self.assertLess(mixture(.50, a), mixture(.50, b))

    def test_anarres_reset_vs_grader_factorization(self) -> None:
        # Exercise 8.6: normalized 256-row disjoint cells D_HH and D_LH.
        d_hh = ("hh_frac_part_7", *(f"hh_row_{i}" for i in range(1, 256)))
        d_lh = ("lh_binom_zeros_0", *(f"lh_row_{i}" for i in range(1, 256)))
        law_hh = anarres_reset_law(d_hh)
        law_lh = anarres_reset_law(d_lh)
        self.assertEqual(sum(law_hh.values()), Fraction(1))
        self.assertEqual(sum(law_lh.values()), Fraction(1))
        self.assertEqual(anarres_reset_mass("hh_frac_part_7", d_hh), Fraction(1, 256))
        self.assertEqual(anarres_reset_mass("hh_frac_part_7", d_lh), Fraction(0))
        self.assertEqual(anarres_reset_mass("lh_binom_zeros_0", d_lh), Fraction(1, 256))
        with self.assertRaises(ValueError):
            anarres_reset_law(())
        # Holding row z_H and response fixed, the grader kernel sums to 1 and is quadrant-invariant.
        k_pass = anarres_grade_kernel(r"\boxed{7}", "7", half_credit_wrong=False)
        k_fail = anarres_grade_kernel(r"\boxed{6}", "7", half_credit_wrong=False)
        self.assertEqual(k_pass, {(Fraction(1), None): Fraction(1)})
        self.assertEqual(k_fail, {(Fraction(0), None): Fraction(1)})
        self.assertEqual(sum(k_pass.values()), Fraction(1))
        self.assertEqual(sum(k_fail.values()), Fraction(1))
        # Swapping the grader rule b -> 1/2 + (1/2)b shifts terminal reward mass on fixed (z_H, \boxed{6}).
        self.assertEqual(
            anarres_grade_kernel(r"\boxed{6}", "7", half_credit_wrong=True),
            {(Fraction(1, 2), None): Fraction(1)},
        )
        self.assertEqual(
            anarres_grade_kernel(r"\boxed{7}", "7", half_credit_wrong=True),
            {(Fraction(1), None): Fraction(1)},
        )
