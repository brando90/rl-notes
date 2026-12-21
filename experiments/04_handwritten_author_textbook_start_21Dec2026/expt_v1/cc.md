# Write Brando Miranda's RL textbook from his own notes — 12-21-2026

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/expt_v1/cc.md>

**TLDR:** Develop an author-led edition of Brando Miranda's reinforcement learning textbook, using his handwritten notes and verified personal writing as the primary source. Let his questions, notation, examples and explanatory order determine the manuscript. Preserve source images and raw transcriptions, distinguish editorial additions, and deliver a readable PDF with a source-to-section map and complete exercise solutions. Begin with the available source material and a small first chapter; report missing pages and uncertain handwriting precisely.

As of 12-21-2026. This is a reusable writing assignment. Its creation does not mean that the new textbook has already been written.

## 1. Establish the source of truth

Read the current repository `AGENTS.md`, `CLAUDE.md`, the shared instructions they reference, and this experiment's [README](../README.md), [protocol](../PROTOCOL.md), [source inventory](../author_source_inventory.md), [source manifest](../source_manifest.json) and [results](../results.md). Resolve the paths against the repository root. Read the actual source files before drafting from them.

Use the manifest's current acquisition status. The initial intake obtained a cropped image preview of a Notability note titled **Note Dec 21, 2026**. The preview alone does not establish the full note's page count or contents. If a complete export has since been added, verify it and update the page inventory before treating it as complete. Never infer unseen pages from a title, thumbnail or earlier assistant summary.

The source inventory distinguishes:

| Priority | Material | Use |
| --- | --- | --- |
| Primary | Brando's handwriting and verified text he personally wrote | Preserve substantive wording, questions, motivations, notation and diagrams. |
| Primary for intent | Exact quoted requests and corrections from Brando | Establish teaching priorities, scope and delivery requirements. |
| User-supplied, composition unverified | Archived policy-gradient text | Use as supplied mathematical input; verify claims and do not assume every sentence was personally composed by Brando. |
| Supporting | Printed references with Brando's annotations | Attribute printed material to its authors and annotations to Brando. |
| Editorial | Existing generated chapters, summaries, transcriptions and prompts | Reuse checked mathematics or infrastructure with editorial provenance. These are not automatically original author prose. |

Keep private source links in the restricted provenance record. The public repository contains the authorized source files, public source IDs and source descriptions.

## 2. Make this edition primarily his book

Build the outline from the author-source inventory. Each proposed chapter needs identified author material or a clearly stated editorial purpose. The main explanations, examples, questions and ordering should come from his notes. Use reference books to verify a claim, supply an essential prerequisite or cite prior work.

Preserve meaningful first-person choices such as why he prefers an explicit time index or a particular trajectory convention. Improve grammar and organization without replacing his reasoning with generic textbook prose. Retain questions and conjectures as such until resolved. Do not manufacture quotations, personal motivations or claims of originality.

Treat “mostly based on what I actually wrote” as a requirement about the substance and structure. Report which sections are grounded in author sources and which are editorial additions. Do not invent an authorship percentage or pad the draft to meet one.

Develop this as a distinct author-led edition under the existing `paper_latex_and_notes/` root, for example `paper_latex_and_notes/author_textbook/00_main.tex`. Preserve the existing reading edition and its stable links. Reuse its build components where helpful. Give the new edition a clearly named PDF, for example `book/rl-notes-author-edition.pdf`, and a visible link in the repository and reading indexes. Confirm actual paths against concurrent work before creating them.

## 3. Transcribe before rewriting

Preserve original bytes and existing filenames in provenance. Keep each source image or PDF with its experiment assets and a same-basename Markdown sidecar. For a multi-page export, assign stable page IDs and retain the original order. Record page count, format, byte size, checksum, retrieval date and whether annotations or page edges are missing.

Maintain three separate layers:

1. **Original:** the unmodified handwritten image, native export or PDF.
2. **Diplomatic transcription:** what the source actually says, including symbols, meaningful deletions, insertions, diagram labels and `[unclear]` markers.
3. **Edited exposition:** organized prose and mathematics, with added assumptions and corrections recorded separately.

Use region locators such as `N1:P1:initial-reward` and `N1:P1:trajectory-diagram`. Do not silently resolve uncertain symbols or copy a conjectured reading into the textbook as established fact. Work around an unreadable phrase when the surrounding section can be completed. Ask Brando only when the ambiguity materially changes the mathematics or intended explanation.

For each manuscript section, maintain a source map with: section ID, source ID and page/region, author wording or paraphrase, editorial additions, external references, mathematical corrections, and unresolved questions. Put detailed provenance in the source map and an appendix so the main reading flow stays clean.

## 4. Start from the questions visible in his notes

Use this as a provisional sequence, adjusting it when the full source inventory supplies a better author-led order:

