# Write the notation chapter from the complete note and both photos

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/expt_v3/cc.md>

**TLDR:** Start from Brando’s discussion of a real observation and a variable inside a sum. Reconstruct his active-recall exercise and let the reader test the same notation in a simulator and in L5 and L6. Use every written page of the export.

As of 12-21-2026.

Write the first chapter of Brando Miranda’s author-led RL textbook. Follow [the edition brief](../expt_v1/cc.md) and execute the [two-photo assignment](../expt_v2/cc.md), with the following source update. The scope of this pass is Chapter 0. Read the [four-page Notability PDF, two original JPEGs and paired transcriptions](prompts/00_notability_export.md) before consulting the edited text. Keep the earlier preview as historical evidence. Prefer N1F for the content that crosses page breaks.

1. Make the chapter optional for a reader who can already reconstruct the notation. Open with the two-action path. Explain why Brando pairs rewards with arriving states, writes explicit indices and keeps the reset slot. Show exactly what belongs in the first and final blocks.
2. Use the observation example from pages 1–2. Put the tilde on the state actually seen. Hold it fixed while the action ranges over the policy’s support. Explain the roles of an uppercase random variable, a recorded value and a dummy index. Demonstrate the difference between evaluating a given policy and taking a greedy action. Identify which policy dependencies remain in the action value.
3. Keep the lined-page questions, the five prior exercise keys, the simulator example, L5, L6 and the three related exercises. Add a compact notation table and Brando’s four-step exercise from pages 3–4. Preserve the sequence of filling the dots, drawing from memory, averaging one, and computing the state marginal. Distinguish a column mass from a normalized expectation and a conditional transition from the time-indexed state distribution. Use the same example to compute both. Mark unclear superscripts explicitly in the transcription. No new meaning should be assigned to them without evidence.
4. Include the author’s invitation to write an explanation from memory in the reader’s own words. Add a bracket at the end of each exercise describing when to revisit it. Keep mechanical answers together in the last part. Use the author’s actual questions and distinctive phrases with precise attribution. Label editorial proofs, conventions, example choices and corrections in the [source map](../source_map.md).
5. Execute [verification](../expt_v2/verify.md). Also check the action average against the maximum, propagate the initial state distribution one step, verify the number of PDF pages in the export and follow each exercise link in both directions. Record outcomes in [results](../results.md). Publish the chapter PDF beside its editable source, link it from the reading index and keep the experiment’s prompts, original files and transcriptions together on GitHub and in the Drive packet.

TL;DR: Let an observed state, a summed action and a sampled transition carry the explanation. End with Brando’s recall challenge and all worked answers, and verify the actual reading copy.
