# 11 · Joint policy change under partial recording · 01-01-2027

Can a policy choose a useful lemma more often while its recorded pass
rate falls? Yes. In the [worked example](worked-note.pdf), selection
rises from 1/2 to 3/4 while the probability of a correct application
falls from 1/2 to 1/4. Passes per recorded grade fall from 2/7 to 6/23.

The [derivation](worked-note.tex) also shows when the two denominators
give opposite conclusions. In the same model, changing the final
application probability to 3/10 makes passes per start fall from 1/4
to 9/40 while passes per recorded grade rise from 2/7 to 18/59.
These probabilities come from a synthetic model with half of failed
applications recorded.

[Protocol](PROTOCOL.md) · [Results and PDF build](results.md) ·
[Original request](expt_v1/prompts/00_wave6.md) · [Reproduction prompt](expt_v1/cc.md)

Run the [exact verifier](expt_v1/verify.py) from the repository root.

```sh
python3 -B experiments/11_joint_policy_recording_start_01Jan2027/expt_v1/verify.py
```

The [separate reader walkthrough](../10_recording_rule_transfer_start_31Dec2026/PROTOCOL.md)
remains unmeasured.
