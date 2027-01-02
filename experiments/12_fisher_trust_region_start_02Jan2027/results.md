# Inverse Fisher and finite policy steps · 01-02-2027

As of 01-02-2027, the [worked note](fisher-step_01-02-2027.pdf) shows why the inverse Fisher appears in a constrained local model and where that model can fail. The [question record](expt_v1/prompts/00_request.md), [source manifest](source_manifest.json), [protocol](PROTOCOL.md) and [reproduction prompt](expt_v1/cc.md) describe the inputs and scope.

## Worked check

Under $P_{E,\theta}$ a common logit sets the action-one probability at two states. Start in $x$, discount by $1/2$, and take action one with old probability $1/4$. The [transition diagram](fisher-step_01-02-2027.pdf#page=5) defines the payments. The start return is $1/4$, the gradient is $3/80$ and the Fisher is $3/16$. The natural direction is $1/5$. At budget $3(\log 3)^2/32\approx0.113151$, the local model takes a logit step of $\log 3$.

| Logit step | New probability | Exact old-to-new KL (nats) | Gain using old visits | True change |
| --- | ---: | ---: | ---: | ---: |
| Zero | 0.25 | 0 | 0 | 0 |
| Half | 0.366025 | 0.030738 | +0.023205 | −0.008330 |
| Full | 0.5 | 0.130812 | $+1/20$ | $-1/12$ |

The full step also exceeds budget in the opposite direction (0.143841 nats). The half step passes the exact divergence check but loses return because the new policy spends more time in the costly state. The [solution](fisher-step_01-02-2027.pdf#page=7) gives the strict improvement interval $0<\Delta<\log(3/2)$ for this starting point. This constructed example tests a surrogate and a KL threshold. It makes no empirical claim about any training algorithm.

## Verification

- The [six tests](expt_v1/verify.py) passed. They include 121/121 rational old/new policy pairs for the exact identity, both occupancy conventions and the worst-state error bound. Central differences for both KL orientations at nine initial probabilities agreed with the score variance to absolute error below $10^{-7}$. The verifier also checks the units, null space, zero first derivative, finite steps and PDF.
- Seven pages rendered and inspected. All four statement-to-answer links and all four return links resolve to their expected pages. Two clean two-pass builds produced the same PDF bytes. SHA-256 is `0a37689c73f614ae9db80483bc57d66c8a950665d3ccbff4bb3dee3325d9a220`.
- The original [reading](../../book/rl-notes.pdf) and [author](../../book/rl-notes-author-edition.pdf) copies passed their manifest checks. The existing 37 tests passed. A separate working copy passed `make examples` and `GITHUB_ACTIONS=true make check`, including the 46-page reader, 14-page author edition and 68-page tutorial. No rebuilt textbook files were carried into this change.
- The private image was compared byte for byte with the original after archiving. See the [source notes](assets/2027-01-02_hamid_p24_fisher.md) for uncertain readings. The intake date is known, the photo date is unknown, and no public reuse permission for the complete printed page was established.

## Reproduce

From the repository root with Python 3.10 or later, the project’s PDF dependency and a working TeX Live installation, run the following. The byte comparison is specific to the same TeX toolchain (here pdfTeX 1.40.26, LaTeX 2024-11-01). Different installations can produce visually equivalent PDFs with different hashes.

```sh
topic=experiments/12_fisher_trust_region_start_02Jan2027
out=$(mktemp -d)
for pass in 1 2; do
  SOURCE_DATE_EPOCH=1798909991 FORCE_SOURCE_DATE=1 pdflatex \
    -no-shell-escape -halt-on-error -interaction=nonstopmode \
    -output-directory="$out" "$topic/fisher-step_01-02-2027.tex" || exit 1
done
cmp "$out/fisher-step_01-02-2027.pdf" "$topic/fisher-step_01-02-2027.pdf"
python3 -B "$topic/expt_v1/verify.py"
make check-readers check-author-readers
```

**TLDR** The inverse Fisher assigns the steepest local direction under the stated KL model. The old-visit approximation can have the wrong sign even for a step that passes the exact KL test.
