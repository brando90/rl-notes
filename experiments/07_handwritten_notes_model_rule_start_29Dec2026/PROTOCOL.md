# 07 · Who may process handwritten notes?

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/07_handwritten_notes_model_rule_start_29Dec2026/PROTOCOL.md)**

**TLDR** Record Brando’s standing instruction that a strong model processes
handwritten RL notes, and that each original Notability PDF is committed with
its transcription.

Date: 12-29-2026.

## Question and scope

Can every agent that works on this repository follow one short rule: a strong
model reads, transcribes and interprets Brando’s handwritten notes, a
lightweight chat assistant may only capture and hand off the pages, and each
original Notability PDF is stored with that transcription?

This record covers the instruction change. It does not transcribe a new note
or edit either textbook edition. Experiment 06 remains the record for the
12-28-2026 REINFORCE note.

## Checks

1. Put the full rule in [AGENTS.md](../../AGENTS.md#handwritten-notes). Keep
   [CLAUDE.md](../../CLAUDE.md#project-workflow) and the
   [Cursor rule](../../.cursor/rules/handwritten-notes.mdc) as short pointers.
2. Keep [Notability intake](../../AGENTS.md#notability-intake) as the owner of
   PDF storage. Name the strong model at the transcription step.
3. Keep PPO and GRPO author-led.
4. Run `make check`. Record the outcome in [results](results.md).
