# Anarres mixed-group signal

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/03_anarres_mixed_signal_start_20Dec2026/README.md)**

**TLDR** At every released scale, high-mixed and low-mixed Anarres quadrants keep similar probe accuracy and very different mixed-group counts. Two reset laws can share $J_{E,\theta}$ and the same grader while inducing different group-centered REINFORCE signal.

[Read the worked example and exercise](../../book/anarres.pdf) · [Original question and prompt](expt_v1/cc.md) · [Protocol](PROTOCOL.md) · [Evidence and interpretation](results.md)

**Status** · Open for review · Started 20 December 2026
**Scope** · Audit of published probe and post-RL tables, plus a finite numerical identity. No training runs or new model measurements.

## Reproduce the comparison

Use the [pinned Anarres study](https://github.com/brando90/anarres/tree/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility) at commit `0cbb3fd405e26478855eacad821caebd05780381`. Keep that checkout outside this Git tree. Run these commands from the repository root.

```bash
python3 experiments/03_anarres_mixed_signal_start_20Dec2026/expt_v1/audit.py /path/to/anarres
python3 src/examples/mixed_signal.py
```

The [checker](expt_v1/audit.py) reads local CSV files only. Unit tests in `tests/` use synthetic tables and do not need the network. Check the revision before running the checker on another checkout.
