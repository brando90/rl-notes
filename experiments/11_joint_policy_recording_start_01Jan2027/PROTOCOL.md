# Joint policy change under partial recording · preregistration · 01-01-2027

As of 01-01-2027. Can a policy select a useful lemma more often while
its pass rate per recorded grade falls? Which joint policy changes move
passes per start and passes per recorded grade in strictly opposite directions?

## Scope and estimands

Use source revision `9fb716050399c6e12f8047b4c21e704f54745417` and the
published [12-31-2026 recording-rule receipt](../10_recording_rule_transfer_start_31Dec2026/results.md).
Keep the fixed start state and two decisions. Keep every early failure
and success in the grade log. For a failed application, hold its recording
probability fixed across the two policies and along the policy path.

The estimands are finite changes and local directional changes in
the pass probability per start and the conditional pass probability per
recorded grade. An undefined conditional rate stays undefined. All checks
use exact rational arithmetic on synthetic fixtures. Sampling uncertainty,
confidence intervals and hypothesis tests are inapplicable.

## Checks and acceptance

1. Derive necessary and sufficient conditions for strict opposite signs
   for finite endpoint changes and derivatives along a differentiable path.
   Give a rational policy pair and a path with fixed failed-application
   recording probability one half. Check both the reversal that is possible
   and the direction that is impossible under increasing selection. Give a
   second rational example in which selection increases and the observed
   rate falls.
2. Enumerate six terminal paths, including zero-mass rows, by branching
   on policy choices and on the environment's recording coin. Compare
   normalization, pass mass, recording mass and both rates with the
   closed forms for all 125 triples on the grid
   $\{0,1/4,1/2,3/4,1\}^3$.
3. For each fixed recording probability on that grid, check all 3,125
   ordered endpoint comparisons in total, including identical endpoints
   and undefined recorded rates. Compare strict sign classifications
   to the enumerated rates. For the same comparisons, use quadratic
   interpolation of summed path masses at the start, midpoint and end
   of the affine policy segment to check the local derivative at the start.
   Require exact agreement on both slopes wherever defined.
4. Exercise all 625 fixed-application comparisons from the same grid.
   Check the equality cases, complete recording, the singular corner and
   approach to that corner from distinct feasible paths. Require zero
   discrepancies. Report counts and keep the book and transfer packet
   separate from the new worked note.

The identities require fixed recording behavior, complete recording of
passes and early failures, and a common start state. A log that drops
other outcomes or changes its recording probabilities across policies
falls outside this derivation. Real policy and logging behavior, sampling
effects and reader learning are unmeasured.

## Deliverables

Publish a standalone worked teaching note with typesetting source,
an offline Python verifier and a dated result receipt. The
[scientific request](expt_v1/prompts/00_wave6.md) and
[runnable brief](expt_v1/cc.md) document the work. The prior
reader eligibility and scoring procedure remains with the coordinator.
