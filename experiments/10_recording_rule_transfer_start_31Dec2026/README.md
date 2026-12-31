# 10 · A new recording rule · 12-31-2026

As of 12-31-2026. This exercise extends Brando Miranda’s
[One reward, two decisions](../../book/one-reward.pdf). The offline packet is
verified. The independent reader walkthrough remains pending.

- [Reader handout](reader.pdf) ([source](reader.tex)). Give readers only the
  standalone PDF after they finish the practice route.
- [Reviewer solution and scoring key](reviewer.pdf) ([source](reviewer.tex)).
  Keep this separate from the handout during the walkthrough.
- [Preregistration and reader protocol](PROTOCOL.md) · [Results](results.md) ·
  [Request excerpt](expt_v1/prompts/00_wave5.md) · [Reproduction prompt](expt_v1/cc.md)

## Verify offline

From the repository root, use Python 3.10 or later, the repository’s existing
`pypdf` dependency, and pdfLaTeX with Latin Modern. The check rebuilds in a
temporary directory and compares the committed pages with the rebuild.

```sh
d=experiments/10_recording_rule_transfer_start_31Dec2026
python3 "$d/expt_v1/verify_numbers.py" &&
python3 "$d/expt_v1/verify_packet.py"
```

To regenerate the two PDFs, run `python3 "$d/expt_v1/verify_packet.py --build"`.
The coordinator can open the [reader protocol](PROTOCOL.md#reader-criterion-and-future-procedure)
for the eligibility screen and the four-of-five rule.
