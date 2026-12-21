# Verify the notation chapter against its sources

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/expt_v2/verify.md>

**TLDR:** Read the manuscript as a mathematical reviewer and compare it directly with N1, N2 and N3. Verify the PDF navigation, hand calculations and source copies independently of the prose.

As of 12-21-2026.

Run after the [writing prompt](cc.md). Use the [manifest](../source_manifest.json) and [correction ledger](../source_map.md).

1. Follow one path from reset to termination. Check that the first reward after acting has index 1, the final reward has index T and there are T decisions. Compare the figure to the source braces. Distinguish the real initial state from the dummy reward.
2. Sum each column of the table before conditioning. Find the zero-mass edge case. Check the conditional means, both value functions and the one-step updates with exact fractions. Compare the joint mass of a cell to the product of its marginals.
3. Re-derive L5 and L6 at fixed trajectory, then prove or reject mean substitution in the full score using the history before and after the action. Evaluate the gradient by summing paths, differentiating the objective and taking a central difference. Test a trace where substitution changes the sample. Keep discounts explicit.
4. Run `make check-author` and `make check-author-readers`. Inspect every rendered page. Check both directions of every exercise link, the order of solutions, bracketed cues and the two reading copies. Run `make check` and `make examples` in a clean copy when the build changes. Confirm the original reading edition is unchanged in the publication diff.
5. Check relative links, the staged diff, original-file hashes and private-data exclusions. Record actual results and unresolved readings in [results](../results.md). Verify the remote tree and the Drive hashes after publishing.

TL;DR: Report the first failing equation, page or file if a check fails. Correct the edited text without silently changing the handwriting.
