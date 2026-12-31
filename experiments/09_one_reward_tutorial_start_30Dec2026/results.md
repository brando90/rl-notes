# One reward, two decisions · results · 12-30-2026

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/09_one_reward_tutorial_start_30Dec2026/results.md)**

**Status** Published for guided use · 12-30-2026

**Last updated** 12-30-2026 21:49 CST

As of 12-30-2026, when both decisions succeed with probability ½ conditional on reaching them and no early failures are logged, both slopes equal 1 along the tied policy. Changing selection alone gives slopes ½ and 0. The [tutorial](../../book/one-reward.pdf) connects all 51 questions to their worked answers.

[Request](expt_v1/prompts/00_wave4.md) · [Reproduction prompt](expt_v1/cc.md) · [Protocol](PROTOCOL.md)

| Phase | Status | Evidence |
| --- | --- | --- |
| Plan | DONE | Frozen before the exact checks |
| Arithmetic | DONE | 27/27 cases, including both recording extremes |
| Publication | DONE | 64/64 source pages preserved, 51/51 round trips |
| Light QA | DONE | One completed review, five minor fixes |

## Exact comparison

The [plan at 43a7a85](https://github.com/brando90/rl-notes/commit/43a7a850a23fb33c9c5f9327040f8576e0e5120a) predates the new checks. The [path sum](expt_v1/verify_numbers.py) and quotient rule agree on the two rates and four partial derivatives in **27/27** fixed cases. Each uses the same four possible paths, including two ways to record an early failure. All 9/9 complete-record controls match the full objective and 9/9 solver-only controls give zero selection derivative. No discrepancy, sampling, statistical test or multiplicity adjustment. Confidence intervals and p-values do not apply.

Let the policy probabilities of selection and successful application be $p$ and $u$. All solver attempts receive a grade. An early failure receives a grade with probability $c$. At $p=u=1/2$, full success is $1/4$ with partial derivatives $(1/2,1/2)$. Set $p=u=t$ before taking the total derivative and the two partials add to 1.

| Early failure recording probability | Recorded rate | Selection partial | Application partial | Slope along the tied policy |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 1/2 | 0 | 1 | 1 |
| 1/2 | 1/3 | 4/9 | 2/3 | 10/9 |
| 1 | 1/4 | 1/2 | 1/2 | 1 |

The first row shows why checking one derivative can miss a mistake in credit assignment. Compare the two partials separately. The example specifies how grades disappear. The Anarres records do not establish this mechanism.

## The offline tutorial

[One reward, two decisions](../../book/one-reward.pdf) has 68 pages. The [guide](../../book/one-reward.pdf#page=2) uses the PDF page counter. Chapter 0 begins on page 3. The reading edition begins on page 11. The checker example starts on page 45. [Exercise T1](../../book/one-reward.pdf#page=48) precedes the references. The solutions run from page 50 to the [answer to T1](../../book/one-reward.pdf#page=68).

The 10, 38 and 2 existing exercise pairs plus T1 give 51 pairs. The [assembler](../../paper_latex_and_notes/support/tutorial.py) prefixes internal destinations by source so that two different exercises with the same original anchor remain distinct. All 102 exercise links, 203 total internal links and 21 bookmarks resolve. The 31 external link annotations were preserved. Online source availability was outside this test. All 64 inherited pages rendered identically to the sources at 110 dots per inch in PyMuPDF. Three deliberate faults were rejected, including a return link aimed at an existing exercise in the wrong edition.

[Readiness assessment](HONEST_MONOGRAPH_READINESS_12-30-2026.md) · [Technical report, record 09](../../paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf#page=14) · [Source](../../paper_latex_and_notes/mega_tech_report/results/09_one_reward.tex)

## Verification as of 12-30-2026

The staged files passed `make check-readers check-author-readers check-tutorial test`, `python3 -m pytest -q` (37/37 tests), `GITHUB_ACTIONS=true make check`, `make examples`, both number verifiers and `git diff --check`. A fresh build ran in a separate copy so the original releases stayed byte-identical to eb5d108. The final LaTeX logs had no overfull boxes or unresolved references. The technical report has nine records in 14 pages. The public tutorial credits Brando Miranda. This is a named publication with no anonymous submission package.

Local CPU only, Python 3.11.6, pypdf 6.4.1 and TeX Live 2024. No sampling or cluster work. New paid API spend was $0.00.

The first clean build passed its checks but a separate `make check-tutorial` afterward caught stale hashes. The source editions acquire new hashes during typesetting. The full check now publishes the combined reader after those editions and rechecks all three manifests. The [independent rendering check](expt_v1/compare_pages.py) passed with tutorial builds using pypdf 5.9.0, 6.4.1 and 7.4.2. Stanford Claude exhausted its five-hour allowance before returning a verdict.

## Light QA and fixes

The authorized fallback, Grok 4.7 High in read-only mode, reviewed [ccb2bcd](https://github.com/brando90/rl-notes/commit/ccb2bcd2dd998f0f6fbc7bcf7bf9a833f55fad0b) after the incomplete Stanford Claude attempt. **PASS · 1 model, 1 stage** completed, with zero critical, zero major and five minor findings.

The revision names the point where the slopes agree, distinguishes the first check from part (c), asks readers to compare passes per start with passes per recorded grade, aligns the Part I labels and verifies the committed tutorial before local rebuilds. The stale-source control stopped before compilation. Corrected files were checked deterministically. The [preregistration](PREREG.md) remains unchanged.

**TLDR-end:** [rl-notes: Wave 4] The one-file tutorial preserves all answers. Equal slopes can conceal different credit. Learning outcomes remain unmeasured.
