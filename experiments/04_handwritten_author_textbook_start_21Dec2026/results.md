# Handwritten textbook intake results — 12-21-2026

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/results.md>

**TLDR:** The visible handwritten source has been preserved and transcribed, and the author-led writing prompt is ready. A complete Notability export remains pending; no new textbook edition has been drafted in this intake.

As of 12-21-2026. Execution status: **ACTIVE — intake milestone, fuller source pending.**

## Available source

- One original WebP preview, 864 × 1118 pixels and 145,918 bytes.
- SHA-256: `702fbda1ed7fea9f8f0dc2e940cbfcd9d11426d4fb2c6e4eb9d7e65f5a7e9af4`.
- The preview's lower edge is cropped. The full note page count is unknown.
- The sidecar preserves visible prose, mathematical notation, diagram structure, deletions and uncertain readings. It is a transcription of the preview only.

The [source manifest](source_manifest.json) records any later complete export. Retain this initial acquisition record when updating coverage.

## Prepared writing deliverables

The [runnable prompt](expt_v1/cc.md) requires an edition driven by Brando's handwritten and verified personal material, with source-to-section traceability and explicit editorial attribution. The [inventory](author_source_inventory.md) separates direct author requests, user-supplied mathematical text, annotations on third-party pages, editorial summaries and existing generated manuscript prose.

The proposed first chapter covers notation, timing and trajectory generation. Later material follows the author's existing policy-gradient and unrolling questions. The prompt preserves the current edition and requires readable PDF outputs for the new one.

## Verification and delivery

The local preview is byte-identical to the downloaded image. All 58 relative links in the experiment Markdown resolved at the intake check. `git diff --cached --check` passed, and `make check-readers` confirmed that the existing reading PDFs still match their recorded manuscript-source hashes.

Drive accepted the preview, transcription, writing prompt and source inventory in the RL project folder. Metadata readback confirmed the filenames, MIME types, restricted access and parent folder. The uploaded preview's SHA-256 matches the preserved original. GitHub publication uses an expected-parent, nonforced update and is verified against the resulting commit before the final delivery report.

No new manuscript or existing manuscript was edited. A textbook rebuild is not claimed for a source-and-prompt intake.
