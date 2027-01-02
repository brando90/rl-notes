# Reproduce the natural gradient worked note · 01-02-2027

Use the [page 24 question map](../assets/2027-01-02_hamid_p24_fisher.md) and the [project notation](../../../paper_latex_and_notes/rl_notes/notation.tex). Derive the local step and its limits, the two KL expansions and the exact return identity. Test whether a policy with positive surrogate gain can lose return inside the exact average KL budget. Solve the two-state model, including the half step. Preserve both book editions and keep the comparison to language-model methods within the margin question.

Read the [protocol](../PROTOCOL.md). Use Python 3.10 or later with the repository’s `requirements-check.txt` installed. From the repository root run

```sh
python3 -B experiments/12_fisher_trust_region_start_02Jan2027/expt_v1/verify.py
```

[Build and results](../results.md) · [Original request record](prompts/00_request.md)
