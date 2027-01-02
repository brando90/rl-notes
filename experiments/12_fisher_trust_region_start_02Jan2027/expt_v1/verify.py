"""Deterministic checks for Experiment 12. Run from any directory with Python >=3.10."""
from fractions import Fraction as Q
from itertools import product
from math import exp, isclose, log, sqrt
from pathlib import Path
import unittest

from pypdf import PdfReader

HERE = Path(__file__).resolve().parents[1]
PDF = HERE / "fisher-step_01-02-2027.pdf"
HALF = Q(1, 2)


def bernoulli_kl(p, q):
    return p * log(p / q) + (1 - p) * log((1 - p) / (1 - q))


def sigmoid(theta):
    return 1 / (1 + exp(-theta))


def dot(v, w):
    return sum(x * y for x, y in zip(v, w, strict=True))


def solve2(matrix, rhs):
    (a, b), (c, d) = matrix
    x, y = rhs
    det = a * d - b * c
    return ((d * x - b * y) / det, (a * y - c * x) / det)


def evaluate(p):
    """Solve Bellman and transpose flow independently from the two-action kernel."""
    # (reward, next state) in action order at x and y
    kernel = (((0, 0), (1, 1)), ((0, 1), (Q(-3, 2), 1)))
    action = (1 - p, p)
    reward = [dot(action, [r for r, _ in row]) for row in kernel]
    transition = [[dot(action, [s == j for _, s in row]) for j in range(2)]
                  for row in kernel]
    system = [[int(i == j) - HALF * w for j, w in enumerate(row)]
              for i, row in enumerate(transition)]
    v = solve2(system, reward)
    eta = solve2(tuple(zip(*system)), (1, 0))
    adv = [[r + HALF * v[j] - v[i] for r, j in row] for i, row in enumerate(kernel)]
    return v[0], eta, adv


