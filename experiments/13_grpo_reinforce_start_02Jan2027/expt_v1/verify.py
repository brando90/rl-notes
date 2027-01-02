"""Experiment 13. Run with Python 3.10+ from any directory, no dependencies."""

from fractions import Fraction as Q
from itertools import product
from math import exp, log, prod, sqrt
import unittest

HALF = Q(1, 2)


def sigmoid(theta):
    return 1 / (1 + exp(-theta))


def derivative(f, x):
    h = 1e-5
    return (f(x + h) - f(x - h)) / (2 * h)


def group(rewards, scores, correction=0, eps=0):
    """Return four mean score updates. Keep rational arithmetic for pairs."""
    n = len(rewards)
    if n < 2:
        raise ValueError("leave-one-out needs at least two responses")
    mean = sum(rewards) * Q(1, n)
    centered = [y - mean for y in rewards]
    peers = [y - sum(rewards[:i] + rewards[i+1:]) * Q(1, n-1)
             for i, y in enumerate(rewards)]
    variance = sum(c*c for c in centered) / (n - correction)
    sd = abs(centered[0]) if n == 2 and correction == 0 else sqrt(variance)
    scaled = [c / (sd + eps) if sd else 0 for c in centered]

    def update(weights):
        return sum(w*z for w, z in zip(weights, scores, strict=True)) * Q(1, n)

    return tuple(map(update, (rewards, centered, peers, scaled)))


def groups(law, n, p):
    """Enumerate n iid (mass, action, reward) draws conditional on one prompt."""
    for draws in product(law, repeat=n):
        probabilities, actions, rewards = zip(*draws)
        scores = [a - p for a in actions]  # derivative w.r.t. the Bernoulli logit
        yield prod(probabilities), group(rewards, scores)


def binary(p):
    return [(1-p, 0, 0), (p, 1, 1)]


def expected(law, n, p):
    totals = [0] * 4
    for mass, updates in groups(law, n, p):
        for i, u in enumerate(updates):
            totals[i] += mass * u
    return tuple(totals)


