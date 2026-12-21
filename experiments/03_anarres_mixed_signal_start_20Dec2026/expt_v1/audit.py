"""Audit released Anarres probe and post-RL tables. No training and no network."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path
from typing import Any

STUDY = Path("experiments/mathematics/environment-utility")
SCALES_PROBE = ("1p7b", "4b", "8b", "14b")
SCALES_EVAL = ("1p7", "4b", "8b", "14b")
CELLS = (
    "high_mixed_high_adm",
    "high_mixed_low_adm",
    "low_mixed_high_adm",
    "low_mixed_low_adm",
)
CELL_SHORT = {
    "high_mixed_high_adm": "HH",
    "high_mixed_low_adm": "HL",
    "low_mixed_high_adm": "LH",
    "low_mixed_low_adm": "LL",
}
PROBE_SCALE = {"1p7b": "1p7", "4b": "4b", "8b": "8b", "14b": "14b"}
POLICY_FILES = (
    "results/g1/1p7b_4b_policy_summary.csv",
    "results/g1/8b_policy_summary.csv",
    "results/g1/14b_policy_summary.csv",
)
DELTA_FILES = (
    "results/g1/1p7b_4b_endpoint_deltas.csv",
    "results/g1/8b_endpoint_deltas.csv",
    "results/g1/14b_endpoint_deltas.csv",
)
FACTOR_FILES = (
    "results/g1/1p7b_4b_factorial_effects.csv",
    "results/g1/8b_factorial_effects.csv",
    "results/g1/14b_factorial_effects.csv",
)


def study_root(path: Path) -> Path:
    return path / STUDY if (path / STUDY).is_dir() else path


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def mixed_count(row: dict[str, str]) -> int:
    groups = int(row["groups"])
    mixed = groups * float(row["mixed_group_rate"])
    if groups != 256 or int(row["responses"]) != groups * 8:
        raise ValueError(f"Review group counts for {row['scale']} {row['cell']}")
    if abs(mixed - round(mixed)) > 1e-9:
        raise ValueError(f"Mixed-group rate is not an integer count for {row['cell']}")
    return int(round(mixed))


def audit_prerl(root: Path) -> list[dict[str, Any]]:
    path = root / "results/mechanism/prerl_rho_h.csv"
    rows = read_csv(path)
    expected = {(scale, cell) for scale in SCALES_PROBE for cell in CELLS}
    found = {(row["scale"], row["cell"]) for row in rows}
    if found != expected or len(rows) != 16:
        raise ValueError(f"Expected 16 probe rows, found {sorted(found)}")
    report = []
    for row in sorted(rows, key=lambda item: (SCALES_PROBE.index(item["scale"]), CELLS.index(item["cell"]))):
        mixed = mixed_count(row)
        report.append({
            "scale": row["scale"],
            "cell": row["cell"],
            "short": CELL_SHORT[row["cell"]],
            "accuracy": float(row["success_rate"]),
            "mixed": mixed,
            "groups": int(row["groups"]),
            "admission": float(row["admission_rate"]),
            "responses": int(row["responses"]),
        })
    return report


def _policy_rows(root: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for relative in POLICY_FILES:
        path = root / relative
        if not path.is_file():
            raise FileNotFoundError(path)
        rows.extend(read_csv(path))
    return rows


def audit_postrl(root: Path) -> dict[str, Any]:
    policies = _policy_rows(root)
    pi0 = {}
    endpoints: dict[tuple[str, str], list[tuple[int, float]]] = defaultdict(list)
    for row in policies:
        if int(row["n"]) != 1000:
            raise ValueError(f"Expected 1000 evaluation prompts, found {row['n']}")
        if row["cell"] == "pi0":
            pi0[row["scale"]] = float(row["pass_at_1"])
            continue
        if int(row["step"]) != 128:
            continue
        endpoints[(row["scale"], row["cell_short"])].append(
            (int(row["seed"]), float(row["pass_at_1"]))
        )
    if set(pi0) != set(SCALES_EVAL):
        raise ValueError(f"Missing warm-start rows: {sorted(pi0)}")
    summary = []
    for scale in SCALES_EVAL:
        for short in ("HH", "HL", "LH", "LL"):
            values = endpoints[(scale, short)]
            if sorted(seed for seed, _ in values) != [9001, 9002]:
                raise ValueError(f"Expected two endpoint seeds for {scale} {short}")
            mean = sum(score for _, score in values) / 2
            summary.append({
                "scale": scale,
                "short": short,
                "mean": mean,
                "delta": mean - pi0[scale],
                "seeds": dict(values),
            })
    deltas = []
    for relative in DELTA_FILES:
        deltas.extend(read_csv(root / relative))
    factors = []
    for relative in FACTOR_FILES:
        for row in read_csv(root / relative):
            if row["step"] == "128" and row["effect"] == "mixed_main":
                factors.append(row)
    if len(factors) != 4:
        raise ValueError("Expected one mixed_main effect at step 128 per scale")
    return {"pi0": pi0, "endpoints": summary, "deltas": deltas, "mixed_main": factors}


def print_prerl(rows: list[dict[str, Any]]) -> None:
    print("Pre-RL probe: 256 groups of eight responses")
    print(f"{'scale':6} {'cell':4} {'accuracy':>10} {'mixed':>10} {'admitted':>10}")
    for row in rows:
        print(f"{row['scale']:6} {row['short']:4} {row['accuracy']:10.2%} "
              f"{row['mixed']:4d}/{row['groups']:<4d} {row['admission']:10.2%}")
    print("High-admission mixed-group gaps")
    by_key = {(row["scale"], row["short"]): row for row in rows}
    for scale in SCALES_PROBE:
        high = by_key[(scale, "HH")]
        low = by_key[(scale, "LH")]
        print(f"{scale}: mixed {high['mixed'] - low['mixed']} groups, "
              f"accuracy gap {100 * (high['accuracy'] - low['accuracy']):.2f} pp")


def print_postrl(result: dict[str, Any]) -> None:
    print("Post-RL held-out pass@1 at step 128 on the shared 1000-prompt panel")
    for row in result["endpoints"]:
        seed_text = ", ".join(f"{seed}:{score:.3f}" for seed, score in sorted(row["seeds"].items()))
        print(f"{row['scale']:4} {row['short']:2} mean {row['mean']:.3f} "
              f"delta {100 * row['delta']:+.2f} pp  ({seed_text})")
    print("Released mixed_main effect at step 128")
    for row in result["mixed_main"]:
        print(f"{row['scale']}: {float(row['estimate']):+.4f} {row['paired_prompt_bootstrap95']}")


def audit(root: Path) -> dict[str, Any]:
    prerl = audit_prerl(root)
    postrl = audit_postrl(root)
    return {"prerl": prerl, "postrl": postrl}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Anarres checkout or environment-utility directory")
    report = audit(study_root(parser.parse_args().root))
    print_prerl(report["prerl"])
    print_postrl(report["postrl"])
