# Single-Writer Multi-Agent: an orchestrator–checker workflow that survives contact with reality

A field-tested collaboration pattern for **one human + one orchestrator agent + a cross-vendor checker model**, built for research, spec design, and memory governance — not for parallel code swarms.

> Status: honest draft, in production use by its author since Dec 2026. The receipt/metrics layer is in a **trial period (1 month or 30 dispatches)** and may be slimmed down based on measured friction. Nothing here is a framework. It is a set of small mechanisms you can copy into whatever agent setup you already run.

## The shape

```
                 ┌────────────────────────────────────────────┐
                 │  HUMAN — decides, one item at a time (M=1) │
                 │  blind-audits 20–30 raw records at gates   │
                 └───────────────▲───────────────┬────────────┘
                                 │ decisions     │ audited results
                 ┌───────────────┴───────────────▼────────────┐
                 │  ORCHESTRATOR — the only writer            │
                 │  holds the source of truth (files), plans, │
                 │  dispatches, filters checker findings,     │
                 │  writes every receipt                      │
                 └───▲───────────────▲───────────────▲────────┘
                     │ briefs        │ frozen artifact│ receipts
              ┌──────┴─────┐  ┌──────┴──────┐  ┌──────┴─────────┐
              │  WORKERS   │  │   CHECKER   │  │ DETERMINISTIC  │
              │ subagents, │  │ other-vendor│  │ scripts: hash, │
              │ read/write │  │ model, read-│  │ schema, tests, │
              │ own scratch│  │ only, clean │  │ counts, lint   │
              └────────────┘  │ context     │  └────────────────┘
                              └─────────────┘
```

Five rules do most of the work:

1. **One writer.** Only the orchestrator writes to the source of truth (memory, specs, final documents). Workers write only their own scratch/worktree; the checker never writes at all. Parallel writers are the pattern that keeps failing in the literature — and in our own early experiments.
2. **The checker is a different vendor's model, read-only, and sees a clean frozen artifact** — not the orchestrator's working transcript. Same-model "debate panels" are one opinion echoed: role-prompted copies of one model show rationale cosine similarity ≈ 0.888 (representational collapse). A cross-vendor reviewer removes self-preference bias by construction.
3. **Deterministic checks run before the LLM checker.** Hashes, schemas, counts, tests, and arithmetic are settled by scripts — free, unbiased, reproducible. The LLM judge only judges what determinism cannot.
4. **The human queue is one item (M=1), and major gates cost a "blind-draw tax":** the human personally spot-checks 20–30 *raw* records, not the agent's summary. This audits both the orchestrator *and* the checker.
5. **Every dispatch leaves a receipt.** Hash-chained, append-only, written by the orchestrator alone — including checker runs and human decisions, which arrive later as separate `decision_update` rows, never by editing history.

## Why not a swarm / a framework?

Controlled evidence (Dec 2026 survey, sources in [docs/EVIDENCE.md](docs/EVIDENCE.md)):

- Multi-agent fan-out costs roughly **15×** the tokens of a chat baseline (Anthropic's production research system, vendor-reported).
- In a 180-configuration scaling study, **every** multi-agent variant lost **39–70%** on *sequential* tasks, while centralised orchestration gained on parallelisable ones. Most personal/research work is sequential.
- Failure taxonomies (MAST, 1,642 traces) put the top failures in boring places: step repetition (15.7%), termination blindness (12.4%), weak verification (23.5% of failures). Budgets, stop conditions, and receipts fix more than extra agents do.
- Frameworks (CrewAI/LangGraph/etc.) add a second state store that competes with your file source of truth — a second writer in effect. We take *mechanisms* from community projects (e.g. VNX's hash-chained dispatch receipts, worktree isolation for rare parallel coding), never whole runtimes.

## What's in this repo

| File | What it is |
|---|---|
| [SKILL.md](SKILL.md) | The workflow as a portable agent skill: triggers, the three mechanisms, the review rubric |
| [docs/WORKFLOW.md](docs/WORKFLOW.md) | The full workflow spec: receipts schema, check order, rubric v1, metrics, trial & exit rules |
| [docs/EVIDENCE.md](docs/EVIDENCE.md) | The community evidence base, with honesty labels (primary / cross-checked / vendor-claim) and a dead-projects list |
| [docs/EXPERIENCE.md](docs/EXPERIENCE.md) | Field notes: what the checker actually caught, what we got wrong first, what it costs |
| [templates/receipt.py](templates/receipt.py) | Append a hash-chained receipt to `receipts.jsonl` (stdlib only) |
| [templates/metrics-ledger.md](templates/metrics-ledger.md) | Monthly collaboration-metrics ledger template |

## The three mechanisms in one paragraph each

**Receipts.** Every dispatch (worker, checker, external consult) closes with one JSON line: who ran it (model + tier), the brief's hash, input/output file hashes, cost if measurable (never estimated), and a termination reason from a fixed enum. Later events — a human decision, a correction — are *new* lines referencing the dispatch. A monthly metrics ledger is computed from these lines, not maintained by hand.

**Check order & rubric.** Deterministic → cross-vendor LLM review → human blind audit. The checker is bound to the *exact hash* of the frozen artifact plus a versioned rubric: clause-by-clause findings, each citing a line/section/quote; length-neutral; if context is missing, the checker must say what to retrieve instead of theorising; order-swapped double runs only for high-stakes subjective A/B choices, in fresh sessions. The orchestrator may disagree with a finding — but must surface the disagreement to the human, never silently filter it. Revise→re-review loops cap at 2 rounds, then escalate.

**Collaboration metrics.** Monthly: checker precision (accepted ÷ total findings — mind the direction), both-missed rate (errors the human blind audit caught that *both* agents missed, over the audit sample), rework rate, and cost per accepted decision with a coverage note. If both-missed stays positive two months running, do root-cause analysis before adding any new agent or rule.

## Honest limits

- Single-operator, single-machine, single trust domain. Cross-organisation delegation is what A2A exists for; this workflow deliberately doesn't solve it.
- The metrics layer is young (trial period). The pattern (single-writer + heterogeneous checker + file blackboard) has run daily since Dec 2026; the receipts/metrics formalisation is newer and is published *as* a trial, with exit criteria.
- Judge-bias numbers cited are from 2023-era models unless noted; treat them as existence proofs, not constants.

## License

MIT (code and text). Use the mechanisms, keep what survives your own trial, publish your numbers.
