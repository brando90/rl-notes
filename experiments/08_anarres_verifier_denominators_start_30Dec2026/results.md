# Anarres verifier denominators · 12-30-2026

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/08_anarres_verifier_denominators_start_30Dec2026/results.md)**

**Status:** Published companion · open for reader feedback

**Last updated:** 12-30-2026 13:40 CST

As of 12-30-2026, **269/378 = 71.16%** weights each scored proof equally. The same Goedel foundations records yield **70.80%** when each of 48 tasks gets equal weight. Three tasks lost six grades. The published numbers answer different questions.

| Phase | State |
| --- | --- |
| Source inspection | DONE |
| Summary reconciliation | DONE · 6/6 Python pools and 6/6 Lean groups |
| Companion and verification | DONE · 33 tests, 100 links across three PDFs |

[Four-page companion](../../book/verifier-denominators.pdf) · [Readiness](HONEST_MONOGRAPH_READINESS_12-30-2026.md) · [Technical report](../../paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf#page=13)

## Released starting policies

Each row assigns eight attempts per task. “Zero” counts Python execution timeouts that receive zero. “Missing” counts attempts excluded from the average. A dash indicates a different contract. The last column quotes the Lean release's 95% task bootstrap interval (2,000 resamples) for the task mean. The Python summaries provide no such intervals.

| Policy and pool | Tasks | Passes/scored | Zero | Missing | Pooled | Task mean | Source interval |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen A | 243 | 781/1944 | 2 | 0 | 40.17% | 40.17% | — |
| Qwen B | 243 | 768/1944 | 3 | 0 | 39.51% | 39.51% | — |
| Qwen C | 243 | 837/1944 | 7 | 0 | 43.06% | 43.06% | — |
| Smol A | 243 | 628/1944 | 6 | 0 | 32.30% | 32.30% | — |
| Smol B | 243 | 673/1944 | 2 | 0 | 34.62% | 34.62% | — |
| Smol C | 243 | 764/1944 | 8 | 0 | 39.30% | 39.30% | — |
| Goedel Foundations | 48 | 269/378 | — | 6 | 71.16% | 70.80% | 59.30%–81.96% |
| Goedel Olympiad | 48 | 122/375 | — | 9 | 32.53% | 32.37% | 22.43%–42.37% |
| Goedel ProofNet | 48 | 25/384 | — | 0 | 6.51% | 6.51% | 1.82%–12.50% |
| DeepSeek Foundations | 48 | 0/384 | — | 0 | 0.00% | 0.00% | 0.00%–0.00% |
| DeepSeek Olympiad | 48 | 0/384 | — | 0 | 0.00% | 0.00% | 0.00%–0.00% |
| DeepSeek ProofNet | 48 | 0/384 | — | 0 | 0.00% | 0.00% | 0.00%–0.00% |

## What was checked

- **Mostly Basic Python Problems (MBPP).** Qwen2.5-1.5B-Instruct and SmolLM2-1.7B-Instruct each saw three custom candidate pools. The [Python handler](https://github.com/brando90/anarres/blob/4a29e75791f1f9539154442bc9fde1aaebed72c2/experiments/surrogate-models/prospective-pi0-surrogate-validation-v1/run_mbpp_prospective_rl.py#L94-L155) assigns zero on an execution timeout, despite the broader wording of its docstring. A separate infrastructure exception yields an absent score. One assertion is visible and graded. All 11,664 attempts received scores, including 28 execution timeouts. These are candidate pools only. The [Qwen](https://github.com/brando90/anarres/blob/4a29e75791f1f9539154442bc9fde1aaebed72c2/experiments/surrogate-models/prospective-pi0-surrogate-validation-v1/results/probes/probe_qwen25_1p5b_instruct.json) and [Smol](https://github.com/brando90/anarres/blob/4a29e75791f1f9539154442bc9fde1aaebed72c2/experiments/surrogate-models/prospective-pi0-surrogate-validation-v1/results/probes/probe_smollm2_1p7b_instruct.json) summaries allow a totals check, not a replay of per-attempt decisions.
- **Lean 4.22.** The [proof handler](https://github.com/brando90/anarres/blob/4a29e75791f1f9539154442bc9fde1aaebed72c2/experiments/cyber/formal-verification/open-weight-lean-support-probe-v1/run_open_lean_probe.py#L162-L225) marks infrastructure failures missing and compilation or integrity failures zero. The 25-second deadline covers the entire `lake env lean` process. Timeout and other checker exceptions share one missing count. The records cannot separate their contributions. Recomputed both averages from [288 policy-task records](https://github.com/brando90/anarres/blob/4a29e75791f1f9539154442bc9fde1aaebed72c2/experiments/cyber/formal-verification/open-weight-lean-support-probe-v1/results/open_weight_lean_probe_task_records.json) and checked the [published summaries](https://github.com/brando90/anarres/blob/4a29e75791f1f9539154442bc9fde1aaebed72c2/experiments/cyber/formal-verification/open-weight-lean-support-probe-v1/results/open_weight_lean_probe_results.json). Goedel-Prover-V2-8B lost 15/1,152 grades. DeepSeek-Prover-V2-7B lost 0/1,152. Both used the same 144 validation tasks. A zero-width bootstrap interval on all-zero observations cannot exclude success on other tasks.
- **Scope.** These are frozen starting-policy probes with temperature 0.7, top-p 0.95 and generation caps of 256 tokens for [Python](https://github.com/brando90/anarres/blob/4a29e75791f1f9539154442bc9fde1aaebed72c2/experiments/surrogate-models/prospective-pi0-surrogate-validation-v1/run_mbpp_prospective_rl.py) and 1,024 for [Lean](https://github.com/brando90/anarres/blob/4a29e75791f1f9539154442bc9fde1aaebed72c2/experiments/cyber/formal-verification/open-weight-lean-support-probe-v1/run_open_lean_probe.py). No new training, sampling, theorem checking, model evaluation or hypothesis tests. The missing grades' binary values are unknown. On foundations, all possible completions lie between 269/384 and 275/384. Those deterministic bounds address missingness, while the bootstrap addresses task sampling.
- **Teaching example.** In a separate exact two-action model, recording all successes but selectively losing failures makes the conditional pass rate increase as true success decreases. This possibility does not diagnose either release.

## Verification

A clean build of the staged files ran `make check-readers check-author-readers test`, `python3 -m pytest -q`, `make check examples check-author-readers` and the source replay. The 46-page reading edition, 14-page author’s edition and four-page supplement contribute 76, 20 and 4 exercise links respectively. Both editions remain byte-identical to the incoming main revision. The 13-page technical report covers all eight records.

One read-only Light QA pass (1 model, 1 stage) by Claude Opus 5.5 reviewed [a584d94](https://github.com/brando90/rl-notes/commit/a584d94a4a2813f226cba5fd082f034f7d3532d3). The reviewer confirmed the arithmetic and flagged one major clarification and three minor issues, with no critical issues. The revision explains the 25-second deadline and unresolved failure types, disambiguates the nine olympiad failures, links the full averaging function and updates the status. New paid API spend was $0.00.

[Original request](expt_v1/prompts/00_wave3.md) · [Runnable prompt](expt_v1/cc.md) · [Analysis scope](PREREG.md) · [Protocol](PROTOCOL.md) · [Source replay](expt_v1/verify_numbers.py) · [Counts](expt_v1/counts.json)

**TLDR-end:** [rl-notes: Wave 3] All 12 summaries reconcile. Both editions preserved. The release does not distinguish timeouts from other Lean infrastructure exceptions.
