"""Finite LLM environments for Chapter 8. Only Python's standard library is needed.

The fixed vocabulary is pedagogical. No language model or Lean installation is used.
"""
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from fractions import Fraction
from math import fsum, prod

Prefix = tuple[str, ...]
ActionLaw = dict[str, float]
Outcome = tuple[int, Prefix | None]
Kernel = Callable[[Prefix, str], dict[Outcome, float]]
Policy = Callable[[Prefix], ActionLaw]


@dataclass(frozen=True)
class Path:
    actions: tuple[str, ...]
    successors: tuple[Prefix | None, ...]
    rewards: tuple[int, ...]
    policy_factors: tuple[float, ...]
    environment_factors: tuple[float, ...]

    def probability(self) -> float:
        return prod(self.policy_factors) * prod(self.environment_factors)

    def discounted_return(self, gamma: float = 1.0) -> float:
        return fsum(gamma**t * reward for t, reward in enumerate(self.rewards))


def paths(policy: Policy, environment: Kernel, state: Prefix = ()) -> Iterator[Path]:
    """Alternate action and joint outcome draws. These examples have finite depth."""
    actions = policy(state)
    check_law(list(actions.values()))
    for action, pa in actions.items():
        outcomes = environment(state, action)
        check_law(list(outcomes.values()))
        for (reward, successor), pe in outcomes.items():
            if not pa * pe:
                continue
            if successor is None:
                yield Path((action,), (None,), (reward,), (pa,), (pe,))
            else:
                for tail in paths(policy, environment, successor):
                    yield Path((action,) + tail.actions, (successor,) + tail.successors,
                               (reward,) + tail.rewards,
                               (pa,) + tail.policy_factors, (pe,) + tail.environment_factors)


def check_law(masses: list[float]) -> None:
    if any(not 0 <= x <= 1 for x in masses) or abs(fsum(masses) - 1) > 1e-12:
        raise ValueError("Expected a probability distribution")


def expected_return(law: list[Path], gamma: float = 1.0) -> float:
    check_law([path.probability() for path in law])
    return fsum(path.probability() * path.discounted_return(gamma) for path in law)


def append_or_grade(prefix: Prefix, token: str) -> dict[Outcome, float]:
    if token == "EOS":
        return {(int(prefix == ("exact", "h")), None): 1.0}
    return {(0, prefix + (token,)): 1.0}


def token_law(p: float = 0.60, q: float = 0.75) -> list[Path]:
    def policy(prefix: Prefix) -> ActionLaw:
        if not prefix:
            return {"exact": p, "EOS": 1 - p}
        if prefix == ("exact",):
            return {"h": q, "z": 1 - q}
        return {"EOS": 1.0}

    return list(paths(policy, append_or_grade))


def tool_law(diagnostic: float = 0.80) -> list[Path]:
    def policy(transcript: Prefix) -> ActionLaw:
        if not transcript:
            return {"Check(exact z)": 0.4, "Submit(exact z)": 0.6}
        p = 0.75 if transcript[-1] == "diagnostic" else 0.25
        return {"Submit(exact h)": p, "Submit(exact z)": 1 - p}

    def environment(transcript: Prefix, action: str) -> dict[Outcome, float]:
        if action == "Check(exact z)" and not transcript:
            return {(0, (action, "diagnostic")): diagnostic,
                    (0, (action, "timeout")): 1 - diagnostic}
        return {(int(action == "Submit(exact h)"), None): 1.0}

    return list(paths(policy, environment))


def mixture(weight: float, passes: tuple[float, float]) -> float:
    check_law([weight, 1 - weight])
    return weight * passes[0] + (1 - weight) * passes[1]


def anarres_reset_law(cell_rows: tuple[str, ...]) -> dict[str, Fraction]:
    """Uniform reset law d_c(z) = p_{E_c}(0, (x, y*, empty)) over a non-empty cell D_c of distinct rows."""
    if not cell_rows or len(set(cell_rows)) != len(cell_rows):
        raise ValueError("Expected a non-empty tuple of distinct row identifiers")
    mass = Fraction(1, len(cell_rows))
    return {row_id: mass for row_id in cell_rows}


def anarres_reset_mass(row_id: str, cell_rows: tuple[str, ...]) -> Fraction:
    """Evaluate the normalized uniform reset law d_c(row_id) for any candidate row in the union of tasks."""
    return anarres_reset_law(cell_rows).get(row_id, Fraction(0))


def _strip_boxed(text: str) -> str:
    stripped = text.strip()
    if stripped.startswith(r"\boxed{") and stripped.endswith("}"):
        return stripped[len(r"\boxed{"):-1].strip()
    return stripped


def anarres_grade_kernel(
    answer: str, key: str, half_credit_wrong: bool = False
) -> dict[tuple[Fraction, None], Fraction]:
    """Normalized terminal transition kernel p_E(r, None | a, (x, y*)) for a simplified boxed/string-match grader."""
    if _strip_boxed(answer) == _strip_boxed(key):
        return {(Fraction(1), None): Fraction(1)}
    wrong_payoff = Fraction(1, 2) if half_credit_wrong else Fraction(0)
    return {(wrong_payoff, None): Fraction(1)}


if __name__ == "__main__":
    for name, law in [("Token", token_law()), ("Tool", tool_law()),
                      ("Always timeout", tool_law(0))]:
        print(f"{name} environment, expected grade {expected_return(law):.3f}")
        for sample in law:
            p = " × ".join(f"{v:.2f}" for v in sample.policy_factors)
            e = " × ".join(f"{v:.2f}" for v in sample.environment_factors)
            print(f"  {sample.actions}  successors={sample.successors}  pi=({p})  "
                  f"p_E=({e})  "
                  f"path mass={sample.probability():.3f}  rewards={sample.rewards}")
