# Reference editions

**[Doc link](https://github.com/brando90/rl-notes/blob/main/paper_latex_and_notes/source-editions/README.md)**

**TLDR** The [book](../rl_notes/00_main.tex) builds independently. Four private LaTeX readers reproduce full source pages. Their page content comes from the PDFs. The separate working editions for Sutton and Barto and the 66-page Hamid notes expose portions of the prose for editing. Mathematical graphics still require the source or careful re-typesetting. Full formula-level transcription and clearance for public distribution remain open.

| Source | Verified locator | Reader status |
| --- | --- | --- |
| Sutton and Barto, 2018 PDF | Printed p. 325 is PDF p. 347 | 548 pages |
| Hamid, *Deep Reinforcement Learning*, May 2026 PDF | L5, L6 and T7 on pp. 12–14 | 66 pages |
| Hamid, *Deep Reinforcement Learning*, October 2026 PDF | L6, L7 and T8 on pp. 13–15 | 72 pages |
| Hamid, *Reinforcement Learning*, November 2026 PDF | Theorem 2.1 on pp. 15–16 | 38 pages |

We checked the rendered page dimensions, extracted text apart from whitespace, bookmarks and links after restoring the original PDF navigation. We also compared grayscale renderings at 72 dpi. All four readers remain local. The [2020 Sutton and Barto mirror](../sources/manifest.yaml) was checked separately to identify its notice and page numbering.

## Check a source before using it

Keep local downloads in the ignored `paper_latex_and_notes/sources/local/` directory. For a file acquired from a verified URL, run the following from the repository root with the actual source key, local PDF, URL and retrieval date.

```sh
python3 paper_latex_and_notes/support/record_source.py "$key" "$pdf" --url "$url" --retrieved "$date"
```

Compare that record with the [manifest](../sources/manifest.yaml). Leave private file links and digests out of public commits. See [source review](../sources/permissions.md) for the grant applicable to each file and the remaining questions. For any proposed editable edition, verify equations, ordering, cross-references, figures and page coverage. Keep the original wording and independent editorial changes in separate projects.
