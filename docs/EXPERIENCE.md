# Field notes: what actually happened

One operator, one orchestrator agent, one cross-vendor checker (a frontier model from a different vendor, driven over CLI), daily use from Dec 2026 across research design, a formal spec project, and data experiments. Numbers below are from our own logs; treat them as one setup's experience, not a benchmark.

## What the checker caught that the orchestrator didn't

- **A reversed formula in this very workflow's draft.** The metrics section defined checker precision as `total / accepted`. The checker flagged it as a hard error (it is the reciprocal, and it divides by zero when nothing is accepted). Fixed before the spec froze. This is the strongest argument we have for the loop: the error was in the *quality-assurance document itself*.
- **A lifecycle paradox in the receipt design.** The draft required a dispatch row to reference the checker's verdict and the human's final decision — at dispatch time, neither exists yet, and append-only rows can't be edited later. The fix (three row types, decisions appended as updates) came from the checker.
- **Two real drifts in one evening** when the check-everything rule was first adopted: a conclusion graded stronger than its evidence, and a qualifier from an already-decided item silently dropped in a summary. Both fixed before the report reached the human.
- **Stale numbers in an outbound context pack**: a pack sent to an external reviewer carried a superseded cost figure and a wrong personal fact (a year-of-study). Now a pre-send rule: verify every load-bearing fact in a pack against current memory, and let the checker hunt specifically for drift, not just logic.

## What we got wrong first

- **Reporting process state as results.** An experiment was reported as "640/800 usable" because the process was running; the audited count was 500/800 (the gap was error records). Rule since: status is only ever reported from verified output, never from "the job started".
- **Misreading a deferral.** "Not tonight" was recorded as "parked until re-raised", and the item vanished from the queue. The human corrected it the same night. Rule since: record deferrals at the weakest strength the words support (skip ≠ park ≠ close).
- **Empty checker runs blamed on the platform.** A quarter of historical checker runs returned success with an empty response. Root cause, found by inspecting the run envelopes: the checker model itself invoked a shell tool that wasn't on the headless allowlist, got auto-denied, and ended the run. Fix: briefs either forbid tool use and inline the material, or mandate the read tool explicitly — and every run's response is checked non-empty before it counts. (Canary after the fix: two test runs, 9s and 10s, both non-empty.)
- **Assuming a second local copy of the checker would "just sync".** A desktop copy of the same CLI shares the account quota and nothing else — no sessions, no files. It became a manual local sidekick by explicit decision; the VM copy stays the executor of record.

## What it costs

- A high-tier checker review of a long spec runs to a noticeable slice of a weekly quota (one long review ≈ 11% of a weekly pool in our setup). Budget for it: checks on frozen/decision material are worth it; routine lookups are not checker work.
- The human's time is the scarcest resource: ~1–2 hours/week of decisions. Hence M=1 — execution parallelises freely, decisions never do.

## What we'd tell someone copying this

1. Start with rules 1–3 (one writer, cross-vendor read-only checker, deterministic first). They cost nothing and catch most of it.
2. Add receipts only when you notice you can't reconstruct "who produced this, from what, at what cost" — that's the moment they pay for themselves.
3. Count both-missed from day one if you blind-audit at all. It's the only number that tells you whether the whole apparatus works.
4. Give every mechanism an exit date. Workflow rules accumulate like sediment; the trial clause is the only reason this document is short.
