"""Check exercise T1 by summing the four possible logged trajectories exactly."""
from fractions import Fraction as F
from itertools import product


def path_sum(p, u, c):
    # Mass, success, recorded, and the two partials of log policy probability.
    # A zero recording probability simply removes that branch from the sum.
    paths = [
        ((1 - p) * (1 - c), 0, 0, (-1 / (1 - p), 0)),
        ((1 - p) * c, 0, 1, (-1 / (1 - p), 0)),
        (p * (1 - u), 0, 1, (1 / p, -1 / (1 - u))),
        (p * u, 1, 1, (1 / p, 1 / u)),
    ]
    if sum(mass for mass, *_ in paths) != 1:
        raise ValueError("Invalid trajectory mass")

    def average(recorded_only):
        rows = [(mass, y, score) for mass, y, recorded, score in paths
                if recorded or not recorded_only]
        weight = sum(mass for mass, *_ in rows)
        rate = sum(mass * y for mass, y, _ in rows) / weight
        # Differentiating the normalizer centers the outcome, even when
        # recording probabilities have no explicit policy dependence.
        gradient = tuple(sum(mass * (y - rate) * score[k] for mass, y, score in rows)
                         / weight for k in range(2))
        return rate, *gradient

    return average(False), average(True)


def formulas(p, u, c):
    d = p + (1 - p) * c
    return (p * u, u, p), (p * u / d, c * u / d**2, p / d)


def verify():
    probs = (F(1, 4), F(1, 2), F(3, 4))
    errors = []
    for p, u, c in product(probs, probs, (F(0), F(1, 2), F(1))):
        full, logged = path_sum(p, u, c)
        if (full, logged) != formulas(p, u, c):
            errors.append((p, u, c, "closed form"))
        if c == 1 and full != logged:
            errors.append((p, u, c, "all recorded"))
        if c == 0 and logged != (u, 0, 1):
            errors.append((p, u, c, "solver only"))
        if p == u == F(1, 2):
            slopes = sum(full[1:]), sum(logged[1:])
            print(f"c={c}: (rate, dp, du) full={tuple(map(str, full))}, "
                  f"logged={tuple(map(str, logged))}, tied slopes={tuple(map(str, slopes))}")
            if c == 0 and (slopes != (1, 1) or full[1:] != (p, p)):
                errors.append((p, u, c, "tied slopes"))
    if errors:
        raise ValueError(errors)
    print("27/27 exact cases agree on both rates and all four partial derivatives.")


if __name__ == "__main__":
    verify()
