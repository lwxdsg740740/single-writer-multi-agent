# Evidence base (surveyed 27 Dec 2026)

Labels: **primary** = read the paper/vendor engineering post/repo itself · **cross-checked** = ≥2 independent secondary sources agree · **vendor-claim** = maker's own numbers, no independent replication · **unverified** = conflicting or single-source; never used as a load-bearing claim here.

## Patterns

- **Orchestrator–worker survives; parallel writers don't.** Anthropic's production multi-agent research system (Jun 2025, primary): lead agent + read-mostly subagents + a separate citation pass; ≈15× chat tokens; the headline +90.2% is a **vendor-claim** (internal eval, unmatched budgets). Cognition's 2026 follow-up to *Don't Build Multi-Agents* (primary, read in full): what works is a code-review loop where the reviewer has a *clean context and sees only the diff*, plus consulting a stronger model as a "smart friend"; parallel-writer swarms still rejected; child-agent managers falsely assume shared state.
- **Scaling study** (Kim et al., Google/DeepMind/MIT, arXiv:2512.08296, primary): 180 configurations, matched budgets. Centralised +80.8% on parallelisable tasks; **all multi-agent variants −39% to −70% on sequential planning**; error amplification 17.2× (independent) vs 4.4× (centralised); returns go negative once the single-agent baseline passes ≈45%.
- **Failure taxonomy** (MAST, NeurIPS 2025, arXiv:2503.13657, primary via cross-checked summaries): 1,642 traces; system design 44.2% (step repetition 15.7%, termination blindness 12.4%), inter-agent misalignment 32.3%, verification failures 23.5%. Benchmark tasks, not production rates.
- **Homogeneous debate collapses** (primary preprints, small models — do not over-generalise): representational collapse, rationale cosine ≈ 0.888, effective rank 2.17/3 (Qwen2.5-14B, n=100); *Cost of Consensus*: sycophantic adoption up to 85.5%, 2.1–3.4× tokens for equal/lower accuracy (7–8B models).
- **Judge biases** (Zheng et al. 2023, primary; 2023-era models = existence proofs, not constants): position consistency 65% for the best judge tested; verbosity attacks fooled weaker judges 91.3% of the time (n=23); giving the judge a reference answer cut its maths-grading failures from 14/20 to 3/20 — hence "checker reviews against a spec/golden, not from vibes".
- **Heterogeneity helps only with independent selection** (cross-checked): diverse-team gains attenuated 53–67% under fully independent judges — much apparent gain was measurement circularity. Independence must be structural (different vendor, no stake, human decides), which is how this workflow is built.

## Community mechanisms worth copying (not installing)

- **VNX** — local control plane whose every dispatch leaves an append-only, hash-chained NDJSON receipt. The single most transferable design we found; its scale claims are author-reported (**vendor-claim**).
- **Worktree-per-agent + diff review** (several CLI orchestrators, cross-checked as a mechanism): isolates files, not decisions — fine for rare parallel coding, wrong default for sequential research work.
- **Work-as-structured-data + stale-job patrol** (Gas Town/Beads lineage): a queryable work ledger beats reading transcripts. The 20–30-agent fleet around it is not evidence-backed.

## Dead / superseded — don't adopt without new evidence

OpenAI Swarm (→ Agents SDK) · Microsoft AutoGen (**archived 20 Nov 2026**; successor: Microsoft Agent Framework) · IBM ACP (merged into A2A, Aug 2025; not Zed's unrelated ACP) · MetaGPT (stalled since Jan 2026) · ChatDev 1.0 (legacy branch; 2.0 is a different product) · MCP HTTP+SSE transport and session handshake (removed in spec 2026-07-28) · A2A 0.x (1.0 broke compatibility, Mar 2026).

Protocols: MCP is the settled agent→tool layer; A2A solves cross-organisation federation. A single-operator setup needs neither as a *collaboration* fabric — files already do that job.
