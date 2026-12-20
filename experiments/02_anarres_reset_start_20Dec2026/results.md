# What changes in the OpenR1-Math comparison?

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/02_anarres_reset_start_20Dec2026/results.md)**

**TLDR** In each of the eight fixed-size, fixed-seed comparisons, the only varying input is the training file. The problem and hidden key enter at reset. Replaying the same completed response on the same row calls the same verifier.

## Configuration audit

The [checker](expt_v1/audit.py) read 32 [released configurations](https://github.com/brando90/anarres/tree/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility/configs) and the [probe CSV](https://github.com/brando90/anarres/blob/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility/results/mechanism/prerl_rho_h.csv#L10-L13). All eight blocks had the same four varying fields. Compare the 4B seed 9001 [high-mixed](https://github.com/brando90/anarres/blob/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility/configs/1p7b_4b/4b_high_mixed_high_adm_seed9001_v4_256x2pass.yaml#L89-L113) and [low-mixed](https://github.com/brando90/anarres/blob/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility/configs/1p7b_4b/4b_low_mixed_high_adm_seed9001_v4_256x2pass.yaml#L89-L113) configurations.

| Field | Meaning |
| --- | --- |
| `data.train.data_path` | Selects the rows from which training starts |
| `checkpointing.checkpoint_dir` | Selects where checkpoints are saved |
| `logger.log_dir` | Selects the log directory |
| `logger.wandb.name` | Names the run |

The [upstream audit](https://github.com/brando90/anarres/blob/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility/scripts/audit_study.py#L34-L48) specifies 256 distinct example IDs per cell, disjoint within each scale. Our configuration check does not inspect the training rows or resolve runtime overrides. The declared processor is `math_hf_data_processor` and the grader is `hf_math_verify` throughout.

## Where the key goes

Let $c$ be the quadrant, $z=(x,y^\star)$ the selected row and $d_c(z)$ the mass of that row at a uniformly chosen position in a shuffled pass. With the token prefix initially empty, $S_0=(x,y^\star,\varnothing)$. The [processor](https://github.com/NVIDIA-NeMo/RL/blob/5fb588932bf835506a8a5bac01de4f8c7ab0a065/nemo_rl/data/processors.py#L446-L470) formats the question $x$ for the model and puts $y^\star$ in the environment metadata. The [grader](https://github.com/NVIDIA-NeMo/RL/blob/5fb588932bf835506a8a5bac01de4f8c7ab0a065/nemo_rl/environments/math_environment.py#L438-L506) compares the full response $a$ against this key and ends the episode.

At the whole-response level, write $\Pi_\theta(a\mid x)$ for the policy and $b(a,y^\star)$ for the grade of an ordinary completed answer. For that path,

$$
P_{E_c,\theta}(\tau)
= \underbrace{d_c(z)}_{p_{E_c}(0,s_0)}
  \,\Pi_\theta(a\mid x)
  \underbrace{\mathbf{1}\{r_1=b(a,y^\star)\}}_{p_{E_c}(r_1,\perp\mid a,s_0)}.
$$

Only the first factor changes directly with $c$. Different rows can induce different action probabilities and grades. The policy can also change after training. Holding the row and the answer fixed separates both effects from a change to the grader itself.

## Published 4B probe

| Mixed frequency | Admission level | Accuracy | Mixed groups | Admission rate |
| --- | --- | ---: | ---: | ---: |
| High | High | 31.01% | 219/256 | 60.99% |
| High | Low | 28.37% | 214/256 | 36.57% |
| Low | High | 30.71% | 37/256 | 61.82% |
| Low | Low | 30.08% | 31/256 | 34.03% |

A group is mixed when its eight responses include both success and failure. The two high-admission quadrants differ by **182 mixed groups** despite nearly equal accuracy across 2,048 responses each. The table summarizes the released probe before training. It cannot establish how much either model learned.
