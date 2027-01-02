# Why the inverse Fisher? · 01-02-2027

[Full derivation and four solutions](fisher-step_01-02-2027.pdf) · [Typesetting source](fisher-step_01-02-2027.tex)

In the joint trajectory law $P_{E,\theta}$, the policy chooses $A_t$ and the fixed environment draws $(R_{t+1},S_{t+1})$. Hold the start law fixed. Let $J_{E,\theta}$ be expected discounted return, $g=\nabla_\theta J_{E,\theta}$, $u=\nabla_\theta\log\pi_\theta(a\mid s)$ and $F=\mathbb E[uu^\top]$ under normalized discounted old visits and old actions.

For smooth policies with fixed positive support, the expected squared first-order log-probability change is $\mathbb E[(u^\top\Delta)^2]=\Delta^\top F\Delta$. Both directions of Kullback–Leibler divergence start at half this quantity. For $F$ positive definite, $g\ne0$ and $\delta>0$, the optimizer of linearized gain is

$$
\Delta_*=\underset{\Delta^\top F\Delta/2\le\delta}{\arg\max}\ g^\top\Delta
=\sqrt{\frac{2\delta}{g^\top F^{-1}g}}\,F^{-1}g.
$$

A sensitive direction costs more of the budget. Its gradient component is divided by the corresponding Fisher eigenvalue. The [derivation](fisher-step_01-02-2027.pdf#page=3) covers singular matrices and redundant logits.

The exact change uses **new visits and old advantages**. With $0\le\gamma<1$, continuing discounted visits $\eta_{E,\theta'}(s)=\sum_{t\ge0}\gamma^t\Pr_{E,\theta'}(S_t=s)$ and $\mu=(1-\gamma)\eta$,

$$
J_{E,\theta'}-J_{E,\theta}
=\sum_s\eta_{E,\theta'}(s)\sum_a\pi_{\theta'}(a\mid s)A_{E,\theta}(s,a)
=\frac{\mathbb E_{s\sim\mu_{E,\theta'},a\sim\pi_{\theta'}}[A_{E,\theta}(s,a)]}{1-\gamma}.
$$

In [the two-state example](fisher-step_01-02-2027.pdf#page=5), old visits predict $+1/20$ and new visits give $-1/12$. Halving the logit step brings exact KL inside budget while return still falls. [Calculation](fisher-step_01-02-2027.pdf#page=7) · [Reproducible checks](results.md)
