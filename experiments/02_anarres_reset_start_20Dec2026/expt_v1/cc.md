# Trace the Anarres environment

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/02_anarres_reset_start_20Dec2026/expt_v1/cc.md)**

**TLDR** Locate the intervention in the joint trajectory law, using the actual configuration and grading path.

## Brando’s question

> Ok so for Anarres, when we change the training environment are we actually changing p_E(r_{t+1},s_{t+1}|a_t,s_t) or just p_E(r_0,s_0)? Look at our actual code and explain it in BMG SB H notation.

## Reproducible prompt

Follow the [protocol](../PROTOCOL.md). Use the published Anarres OpenR1-Math study at [0cbb3fd4](https://github.com/brando90/anarres/tree/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility). Run the [local checker](audit.py) as described in the [experiment README](../README.md). Report every field that changes at fixed scale and seed. Show how the answer key reaches the verifier and what the model observes.

Write down $P_{E,\theta}(\tau)$ with the initial state, action and final outcome identified. Hold one row and one response fixed. Explain what changing the file does, then contrast it with changing the grader. Give the 4B mixed-group counts for the two high-admission quadrants and distinguish reported probes from training outcomes. Include a short exercise with its solution at the end of the book.

**TLDR** Give the answer first, then the code evidence, factorization, and limits of the comparison.
