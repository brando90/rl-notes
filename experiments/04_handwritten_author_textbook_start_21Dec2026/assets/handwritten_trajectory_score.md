# N3 · From a trajectory score to the reward routine

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/assets/handwritten_trajectory_score.md>

**TLDR:** The notebook page contains the two boxed policy-gradient steps L5 and L6, an agent–environment sketch and a blue clarification about the state retained by a reward routine. The last line expands a mean reward from the joint law.

As of 12-21-2026.

[Original JPEG](handwritten_trajectory_score.jpeg) · [Two-photo request](../expt_v2/prompts/01_notation_photos.md) · [Edited readings](../source_map.md)

Brando Miranda supplied `IMG_0045.jpeg` on 12-21-2026. The unnumbered notebook page is N3:P1. Writing date unknown. Dimensions are 1152 × 1536, file size 756,140 bytes. See [manifest](../source_manifest.json) for the digest. This is a visual reading of the notebook. Brackets flag uncertainty or describe layout. The notebook sits over other sheets. The print on them belongs to its respective authors.

## N3:P1:L5 · Top of the notebook in black

$$
V(\theta)=J(\theta)=\mathbb E_{\tau\sim p_{E,\theta}(\cdot)}[R(\tau)]
\qquad
\nabla_\theta\log p_{E,\theta}(\tau)
$$

$$
\nabla_\theta V(\theta)
=\nabla_\theta\sum_\tau p_{E,\theta}(\tau)R(\tau)
=\sum_\tau\frac{\nabla_\theta p_{E,\theta}(\tau)}
                  {p_{E,\theta}(\tau)}p_{E,\theta}(\tau)R(\tau)
$$

[Box, left edge close to the page boundary. The log glyph resembles “lg” or “log”.]

$$
\nabla J=\mathbb E_{\tau\sim p_{E,\theta}(\cdot)}
 [\nabla_\theta\lg p_{E,\theta}(\tau) R(\tau)]\ \longrightarrow\ \mathrm{L5}
$$

## N3:P1:L6 · Cancellation and second box

$$
\nabla J=\mathbb E_\tau\left[
 \nabla_\theta\sum_t \lg p_E(r_t,s_t\mid a_{t-1},s_{t-1})
 +\lg\pi_\theta(a_t\mid s_t)\ \text{[inked out]}\ (R(\tau))\right]
$$

[Diagonal stroke across the environment term leading to “0”. Grouping around the sum is indistinct. The following line has an inked-out patch before the summation.]

$$
\nabla J=\mathbb E_\tau\left[
 \sum_t\nabla_\theta\lg\pi_\theta(a_t\mid s_t)\ R(\tau)\right]
$$

[Short trace between the lines. Approximately $\tau$ [crossed initial symbol] $s_0\,a_0\mid r_1\,s_1\,a_1\mid\cdots\mid r_{[?]}\,s_{[?]}$ [last action struck through]. Dotted separators are visible. Some subscripts near the right are unclear.]

$$
\nabla J=\mathbb E_{\tau\sim p_{E,\theta}(\cdot)}\left[
 \left(\sum_{t=0}^{|\tau|-1}\nabla_\theta\lg\pi_\theta(a_t\mid s_t)\right)
 \cdot\left(\sum_{t'=1}^{|\tau|}r_{t'}\right)\right]
 \longrightarrow\mathrm{L6}
$$

[An inked-out term follows the left sum sign. A small mark follows the policy factor. An arrow at the reward sum points toward $R(s_{t'},a_{t'})$ or similar. The prime marks are uncertain. No discount factor is visible.]

## N3:P1:loop · Black text and figure

> I like to use Sutton Barto (style) (SB) notation.

$$
p_E(s_t,r_t\mid a_{t-1},s_{t-1})=\text{env dist. / distribution}
\qquad
\pi_\theta(a_t\mid s_t)=\text{policy}.
$$

> [arrow left] unified notation :)
>
> note: $p(r_0,s_0\mid a_{-1},s_{-1})=p(r_0,s_0)$
>
> [arrow] so that’s unified.

[Blue “fig 1” with a circled 1. The loop includes a smiling agent next to $\pi_\theta(\cdot\mid\cdot)$, a circle labeled “RL algorithm” with a cramped word below, and a rectangle “Env E” with $p_E(\cdot,\cdot\mid\cdot,\cdot)$ underneath. State $S_t$ enters the agent and $A_t$ heads to the environment. The return lines read $R_{t+1}$ and $S_{t+1}$. Blue arrows refer back to the state and reward labels. The left-margin blue text and initials are unclear.]

## N3:P1:routine · Blue addition

> More clarification on notation for R’s. Assume it’s a function of both $s_t,a_t$.
>
> In my unified SB notation (BMG-RL notation):

[The initials in parentheses are crowded. A brace after $R(s_t,a_t)=$ runs down the left of these lines.]

$$
(S_t,R_t)\sim p(r_t,s_t\mid s_{t-1},a_{t-1})
$$

> return $R_t$, but keep “secretly”/implied the state as
> in figure fig [circled 1], as a global variable cuz we
> are sampling them from joint but conditioned on $s_t,a_t$.

[The order in the draw and the change of time index are both visible. The word “return” and “global variable” are underlined. A curved line points toward the state in the figure.]

## N3:P1:mean · Bottom in black

> The Hamid’s notation is: (Similar [unclear] but it’s a real stateless distribution, which
> in that case it’s nicer cuz no global vars but it’s less general than a joint [unclear].

[First equality boxed. The reward subscript and some conditioning letters are faint. The mean is written using R again.]

$$
\begin{aligned}
R(s_t,a_t)
&=\mathbb E_{r\sim p(r\mid s_t,a_t)}[R\mid S_t=s_t,A_t=a_t]\\
&=\sum_r r\,p(r\mid s_t,a_t)
 =\sum_r r\sum_{s_{t+1}}p(r,s_{t+1}\mid s_t,a_t).
\end{aligned}
$$

## N3:P1:margin · Visible fragments on the sheet underneath

[Selected legible handwritten fragments only. The notebook occludes most of this sheet and the right edge is cut off. The printed text is outside this transcription.]

A second loop and a two-step trace are partly visible. Readable fragments include $a_t$, $R(s_t,a_t)=r_{t+1}$, $1+1=2$ [left of equals sign uncertain], $G=r_1+r_2$, $G=R(s_0,a_0)+R(s_1,a_1)$ [right edge cut], braces labeled $r_1,r_2$, “expectation” and $p(r_{t+1}\mid s_{t-1},a_{t-1}\ldots)$ [indices uncertain]. The highlighted equality is followed by a question mark. These fragments do not establish a definition or an attribution to the printed author.
