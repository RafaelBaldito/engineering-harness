> The RC2 roadmap and work-package sequence below are historical. Current instructions are in [AGENTS.md](AGENTS.md); [manual installation](.agents/README.md) uses a trusted source and selected local copies, with a shared rules package or submodule optional. The orchestrator coordinates applicable skills using native capabilities where permitted. Legacy helpers remain for existing tasks. Consumer discovery, simple and complex task execution, approval and independent review behavior remain to be validated in the target host; no stable release is implied.

# Engineering Harness roadmap

This is the planning reference for the existing roadmap; [BACKLOG.md](BACKLOG.md) tracks its capabilities. Current operating authority is in [AGENTS.md](AGENTS.md) and the applicable engineering rules; [V2 decisions](docs/design/v2/DECISIONS.md) document the historical RC2 baseline where superseded. Historical records are evidence, not new approvals or release verdicts. The baseline here is `v2.0.0-rc.2` (`3a05ecc`), a candidate rather than a release-readiness claim.

## Original waves

The original intent is one integrated V2 across seven pillars: Engineering Rules, Skills, Agents & Orchestration, Context Engineering, Deterministic Controls, Observability & Recovery, and Continuous Improvement. The waves were sequential handoffs, not separate releases; manual use and a real isolated pilot were part of the goal.

| Original wave | RC2 position |
| --- | --- |
| [Core Workflow](docs/design/v2/handoff/01-core-workflow.md) | Substantially delivered and exercised: shared skills, rules, optional coordination and recovery. Historical pilot limitations remain. |
| [Reliability & Improvement](docs/design/v2/handoff/02-reliability-improvement.md) | Substantially delivered within recorded limits: legacy validator and snapshot helper, narrow optional hooks, tests and optional retrospective. Structural results do not prove authority or correctness. |
| [Independent Integration & Review](docs/design/v2/handoff/03-integration-review.md) | Partially addressed: scoped reviews and pilots exist, but the historical full release assessment remains incomplete. RC2 has revised acceptance mechanics; assess any remaining criterion against [historical RC2 acceptance criteria](docs/design/v2/ACCEPTANCE-CRITERIA.md), not automatically against superseded mechanics. |

## Historical sequence from RC2

1. **WP04: focused efficiency improvements delivered and accepted.** The [WP04 task record](docs/design/v2/hardening/wp04-rc2.md) covers compact rule and review handoffs, unchanged-scope evidence follow-up and optional native usage reporting. Independent review approved the scope; scenarios were walked through statically, not in live trials, and native usage remained unknown. Assess a focused parallel pilot only for a concrete unresolved question. See the [WP04 assessment](docs/design/v2/SIMPLIFICATION-REVIEW.md) and [backlog](BACKLOG.md).
2. **Targeted outstanding validation as relevant.** Reuse the [candidate evidence](CANDIDATE-BASELINE.md), [consolidation execution record](docs/design/v2/SIMPLIFICATION-PLAN.md), and [historical release assessment](docs/design/v2/handoff/release-readiness-assessment.md). Where a future change or release decision depends on an unresolved applicable acceptance criterion, validate that specific gap; do not start another general integration cycle solely because an old criterion was incomplete. Historical A06/A11 resume evidence, A13 legacy validator coverage, A17 full-scope review and A18 consumer setup retain their recorded limitations; determine their present relevance before acting.
3. **WP05: consumer integration, incremental delivery.** The owner approved the following direction for discussion and planning; it does not approve an implementation plan or a release. See [discovery](docs/design/v2/wp05-discovery.md).
   - **WP05.1 — Single-repo Ready:** Git-based distribution and version pinning, reproducible setup and bootstrap, greenfield and brownfield support, native skill, agent and rule discovery, and independent repository operation. Make the harness available before planning; when applicable, perform repository-specific bootstrap after architectural plan approval. Target **v2.0.0 stable**, subject to release acceptance criteria.
   - **WP05.2 — Multi-repo Ready:** coordinated work across independent repositories, context composition, instruction precedence and scoped rules, and transitions between single- and multi-repo use. Address duplication and conflicts based on demonstrated needs. Target **v2.1.0**, provisional.
   - **WP05.3 — Lifecycle Evolution:** consider upgrade automation, version compatibility, preservation of customization and context optimization based on actual consumer experience.
4. **Devin compatibility validation:** separately authorized future pilot on a real target host; no Devin support is claimed without evidence. Other cross-host or cross-project work remains dependent on a demonstrated need.

## Work-package history

The original wave handoffs above are distinct from later hardening packages:

- [Hardening WP01](docs/design/v2/hardening/wp01/owner-disposition.md): technical delivery owner-accepted with limitations; formal independent delivery verdict remains **INCOMPLETE**.
- [WP01.1](docs/design/v2/hardening/wp01.1/completion.md): complete and owner-accepted within its manual/v1 scope; B21 and B23 closed within that scope, not as universal guarantees.
- [WP02](docs/design/v2/hardening/wp02/completion.md): workspace-management documentation accepted; that acceptance did not prove operational parallelism.
- [WP03](docs/design/v2/hardening/wp03/completion.md): accepted opt-in parallel implementation, with two worktrees integrated and independently reviewed in the observed pilot; B22 addressed within observed scope.
- **WP04:** the original work remains suspended in the separate checkout, with conflicting revision 1 approval statements and revision 2 awaiting approval. Its pending edits and pilot are not part of RC2. The owner accepted a separately approved, narrower [post-RC2 scope](docs/design/v2/hardening/wp04-rc2.md) without relying on the old approval or migrating that task.
- **WP05:** the earlier historical intent had no authoritative definition in available records. The owner has now approved the incremental direction above; implementation and release remain subject to their respective approvals and evidence.

RC2 supersedes earlier mandatory sequential dispatch, universal phase JSON/event evidence, fixed correction budgets, fresh review after every byte change, mandatory usage collection and unconditional delivery acceptance where they conflict with [historical RC2 decisions](docs/design/v2/DECISIONS.md). Actual approval, required checks, independent review for nontrivial work, safe recovery and explicit publication authority remain. Existing legacy tasks retain their protocol unless their owner approves migration.
