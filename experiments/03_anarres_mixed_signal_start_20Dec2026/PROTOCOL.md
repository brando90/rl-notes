## Scientific question (locked)

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/03_anarres_mixed_signal_start_20Dec2026/PROTOCOL.md)**

**TLDR** After [Experiment 02](../02_anarres_reset_start_20Dec2026/README.md) located the Anarres intervention at the reset law $d_c(z)$, do mixed-group frequency, admission and accuracy separate at every released scale, and can two reset laws share $J_{E,\theta}$ while inducing different group-centered REINFORCE signal?

This is a retrospective audit of released tables plus a finite numerical identity. The question stays fixed across revisions. No new training run is launched.

## Unit of comparison

Use the [pinned Anarres study](https://github.com/brando90/anarres/tree/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility) at commit `0cbb3fd405e26478855eacad821caebd05780381`. Read every row of `results/mechanism/prerl_rho_h.csv` for scales 1.7B, 4B, 8B and 14B. Then read the released post-RL tables under `results/g1/`: warm-start and step-128 pass@1 on the shared 1,000-prompt panel, the endpoint deltas, and the step-128 `mixed_main` factorial effects. Keep the checkout outside this Git tree.

## Procedure

1. Convert each mixed-group rate to an integer count of 256 groups. Report accuracy, mixed-group count and admission for all 16 probe cells. Compare high-mixed and low-mixed counts at high admission.
2. Average the two released seeds at step 128. Compare each quadrant with the warm-start policy on the same held-out panel. Record the published `mixed_main` estimate and its paired-prompt bootstrap interval. Do not treat a training-batch reward as held-out learning.
3. Prove the finite identity: after group-mean centering, a homogeneous group has $\widehat A_i=0$ and contributes a zero REINFORCE update. Construct two reset laws with the same grader kernel and the same $J_{E,\theta}=1/2$ but different mixed-group probabilities. Enumerate every pair in [`src/examples/mixed_signal.py`](../../src/examples/mixed_signal.py).
4. Keep the argument in trajectory and REINFORCE notation. Do not introduce clipped ratios or a separate author-led algorithm chapter.

## Decision rule

If mixed-group frequency separates while accuracy stays close at every scale, report that the reset law can change the centered training signal without changing the grader. If held-out pass@1 is not a monotone function of mixed-group frequency, say so. Matching $J_{E,\theta}$ is not evidence that two reset laws induce the same centered update.
