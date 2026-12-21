# Audit mixed-group signal after the reset-law comparison

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/03_anarres_mixed_signal_start_20Dec2026/expt_v1/cc.md)**

**TLDR** Measure mixed-group frequency at every released scale, then show that two reset laws can share $J_{E,\theta}$ and still induce different centered REINFORCE signal.

## Question

Experiment 02 found that switching an Anarres OpenR1-Math quadrant changes the training file and therefore the reset law $d_c(z)$. The next question is whether that reset change is visible as mixed-group frequency at every released scale, and whether two reset laws with the same expected grade can still produce different group-centered gradient signal.

## Reproducible prompt

Follow the [protocol](../PROTOCOL.md). Use the published study at [0cbb3fd4](https://github.com/brando90/anarres/tree/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility). Run the [local checker](audit.py) on all four scales in `prerl_rho_h.csv` and on the released post-RL tables under `results/`. Report mixed-group counts, admission and accuracy. Then give a BMG–SB–H proposition and a finite example in which two reset laws share the grader kernel and $J_{E,\theta}$ but not the mixed-group REINFORCE signal. Keep PPO and GRPO author-led. Include a short exercise with its solution at the end of the book.

**TLDR** Give the all-scale numbers first, then the identity, the numerical check and the limits of the held-out comparison.