1. **Notation, timing and who generates each variable.** The handwritten preview motivates consistent reward/state blocks, explicit time indices, the initial reward convention, a terminal state without a real terminal action, and subtrajectory notation. Explain random variables, their realizations and their distributions. The cropped request about a tilde is unresolved until a source defines it.
2. **Policy gradients from the trajectory law.** Use the user-supplied mathematical text and verified author questions: the joint path law, log-likelihood scores, causality, reward-to-go, action values and exact occupancy normalization. Keep the direct derivation independently readable from the recursive derivation.
3. **What unrolling substitutes.** Follow his exact questions about the missing intermediate step, the free and bound variables, repeated substitution, the remainder term, and why the probability of a single reward can depend on several decisions.
4. **Environment laws for language-model actions.** Add the scope supported by his existing questions about tokens, responses and tools, and the difference between changing the initial task distribution and changing the fixed-state outcome law.

Do not import the previous book's full table of contents merely because those chapters exist. Add prerequisites at the point the author-led explanation needs them. Keep proximal policy optimization (PPO) and group relative policy optimization (GRPO) on the author-led roadmap; Brando's relevant notes and requests determine their scope and order.

## 5. Respect notation and check the mathematics

Use the repository's BMG–SB–H convention, as defined in [the notation guide](../../../paper_latex_and_notes/rl_notes/notation.tex), for the edited text. Preserve the original symbols in the diplomatic transcription and record each translation.

- Keep the joint trajectory law `P_{E,theta}` explicit. In discrete models use `p_{E,theta}(tau)` for path mass, the policy `pi_theta(a_t | s_t)`, and the joint environment kernel `p_E(r_{t+1}, s_{t+1} | a_t, s_t)`.
- Use uppercase random variables, lowercase realizations and calligraphic spaces. A conditioned pair may be reordered consistently; never change which time step it represents.
- Define the horizon, terminal states and exactly which actions occur. For `T` transitions, real decisions run from `0` through `T-1`. If a dummy terminal action is introduced for a product formula, label it as bookkeeping.
- State the initial law, whether `R_0` is a dummy zero or a genuine initial payment, and the return being optimized. The handwritten intuition that the first reward matters little over a long run is not a general equality. Check its scope under the chosen finite, discounted or average-reward objective before using it.
- Distinguish a sampled reward from its conditional mean. Replacing one inside an expectation requires the relevant conditioning argument; it does not imply equality on every sampled trajectory.
- Keep environment and policy dependence visible in values and marginals. Explain why holding the environment fixed during differentiation does not remove it from a probability law.
- Distinguish expected visit counts, total mass and normalized occupancy. Use the exact normalization for the stated objective and stopping rule, including time zero when appropriate.

For every difficult transformation, show the expression before and after, name the identity or assumption, identify the variable being substituted, and state which factors stay fixed. Check finite-horizon boundaries, conditioning, parameter dependence and limit exchanges. Small exact examples or numerical checks can catch mistakes, but do not replace a proof of a general claim.

Keep a correction ledger containing the original claim, source locator, issue, corrected statement, assumptions, justification and status. Differentiate an error from a notation choice, a source-version difference or a pedagogical omission. Verify external attributions from primary sources and record the edition used.

## 6. Write a small first milestone, then expand

First produce the verified source inventory, page-level transcription, source-to-section map, a proposed outline, and a polished first chapter on notation and trajectory timing. Use only what the available evidence supports. If the complete Notability export is still missing, label the draft's source coverage accordingly and continue the sections supported by existing material.

Use the handwritten trajectory drawing as the starting point for a precise typeset figure. Preserve its conceptual organization and label editorial changes. Include an original worked example only when it clarifies an author question, with its editorial status recorded.

Add a small number of useful exercises at the relevant points. Give each a stable semantic key and a complete matching solution in the final **Solutions to All Exercises** part. Preserve the reasoning in the solution, including intermediate substitutions and assumptions. Link each exercise to its answer and back.

After this first readable milestone, continue the source-supported chapters in the agreed order. Record genuine source gaps without filling them with attributed inventions.

## 7. Publish a verifiable reading result

Keep the runnable prompt here and preserve subsequent versions before changing it. Archive exact user requests and supplied images with their experiment. Update this experiment's protocol, source inventory, correction ledger, results and the project indexes as the work progresses.

Build the new manuscript and inspect its rendered equations, source figures, page breaks, citations and exercise links. Run the existing repository checks that apply to changed code or manuscript files, including `make check` and `make examples` when the existing manuscript or shared build is affected. Add an explicit build/check command for the new edition rather than implying the old checks cover it. Commit readable PDFs alongside the LaTeX sources and maintain the reader manifest for the files it governs.

Publish directly to `main` following the repository workflow. Refresh the remote tip, preserve concurrent changes and use a nonforced update with the expected parent. Save the authorized reading outputs and source copies to the project's Drive folder. Verify the completed files in both destinations before reporting delivery.

Return the new PDF first, then the manuscript, source map, transcription and correction ledger links. State what was actually written and checked, how the draft draws on Brando's own material, and the precise remaining source limitations.

TL;DR: Use the configured writing agent, source-file tools and LaTeX workflow to turn Brando's own notes into a traceable author-led RL textbook edition. Deliver a readable first-chapter PDF and source map before expanding, preserving handwriting, verified author intent, complete solutions and explicit editorial attribution.
