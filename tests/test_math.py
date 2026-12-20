import unittest
from math import fsum

from src.examples.evaluation import MODEL, backup, estimate, marginalization, solve
from src.examples.policy_gradient import gradients, one_payment, paths, variance_example


class TestIdentities(unittest.TestCase):
    def test_joint_and_split(self) -> None:
        for gamma in (0.0, 0.5, 0.98, 1.0):
            for loop in (False, True):
                law = dict(MODEL)
                if loop:
                    law["B"] = ((1.0, 1.0, "A"),)
                v = solve(gamma, loop)
                for s, row in law.items():
                    self.assertEqual(fsum(p for p, _, _ in row), 1)
                    joint, separated = backup(row, v, gamma)
                    self.assertAlmostEqual(joint, separated)
                    self.assertAlmostEqual(joint, v[s])
        self.assertAlmostEqual(solve(0.5, True)["A"], 10 / 7)
        self.assertEqual(marginalization(0.5), (1.0, 0.5))

    def test_reproducible_rollouts(self) -> None:
        self.assertEqual(estimate(500, 0.5, 17), estimate(500, 0.5, 17))
        self.assertEqual(estimate(4, 0.5, 4), 2.0)

    def test_paths(self) -> None:
        for p, u in ((0.2, 0.7), (0.5, 0.5), (0.9, 0.4)):
            rows = list(paths(p, u))
            self.assertEqual(len(rows), 6)
            self.assertTrue(all(h.weight > 0 for h in rows))
            self.assertAlmostEqual(fsum(h.weight for h in rows), 1)

    def test_derivatives(self) -> None:
        for theta in ((0.35, -0.4), (0.0, 0.0), (-2.2, 1.3), (0.5, -1.8)):
            for gamma in (0.0, 0.2, 0.8, 1.0):
                z, result = gradients(theta, gamma)
                self.assertTrue(1 <= z + 1e-12 <= 2)
                for method, v in result.items():
                    for x, expected in zip(v, result["direct"]):
                        tol = 1e-9 if method == "finite_difference" else 1e-12
                        self.assertAlmostEqual(x, expected, delta=tol, msg=method)
        z, check = gradients((0.35, -0.4), 0.8)
        self.assertAlmostEqual(z, 1.4826764842)
        self.assertAlmostEqual(check["direct"][0], 0.215695386)
        self.assertAlmostEqual(check["direct"][1], 0.2319364241)

    def test_shared_parameter(self) -> None:
        self.assertEqual(one_payment(0.5, 1), (0.25, 0.5, 0.5))
        for theta in (0.15, 0.5, 0.9):
            for gamma in (0.2, 1):
                _, dp, du = one_payment(theta, gamma)
                h = 1e-5
                fd = (gamma * (theta + h)**2 - gamma * (theta - h)**2) / (2 * h)
                self.assertAlmostEqual(fd, dp + du, delta=1e-10)

    def test_repeated_substitution(self) -> None:
        # At B, continue with probability p, otherwise stop for one.
        for p in (0.2, 0.8):
            for gamma in (0.5, 0.99, 1.0):
                v = (1 - p) / (1 - gamma * p)
                d = (gamma - 1) / (1 - gamma * p)**2
                local = gamma * v - 1
                for n in (1, 2, 5, 20):
                    partial = fsum((gamma * p)**k * local for k in range(n))
                    tail = (gamma * p)**n * d
                    self.assertAlmostEqual(partial + tail, d, places=12)

    def test_variances(self) -> None:
        self.assertEqual(variance_example(), {"full": (0.5, 0.0), "to_go": (0.5, 0.25)})

    def test_visit_sampler(self) -> None:
        for g in (0.5, 1.0):
            long_mass = 1 + g + g**2
            z = (1 + long_mass) / 2
            within_episode = (1 + 1 / long_mass) / 2
            weighted = 0.5 / z + 0.5 * long_mass / z / long_mass
            self.assertAlmostEqual(weighted, 1 / z)
            self.assertGreater(within_episode, weighted)
