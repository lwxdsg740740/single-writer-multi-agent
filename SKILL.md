---
name: single-writer-multi-agent
description: Run multi-agent work as one orchestrator (sole writer) + read-only cross-vendor checker + deterministic checks, with hash-chained dispatch receipts and monthly collaboration metrics. Use when delegating subtasks to subagents or external models, when a decision item or milestone needs independent review, or when setting up a human+agents workflow for research, specs, or memory governance. Do not use for parallel-writer code swarms or cross-organisation agent federation.
---

# Single-Writer Multi-Agent Workflow

## Roles

- **Orchestrator (you):** sole writer to the source of truth. Plans, dispatches, adjudicates checker findings against full context, writes all receipts.
- **Workers:** subagents that research or draft in their own scratch space. They never write final artifacts.
- **Checker:** a *different vendor's* frontier model, read-only, no decision rights. It reviews frozen artifacts in a clean context (no working transcript).
- **Human:** decides one item at a time; blind-audits 20–30 raw records at major gates.

## On every dispatch

1. Save the brief to a file; note its sha256.
2. State a budget and stop condition in the brief (max calls/tokens/time, what "done" looks like, "stop and report if X is not found").
3. When it returns, append a receipt with `templates/receipt.py` (or the same JSONL schema by hand): dispatch id, executor {type, model, tier}, brief hash, input/output file hashes, cost or `null` (never estimate), termination reason (`completed` / `budget_exhausted` / `stuck_or_loop` / `failed` / `denied_empty` / `cancelled_by_user`).
4. Human decisions and corrections are appended later as `decision_update` / `correction` rows referencing the dispatch id. Never edit an old row.

## On every review (decision item or milestone)

Run the checks in this order; do not skip or reorder:

1. **Deterministic first.** Hashes, schema/format, counts, tests, lint, link liveness, arithmetic — whichever apply; mark the rest N/A. Attach results to the review pack.
2. **Checker review.** The pack states: the artifact's exact sha256, the rubric version, the requested model tier, what is included/excluded, and what is already decided and must not be re-litigated. Record the *actual* tier from the run's receipt (a rate-limited downgrade is not a top-tier pass).
3. **Human blind audit** at major gates (existing practice; the first two steps never replace it).

### Rubric v1 (give this to the checker verbatim)

- Judge clause by clause; no overall-impression scores.
- Every finding must cite a line number, section name, or short quote. Uncited findings don't count.
- Length-neutral: length itself earns nothing.
- Missing context: say exactly what to retrieve and re-ask. Do not theorise about unseen material.
- Subjective A/B comparisons with no deterministic standard and high stakes: run twice with the order swapped, in two fresh independent sessions. Disagreement between runs = `position_unstable`; do not trust either single run.

### Disagreement and loop cap

- If you (the orchestrator) reject a checker finding, surface the disagreement and both reasons to the human in the decision item. Never silently filter.
- Revise → re-review loops: maximum 2 rounds per artifact. Round 3 escalates to the human.
- After a revision, the old verdict is void for the changed parts *and their direct dependents/cross-references*; re-review that scope, not the whole document. Frozen files are never edited in place — new version, new review.

## Monthly: score the collaboration itself

From the receipts (never from memory), update the metrics ledger:

- `checker_precision = findings_accepted / findings_total` (0 denominator → N/A)
- `both_missed_rate = (blind-audit errors missed by both orchestrator and checker) / blind-audit sample size`
- `rework_rate = dispatches with rework_of set / total dispatches`
- `cost_per_decision = monthly external spend / decisions finalised that month`, with `cost_coverage = share of dispatches with a recorded cost`

If `both_missed_rate` is positive two months in a row, root-cause it (missing rubric clause / missing context / single-model blind spot) before adding agents or rules.

## Never

- Never let two agents write the same source of truth.
- Never present a low-tier screening pass as a final-grade review.
- Never fabricate a cost, hash, or timestamp to complete a receipt — `null` is a valid value.
- Never adopt a whole multi-agent framework to get one of these mechanisms; copy the mechanism only.

## Trial rule

Any mechanism adopted from this skill starts as a trial: after 1 month or 30 dispatches (whichever first), review measured friction (receipt completion time, null-cost rate, how often each rubric clause actually fired) and keep, slim, or drop each clause. No trial clause becomes permanent by inertia.
