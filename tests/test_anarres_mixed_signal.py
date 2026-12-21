"""Offline checks for the Experiment 03 auditor. No network and no checkout."""
import csv
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "experiments/03_anarres_mixed_signal_start_20Dec2026/expt_v1/audit.py"
SPEC = importlib.util.spec_from_file_location("anarres_mixed_audit", AUDIT)
audit = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(audit)

SCALES_PROBE = ("1p7b", "4b", "8b", "14b")
SCALES_EVAL = ("1p7", "4b", "8b", "14b")
CELLS = audit.CELLS
SHORT = audit.CELL_SHORT


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_fixture(root: Path, broken_mixed: bool = False) -> None:
    probe = []
    for scale in SCALES_PROBE:
        for index, cell in enumerate(CELLS):
            mixed = 200 - 40 * index
            if broken_mixed and scale == "4b" and cell == CELLS[0]:
                rate = 0.333
            else:
                rate = mixed / 256
            probe.append({
                "scale": scale,
                "cell": cell,
                "groups": 256,
                "responses": 2048,
                "success_rate": 0.30 + 0.01 * index,
                "mixed_group_rate": rate,
                "admission_rate": 0.60 if "high_adm" in cell else 0.35,
            })
    write_csv(root / "results/mechanism/prerl_rho_h.csv",
              list(probe[0]), probe)

    policy_fields = ["scale", "cell", "cell_short", "seed", "step", "n", "pass_at_1"]
    bundles = {
        "results/g1/1p7b_4b_policy_summary.csv": ("1p7", "4b"),
        "results/g1/8b_policy_summary.csv": ("8b",),
        "results/g1/14b_policy_summary.csv": ("14b",),
    }
    for relative, scales in bundles.items():
        rows = []
        for scale in scales:
            rows.append({"scale": scale, "cell": "pi0", "cell_short": "pi0",
                         "seed": "", "step": 0, "n": 1000, "pass_at_1": 0.40})
            for cell in CELLS:
                for seed, score in ((9001, 0.42), (9002, 0.38)):
                    rows.append({"scale": scale, "cell": cell, "cell_short": SHORT[cell],
                                 "seed": seed, "step": 128, "n": 1000, "pass_at_1": score})
                    rows.append({"scale": scale, "cell": cell, "cell_short": SHORT[cell],
                                 "seed": seed, "step": 16, "n": 1000, "pass_at_1": 0.41})
        write_csv(root / relative, policy_fields, rows)

    delta_fields = ["scale", "cell", "cell_short", "seed", "pass_at_1", "delta_from_pi0"]
    factor_fields = ["scale", "step", "effect", "estimate", "paired_prompt_bootstrap95"]
    delta_bundles = {
        "results/g1/1p7b_4b_endpoint_deltas.csv": ("1p7", "4b"),
        "results/g1/8b_endpoint_deltas.csv": ("8b",),
        "results/g1/14b_endpoint_deltas.csv": ("14b",),
    }
    factor_bundles = {
        "results/g1/1p7b_4b_factorial_effects.csv": ("1p7", "4b"),
        "results/g1/8b_factorial_effects.csv": ("8b",),
        "results/g1/14b_factorial_effects.csv": ("14b",),
    }
    for relative, scales in delta_bundles.items():
        rows = [{"scale": scale, "cell": cell, "cell_short": SHORT[cell], "seed": seed,
                 "pass_at_1": 0.4, "delta_from_pi0": 0.0}
                for scale in scales for cell in CELLS for seed in (9001, 9002)]
        write_csv(root / relative, delta_fields, rows)
    for relative, scales in factor_bundles.items():
        rows = [{"scale": scale, "step": 128, "effect": "mixed_main",
                 "estimate": 0.02, "paired_prompt_bootstrap95": "[0.00, 0.04]"}
                for scale in scales]
        write_csv(root / relative, factor_fields, rows)


class TestAnarresMixedSignal(unittest.TestCase):
    def test_fixture_audit_counts_and_endpoints(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_fixture(root)
            report = audit.audit(root)
            self.assertEqual(len(report["prerl"]), 16)
            self.assertEqual(report["prerl"][0]["mixed"], 200)
            self.assertEqual(len(report["postrl"]["endpoints"]), 16)
            self.assertEqual(report["postrl"]["pi0"]["4b"], 0.40)
            self.assertAlmostEqual(report["postrl"]["endpoints"][0]["mean"], 0.40)
            self.assertEqual(len(report["postrl"]["mixed_main"]), 4)

    def test_noninteger_mixed_rate_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_fixture(root, broken_mixed=True)
            with self.assertRaises(ValueError):
                audit.audit_prerl(root)

    def test_study_root_accepts_checkout_or_study_directory(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            checkout = Path(tmp)
            study = checkout / audit.STUDY
            write_fixture(study)
            self.assertEqual(audit.study_root(checkout), study)
            self.assertEqual(audit.study_root(study), study)
            self.assertEqual(len(audit.audit_prerl(audit.study_root(checkout))), 16)
