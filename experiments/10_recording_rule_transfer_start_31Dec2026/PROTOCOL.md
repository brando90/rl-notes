# One reward, two decisions · transfer preregistration · 12-31-2026

As of 12-31-2026. Can a reader derive the denominator under a new recording
rule and explain what happens to the recorded pass rate when selection improves
and application is held fixed?

## Frozen inputs and offline checks

- Use source revision `9e2b51c5b0a493762d1fb9f9d38c03dd62fc81ad`. The
  [12-30-2026 readiness assessment](../09_one_reward_tutorial_start_30Dec2026/HONEST_MONOGRAPH_READINESS_12-30-2026.md#1-blocker-experiment-for-the-next-wave)
  gives the new rule and the four-of-five criterion. The [12-30-2026 tutorial
  receipt](../09_one_reward_tutorial_start_30Dec2026/results.md) describes the
  earlier exercise and its exact checks. Neither source contains reader outcomes.
- Preserve the two-decision policy, fixed start and unit discount. Record every
  early failure and successful application. Record a failed application with
  probability one half via an environment coin flip. Use the original exercise
  as practice and deliver the transfer on a separate page.
- Compare a closed form against exact enumeration of six terminal paths,
  including zero-mass paths, for each of nine pairs of selection and application
  probabilities in `{1/4, 1/2, 3/4}`. Require mass one, exact agreement on the
  denominator, joint pass-and-record probability and both pass rates, and on
  both policy partials of the full and recorded rates. Require a positive
  selection effect for the new rule. Display the case with selection probability
  one half and application probability one quarter.
- Repeat the comparisons for 45 controls using the same nine pairs and five
  alternate recording triples in (early failure, failed application,
  success) order. With `(1,1,1)` or `(1/2,1/2,1/2)` the recorded and true
  rates and gradients must agree. With `(0,1/2,1)` the selection partial of the
  recorded rate must vanish. With `(1,1/2,0)` the recorded rate and both of its
  partials must vanish. With `(0,0,0)` the recorded rate and its partials must
  be undefined. Retain every case. Use zero tolerance.
- Verify that the one-page reader PDF is self-contained with no answer text,
  links, outline entries, named destinations, attachments or actions.
  Keep the worked solution and scoring key in a separate reviewer document.
  Demonstrate that the artifact checks reject deliberate navigation and
  answer-content leaks. Record the checks and inspect both rendered pages.

These are exact calculations on a constructed example and local implementation
checks. There is no sampling or statistical inference. Confidence intervals
and p-values do not apply.

## Reader criterion and future procedure

This assignment builds the prerequisite only. Any walkthrough is a separate
coordinator-led activity under the project's existing approvals.

1. Before assigning the transfer page, confirm that each reader is new to the
   tutorial, knows basic calculus and conditional probability, and has never
   seen this transfer exercise or its solution. Use the first five eligible
   enrolled readers in enrollment order. Keep that denominator fixed.
2. Give each reader the pinned tutorial guide (PDF page 2) and the same practice
   route, Exercise 7.1 (page 33) and Exercise T1 (page 48), with ordinary practice
   feedback before the transfer. Close the tutorial before presenting the
   standalone reader PDF. Collect the first independent written response,
   without hints, lookup, collaboration or access to the reviewer materials.
3. Score each reader on both parts using the separate key. Require a correct
   recording probability and a justified direction of change in the recorded
   pass rate when selection alone improves. Both must be correct for the
   same reader. Count a missing or procedurally invalid response as a
   non-pass among the five. Keep per-part counts and the joint count.
4. At least **four of five** must pass. Below that threshold, revise the bridge
   between Exercise 7.1 and T1 before treating the tutorial as ready for unaided
   use. This is an editorial usability criterion. Even five passes would
   leave the causal effect of the tutorial unmeasured.

Reader enrollment, responses and scores are unmeasured as of 12-31-2026.
