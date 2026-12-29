# Add the handwritten-notes rule · 12-29-2026

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/07_handwritten_notes_model_rule_start_29Dec2026/expt_v1/cc.md>

**TLDR:** Add Brando’s standing rule that a strong model processes handwritten
RL notes, and that each original Notability PDF is committed with its
transcription.

1. Read the [model request](prompts/00_model_rule.md), the
   [PDF request](prompts/01_commit_pdfs.md), [AGENTS.md](../../../AGENTS.md)
   and [the project workflow](../../../CLAUDE.md#project-workflow). Start on
   current `main` and preserve concurrent edits.
2. Put the full rule in [Handwritten notes](../../../AGENTS.md#handwritten-notes).
   Require Grok 4.7 or higher at high reasoning effort, or an equally capable
   agent. A lightweight chat assistant may capture pages and hand them off.
   It must not transcribe or interpret them.
3. Require each original Notability PDF, plus captured page images, in the
   experiment’s `assets/` with a same-name Markdown transcription by that
   strong model, linked from the request. Follow
   [Notability intake](../../../AGENTS.md#notability-intake). These notes are
   Brando’s own work and may be committed. Keep third-party PDFs outside Git.
4. Point [CLAUDE.md](../../../CLAUDE.md#project-workflow) and
   [the Cursor rule](../../../.cursor/rules/handwritten-notes.mdc) at that
   section. Keep PPO and GRPO author-led.
5. Run `make check`. Record the rule text and checks in [results](../results.md).
   Push to `main` without force.
