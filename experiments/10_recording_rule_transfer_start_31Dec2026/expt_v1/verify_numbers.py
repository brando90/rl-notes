"""Verify the transfer exercise by summing six terminal paths exactly."""
from fractions import Fraction as F
from itertools import product
from typing import NamedTuple


class Rates(NamedTuple):
    rate: F
    selection_partial: F
    application_partial: F


class Result(NamedTuple):
    denominator: F
    recorded_pass_mass: F
    full: Rates
    recorded: Rates | None


def path_sum(p, u, recording):
    # Outcome mass, reward, and the two scores of the policy path.
    outcomes = (
        (1 - p, 0, (-1 / (1 - p), 0)),
        (p * (1 - u), 0, (1 / p, -1 / (1 - u))),
        (p * u, 1, (1 / p, 1 / u)),
    )
    paths = [
        (mass * (prob if logged else 1 - prob), reward, score, logged)
        for (mass, reward, score), prob in zip(outcomes, recording)
        for logged in (False, True)
    ]
    if len(paths) != 6 or sum(row[0] for row in paths) != 1:
        raise ValueError("Expected six terminal paths of total mass one")

    def summarize(rows):
        weight = sum(mass for mass, *_ in rows)
        success = sum(mass * reward for mass, reward, *_ in rows)
        if not weight:
            return weight, success, None
        rate = success / weight
        # Centering the reward accounts for differentiation of the normalizer.
        partials = [
            sum(mass * (reward - rate) * score[k]
                for mass, reward, score, _ in rows) / weight
            for k in range(2)
        ]
        return weight, success, Rates(rate, *partials)

    _, _, full = summarize(paths)
    denominator, recorded_pass_mass, recorded = summarize(
        [row for row in paths if row[3]]
    )
    return Result(denominator, recorded_pass_mass, full, recorded)


def formulas(p, u, recording):
    early, failed, passed = recording
    late = (1 - u) * failed + u * passed
    denominator = early + p * (late - early)
    recorded_pass_mass = p * u * passed
    full = Rates(p * u, u, p)
    if not denominator:
        return Result(denominator, recorded_pass_mass, full, None)
    recorded = Rates(
        recorded_pass_mass / denominator,
        u * passed * early / denominator**2,
        (p * passed * denominator - recorded_pass_mass * p * (passed - failed))
        / denominator**2,
    )
    return Result(denominator, recorded_pass_mass, full, recorded)


def verify():
    probs = (F(1, 4), F(1, 2), F(3, 4))
    half = F(1, 2)
    new_rule = (F(1), half, F(1))
    rules = {
        "new rule": (new_rule, lambda r: r.recorded.selection_partial > 0),
        "complete recording": ((1, 1, 1), lambda r: r.recorded == r.full),
        "uniform half recording": ((half, half, half), lambda r: r.recorded == r.full),
        "no early grades": ((0, half, 1), lambda r: r.recorded.selection_partial == 0),
        "no recorded passes": ((1, half, 0), lambda r: r.recorded == Rates(0, 0, 0)),
        "no grades": ((0, 0, 0), lambda r: r.recorded is None),
    }
    for label, (recording, criterion) in rules.items():
        count = 0
        for p, u in product(probs, repeat=2):
            observed = path_sum(p, u, recording)
            expected = formulas(p, u, recording)
            if observed != expected or not criterion(observed):
                raise ValueError((label, p, u, observed, expected))
            count += 1
        print(f"{label}: {count}/9 exact cases passed")

    example = path_sum(half, F(1, 4), new_rule)
    if example != Result(F(13, 16), F(1, 8), Rates(F(1, 8), F(1, 4), half),
                         Rates(F(2, 13), F(64, 169), F(96, 169))):
        raise ValueError(f"Incorrect worked example: {example}")
    print(f"Worked case p=1/2, u=1/4: denominator={example.denominator}, "
          f"pass rates={example.full.rate} and {example.recorded.rate}, "
          f"selection partials={example.full.selection_partial} and "
          f"{example.recorded.selection_partial}")


if __name__ == "__main__":
    verify()