class FisherTests(unittest.TestCase):
    def test_units(self):
        g, f = (1, 1), ((1, 0), (0, 100))
        v = solve2(f, g)
        scale = sqrt(0.01 / dot(g, v))
        step = [scale * u for u in v]
        self.assertAlmostEqual(dot(step, [dot(row, step) for row in f]) / 2, .005)
        b = (1, .1)
        h = [b[i] * g[i] for i in range(2)]
        transformed = [[b[i] * b[j] * f[i][j] for j in range(2)] for i in range(2)]
        w = solve2(transformed, h)
        for i in range(2):
            self.assertAlmostEqual(step[i], b[i] * w[i] * sqrt(.01 / dot(h, w)))
        self.assertAlmostEqual(step[0] / step[1], 100)
        self.assertAlmostEqual(dot(step, g), sqrt(.01 * dot(g, v)))

    def test_singular(self):
        # Score for a sum of two logits. Compute both rows of E[uu^T].
        scores = [(a - HALF,) * 2 for a in (0, 1)]
        f = [[sum(HALF * u[i] * u[j] for u in scores) for j in (0, 1)]
             for i in (0, 1)]
        self.assertEqual([dot(row, (2, 2)) for row in f], [1, 1])
        self.assertEqual([dot(row, (1, -1)) for row in f], [0, 0])
        self.assertEqual(dot((1, 0), (1, -1)), 1)
        for h in (.01, .02):
            self.assertAlmostEqual(bernoulli_kl(.5, .5 + h*h) / h**4, 2, places=5)

    def test_local_kl(self):
        # Central Hessians with a step large enough to avoid roundoff cancellation.
        h = 1e-3
        for i in range(1, 10):
            p = i / 10
            theta = log(p / (1 - p))
            for swap in (False, True):
                def cost(t):
                    q = sigmoid(t)
                    return bernoulli_kl(q, p) if swap else bernoulli_kl(p, q)
                plus, minus = cost(theta + h), cost(theta - h)
                self.assertAlmostEqual(cost(theta), 0)
                self.assertLess(abs((plus - minus) / (2*h)), 1e-7)
                self.assertLess(abs((plus + minus - 2*cost(theta)) / h**2 - p*(1-p)), 1e-7)

    def test_return_and_visits(self):
        # Exact rational grid, including the equality boundary q=1/3.
        grid = [Q(i, 12) for i in range(1, 12)]
        for p, q in product(grid, repeat=2):
            j, eta, adv = evaluate(p)
            new_j, new_eta, _ = evaluate(q)
            self.assertEqual(j, (2*p - 3*p*p)/(1+p))
            self.assertEqual(eta, (2/(1+p), 2*p/(1+p)))
            self.assertEqual(sum(new_eta), 2)
            self.assertTrue(all(dot((1-p, p), row) == 0 for row in adv))
            mean = [dot((1-q, q), row) for row in adv]
            true = new_j - j
            surrogate = dot(eta, mean)
            self.assertEqual(true, dot(new_eta, mean))
            self.assertEqual(true, 2 * dot([x/2 for x in new_eta], mean))
            bound = 4 * HALF * max(abs(a) for row in adv for a in row) * (q-p)**2 / (1-HALF)**2
            self.assertLessEqual(abs(true - surrogate), bound)
            if p == Q(1, 4):
                self.assertEqual(true, -(4*q-1)*(3*q-1)/(4*(1+q)))
                self.assertEqual(surrogate, (q-p)/5)
                self.assertEqual(true > 0, p < q < Q(1, 3))

    def test_finite_step(self):
        p, q = Q(1, 4), HALF
        j, eta, adv = evaluate(p)
        new_j, new_eta, _ = evaluate(q)
        self.assertEqual((eta, new_eta), ((Q(8, 5), Q(2, 5)), (Q(4, 3), Q(2, 3))))
        mean = [dot((1-q, q), row) for row in adv]
        self.assertEqual(mean, [Q(1, 8), Q(-3, 8)])
        self.assertEqual(new_j-j, Q(-1, 12))
        self.assertEqual(dot(eta, mean), Q(1, 20))
        g = dot(eta, [dot((1-p, p), [-p*a0, (1-p)*a1]) for a0, a1 in adv])
        fisher = dot((1-p, p), [p*p, (1-p)**2])
        self.assertEqual((g, fisher, g/fisher), (Q(3, 80), Q(3, 16), Q(1, 5)))
        t, h = -log(3), 1e-5
        slope = (evaluate(sigmoid(t+h))[0] - evaluate(sigmoid(t-h))[0]) / (2*h)
        self.assertAlmostEqual(slope, float(g), places=9)
        delta = 3 * log(3)**2 / 32
        step = sqrt(2 * delta / fisher)
        self.assertAlmostEqual(sigmoid(t+step), q)
        self.assertGreater(bernoulli_kl(p, q), delta)
        self.assertGreater(bernoulli_kl(q, p), delta)
        half = sigmoid(t + step/2)
        self.assertAlmostEqual(half, 1/(1+sqrt(3)))
        self.assertTrue(isclose(bernoulli_kl(p, half), log((3+sqrt(3))/4)-log(3)/8))
        self.assertLess(bernoulli_kl(p, half), delta)
        self.assertGreater(dot(eta, [dot((1-half, half), row) for row in adv]), 0)
        self.assertLess(evaluate(half)[0], j)
        self.assertAlmostEqual(sigmoid(t + log(1.5)), 1/3)

    def test_reader(self):
        doc = PdfReader(PDF)
        self.assertEqual(len(doc.pages), 7)
        links = []
        for page_no, page in enumerate(doc.pages, 1):
            for ref in page.get("/Annots", []):
                action = ref.get_object()["/A"]
                if action["/S"] == "/GoTo":
                    key = action["/D"]
                    dest = doc.get_destination_page_number(doc.named_destinations[key]) + 1
                    links.append((page_no, key, dest))
        expected = []
        for key, page, answer in [("units", 3, 6), ("null", 3, 6),
                                  ("visits", 5, 7), ("finite", 5, 7)]:
            expected.extend([(page, "sol:"+key, answer), (answer, "ex:"+key, page)])
        self.assertCountEqual(links, expected)
        self.assertIn("Why the inverse Fisher?", doc.pages[0].extract_text())
        self.assertIn("Test the half step", doc.pages[-1].extract_text())


if __name__ == "__main__":
    unittest.main(verbosity=2)
