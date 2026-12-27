# Notability RL notation preview — transcription (12-21-2026)

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/assets/2026-12-21_notability_rl_notation_preview.md>

**TLDR:** This is a careful transcription of the single available preview of Brando's
handwritten note. It records notation choices, an initial-reward discussion, a
trajectory diagram and a joint environment kernel; the lower edge is cropped and
the complete note has not been read.

Date: 12-21-2026. As of 12-21-2026.

## Source and scope

- **Source identifier:** Notability note `cd34af7b`; the private source record holds
  the canonical link.
- **Visible note title:** `Note Dec 21, 2026`.
- **Author attribution:** Brando Miranda, based on his accompanying request that
  the textbook be based primarily on what he wrote by hand or himself.
- **Source preview:** [2026-12-21_notability_rl_notation_preview.webp](2026-12-21_notability_rl_notation_preview.webp).
- **Original download name:** `f8e17e10-c636-40fe-9997-bafe715dd401`.
- **Available format:** WebP preview, 864 × 1118 pixels, 145,918 bytes.
- **Locator:** **P1**, meaning this one available preview image, not a verified
  page number in a complete export. The full page count is unknown.
- **Coverage:** Preview only. The bottom line continues beyond the image boundary.
  This is neither a complete-note transcription nor a PDF export.
- **Transcription method:** Visual reading of the preview, with enlarged crops
  used for inspection. No mathematical corrections have been folded into the
  transcription. `[unclear]` marks handwriting that could not be read confidently;
  bracketed descriptions distinguish layout and editorial observations from ink.

## Diplomatic transcription — P1

The order below follows the main page from top to bottom. Side annotations are
placed beside the passage they concern. Spelling, abbreviations and incomplete
sentences are retained where legible.

### Black introductory text

> The goal of this notes is more of definition rather than "journaling"
> or "thinking".
>
> I like the SB notation, so we are to use my BMG-SB-H
> notation.

[Insertion marks place **mostly** near "SB notation", **trying** above "to use",
and **unified** above "BMG-SB-H". The closing punctuation after "journaling" is
unclear. These insertions are recorded separately rather than silently rewriting
the sentence.]

### Initial trajectory and first-reward annotation

The short blue trajectory begins:

$$
\tau_{0:T} = r_0\,S_0\,a_0\,\ldots
$$

[The initial reward symbol is heavily crossed out. Its reading as $r_0$ is supported
by the adjacent first-reward discussion and the longer diagram below. A brace
under that symbol and $S_0$ is labeled **E**. A long wavy downward arrow leads to
the longer trajectory diagram.]

> SB doesn't put [unclear: "his" or "this"] first reward. Personally I would have
> included it. Why?
>
> 1) the first reward [unclear] makes little
> difference in the long term.
>
> 2) Makes notation more consistent eg if
> the env. transition gives both, then "always"
> generating both makes more sense/consistency,
> especially if it (likely makes no big diff
> in what $a^{[\text{unclear}]}$ you'd choose).
>
> 3) where you start off likely matters
> in practice, cuz $T = |\tau| \ne \infty$ [unclear]
> + starting on "fire"/Ocean for a helicopter
> [unclear] does matter.

[The word following "first reward" in point 1 is not reliable enough to transcribe.
The superscript on $a$ in point 2 is unclear. In point 3, a short phrase after
$\infty$ and the word before "does matter" remain unresolved. The last word may
be "flying", but this is not a confirmed reading.]

### Diagonal annotation at the left

> from python I never liked the
> exclusive or whatever notation.

[This is written diagonally beside the trajectory; an initial parenthesis-like
stroke is visible before "exclusive". The note does not resolve precisely which
endpoint convention the author intends.]

Another annotation reads:

> set to zero ala SB.

[Its arrow points to the crossed initial reward in the lower diagram. A **0**
appears above that crossed symbol, with short strokes connecting the annotation
to it.]

### Longer trajectory diagram

The visible sequence is transcribed below. The initial $r_0$ and terminal $a_T$
are shown as readable symbols here so the sequence can be inspected; **both are
crossed out in the original**.