class AdvantageChecks(unittest.TestCase):
    def test_group_grid(self):
        for k in range(1, 12):
            p = Q(k, 12)
            g = p * (1-p)
            self.assertAlmostEqual(derivative(sigmoid, log(p / (1-p))), g, places=9)
            for n in range(2, 7):
                rows = list(groups(binary(p), n, p))
                self.assertEqual(sum(m for m, _ in rows), 1)
                for _, (_, c, loo, z) in rows:
                    self.assertEqual(n*c, (n-1)*loo)
                    # Binary rewards give c = empirical variance, z = population SD.
                    self.assertAlmostEqual(z, sqrt(c), places=12)
                for i, target in enumerate((g, Q(n-1, n)*g, g)):
                    self.assertEqual(sum(m*u[i] for m, u in rows), target)

    def test_pair_and_chapter_eight(self):
        p = Q(1, 4)
        self.assertEqual(expected(binary(p), 2, p),
                         (Q(3, 16), Q(3, 32), Q(3, 16), Q(3, 16)))
        for resets, mixed, centered, gradient in (
            ([HALF], HALF, Q(1, 8), Q(1, 4)),
            ([Q(1, 10), Q(9, 10)], Q(9, 50), Q(9, 200), Q(9, 100)),
        ):
            # Equal reset mass over the rows of each environment.
            rows = [(mass / len(resets), u) for p in resets
                    for mass, u in groups(binary(p), 2, p)]
            self.assertEqual(sum(resets) / len(resets), HALF)
            self.assertEqual(sum(m for m, u in rows if u[1]), mixed)
            self.assertEqual(sum(m*u[1] for m, u in rows), centered)
            self.assertEqual(sum(m*u[0] for m, u in rows), gradient)

    def test_ties_and_units(self):
        z = (Q(-1, 4), Q(3, 4))
        with self.assertRaises(ValueError):
            group([1], [z[1]])
        self.assertEqual(group([1, 1], z), (Q(1, 4), 0, 0, 0))
        raw, c, loo, scaled = group([0, 1], z)
        self.assertEqual(group([5, 8], z), (3*raw + 5*Q(1, 4), 3*c, 3*loo, scaled))
        self.assertEqual(group([0, -1], z)[3], -scaled)
        self.assertEqual(scaled, HALF)
        for a in (1, 3):
            sample = group([0, a], z, correction=1, eps=1e-4)[3]
            self.assertAlmostEqual(sample, a / (4 * (a / sqrt(2) + 1e-4)))
        self.assertNotEqual(group([0, 1], z, eps=1e-4)[3], group([0, 3], z, eps=1e-4)[3])

    def test_rare_jackpot(self):
        # Safe pays 1. Risky pays 8 one quarter of the time and 0 otherwise.
        law = [(HALF, 0, 1), (Q(3, 8), 1, 0), (Q(1, 8), 1, 8)]
        self.assertEqual(expected(law, 2, HALF), (Q(1, 4), Q(1, 8), Q(1, 4), Q(-1, 8)))
        self.assertAlmostEqual(derivative(lambda t: 1 + sigmoid(t), 0), .25, places=9)

    def test_baseline_variance(self):
        p = Q(9, 10)
        law = binary(p)
        optimal = (sum(m*y*(a-p)**2 for m, a, y in law)
                   / sum(m*(a-p)**2 for m, a, _ in law))
        self.assertEqual(optimal, 1-p)
        for b, v in ((0, Q(9, 10000)), (p, Q(576, 10000)), (optimal, 0)):
            draws = [(m, (y-b)*(a-p)) for m, a, y in law]
            mean = sum(m*u for m, u in draws)
            self.assertEqual(mean, p*(1-p))
            self.assertEqual(sum(m*(u-mean)**2 for m, u in draws), v)

    def test_two_step_discount(self):
        # Fixed start. S1 records A0. The second logit depends on S1.
        gamma = Q(2, 3)
        p = Q(2, 5)
        q = (Q(1, 4), Q(3, 4))
        full = causal = past = 0
        for a, b in product((0, 1), repeat=2):
            m = (p if a else 1-p) * (q[a] if b else 1-q[a])
            u0, u1 = a-p, b-q[a]
            r1, r2 = a, 2*b
            g0 = r1 + gamma*r2
            full += m * g0 * (u0 + u1)
            causal += m * (g0*u0 + gamma*r2*u1)
            past += m * r1*u1
        self.assertEqual(past, 0)
        self.assertEqual(full, causal)

        def objective(delta):
            # Shift every logit by delta, then integrate by conditioning on A0.
            def shift(prob):
                return sigmoid(log(prob / (1-prob)) + delta)
            x = shift(p)
            return x + 2*gamma*((1-x)*shift(q[0]) + x*shift(q[1]))

        self.assertAlmostEqual(derivative(objective, 0), causal, places=9)

    def test_clipped_surrogate(self):
        old = .5
        for weight in (-1, 1):
            def objective(t):
                ratio = sigmoid(t) / old
                return min(ratio*weight, max(.8, min(1.2, ratio))*weight)

            for p in (.3, old, .7):
                capped = (weight > 0 and p > .6) or (weight < 0 and p < .4)
                grad = 0 if capped else weight*p*(1-p) / old
                self.assertAlmostEqual(derivative(objective, log(p/(1-p))), grad, places=9)

    def test_reference_kl(self):
        current, ref, old = .7, .2, .5

        def penalty(p, a):
            r = ref/p if a else (1-ref)/(1-p)
            return r - log(r) - 1

        def average(p, sampling):
            return (1-sampling)*penalty(p, 0) + sampling*penalty(p, 1)

        t = log(current/(1-current))
        kl = current*log(current/ref) + (1-current)*log((1-current)/(1-ref))
        self.assertAlmostEqual(average(current, current), kl)
        self.assertNotAlmostEqual(average(current, old), kl)
        exact = current*(1-current)*(t-log(ref/(1-ref)))
        self.assertAlmostEqual(derivative(lambda x: average(sigmoid(x), sigmoid(x)), t),
                               exact, places=9)
        frozen = derivative(lambda x: average(sigmoid(x), current), t)
        self.assertAlmostEqual(frozen, current-ref, places=9)
        self.assertNotAlmostEqual(frozen, exact)

    def test_length_weights(self):
        # At the old policy a mixed pair has weights (+1,-1). Its first scores
        # are (+1/2,-1/2). Only the second response has a forced suffix.
        def contributions(x):
            p = sigmoid(x)
            return [p / .5], [-(1-p) / .5, -1.0]

        def objective(x, reduction):
            responses = contributions(x)
            if reduction == "response":
                return sum(sum(r)/len(r) for r in responses) / len(responses)
            total = sum(map(sum, responses))
            return total / (len(responses) if reduction == "sequence" else sum(map(len, responses)))

        for mode, grad in (("sequence", .5), ("response", .375), ("token", 1/3)):
            self.assertAlmostEqual(derivative(lambda x: objective(x, mode), 0), grad, places=9)


if __name__ == "__main__":
    unittest.main(verbosity=2)
