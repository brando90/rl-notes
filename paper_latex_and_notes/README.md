# Manuscript and study notes

**[Doc link](https://github.com/brando90/rl-notes/blob/main/paper_latex_and_notes/README.md)**

**[Part I tutorial](../book/one-reward.pdf)** · [Editorial pages and Exercise T1](notes/one-reward.tex) · [PDF assembly and link checks](support/tutorial.py) · [Rebuild instructions](../experiments/09_one_reward_tutorial_start_30Dec2026/README.md)

**[Author’s edition · Chapter 0](author_edition/00_main.pdf)** · [Editable source](author_edition/00_main.tex) · [Answers](author_edition/solutions/00-notation.tex) · [Writing record](../experiments/04_handwritten_author_textbook_start_21Dec2026/README.md). Run `make check-author` for this edition.

**[Read the manuscript](rl_notes/00_main.pdf)** · [Individual chapter PDFs](../book/README.md) · [Solutions](rl_notes/solutions/solutions.pdf)

**TLDR** Edit [00_main.tex](rl_notes/00_main.tex) and its inputs. Run `make check` from the project root. The PDF alongside the main file and the two public reading copies come from the same build.

| Folder | Contents |
| --- | --- |
| [rl_notes](rl_notes/) | Main source, compiled manuscript, [notation](rl_notes/notation.tex) and bibliography |
| [chapters](rl_notes/chapters/) | Editable LaTeX and corresponding PDFs, each with the relevant answers |
| [solutions](rl_notes/solutions/) | Worked answers at the end of the book |
| [notes](notes/) | [The missing step](notes/unrolling.md) and [LLM environments](notes/language-environment.md) |
| [sources](sources/) | [Coverage](sources/coverage.md), [version checks](sources/errata.md), citations and permissions |
| [source-editions](source-editions/README.md) | Status of the separate reference readers |
| [support](support/) | Build checks, reading-copy generation and reference inventory |
| [mega_tech_report](mega_tech_report/mega_tech_report.pdf) | Chronological technical report across all numbered experiments |

[Project prompts, photos and protocols](../experiments/README.md) live with their experiments. The chapter source is shared by all of them.
