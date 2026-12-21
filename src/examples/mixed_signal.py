"""Same expected grade, different mixed-group signal. Standard library only.

Two reset laws share one binary grader. Groups of independent responses are
centered by their own mean reward. Homogeneous groups contribute a zero update.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import fsum

# Interior success probabilities. One scalar theta shifts every row's logit
# (row z has logit l_z + theta), so the score is 1-p on success and -p on failure.
P_MIX = Fraction(1, 2)
P_EASY = Fraction(9, 10)
P_HARD = Fraction(1, 10)
GROUP = 2


def success_probability(law: str, row: str) -> Fraction:
    if law == "d1" and row == "medium":
        return P_MIX
    if law == "d2" and row == "easy":
        return P_EASY
    if law == "d2" and row == "hard":
        return P_HARD
    raise ValueError(f"Unknown row {row} under {law}")


def reset_rows(law: str) -> tuple[tuple[str, Fraction], ...]:
    if law == "d1":
        return (("medium", Fraction(1)),)
    if law == "d2":
        return (("easy", Fraction(1, 2)), ("hard", Fraction(1, 2)))
    raise ValueError(law)


def expected_grade(law: str) -> Fraction:
    return sum(mass * success_probability(law, row) for row, mass in reset_rows(law))


def mixed_probability(p: Fraction, group: int = GROUP) -> Fraction:
    return 1 - p**group - (1 - p)**group


def law_mixed_probability(law: str, group: int = GROUP) -> Fraction:
    return sum(mass * mixed_probability(success_probability(law, row), group)
               for row, mass in reset_rows(law))


def score(success: int, p: Fraction) -> Fraction:
    return (1 - p) if success else -p


def group_mean_update(rewards: tuple[int, ...], p: Fraction) -> Fraction:
    """Group-centered REINFORCE update for one realized group."""
    baseline = Fraction(sum(rewards), len(rewards))
    total = sum((Fraction(reward) - baseline) * score(reward, p) for reward in rewards)
    return total / len(rewards)


def expected_centered_update(law: str, group: int = GROUP) -> Fraction:
    total = Fraction(0)
    for row, mass in reset_rows(law):
        p = success_probability(law, row)
        for rewards in product((0, 1), repeat=group):
            weight = Fraction(1)
            for reward in rewards:
                weight *= p if reward else (1 - p)
            total += mass * weight * group_mean_update(rewards, p)
    return total


def expected_score_gradient(law: str) -> Fraction:
    """Exact dJ/dtheta for a shared logit offset theta; J is the success probability."""
    total = Fraction(0)
    for row, mass in reset_rows(law):
        p = success_probability(law, row)
        total += mass * p * (1 - p)
    return total


def centered_mass(law: str, group: int = GROUP) -> Fraction:
    """Expected sum of squared centered advantages."""
    total = Fraction(0)
    for row, mass in reset_rows(law):
        p = success_probability(law, row)
        for rewards in product((0, 1), repeat=group):
            weight = Fraction(1)
            for reward in rewards:
                weight *= p if reward else (1 - p)
            baseline = Fraction(sum(rewards), group)
            total += mass * weight * sum((Fraction(reward) - baseline) ** 2 for reward in rewards)
    return total


def homogeneous_update_is_zero() -> bool:
    for p in (P_MIX, P_EASY, P_HARD):
        if group_mean_update((0, 0), p) != 0 or group_mean_update((1, 1), p) != 0:
            return False
    return True


def summary() -> dict[str, Fraction]:
    return {
        "J_d1": expected_grade("d1"),
        "J_d2": expected_grade("d2"),
        "mixed_d1_g2": law_mixed_probability("d1", 2),
        "mixed_d2_g2": law_mixed_probability("d2", 2),
        "mixed_d1_g8": law_mixed_probability("d1", 8),
        "mixed_d2_g8": law_mixed_probability("d2", 8),
        "update_d1": expected_centered_update("d1"),
        "update_d2": expected_centered_update("d2"),
        "grad_d1": expected_score_gradient("d1"),
        "grad_d2": expected_score_gradient("d2"),
        "mass_d1": centered_mass("d1"),
        "mass_d2": centered_mass("d2"),
    }


if __name__ == "__main__":
    values = summary()
    if values["J_d1"] != values["J_d2"]:
        raise SystemExit("The two reset laws must share J")
    if not homogeneous_update_is_zero():
        raise SystemExit("Homogeneous groups must contribute a zero centered update")
    print("Shared grader, shared J, different mixed-group signal")
    for key, value in values.items():
        print(f"  {key} = {value} = {float(value):.6f}")
    print("Uncentered Monte Carlo remains available; centering discards homogeneous groups.")
    # Keep a float checksum so a silent Fraction regression is visible.
    if abs(fsum(float(values[k]) for k in ("J_d1", "J_d2")) - 1) > 1e-12:
        raise SystemExit("Expected both objectives to equal 1/2")
