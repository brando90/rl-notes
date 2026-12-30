# 08 · What does a verifier timeout count as? · 12-30-2026

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/08_anarres_verifier_denominators_start_30Dec2026/README.md)**

**[Read the four-page PDF](../../book/verifier-denominators.pdf)** · [Source](../../paper_latex_and_notes/notes/verifier-denominators.tex) · [Readiness](HONEST_MONOGRAPH_READINESS_12-30-2026.md)

**TLDR** Trace a missing grade from a single response to the pass rate reported for a set of problems.

[Protocol](PROTOCOL.md) · [Analysis scope](PREREG.md) · [Results](results.md) · [Prompt](expt_v1/cc.md) · [Checkpoint](CKPT_verifiers.md)

As of 12-30-2026 this is a standalone Chapter 8 companion. The two editions stay intact while the original export for [note 06](../06_author_note_start_29Dec2026/results.md) is pending.

## Reproduce from the repository root

```sh
python3 experiments/08_anarres_verifier_denominators_start_30Dec2026/expt_v1/verify_numbers.py
python3 experiments/08_anarres_verifier_denominators_start_30Dec2026/expt_v1/verify_numbers.py --anarres /path/to/anarres
```

The first command uses [counts.json](expt_v1/counts.json). Lean histograms store triples of passes, scored attempts and task frequency. The second command also verifies the snapshot against [Anarres 4a29e757](https://github.com/brando90/anarres/tree/4a29e75791f1f9539154442bc9fde1aaebed72c2) by reading Git objects without changing the working tree. Use a clone containing that commit. No prompt text, answers or model executions are required.
