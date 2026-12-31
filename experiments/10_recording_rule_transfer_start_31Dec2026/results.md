# One reward, two decisions · transfer results · 12-31-2026

As of 12-31-2026. The offline exercise and solution are verified. **WIP: the
independent reader walkthrough is pending.** The [preregistration](PROTOCOL.md)
was committed as `be0a3728fee9c993361b03cc58c5b83a9bbaef05` before the new
checks. The [12-30-2026 readiness assessment](../09_one_reward_tutorial_start_30Dec2026/HONEST_MONOGRAPH_READINESS_12-30-2026.md#1-blocker-experiment-for-the-next-wave)
is the source for the recording rule and the proposed reader criterion.

## Exact result for the constructed example

Let $p$ be the selection probability, $u$ the conditional application success
probability, and $M$ the indicator of a recorded grade. Under the fixed
recording rule, the probability of a record is
$D=\Pr_{E,\theta}(M=1)=1-p(1-u)/2$. The only omitted path is a failed
application whose grade is dropped. Every pass is recorded. The true and
recorded pass rates are $J=pu$ and $C=pu/D$.

Increasing $p$ at fixed $u$ and fixed environment $E$ increases both rates.
The selection partial of $C$ is $u/D^2>u$, the selection partial of $J$,
for $0<p,u<1$. At the worked point $p=1/2$, $u=1/4$:

| Quantity | Exact value |
| --- | ---: |
| Recording probability | $13/16$ |
| Pass rate per start | $1/8$ |
| Pass rate per recorded grade | $2/13$ |
| Selection partial of the pass rate per start | $1/4$ |
| Selection partial of the pass rate per recorded grade | $64/169$ |

The [enumerator](expt_v1/verify_numbers.py) compared six terminal paths per
case with the closed form. All **9/9** new-rule cases and **45/45** controls
passed, for 324 path rows including zero-mass rows. Each of the five control
rules passed all nine policy pairs. The comparison checks recording and
pass-and-record probabilities, both pass rates and both policy partials of
each rate where defined. There were no observations or sampling. Confidence
intervals and p-values do not apply.

## Implementation checks

- **2/2** committed one-page PDFs match their local rebuilds in extracted
  text and page content. Both pages were rendered and visually inspected.
- The reader page contains only the exercise. Its PDF has zero links,
  bookmarks, named destinations, attachments or actions. The checker
  rejected **9/9** deliberate leaks: a local link, an external link, a
  bookmark, a named destination, an attachment, an open action, metadata,
  reviewer text on the reader page, and an appended answer page.
- The pinned tutorial has the practice pages named by the protocol. Its
  published original exercise replay passed **27/27** exact synthetic cases.
  The standalone PDFs total 244,154 bytes. Checks used Python 3.11.6,
  pypdf 6.4.1 and TeX Live 2024.

## Reader outcome

No reader responses or learning outcomes were collected. The remaining
criterion is at least **four of five** eligible first-time readers deriving
the denominator and justifying the direction of the selection effect without
hints. The coordinator owns the walkthrough and independent review.
