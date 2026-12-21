# N1F · Note Dec 21, 2026 · Four-page transcription

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/assets/2026-12-21_notability_rl_notation.md>

**TLDR:** The complete written note explains why the author keeps a reset slot, marks observed states with a tilde and distinguishes an action inside a sum from one actually taken. It asks for an optional notation chapter, a table and a four-step active-recall exercise.

As of 12-21-2026.

[Original PDF](2026-12-21_notability_rl_notation.pdf) · [Request and attachments](../expt_v3/prompts/00_notability_export.md) · [Earlier preview only](2026-12-21_notability_rl_notation_preview.md) · [Editorial corrections](../source_map.md)

Brando Miranda, *Note Dec 21, 2026*. Exported through Notability’s PDF command on 12-21-2026. The editor showed five canvases. The fifth was visibly blank. The export contains four written US Letter pages, 1,785,132 bytes. The [manifest](../source_manifest.json) records the browser download name and checksum. The PDF is unmodified. Where a written line crosses a page break, the text on both sides is read together. The original colors and arrows are described in brackets. Abbreviations and the writer’s different argument orders are preserved. An uncertain reading stays in brackets.

## N1F:P1 · Definitions and the trajectory

[Black. The words “mostly”, “trying” and “unified” are interlinear additions.]

> The goal of this notes is more of definition rather than “journaling” or “thinking”.
>
> I like the SB notation [insert “mostly”], so we are [insert “trying”] to use my [insert “unified”] BMG-SB-H notation.

[Blue. A short $\tau_{0:T}=$ starts with a crossed-out reward beside $s_0$, an E brace and $a_0\ldots$. A long arrow leads to the main diagram.]

> SB doesn’t put [his/this?] first reward. Personally I would have included it. Why?
>
> 1) the first reward [likely?] makes little difference in the long term.
>
> 2) Makes notation more consistent eg if the env transition gives both, then “always” generating both makes more sense/consistency, especially if it (likely makes no big diff in what $a^{[?]}$ you’d choose).
>
> 3) where you start off likely matters in practice, cuz $T=|\tau|\ne\infty$ ever really [uncertain] + starting on “fire”/ocean for a helicopter [eg flying?] does matter.

[Diagonal note at left.]

> from python I now liked the exclusive or whatever notation.
>
> set to zero ala SB.

[Trajectory. Vertical bars here represent dotted dividers. Both $r_0$ and $a_T$ are crossed out on the page. A zero is written above the former and “no action” beside the latter. State letters here are reproduced as lowercase where case is ambiguous.]

$$
\begin{aligned}
\tau_{0:T}={}&\underbrace{r_0s_0}_{E}\underbrace{a_0}_{A}\mid
 \underbrace{r_1s_1}_{E}\underbrace{a_1}_{A}\mid\ldots\mid\\
 &\underbrace{r_ts_t}_{E}\underbrace{a_t}_{A}\mid
 \underbrace{r_{t+1}s_{t+1}}_{E}\underbrace{a_{t+1}}_{A}
 \mid\ldots\mid\underbrace{r_Ts_T}_{E}\underbrace{a_T}_{A}.
\end{aligned}
$$

[A second brace spans the block at $t$ through the end.]

> $\tau_{t:T}$ ← example of manipulation.
>
> for env prob/transition prob:

$$
p_E(r_{t+1},S_{t+1}\mid S_t,a_t)
$$

> nearly same as SB, except I personally don’t like the $r',s'$ makes ppl lazy to think about time steps.

## N1F:P1–P2 · Tilde, action average and greedy choice

[Blue. The first sentence crosses the page boundary. “true” appears above “samples”.]

> here it would be good to explain my $\sim$ tilde notation, for “true observations”/[true] samples vs samples that come from Expectation eg

$$
\sum_{a_t\in\mathcal A(\tilde s_t)}
\pi_\theta(a_t\mid\tilde s_t)\,q_{\pi_\theta}(\tilde s_t,a_t)
=V_{\pi_\theta}(\tilde s_t)
$$

[Arrow to the action.]

> This one is a pretended [RV?], since it’s part of the

$$
\sum_{a_t\in\mathcal A(\tilde s_t)}
\pi_\theta(a_t\mid\tilde s_t)
=\mathbb E_{A_t\mid\tilde s_t}[\ \cdot\ ]
$$

[The left is written as a sum with weights and the right has an open argument. An arrow to the state at right reads as follows.]

> likely, maybe or at least I like to think of it as an actual/true sample from reality. At least for $\tilde s_0$.
>
> note: I really like putting $a_t\mid s_t$ since thy match in the notation for time step. Action @ $s_t$.
>
> so random variables are capitals: $A_t,S_t,R_t,$ [trajectory glyph with range $t:t'$?] etc.

[An arrow from $Q_{\pi_\theta}(\cdot,\cdot),V_{\pi_\theta}(\cdot)$ points back toward the capitals. “sample” is inserted over the next line.]

> “Expectation [sample] variables” $: a_t,s_t,r_t,$ [trajectory glyph] $,q_{\pi_\theta}(s_t,a_t), V_{\pi_\theta}(s_t,a_t)$
>
> Note: for optimal policies we often do maxes/greedy & “replace” the expectation for that:

$$
\mathbb E_{A_t\mid s_t}[Q_{\pi_\theta}(s_t,A_t)]
\ \longrightarrow\
\max_{a_t^{*}\in\mathcal A(s_t)}[Q_{\pi_\theta}(s_t,A_t)]
$$

[The action at the maximum has a heavy mark. The right-hand argument looks uppercase. The nearby arrow reads approximately “dropping dependence of dist[ri]b. to $\pi_\theta(a_t\mid s_t)$”.]

## N1F:P2–P3 · Table and practice

[Blue across the break.]

> We want a “table” like Sutton Barto has and a optional Chapter explaining this notation with these comments I’ve made.

[Black. The word “your” is underlined. A face and a wink follow it.]

> Telling the reader too that practicing writing down this notation from memory, not looking at anything, repeatedly is important. eg every morning, eventually each time takes less & less time to (active) recall. eg recall my explanations. Make your own & recall them. Write them on the textbook. Make it your textbook. [wink]
>
> We can also write exercise for you too:

## N1F:P3–P4 · Exercise 1

[Red note above the number, “in real .tex, .pdf. This can change of course.” The superscript on the third state symbol is indistinct.]

> Exercise 1: a) Step 1: recall $p_E(\cdot,\cdot\mid\cdot,\cdot)$, fill dots & put the different $\tilde s_t,s_t,s_t^{[?]},S_t$’s etc.
>
> b) Step 2: Draw RL SB-BMG-H from memory (active recall).
>
> c) Step 3: Compute

$$
\mathbb E_{R_{t+1}\mid s_{[?]},\,r_{[?]}\sim p_E(\cdot)}[1].
$$

[Subscript after the bar is cramped and uncertain. The next sentence runs over the page break.]

> What is the single dot (in an MDP/“RL”). What is the name of the quantity?
>
> d) Step 4: Compute marginal dist of states for an MDP.
>
> [arrow] hint: see step c)

[The rest of exported page 4 is blank apart from the dot grid. The lined page N2 helps interpret part (c). The chapter tests both readings separately.]
