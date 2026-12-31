# Tutorial checkpoint · 12-30-2026

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/09_one_reward_tutorial_start_30Dec2026/CKPT_tutorial.md)**

**TLDR** As of 12-30-2026 Codex owns assembly, verification and the completion notice.

## Goal
Publish one continuous reading path with the two sources of credit exposed.
## What ran
Synchronized main at eb5d108. Local CPU only for short document and arithmetic checks, within the 90-minute wrapper. No cluster or paid calls.
## Results
See [results](results.md).
## Stuck / blocked
No blocker for assembly. Record 06 awaits its original export.
## Next steps
Verify existing readers and implement the frozen plan.
## Brando to-do
None for this build.
## Log
12-30-2026 21:26 CST — Inspected the previous verdict. Defined the plan before new checks.

12-30-2026 21:28 CST — Plan 43a7a85 on main. Original manifests and 33/33 tests passed. Exact check 27/27. Next build the reading path.

12-30-2026 21:34 CST — Arithmetic at 628ca53. Tutorial assembled. Verified all 203 internal links, 21 bookmarks and three negative controls. Report built with 9 records. Next run full checks and one read-only Stanford Claude review.

12-30-2026 21:36 CST — Clean staged build and examples passed. Tests 37/37. Stanford Claude enterprise subscription authenticated, configured Opus 5.5 at xhigh for one read-only Light QA pass. No research model calls or live cluster jobs.

12-30-2026 21:43 CST — Stanford Claude Opus 5.5 reached its five-hour limit before a verdict on fc744eb. No completed review. Use the requested Grok 4.7 High fallback once. A post-build check exposed stale hashes after regenerating the source editions. Rebuild the tutorial last. Confirmed with pypdf 5.9.0, 6.4.1 and 7.4.2.
