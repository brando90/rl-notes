# Results · 01-02-2027

**[Worked answer](advantage_01-02-2027.pdf)** · [Checks](expt_v1/verify.py) · [Protocol](PROTOCOL.md) · [Revision status](../06_author_note_start_29Dec2026/expt_v3/diff.md)

All nine mathematical tests passed. The 55 binary settings cover 1,364 ordered groups. Exact arithmetic verifies the raw, centered and leave-one-out mean updates and the scaling identity on every group. The standardized binary check uses a numerical square root for larger groups. Chapter 8’s centered updates of $1/8$ and $9/200$ agree with direct enumeration.

| Case | Raw | Centered | Leave one out | Standardized |
| --- | --- | --- | --- | --- |
| Unit binary pair, $p=1/4$ | $3/16$ | $3/32$ | $3/16$ | $3/16$ |
| Sure reward versus gamble, $p=1/2$ | $1/4$ | $1/8$ | $1/4$ | $-1/8$ |

These expectations use the full-sequence score, group population SD and zero standardized weight on ties. The variance example gives 0.0009, 0.0576 and zero for no baseline, value and optimal scalar baseline. Central differences with step $10^{-5}$ check the logit, discount timing, clipping, KL and length reductions to nine decimal places. The unequal-length example gives $1/2$, $3/8$ and $1/3$. No training benchmark or general convergence claim follows.

## Reproduce from the repository root

```sh
d=experiments/13_grpo_reinforce_start_02Jan2027
python3 -B "$d/expt_v1/verify.py"
python3 -B "$d/expt_v1/check_publication.py"
mkdir -p build/reps13
for pass in 1 2
do
  pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build/reps13 "$d/advantage_01-02-2027.tex"
done
python3 -B "$d/expt_v1/check_publication.py" build/reps13/advantage_01-02-2027.pdf
```

Use the project’s TeX packages, Python 3.10+ and [pypdf](../../requirements-check.txt). The companion is separately compiled. The repository-wide build runs in an isolated checkout to keep both reading copies and the previous tutorial byte-identical.

## Review status

Verified input for [independent review](expt_v1/prompts/01_review.md). The four-provider gate is pending. The handwritten revision is a separate open item in Experiment 06.
