# Architecture decisions and deferred work

Status: design baseline for implementation; local validation required. Decisions below preserve the agreed V2 scope, with concrete schema and path choices proposed by the design author for owner review.

| ID | Decision | Rationale / consequence |
|---|---|---|
| D01 | Native-first, declarative orchestration | Avoid recreating agent runtimes; orchestration behavior is probabilistic, validated by tests and limited controls |
| D02 | Single integrated V2 release | All seven pillars must work together, not seven separate releases |
| D03 | Existing skills/rules remain canonical | Avoid rewriting or duplicating phase procedures; explicit manual and orchestrated modes |
| D04 | Four native subagents, fresh reviewer each round | Reduce context contamination; no concurrent application writes or nested agents |
| D05 | Local JSON state + existing Markdown artifacts | Resume without chat history; JSON is a ledger, not an execution engine or proof |
| D06 | Human approvals at plan and delivery | Bind to exact revision/snapshot; separate Git/deploy authority; preserve host and project restrictions |
| D07 | Two reviewer-driven correction rounds maximum | Prevent unbounded loops; existing failed-check limits stay in force; pause at material changes |
| D08 | At most two scripts and two hook registrations | Deterministic checks where objectively verifiable, no shell security engine; guardrail coverage explicit |
| D09 | Selective rule resolution and evidence | Mandatory rule omission is a gate, but evidence cannot prove cognitive reading |
| D10 | Manual retrospective | No automatic rule/skill edits, no online learning; proposed changes need separate approval |
| D11 | Codex first, Devin validated later | Shared portable content, host-specific integration; do not hardcode untested runtime configs |
| D12 | No automatic Git actions | Keep user authority and stable main; no commit/push/tag until explicitly authorized |
| D13 | Local-only sanitized observability | No external telemetry or raw prompts; unknown metrics explicitly unknown |

## Known V1 issues and disposition
| Issue | V2 treatment |
|---|---|
| Task ID omitted / resume ambiguity | Core: safe task resolution and collisions |
| Mandatory rule omission (previous ENG-002 example) | Core: expected vs read evidence; Reliability: check and negative fixture |
| Repeated L2 prompts during isolated DB cleanup | Preserve canonical AGT-001, clarify scope and proven isolation in handoff; never override host prompt. Actual Devin test deferred |
| Optional plan review skill | Deferred; planner readiness and human approval sufficient for minimum V2 |
| Python testing reproducibility | Preserve existing rule; verify project-local commands and actual environment; avoid hardcoded app/ or corporate CI. Only material gaps warrant targeted amendments |
| Retrospective | Implement now with evidence-backed proposals |
| Semantic commit skill | Separate optional future capability; no auto commit in RPI |
| Context/token visibility | Record actual metrics if available, labeled estimates otherwise; no transcript scraping or custom compaction |

## Explicit non-goals
No parallel implementation, worktrees, dynamic routing/classifiers, multi-agent framework, custom orchestration service, persistent database, RAG, universal adapters, automatic learning, automatic commit or external deployment. No wholesale imports of other harnesses. No corporate-specific examples, credentials or prior corporate execution logs. Do not promote optional features to blockers unless required by safety or an acceptance criterion.

## Sources inspected (2026-12-12)
- Published V1: https://github.com/RafaelBaldito/engineering-harness — main README, AGENTS.md and `.agents/README.md`; phase skills, selected templates, verification reference, Python API profile, rule precedence, AGT-001, eval scenarios. Branch develop and complete tree not inspected; verify locally. Owner supplied commit and branch status.
- Codex native subagents: https://developers.openai.com/codex/subagents — custom agents and thread behavior; verify local installed version and configuration schema.
- Codex hooks: https://developers.openai.com/codex/hooks — trust, event coverage and denial behavior; errors/timeouts can fail open, coverage is incomplete. No claim of runtime validation in this design.
- Prior design decisions and pilot issues supplied by conversation history; corporate parity and exact corporate source are unverified. No third-party implementation text imported by this package.

## WP02 workspace foundation clarification

Subject to the existing approval and review gates, WP02 may document workspace identity, task custody and delivery boundaries using existing contracts. This preparatory clarification does not enable parallel implementation, cross-worktree orchestration or automatic Git actions; D04, D12 and the sequential single-writer operating assumptions remain in force. Worktree integration and parallel execution require separate future authorization and evidence.
