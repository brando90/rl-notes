# Anarres and the initial state

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/02_anarres_reset_start_20Dec2026/README.md)**

**TLDR** Changing the OpenR1-Math quadrant at fixed model size and seed changes which problem and answer key the environment draws. The same grading function receives the completed answer and the key.

[Read the worked example and exercise](../../book/anarres.pdf) · [Original question and prompt](expt_v1/cc.md) · [Protocol](PROTOCOL.md) · [Evidence and interpretation](results.md)

**Status** · Open for review · Started 20 December 2026
**Scope** · Audit of published configurations and probe summaries. No training runs or new model measurements.

## Reproduce the comparison

Use the [pinned Anarres study](https://github.com/brando90/anarres/tree/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility) at commit `0cbb3fd405e26478855eacad821caebd05780381`. Run these commands from this experiment folder with Python 3.10+ and the path to that checkout.

```bash
python3 -m pip install 'PyYAML>=6,<7'
python3 expt_v1/audit.py /path/to/anarres
```

The [checker](expt_v1/audit.py) also accepts the study directory directly. It needs only the 32 files under `configs/` and `results/mechanism/prerl_rho_h.csv`. It reads local files and prints the eight comparisons, the varying fields and the four 4B rows. Check the revision before running it on another checkout.
