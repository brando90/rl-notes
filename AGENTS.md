# Working on Reinforcement Learning Notes

**[Doc link](https://github.com/brando90/rl-notes/blob/main/AGENTS.md)**

**TLDR** Answer the reader’s mathematical question first. Preserve the intermediate step in the book, give it an exercise when useful, and put the complete solution at the end.

## Start here

Refresh Brando’s shared rules at the start of a task. If the checkout is missing, run `git clone https://github.com/brando90/agents-config.git ~/agents-config`. Otherwise run `git -C ~/agents-config pull --ff-only`. Offline, use the local copy. Read `~/agents-config/INDEX_RULES.md` and the matching rules. With connector-only access use the [shared index](https://github.com/brando90/agents-config/blob/main/INDEX_RULES.md) and the referenced files directly.

Follow the [instruction authoring guide](https://github.com/brando90/agents-config/blob/main/docs/instruction-audit/README.md#write-agent-instructions) when writing agent instructions.

Read the [project workflow](CLAUDE.md#project-workflow) before making changes.

## Default notation

Use Brando’s unified **BMG–SB–H** notation by default for every RL explanation, derivation, exercise, and solution. Start from the joint trajectory law $P_{E,\theta}(\tau)$. Keep the environment $E$ and policy parameter $\theta$ visible in derived probabilities and values. Pair $A_t$ in $S_t$ with $(R_{t+1},S_{t+1})$. When a source suppresses a dependency, translate its symbols into this notation before explaining the step. Define any shorthand before using it. Apply this without waiting for a reminder.

BMG-RL is an earlier local name. Use the [notation guide](paper_latex_and_notes/rl_notes/notation.tex) as the dictionary. The names describe the project’s convention.

- In discrete models $p_{E,\theta}(\tau)$ is the path mass. Use the joint outcome kernel $p_E(r_{t+1},s_{t+1}\mid a_t,s_t)$ and policy $\pi_\theta(a_t\mid s_t)$. Keep the sampled reward distinct from its conditional mean $R_E(s_t,a_t)$.
- Write $V_{E,\theta},Q_{E,\theta}$. When reading Sutton and Barto, state the correspondence $v_\pi=V_{E,\theta}$ and $q_\pi=Q_{E,\theta}$. Use uppercase random variables, lowercase realizations, calligraphic spaces, and natural logarithms.
- Translate the step-6 probability to $\Pr_{E,\theta}(S_k=s,k<T\mid S_0=s_0)=[K_{E,\theta}^k]_{s_0s}$. Keep the start law explicit whenever it is averaged. Holding $E$ fixed in a derivative leaves its role in the probability intact.
- Distinguish expected visits $\eta_{E,\theta}$, total mass $Z_{E,\theta}$ and the normalized distribution $\mu_{E,\theta}$. Use the exact normalization for the chosen objective.

## Purpose and teaching principles

The notes give everyone working on Anarres the background for solid ML research. They show what changes from classical reinforcement learning textbooks when the agent is a language model or another agent, and they focus on the techniques our papers and experiments use. The raw notes and prompts stay public in `experiments/`. Publishing a textbook is an option, not a promise.

- **Be precise, never magical.** Say exactly which probability, expectation and variable each step uses. Replace phrases that make a result sound mysterious with the identity that gives it.
- **Teach how to think.** Give the reason for each choice of definition, index or order. Do not make arbitrary choices silently.
- **Prune the proof.** At each step name the identity applied and why it is the natural move. Keep the full mechanical check in the worked solutions. Test which parts of a derivation a reader can see as obvious, since machines can do the brute-force algebra faster.
- **Connect to experiments.** End a topic with what it implies for conjectures, diagnostics or experiments.

## Author-led topics

Brando will lead **PPO and GRPO** through his handwritten notes, questions and prompts. Keep both on the roadmap. Let him choose the scope and sequence. Answer the specific question he brings and wait for his direction before drafting book material, exercises or code for these topics. Work on the other chapters can continue independently.

## Handwritten notes

When Brando sends handwritten reinforcement learning notes, including Notability
shares, photos and scans, have a strong model read, transcribe and interpret them.
Use Grok 4.7 or higher at high reasoning effort, or an equally capable agent.
A lightweight chat assistant may capture the pages and hand them off. It must not
transcribe or interpret the notes itself. Keep PPO and GRPO author-led.

Commit each Notability note Brando sends as its original PDF, plus page images
when they were captured. Store the files in the relevant experiment’s `assets/`
with a same-name Markdown transcription written by that strong model. Link the
PDF, any page images and the transcription from the request. Follow
[Notability intake](#notability-intake) and the asset rules in
[Git and experiments](#git-and-experiments). These notes are Brando’s own work
and may be committed. Keep third-party PDFs outside Git.

## Writing and verification

1. Read the relevant chapter and the [public writing prompt](experiments/01_rl_notes_book_start_18Dec2026/expt_v1/cc.md). When discussing a particular line, identify the expression being replaced, state why the replacement holds, and show which factors remain fixed. Keep the direct trajectory proof independent of the recursive proof.
2. Incorporate new reader questions as original explanations. Track sources in [coverage](paper_latex_and_notes/sources/coverage.md) and distinguish source versions, pedagogical omissions and mathematical errors. Check the source and label any handwritten reading aids separately from printed numbering.
3. Pair each exercise with a complete answer using the same semantic key. Keep the statement by its chapter and the answer in the last part. Verify rendered links in both directions. Treat a numerical check as evidence alongside a proof.
4. Run `make check` and inspect changed PDF pages. Commit the full book, chapter PDFs, solutions, case study and `readers.json` with their sources. Lead with a [PDF link](book/README.md) when sharing a result.
5. Keep independent writing and verification parallel when requested, with distinct file ownership.

## Notability intake

For each new Notability note, create its own numbered folder in the
[experiment index](experiments/README.md). Use the intake date for the folder and the
note date for the source filename. Keep revisions together without overwriting earlier exports.

1. **Record the request.** Keep the original prompt in `expt_vN/prompts/`, the runnable
   prompt in `expt_vN/cc.md` and provenance in `source_manifest.json`. Record the author,
   title, source link and date. Keep private share links in a restricted record and
   identify that record by name in the public manifest.
2. **Obtain the complete PDF.** Use Notability’s all-pages PDF export or the original
   file supplied by Brando. Check the title, page count and every page for ownership,
   completeness and private or unrelated content before public release. If blocked,
   mark the raw PDF pending in the manifest, results and index. Never substitute a
   thumbnail, screenshot, printout or reconstructed PDF.
3. **Commit the untouched export.** Put the verified original under
   `assets/YYYY-MM-DD_notability_<topic>.pdf` in that experiment. Record the original
   filename, export date if known, byte count, page count and SHA-256. Pair it with
   a same-name Markdown transcription by page, written by the strong model named in
   [Handwritten notes](#handwritten-notes). Mark uncertainties and keep editorial
   corrections separate. Link both files from the request. Verify the SHA-256 against
   the original before staging and against the Git blob on `origin/main` after pushing.
4. **Keep both editions.** Follow Brando’s notation, questions and order in the
   author’s edition. Map additions to the source and label editorial work. Put freer
   explanations and supplements in the reading edition. Build with `make author-edition`
   and `make book`. Keep each `00_main.pdf` beside its own `00_main.tex` and check both
   [reading copies](book/README.md), manifests and exercise links with `make check`
   and `make check-author-readers`. Leave both editions unchanged while intake is pending.

## Git and experiments

Commit and push directly to `main`, following the owner's standing instruction. Inspect changes and preserve concurrent work. Run `git pull --rebase` before pushing, never force-push, and never clobber in-flight edits. Each piece of work lives in `experiments/<name>/` on `main`. Use `experiments/NN_<setup_name>_start_<DDMonYYYY>/` as the canonical record. Do not create branches or pull requests for that work. Shared files such as `README.md`, `AGENTS.md`, `CLAUDE.md` and the manuscript stay where they belong. With GitHub tools, read the current tip, integrate any changes and use a nonforced update with the expected parent.

All prompts in this project belong to their [experiment](experiments/README.md), including book prompts. Store the runnable version in `expt_vN/cc.md`, the original requests in `expt_vN/prompts/`, and supplied prompt images in `assets/`. Save the original image bytes under a descriptive name with a same-name Markdown transcription, attribution, original filename and a link to the requesting prompt. Link both from the request. Preserve old versions. Exclude private links, credentials, correspondence and full reference downloads. Record the question in `PROTOCOL.md`, the findings in `results.md` and the status in the [index](experiments/README.md). Follow the [archive protocol](experiments/archive/README.md) when work closes.
