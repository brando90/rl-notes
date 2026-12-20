## Scientific question (locked)

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/01_rl_notes_book_start_18Dec2026/PROTOCOL.md)**

**TLDR** How can two decisions contribute to the gradient of a single payment, and how do the trajectory and recurrence derivations reconcile under one joint law?

This is a retrospective mathematical and editorial protocol for a living textbook. It records the checks for the [current writing prompt](expt_v1/cc.md). It makes no claim of preregistration or new training runs.

## Method

1. Fix the environment and start law. State the horizon, support and differentiation assumptions. Draw reward and successor jointly. Distinguish payment, conditional mean and action value. Map each source symbol to the [notation guide](../../paper_latex_and_notes/rl_notes/notation.tex).
2. Start with the trajectory law. Derive the score, eliminate already observed payments by conditioning on pre-action history, and retain the outer discount. Convert reward-to-go to $Q_{E,\theta}$. Account for time zero and the mass of discounted visits.
3. Independently start with the value equation. Write step 4.5 for the derivative at the successor. Keep the outer factors fixed. Expand repeatedly with the finite remainder, justify its limit and identify the state marginal. Test the single-payment case with two parameters and with a shared parameter.
4. Compare analytic derivatives with enumerated probabilities and independent central differences. Verify that the probabilities of all paths sum to one in the finite examples. Test a counterexample to a universal variance-reduction claim. Use [the numerical tests](../../tests/test_math.py) and [the language-model tests](../../tests/test_language_environment.py).
5. Use [the supplied photos](assets/README.md) and [edition records](../../paper_latex_and_notes/sources/manifest.yaml) for source alignment. Distinguish a handwritten label, a proposed teaching clarification and a mathematical correction. Preserve the input separately from the new exposition.

## Acceptance checks

- Run `make check` and `make examples`. Check solution order, unique keys, working links in both directions and clean citations. Read the printed equations and the changed pages in the PDF.
- Publish every chapter with relevant solutions after the references. Keep the full book with all answers together at the end. Compare the published source and reader hashes with `make check-readers`.
- Log the outcome and unresolved limitations in [results](results.md). Prompts about Anarres code use [their own audit protocol](../02_anarres_reset_start_20Dec2026/PROTOCOL.md).

## Revision record

20 December 2026 · Reading edition 03 added the controlled Anarres comparison, Exercise 8.6, chapter readers, source photos and the prompt history. Brando leads PPO and GRPO in a later installment.
