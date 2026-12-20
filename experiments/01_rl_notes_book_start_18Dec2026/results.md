# Results · Reading edition 03

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/01_rl_notes_book_start_18Dec2026/results.md)**

**TLDR** Both derivations give the same gradient. They assign credit for one payment to each decision that can change its probability.

[Working prompt](expt_v1/cc.md) · [Earlier prompts](expt_v1/prompts/history/README.md) · [Protocol](PROTOCOL.md) · [Full PDF](../../rl-notes.pdf)

## The reader’s question

In [Chapter 7](../../paper_latex_and_notes/rl_notes/chapters/07-recurrence.pdf), let $D(s)=\nabla_\theta V_{E,\theta}(s)$, $B(s)=\sum_a \nabla_\theta\pi_\theta(a\mid s)Q_{E,\theta}(s,a)$ and $K=K_{E,\theta}$ on live states. The line marked 4.5 supplies the right side of $D(s')$ for substitution. One use of the recurrence gives

$$
D=B+\gamma K(B+\gamma KD)=B+\gamma KB+\gamma^2 K^2D.
$$

For a single payment requiring two successful decisions of probabilities $p$ and $u$, $J=pu$ and $\nabla J=u\nabla p+p\nabla u$. The same payment is sensitive to two changes. Exercise 7.1 starts on PDF page 23 and its answer begins on page 42.

## Checks performed on 20 December 2026

- The [book](../../rl-notes.pdf) has 44 PDF pages, eight chapters and 37 ordered exercise and answer pairs. All 74 internal question and answer links resolve.
- The 14 numerical tests passed. Two additional tests cover project links and experiment records. At logits $(0.35,-0.4)$ and discount $0.8$, [exact enumeration](../../src/examples/policy_gradient.py) gives $\nabla J=(0.2156953860,0.2319364241)$, matching both derivations and the finite difference check.
- All eight chapter excerpts, the solutions and the Anarres excerpt passed individual page-rendering and link comparisons against the full manuscript. Each chapter includes its answers.
- [Experiment 02](../02_anarres_reset_start_20Dec2026/results.md) covers 32 released Anarres configurations. The task distribution changes. The same verifier receives a fixed response and reference key.

## Limits and next work

The notes cover selected questions. Reference-reader work and its remaining limits are [tracked separately](../../paper_latex_and_notes/source-editions/README.md). PPO and GRPO await the author’s notes. The book remains active.
