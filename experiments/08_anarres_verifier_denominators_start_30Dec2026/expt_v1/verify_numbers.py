"""Replay the released starting-policy denominators. No model or network calls."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess

PIN = "4a29e75791f1f9539154442bc9fde1aaebed72c2"
MBPP = "experiments/surrogate-models/prospective-pi0-surrogate-validation-v1/results/probes"
LEAN = "experiments/cyber/formal-verification/open-weight-lean-support-probe-v1/results"
PYTHON_MODELS = {"Qwen": "qwen25_1p5b_instruct", "Smol": "smollm2_1p7b_instruct"}
LEAN_MODELS = {"Goedel": "goedel_prover_v2_8b", "DeepSeek": "deepseek_prover_v2_7b"}
ENVS = {"Foundations": "minif2f_val_foundations", "Olympiad": "minif2f_val_olympiad",
        "ProofNet": "proofnet_val_undergrad"}
HERE = Path(__file__).resolve().parent
SNAPSHOT = HERE / "counts.json"


def require(ok, what):
    if not ok:
        raise ValueError(what)


def rates(tasks, group_size=8):
    """(passes, scored) per task. Bounds assume binary completions of missing slots."""
    require(tasks and group_size > 0, "empty panel")
    for k, n in tasks:
        require(type(k) is int and type(n) is int and 0 <= k <= n <= group_size,
                f"bad count {k}/{n}")
    observed = [F(k, n) for k, n in tasks if n]
    wins = sum(k for k, n in tasks)
    scored = sum(n for k, n in tasks)
    total = group_size * len(tasks)
    return (sum(observed) / len(observed) if observed else None,
            F(wins, scored) if scored else None,
            F(wins, total), F(wins + total - scored, total))


def from_git(repo):
    """Extract only sufficient counts and published comparisons, never task text."""
    def read(name):
        return json.loads(subprocess.check_output(["git", "-C", repo, "show", f"{PIN}:{name}"]))

    def summary(row):
        return {k: row[k] for k in ("n_tasks", "n_scored_tasks", "strict_passes",
                                    "scored_attempts", "total_attempts", "pass_at_1")}

    out = {}
    for name, model in PYTHON_MODELS.items():
        doc = read(f"{MBPP}/probe_{model}.json")
        require(doc["policy"]["policy_id"] == model, model)
        for label in "ABC":
            row = doc["cohorts"][f"cohort_{label}"]["candidate_pool_summary"]
            out[f"{name} {label}"] = dict(summary(row), timeouts=row["exec_timeouts"],
                                           missing=row["infra_errors"])
    groups = read(f"{LEAN}/open_weight_lean_probe_results.json")["policies"]
    records = read(f"{LEAN}/open_weight_lean_probe_task_records.json")
    for name, model in LEAN_MODELS.items():
        require(groups[model]["policy"]["policy_id"] == model, model)
        require(len(records[model]) == len({t["task_id"] for t in records[model]}) == 144, model)
        for label, env in ENVS.items():
            row = groups[model]["environments"][env]
            counts = Counter()
            for t in records[model]:
                if t["environment_id"] != env:
                    continue
                k, n = t["k_pass"], t["n_scored"]
                require(n + t["infra_failures"] == 8 and n > 0, t["task_id"])
                require(abs(k / n - t["pass_at_1"]) <= 1e-12, t["task_id"])
                counts[k, n] += 1
            out[f"{name} {label}"] = dict(summary(row), missing=row["infra_failures"],
                pooled=row["strict_pass_rate"], ci=row["pass_at_1_ci95"],
                histogram=[[k, n, count] for (k, n), count in sorted(counts.items())])
    return out


def check(data):
    expected = {f"{m} {s}" for m in PYTHON_MODELS for s in "ABC"}
    expected.update(f"{m} {s}" for m in LEAN_MODELS for s in ENVS)
    require(data.keys() == expected, "expected all 12 named groups")
    for name, d in data.items():
        k, n, total = d["strict_passes"], d["scored_attempts"], d["total_attempts"]
        require(0 <= k <= n <= total and n + d["missing"] == total, name)
        require(d["n_tasks"] == d["n_scored_tasks"] == total / 8, name)
        if name.split()[0] in PYTHON_MODELS:
            # Only pool summaries available. Eight scored attempts per task imply equal weights.
            require(n == total == 1944 and 0 <= d["timeouts"] <= n - k, name)
            macro = pooled = lower = upper = F(k, n)
        else:
            tasks = [(a, b) for a, b, freq in d["histogram"] for _ in range(freq)]
            require(len(tasks) == 48 and all(b > 0 for a, b in tasks), name)
            require((sum(a for a, b in tasks), sum(b for a, b in tasks)) == (k, n), name)
            macro, pooled, lower, upper = rates(tasks)
            require(abs(pooled - d["pooled"]) <= 1e-12, name)
        require(abs(macro - d["pass_at_1"]) <= 1e-12, name)
        print(f"{name:20} {k:4}/{n:<4}  task {macro!s:>10} = {float(macro):.4%}  "
              f"pooled {float(pooled):.4%}  full [{float(lower):.4%}, {float(upper):.4%}]")
    coding = [d for d in data.values() if "timeouts" in d]
    proof = [d for d in data.values() if "histogram" in d]
    require(sum(d["timeouts"] for d in coding) == 28, "MBPP timeouts")
    require(sum(d["missing"] for d in proof) == 15, "Lean missing")
    print("Verified 6 MBPP pools and 6 Lean groups. MBPP timeouts 28/11664, Lean missing 15/2304.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--anarres", type=Path, help="compare with the pinned Git objects")
    args = parser.parse_args()
    saved = json.loads(SNAPSHOT.read_text())
    if args.anarres:
        require(from_git(args.anarres) == saved, f"snapshot differs from Anarres {PIN}")
    check(saved)
