# An inverse Fisher step and an exact change in return · 01-02-2027

**Question.** Which parts of a natural policy gradient update are identities, and which require the step to stay local?

This retrospective teaching protocol covers the [source questions](assets/2027-01-02_hamid_p24_fisher.md). It reports a constructed example and deterministic calculations. No learning outcome, training run or benchmark gain is measured.

1. Match the printed layout to the [edition records](../../paper_latex_and_notes/sources/manifest.yaml) and label uncertain handwritten words separately. Keep the full annotated page and transcript in the private intake record named in the [manifest](source_manifest.json).
2. Use the book’s [notation](../../paper_latex_and_notes/rl_notes/notation.tex). Derive both orientations of action KL under fixed old visits. Identify the power of the radius and the factor of two. Separate the exact Taylor remainder from the surrogate's visitation error.
3. Solve the constrained problem, check a change of units, and construct a redundant model. Compare the directional derivative against a central difference and both KL Hessians against score variance.
4. Independently solve the Bellman and discounted-flow systems in the [verifier](expt_v1/verify.py). Use all pairs of probabilities drawn from $1/12,2/12,\ldots,11/12$. Verify both visitation conventions and a worst-state total variation bound with rational arithmetic. Check the full and half logit steps separately.
5. Compile twice. Render all seven pages, check links both ways and compare a clean rebuild. Check the existing readers before rebuilding in an isolated copy. Keep the two published editions untouched.

[Findings and exact commands](results.md)
