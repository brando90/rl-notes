"""Two tabular models for the Bellman and Monte Carlo chapters."""
from math import fsum
from random import Random

Law = tuple[tuple[float, float, str], ...]
MODEL: dict[str, Law] = {
    "A": ((0.5, 2, "end"), (0.5, 0, "B")),
    "B": ((1, 1, "end"),),
}


def backup(law: Law, v: dict[str, float], gamma: float) -> tuple[float, float]:
    joint = fsum(p * (r + gamma * v[x]) for p, r, x in law)
    reward = fsum(p * r for p, r, x in law)
    marginal: dict[str, float] = {}
    for p, _, x in law:
        marginal[x] = marginal.get(x, 0) + p
    separate = reward + gamma * fsum(p * v[x] for x, p in marginal.items())
    return joint, separate


def solve(gamma: float, loop: bool = False) -> dict[str, float]:
    # Eliminate v_B from v_A = 1 + gamma v_B / 2.
    v_a = (1 + gamma / 2) / (1 - gamma**2 * int(loop) / 2)
    return {"A": v_a, "B": 1 + gamma * v_a * int(loop), "end": 0.0}


def marginalization(z: float) -> tuple[float, float]:
    joint = (z, 1 - z)  # reward is always 1
    return sum(joint), sum(p * p for p in joint)


def estimate(n: int, gamma: float, seed: int = 47) -> float:
    """Start a new episode at A each time. B pays one for certain."""
    rng = Random(seed)
    return fsum(2.0 if rng.random() < 0.5 else gamma for _ in range(n)) / n


if __name__ == "__main__":
    print("Exact values", solve(0.5))
    print("Loop values", solve(0.5, loop=True))
    print("Independent resets (10000)", estimate(10000, 0.5))
    print("Marginal and mistaken average", marginalization(0.5))
