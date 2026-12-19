# Engineering Harness roadmap

This is the planning reference for the existing roadmap; [BACKLOG.md](BACKLOG.md) tracks its capabilities. Current operating authority remains in [AGENTS.md](AGENTS.md), the engineering rules and [V2 decisions](docs/design/v2/DECISIONS.md). Historical records are evidence, not new approvals or release verdicts. The baseline here is `v2.0.0-rc.2` (`3a05ecc`), a candidate rather than a release-readiness claim.

## Original waves

The original intent is one integrated V2 across seven pillars: Engineering Rules, Skills, Agents & Orchestration, Context Engineering, Deterministic Controls, Observability & Recovery, and Continuous Improvement. The waves were sequential handoffs, not separate releases; manual use and a real isolated pilot were part of the goal.

| Original wave | RC2 position |
| --- | --- |
| [Core Workflow](docs/design/v2/handoff/01-core-workflow.md) | Substantially delivered and exercised: shared skills, rules, optional coordination and recovery. Historical pilot limitations remain. |
| [Reliability & Improvement](docs/design/v2/handoff/02-reliability-improvement.md) | Substantially delivered within recorded limits: legacy validator and snapshot helper, narrow optional hooks, tests and optional retrospective. Structural results do not prove authority or correctness. |
| [Independent Integration & Review](docs/design/v2/handoff/03-integration-review.md) | Partially addressed: scoped reviews and pilots exist, but the historical full release assessment remains incomplete. RC2 has revised acceptance mechanics; assess any remaining criterion against [current acceptance criteria](docs/design/v2/ACCEPTANCE-CRITERIA.md), not automatically against superseded mechanics. |

## Sequence from RC2

1. **Next: remaining useful WP04 capabilities.** Prioritize compact reviewer handoffs and contemporaneous decision references, clarify follow-up when evidence arrives for an unchanged scope, and observe native usage only when useful and available. RC2 already addresses parts of these; first identify an actual remaining gap and reuse existing evidence. Preserve independent rule selection and review. Assess a focused parallel pilot only if needed to answer a concrete unresolved question; do not make telemetry or an interaction count a completion gate. See [WP04 assessment](docs/design/v2/SIMPLIFICATION-REVIEW.md) and [backlog](BACKLOG.md).
2. **Targeted outstanding validation as relevant.** Reuse the [candidate evidence](CANDIDATE-BASELINE.md), [consolidation execution record](docs/design/v2/SIMPLIFICATION-PLAN.md), and [historical release assessment](docs/design/v2/handoff/release-readiness-assessment.md). Where a future change or release decision depends on an unresolved current acceptance criterion, validate that specific gap; do not start another general integration cycle solely because an old criterion was incomplete. Historical A06/A11 resume evidence, A13 legacy validator coverage, A17 full-scope review and A18 consumer setup retain their recorded limitations; determine their present relevance before acting.
3. **WP05: historical intent, scope unconfirmed.** Retain this reference; no authoritative definition, dependency or acceptance criteria were located in the available repository and history. Do not invent a work package or treat it as approved implementation.
4. **Devin compatibility validation:** separately authorized future pilot on a real target host; no Devin support is claimed without evidence. Other cross-host or cross-project work remains dependent on a demonstrated need.

## Work-package history

The original wave handoffs above are distinct from later hardening packages:

- [Hardening WP01](docs/design/v2/hardening/wp01/owner-disposition.md): technical delivery owner-accepted with limitations; formal independent delivery verdict remains **INCOMPLETE**.
- [WP01.1](docs/design/v2/hardening/wp01.1/completion.md): complete and owner-accepted within its manual/v1 scope; B21 and B23 closed within that scope, not as universal guarantees.
- [WP02](docs/design/v2/hardening/wp02/completion.md): workspace-management documentation accepted; that acceptance did not prove operational parallelism.
- [WP03](docs/design/v2/hardening/wp03/completion.md): accepted opt-in parallel implementation, with two worktrees integrated and independently reviewed in the observed pilot; B22 addressed within observed scope.
- **WP04:** suspended, with discovery, research and proposed plans in the separate original checkout. Revision 2 awaits approval, and revision 1 approval statements conflict. Its pending edits and pilot are not part of RC2; the consolidation approval did not approve WP04. Reconcile actual decision evidence before relying on its approval or resuming its old scope.
- **WP05:** retained as historical intent only; its scope is unconfirmed.

RC2 supersedes earlier mandatory sequential dispatch, universal phase JSON/event evidence, fixed correction budgets, fresh review after every byte change, mandatory usage collection and unconditional delivery acceptance where they conflict with [current decisions](docs/design/v2/DECISIONS.md). Actual approval, required checks, independent review for nontrivial work, safe recovery and explicit publication authority remain. Existing legacy tasks retain their protocol unless their owner approves migration.
