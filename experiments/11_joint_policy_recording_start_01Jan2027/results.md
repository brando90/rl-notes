# Joint policy change under partial recording · results · 01-01-2027

As of 01-01-2027. The [worked teaching note](worked-note.pdf) derives a strict
reversal region when both policy decisions change. The [preregistration](PROTOCOL.md)
was committed as `a024d98fe505e504510e0e635386b69d371b1a5b` before executing
the new checks. The rule is an extension of the published
[12-31-2026 result](../10_recording_rule_transfer_start_31Dec2026/results.md)
at source revision `9fb716050399c6e12f8047b4c21e704f54745417`.

## Exact result in the synthetic model

Under the joint trajectory law $P_{E,\theta}(\tau)$ let $p$ be useful-lemma
selection probability and $u$ be correct application probability given the
second decision is reached. Fix the failed-application recording probability
$q$, and write $\ell=1-q$. Every pass and early failure is recorded.
Let $Y$ indicate a pass and $M$ indicate that a grade is recorded.
Then $J=\Pr_{E,\theta}(Y=1)=pu$ counts passes per start, and
$C=\Pr_{E,\theta}(Y=1\mid M=1)=J/D$ counts passes per recorded grade
when $D=\Pr_{E,\theta}(M=1)=1-\ell p(1-u)>0$.

For any pair of policies with $D_0,D_1>0$, strict reversal holds exactly when

$$
\Delta J\big[(1-\ell p_0)\Delta J+\ell J_0\Delta p\big]<0.
$$

For $p_1>p_0$, put $H=p_0u_0/p_1$ and $L=H(1-\ell p_1)/(1-\ell p_0)$.
The reversal region is $L<u_1<H$. There, $J$ decreases and $C$ increases.
If $u_1<L$, both decrease. An increase in $J$ forces an increase in $C$
when selection rises. On a differentiable path, the corresponding local
criterion is $J'[(1-\ell p)J'+\ell Jp']<0$ at $D>0$. At fixed $u$,
the finite change in $C$ is $u\Delta p/(D_0D_1)$, so the rates cannot
strictly reverse. Only $q=0,p=1,u=0$ gives $D=0$, and $C$ has
path-dependent limits at that corner.

With $q=1/2$ and the initial policy $(1/2,1/2)$, increasing selection to
$3/4$ gives the thresholds $L=5/18$ and $H=1/3$.

| Policy $(p,u)$ | Passes per start $J$ | Recording probability $D$ | Passes per recorded grade $C$ |
| --- | ---: | ---: | ---: |
| $(1/2,1/2)$ | $1/4$ | $7/8$ | $2/7$ |
| $(3/4,3/10)$ | $9/40$ | $59/80$ | $18/59$ |
| $(3/4,1/4)$ | $3/16$ | $23/32$ | $6/23$ |

The middle row gives a strict reversal. The last row answers the original
question affirmatively with both rates falling. The note gives continuous
paths with those signs throughout. These are exact probabilities of a
constructed system. Sampling uncertainty, confidence intervals and p-values
are inapplicable. Changes to which outcomes are retained or to the start
law require a new derivation. Actual policy changes, missing grades and
reader learning were unmeasured.

## Deterministic implementation checks

| Check | Matched | Coverage |
| --- | ---: | --- |
| Joint laws and rates | 125/125 | 750 terminal rows including zero-mass rows |
| Finite endpoint comparisons | 3,125/3,125 | 49 undefined recorded comparisons. In the defined cases, 20 strict reversals with selection increasing and 20 with selection decreasing |
| Affine-path tangents | 3,125/3,125 | 25 undefined recorded slopes. Exact quadratic interpolation of the enumerated masses at times $0,1/2,1$ |
| Fixed application | 625/625 | Subset of the finite comparisons, including complete recording and singular cases |
| Worked paths and singular approaches | 2/2 and 12/12 | Both rational paths and four approaches to the singularity at three offsets each |
| Standalone PDF | 4/4 pages, 2/2 links | Visual inspection of each page, exercise links in both directions, and byte-identical clean rebuilds |
| Local Markdown links | 19/19 | Resolved to tracked files |

The reversal counts describe the prespecified grid, without a population
frequency interpretation. [Verifier source](expt_v1/verify.py) ·
[Typesetting source](worked-note.tex) · [Scientific request](expt_v1/prompts/00_wave6.md)

## Reproduce offline

From the repository root, with Python 3.10 or later and its standard library:

```sh
python3 -B experiments/11_joint_policy_recording_start_01Jan2027/expt_v1/verify.py
```

Rebuild the note with pdfLaTeX and its standard LaTeX packages. The published
build used TeX Live 2024. The two passes resolve both exercise destinations.

```sh
wave6_dir=experiments/11_joint_policy_recording_start_01Jan2027
wave6_out=$(mktemp -d)
for wave6_pass in 1 2; do
    SOURCE_DATE_EPOCH=1798804800 FORCE_SOURCE_DATE=1 pdflatex \
        -no-shell-escape -halt-on-error -interaction=nonstopmode \
        -output-directory="$wave6_out" "$wave6_dir/worked-note.tex" || exit 1
done
cmp "$wave6_out/worked-note.pdf" "$wave6_dir/worked-note.pdf"
```

## Remaining gate

Four independent Codex reviews of `352044d` on 01-01-2027 identified a
missing [experiment guide](README.md). Adding it fixed the publication
check without changing the mathematics or the PDF.

The separate transfer
walkthrough remains unmeasured. Its existing editorial criterion is at least
four of five eligible first-time readers deriving the denominator and
justifying the selection-only effect without hints. Its eligibility and
scoring procedure is in the [transfer preregistration](../10_recording_rule_transfer_start_31Dec2026/PROTOCOL.md).
