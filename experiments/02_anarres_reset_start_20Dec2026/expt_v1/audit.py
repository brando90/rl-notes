"""Audit the published YAML overrides and summarize the 4B probe. No training."""

import argparse
import csv
from itertools import product
from pathlib import Path
from typing import Any

import yaml

STUDY = Path("experiments/mathematics/environment-utility")
SCALES = ("1p7", "4b", "8b", "14b")
SEEDS = (9001, 9002)
LEVELS = ("high", "low")
CELLS = [f"{x}_mixed_{y}_adm" for x, y in product(LEVELS, repeat=2)]
VARIED = {"data.train.data_path", "checkpointing.checkpoint_dir",
          "logger.log_dir", "logger.wandb.name"}


def flatten(obj: dict[str, Any], prefix: str = "") -> dict[str, Any]:
    """Keep lists and empty maps as leaves, so changes to either stay visible."""
    fields: dict[str, Any] = {}
    for key, value in obj.items():
        path = prefix + key
        if isinstance(value, dict) and value:
            fields.update(flatten(value, path + "."))
        else:
            fields[path] = value
    return fields


def audit_configs(root: Path) -> None:
    files = list((root / "configs").rglob("*.yaml"))
    by_name = {p.name: p for p in files}
    if len(files) != 32 or len(by_name) != 32:
        raise ValueError("Expected 32 distinct YAML filenames")
    for scale, seed in product(SCALES, SEEDS):
        configs = []
        for cell in CELLS:
            path = by_name[f"{scale}_{cell}_seed{seed}_v4_256x2pass.yaml"]
            fields = flatten(yaml.safe_load(path.read_text(encoding="utf-8")))
            expected = {
                "grpo.seed": seed, "data.train.seed": seed,
                "grpo.num_generations_per_prompt": 8, "data.shuffle": True,
                "data.train.input_key": "prompt", "data.train.output_key": "answer",
                "data.default.processor": "math_hf_data_processor",
                "data.default.env_name": "math", "env.math.math_verify_impl": "hf_math_verify",
            }
            for key, value in expected.items():
                if fields[key] != value:
                    raise ValueError(f"{path.name}: unexpected {key} = {fields[key]!r}")
            if Path(fields["data.train.data_path"]).name != f"{scale}_{cell}_v4_256.jsonl":
                raise ValueError(f"{path.name}: training file does not match cell")
            configs.append(fields)

        keys = set().union(*configs)
        missing = object()
        changed = {k for k in keys if any(c.get(k, missing) != configs[0].get(k, missing)
                                           for c in configs[1:])}
        if changed != VARIED or any(not VARIED <= c.keys() for c in configs):
            raise ValueError(f"{scale} seed {seed}: review varying fields {sorted(changed)}")
        print(f"{scale} seed {seed}: four cells checked")
    print("Varying fields:", ", ".join(sorted(VARIED)))


def report_probe(root: Path) -> None:
    path = root / "results/mechanism/prerl_rho_h.csv"
    with path.open(encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["scale"] == "4b"]
    if sorted(r["cell"] for r in rows) != sorted(CELLS):
        raise ValueError("Expected one 4B row per cell")
    for row in sorted(rows, key=lambda r: r["cell"]):
        n = int(row["groups"])
        mixed = n * float(row["mixed_group_rate"])
        if n != 256 or int(row["responses"]) != n * 8 or not mixed.is_integer():
            raise ValueError(f"Review group counts for {row['cell']}")
        print(f"4b {row['cell']}: accuracy {float(row['success_rate']):.2%}, "
              f"mixed {int(mixed)}/{n}, admitted {float(row['admission_rate']):.2%}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Anarres checkout or environment-utility directory")
    base = parser.parse_args().root
    study = base / STUDY if (base / STUDY).is_dir() else base
    audit_configs(study)
    report_probe(study)
