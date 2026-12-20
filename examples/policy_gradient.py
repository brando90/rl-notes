"""Enumerate the six paths in Chapter 5 without any RL or autodiff dependencies."""
from dataclasses import dataclass
from math import exp, fsum
from typing import Iterator

Vector = tuple[float, float]
C = (0.25, 0.50)


def sigmoid(x: float) -> float:
    return 1 / (1 + exp(-x)) if x >= 0 else exp(x) / (1 + exp(x))


@dataclass(frozen=True)
class Path:
    weight: float
    a: int
    first: float
    b: int | None = None
    second: float = 0.0


def paths(p: float, u: float) -> Iterator[Path]:
    for a, pa in enumerate((1 - p, p)):
        yield Path(pa * C[a], a, 2 + a)
        for b, pb in enumerate((1 - u, u)):
            yield Path(pa * (1 - C[a]) * pb, a, -1, b, 1 + 2 * b)


def objective(theta: Vector, gamma: float) -> float:
    p, u = map(sigmoid, theta)
    return fsum(h.weight * (h.first + gamma * h.second) for h in paths(p, u))


def finite_difference(theta: Vector, gamma: float, step: float = 1e-5) -> Vector:
    x, y = theta
    dx = objective((x + step, y), gamma) - objective((x - step, y), gamma)
    dy = objective((x, y + step), gamma) - objective((x, y - step), gamma)
    return dx / (2 * step), dy / (2 * step)


def gradients(theta: Vector, gamma: float) -> tuple[float, dict[str, Vector]]:
    """Return the occupancy mass and the gradients by independent formulas."""
    p, u = map(sigmoid, theta)
    dp, du = p * (1 - p), u * (1 - u)
    v_b = 1 + 2 * u
    r_a = [c * (2 + a) - (1 - c) for a, c in enumerate(C)]
    q_a = [r_a[a] + gamma * (1 - c) * v_b for a, c in enumerate(C)]
    reach = (1 - p) * (1 - C[0]) + p * (1 - C[1])
    rows = list(paths(p, u))
    eta = (fsum(h.weight for h in rows),
           gamma * fsum(h.weight for h in rows if h.b is not None))
    z = sum(eta)
    mu = (eta[0] / z, eta[1] / z)
    sums = {k: [0.0, 0.0] for k in ("full", "to_go", "conditional_q", "mean_rewards")}
    for h in rows:
        g0 = h.a - p
        g1 = 0.0 if h.b is None else h.b - u
        total = h.first + gamma * h.second
        # The second payment is deterministic conditional on the second action.
        mean_total = r_a[h.a] + gamma * h.second
        for name, weights in (
            ("full", (total, total)),
            ("to_go", (total, gamma * h.second)),
            ("conditional_q", (q_a[h.a], gamma * h.second)),
            ("mean_rewards", (mean_total, mean_total)),
        ):
            sums[name][0] += h.weight * g0 * weights[0]
            sums[name][1] += h.weight * g1 * weights[1]
    # Differentiate E[R1] + gamma Pr(reach B) E[R2 | B] directly.
    direct = (dp * ((r_a[1] - r_a[0]) + gamma * (C[0] - C[1]) * v_b),
              gamma * reach * 2 * du)
    b_a = dp * (q_a[1] - q_a[0])
    b_b = du * (3 - 1)
    # B + gamma P B.  P^2 = 0 on the live states in this example.
    recursive = (b_a, gamma * reach * b_b)
    result = {name: (v[0], v[1]) for name, v in sums.items()}
    result.update(direct=direct, recursive=recursive,
                  occupancy=(eta[0] * b_a, eta[1] * b_b),
                  normalized=(z * mu[0] * b_a, z * mu[1] * b_b),
                  finite_difference=finite_difference(theta, gamma))
    return z, result


def one_payment(theta: float, gamma: float) -> tuple[float, float, float]:
    """Exercise 7.1. Return the mean and the two partial contributions."""
    return gamma * theta**2, gamma * theta, gamma * theta


def variance_example() -> dict[str, tuple[float, float]]:
    """Return (mean, population variance) at zero logit."""
    outcomes = {
        "full": [(2 * a - 1) * (a - 0.5) for a in (0, 1)],
        "to_go": [2 * a * (a - 0.5) for a in (0, 1)],
    }
    result = {}
    for name, pair in outcomes.items():
        mean = sum(pair) / 2
        result[name] = (mean, sum((x - mean)**2 for x in pair) / 2)
    return result


if __name__ == "__main__":
    point = (0.35, -0.4)
    discount = 0.8
    mass, values = gradients(point, discount)
    print(f"J = {objective(point, discount):.10f}    Z = {mass:.10f}")
    for method, (x, y) in values.items():
        print(f"{method:20} {x:.10f}  {y:.10f}")
    print("Mean and variance", variance_example())
    print("One payment, mean and partials", one_payment(0.5, 1.0))