$$
\begin{aligned}
\tau_{0:T} ={}&
\underbrace{r_0\,S_0}_{E}\,
\underbrace{a_0}_{A}\ ;\\
&\underbrace{r_1\,S_1}_{E}\,
\underbrace{a_1}_{A}\ ;\ \ldots\ ;\\
&\underbrace{r_t\,S_t}_{E}\,
\underbrace{a_t}_{A}\ ;\\
&\underbrace{r_{t+1}\,S_{t+1}}_{E}\,
\underbrace{a_{t+1}}_{A}\ ;\ \ldots\ ;\\
&\underbrace{r_T\,S_T}_{E}\,
\underbrace{a_T}_{A}.
\end{aligned}
$$

[The semicolons stand for **dotted vertical separators drawn on the page**; they
are not literal semicolons in the handwriting. The diagram uses braces labeled
**E** below reward–state pairs and **A** below actions. A larger brace runs from
the block at $t$ through the terminal block. The terminal $a_T$ is crossed out,
with the adjacent annotation **no action**.]

Below the larger brace:

> $\tau_{t:T}$ $\leftarrow$ example of manipulation.

[The trajectory symbol has a broad handwritten top stroke. No separate tilde is
asserted for these trajectory labels. The later prose explicitly discusses a
tilde, but its definition is not visible in this preview.]

### Environment transition probability

> for env prob/transition prob:

$$
p_E\bigl(r_{t+1},S_{t+1}\mid S_t,a_t\bigr)
$$

[The leading probability glyph is handwritten with a long stem; its capitalization
is not entirely clear. It is rendered as $p_E$ here, while preserving the visible
argument order: successor reward, successor state, current state, current action.]

Beside this line:

> nearly same as SB, except I personally
> don't like the $r',s'$ makes ppl lazy
> to think about time steps.

### Cropped bottom fragment

> here it would be good to explain my $\sim$ tilde notation,

The next line is cut through by the image boundary. Visible fragments include
**for**, a quoted phrase beginning **time**, **samples**, **vs**, and
**samples that come**. The complete wording and intended distinction are
**[unclear; cropped]**. No continuation is reconstructed.

## Interpretation — editorial, separate from the transcription

This preview can support an author-grounded opening about notation and timing:

1. **Purpose of the notes.** The author distinguishes recording definitions from
   journaling or working through thoughts.
2. **A unified notation.** The author begins from SB notation and names a unified
   BMG-SB-H convention. In this repository, SB refers to Sutton and Barto; the
   preview itself does not spell out the initials.
3. **Initial rewards and initial conditions.** The author considers keeping an
   initial reward visible, records a zero convention, and gives reasons related
   to consistent reward–state blocks and finite trajectories. The preview does
   not establish that any proposed simplification is mathematically valid.
4. **Who generates each part of a trajectory.** The diagram alternates blocks
   labeled E and A, marks the terminal action as absent, and illustrates a
   trajectory suffix. Interpreting E as environment and A as agent is consistent
   with the nearby transition-probability wording and the repository convention.
5. **Explicit time indices.** The kernel uses $t$ and $t+1$, and the adjacent prose
   criticizes primed notation for hiding time-step reasoning.
6. **A definition still missing from the available material.** The visible final
   request is to explain a tilde notation. Its meaning must be recovered from the
   complete note or another actual author source before drafting that explanation.

These are editorial observations, not additional words attributed to Brando. A
textbook draft should retain a source locator for each of them and distinguish
author statements, transcription uncertainties and any later mathematical
verification or correction.

## Unresolved readings and source limitations

| Locator | Unresolved item | Treatment |
| --- | --- | --- |
| P1, first-reward sentence | "his" versus "this" | Keep `[unclear]`; do not infer intent from grammar. |
| P1, point 1 | Word after "first reward" | Keep `[unclear]`. |
| P1, point 2 | Superscript on the action symbol | Keep the uncertainty visible; do not choose a policy or optimality convention. |
| P1, point 3 | Phrase after $T=\lvert\tau\rvert\ne\infty$ and word before "does matter" | Preserve the legible surrounding text only. |
| P1, left annotation | Exact intended Python-style endpoint convention | Record the wording without imposing a convention. |
| P1, transition kernel | Capitalization of the leading probability symbol | Explain the transcription choice explicitly. |
| P1, bottom | Tilde definition and continuation | Cropped; await the complete source. |
| Complete note | Remaining pages, page count, original native file and PDF | Unavailable from this preview; not transcribed or verified. |
