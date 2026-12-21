# Original request · Anarres mixed-group signal

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/03_anarres_mixed_signal_start_20Dec2026/expt_v1/prompts/00_mixed_signal.md)**

**TLDR** This is the public request that opened Experiment 03. The runnable prompt is [`../cc.md`](../cc.md).

Brando approved the next set of experiments on `brando90/rl-notes`, with full QA at the end and direct push to `main`.

Build on Experiment 02 and answer the next scientific question:

1. Audit all four released model scales (1.7B, 4B, 8B, 14B) in `prerl_rho_h.csv` and any released post-RL evaluation tables. Verify how mixed-group frequency, admission rate and accuracy separate across quadrants, and what post-RL learning outcomes show across high-mixed versus low-mixed quadrants.
2. Construct a BMG–SB–H proposition and exact finite example showing that two reset distributions $d_1,d_2$ over problem-key pairs $z=(x,y^\star)$ with the same grader kernel and the same expected reward $J_{E,\theta}$ can produce strictly different mixed-group gradient signal under group-centered Monte Carlo REINFORCE.
3. Keep PPO and GRPO author-led. Integrate the verified proposition, example, exercise and solution into Chapter 8 if it fits. Record the experiment in the usual numbered folder.

No prompt image was supplied.
