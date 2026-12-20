## Scientific question (locked)

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/02_anarres_reset_start_20Dec2026/PROTOCOL.md)**

**TLDR** Does changing a training quadrant in the released Anarres OpenR1-Math study alter $p_E(r_0,s_0)$, $p_E(r_{t+1},s_{t+1}\mid a_t,s_t)$, or both?

This is a retrospective audit. The question stays fixed across revisions of the analysis. The study authors had already released their results.

## Unit of comparison

Within each of four model sizes (1.7B, 4B, 8B and 14B) and two seeds (9001 and 9002), compare all four combinations of high or low mixed-group frequency and high or low admission. Treat the starting model, action interface and grader as controls. Use the [pinned study](https://github.com/brando90/anarres/tree/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility).

## Procedure

1. Match all 32 YAML files by scale, seed and quadrant. Compare every declared field within each block after parsing the YAML. Record differences in the input file separately from differences in output directories and run names. Flag unexpected changes for review. Check the configured processor, verifier, input keys and output keys.
2. Trace one fixed pair $(x,y^\star)$ from the [row selector](https://github.com/brando90/anarres/blob/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility/scripts/select_v4_abc_cells.py#L87-L99) for 1.7B and 4B through the [processor](https://github.com/NVIDIA-NeMo/RL/blob/5fb588932bf835506a8a5bac01de4f8c7ab0a065/nemo_rl/data/processors.py#L446-L470) and [environment step](https://github.com/NVIDIA-NeMo/RL/blob/5fb588932bf835506a8a5bac01de4f8c7ab0a065/nemo_rl/environments/math_environment.py#L438-L506). Include the hidden key in the state. Ask whether replaying the same completed response on the same pair changes the grading rule.
3. Read the [4B summary](https://github.com/brando90/anarres/blob/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility/results/mechanism/prerl_rho_h.csv#L10-L13). Check 256 groups and eight responses per group in each quadrant. Convert mixed-group rates to integer counts. Report accuracy and admission as percentages of responses.
4. Interpret only the declared configuration differences and the code path examined. The [script](expt_v1/audit.py) performs steps 1 and 3. Steps 2 and 4 require a source review. Record changes to the question or comparison in a subsequent version.

## Decision rule

If only the rows change and replay uses the same outcome rule, locate the intervention at reset. If the same state and action can have a different conditional outcome distribution under a different rule, report a kernel change. A change in observed mean reward alone cannot decide between them.
