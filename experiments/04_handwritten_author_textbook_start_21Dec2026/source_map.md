# Chapter 0 · Where each idea came from

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/source_map.md>

**TLDR:** Brando’s notes supply the trajectory, the notation questions, the reward routine, the L5 and L6 derivation and the four-part recall exercise. The typesetting, worked examples, corrections and proofs are editorial.

As of 12-21-2026.

[Read Chapter 0](../../book/rl-notes-author-edition.pdf) · [Chapter source](../../paper_latex_and_notes/author_edition/chapters/00-notation.tex) · [Solutions](../../paper_latex_and_notes/author_edition/solutions/00-notation.tex) · [Full inventory](author_source_inventory.md)

## Read alongside the pages

The page numbers in the first column refer to the **chapter PDF**. P1 through P4 in the second column refer to the handwritten originals. The headings in each transcription identify the region. [N1F](assets/2026-12-21_notability_rl_notation.md) supersedes the earlier [N1 preview](assets/2026-12-21_notability_rl_notation_preview.md) for reading across page breaks. [N2](assets/handwritten_chapter_zero.md) is the lined page. [N3](assets/handwritten_trajectory_score.md) is the cream page. The two sightings of N2 are one source.

| Chapter | Brando’s source | What the editor did |
| --- | --- | --- |
| 1 · Two actions | N1F P1, first reward, helicopter, braces, endpoint annotations. N3 P1 loop and initial law. | Redrew the timeline for two actions. Defined the slice endpoints and separated a reset payment from a change in the starting distribution. |
| 2 · One dot | N1F P1 trajectory and P3–4 exercise (a,c). N2 P1 upper box. U1 path law. | Wrote a finite path mass, translated the argument order and reused the four-cell example from the earlier exercise draft. |
| 3 · Observation and choice | N1F P1–2 tilde, action sum and arrow to a maximum. | Used the helicopter log to explain the observed input and the bound index. Distinguished a greedy first action from optimizing all actions. |
| 4 · Reward and value | N2 P1 middle display and tasks. N3 P1 bottom box. | Kept the five existing exercise keys across pp. 2 and 4. Specified the second action, horizon, discount and update to make the answers checkable. |
| 5 · Simulator | N3 P1 black loop and blue note about keeping the state “secretly.” | Redrew the information flow. Compared a joint draw, sequential conditional draws and independent marginals. Added a diagnostic using the log. |
| 6 · Score | N3 P1 L5 and L6. U1 also uses the trajectory product. | Expanded the algebra with finite support, a fixed horizon, a fixed environment and a differentiable policy. Added a precise substitution problem. |
| 7 · Dictionary | N1F P2–3 table request. N2 P1 random arguments. N3 P1 routine and mean. | Selected the rows and wrote a sampling check. All numerical entries belong to the worked example. |
| 8 · Recall | N1F P2 greedy comparison and P3–4 practice instructions and Exercise 1. N2 P1 last TODO. | Quoted the invitation on P3. Preserved the order of the four tasks, chose a concrete state and added a policy comparison. Bracketed cues throughout the chapter implement the lined-page request. |
| 9–14 · Answers | Questions above. | Wrote and checked the calculations, counterexamples and proofs. First-person teaching prose is reconstructed except where a quotation is explicitly attributed. |

## Exercise concordance

| Number and key | Handwritten starting point | What the solution checks |
| --- | --- | --- |
| 0.1 · `slice` | N2 one, N1F (c) | A joint column, an indicator and a normalized conditional law. |
| 0.2 · `two-means` | N2 mean, N3 mean | Averaging over rewards or over pairs and the effect of also fixing the successor. |
| 0.3 · `arguments` | N2 tasks | A fixed function evaluated with zero, one or two random arguments. |
| 0.4 · `both-values` | N2 tasks | The same two sums inside an action value and a state value. |
| 0.5 · `one-update` | N2 tasks | A single temporal-difference step with a sample or with the mean. |
| 0.6 · `coupling` | N3 loop and routine | Whether the simulator preserves the joint distribution. |
| 0.7 · `indices` | N3 L5, L6 and boundary note | Which action precedes each payment and when a reset score survives. |
| 0.8 · `replacement` | N3 L6 and mean, U1 | A path counterexample and a proof in expectation. |
| 0.9 · `greedy` | N1F P2 | What a maximum removes and what remains policy dependent. |
| 0.10 · `recall` | N1F P3–4 Exercise 1 (a–d) | The drawing, dots, normalization and unconditional next-state mass. |

## Corrections and decisions

1. **Time.** A decision at $t$ produces $(R_{t+1},S_{t+1})$. The initial slot uses a dummy reward of zero. There is no terminal action. The chapter states separately which arrivals a slice includes and which decisions are half-open. The marks about Python in N1F do not unambiguously specify the endpoint of every slice.
2. **One dot.** Summing the joint weights at a fixed successor gives its probability. An expectation of one under the normalized conditional reward law gives one for a possible successor. If the column mass is zero, division by that mass is undefined. An indicator in the original joint expectation still works.
3. **Order.** The source alternates between state first and action first. Move the conditioning values with their variables. The chapter uses the project’s reward-first, action-before-state kernel and defines each marginal explicitly.
4. **Three reward objects.** A routine can store the state or return both outputs. A function returning the mean alone cannot recover the pair. The edited notation reserves $R_E(s,a)$ for the mean and $R_{t+1}$ for the sampled reward. A mean evaluated at random arguments can itself be random.
5. **Policy dependence.** Maximizing over the first action removes its averaging weights. The policy used for later decisions still enters $Q_{E,\theta}$. The optimal action value makes a different continuation choice.
6. **Score.** At a fixed trajectory only parameter-independent factors drop out of the log derivative. Their probabilities still weight the expectation. A reward with index $j$ follows decision $j-1$. Substituting its mean can change a sample. The proof on p. 12 keeps the original trajectory law and uses separate conditioning arguments for scores before and after that reward. It makes no general variance claim.

## Limits of the reading

Small alternate state superscripts, the precise conditioning under the handwritten one, parts of the blue lettering and the index by the reward arrow are uncertain. The transcriptions preserve those doubts. The edited notation resolves the math independently. Background print and cut-off marks on the sheet under N3 are excluded from the author’s prose. No claim about a printed author’s mathematical error follows from these photos.

The earlier standalone five-exercise packet is an editorial source (E3). See the [archived request](expt_v2/prompts/00_chapter_zero.md) and [inventory](author_source_inventory.md) for its role. The full [manifest](source_manifest.json) records the primary files and their hashes.
