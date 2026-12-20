# 02 · What is being unrolled?

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/01_rl_notes_book_start_18Dec2026/expt_v1/prompts/02_unrolling.md)**

**TLDR** Start at line 4. Show the right-hand side for the successor before substituting it into line 5. Then explain why this accounts for the effects of multiple decisions on a single reward.

## First question

> I need help with understanding the unrolling because I would have expected there to be a reward, not a action value. Like it seems it's double counted because there's an action value and a state value in this equation. Help me understand.

| Sutton and Barto, p. 325 | Hamid, p. 14 |
| --- | --- |
| [![Annotated book proof](../../assets/sutton_barto_325_overview.webp)](../../assets/sutton_barto_325_overview.webp) | [![Annotated Stanford handout](../../assets/hamid_14_overview.webp)](../../assets/hamid_14_overview.webp) |
| [Reading and provenance](../../assets/sutton_barto_325_overview.md) | [Reading and provenance](../../assets/hamid_14_overview.md) |

## The precise jump

> Let me be more precise. The step I'm confused about is five, like from four to five, for example, on page three to five. On page 325, step four to five where it says unrolling. Like is it unrolling a step or? Like I understand the product rule, like everything before, like from four and above I understand. So that's what I need help with

| Hamid, numbered comparison | Sutton and Barto, numbered comparison |
| --- | --- |
| [![Hamid lines 1 through 7](../../assets/hamid_14_numbered.webp)](../../assets/hamid_14_numbered.webp) | [![Sutton and Barto numbered steps](../../assets/sutton_barto_325_numbered.webp)](../../assets/sutton_barto_325_numbered.webp) |
| [Reading and provenance](../../assets/hamid_14_numbered.md) | [Reading and provenance](../../assets/sutton_barto_325_numbered.md) |

## Follow-up and assignment

> Why didn’t SB just called it recursion step or something…am I wrong or am I missing something?

> even just writing “unrolling the recurrence for ∇vπ” instead of “unrolling” would have been enough for me.

> Especially the missing step 4.5 on p. 325, why it’s unrolling the recurrence for ∇vπ and why we’re not double counting rewards. Make it an exercise too with the solution at the end.

> Also repeated unrolling…they mean repeated recursion self plugin?

[Chapter 7](../../../../paper_latex_and_notes/rl_notes/chapters/07-recurrence.pdf) gives the replacement, the repeated substitution with its remainder and the one-payment exercise. The handwritten numbers identify the lines being discussed. The inserted line 4.5 is an editorial aid.
