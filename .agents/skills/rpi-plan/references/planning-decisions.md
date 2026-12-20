# Planning decisions and readiness

## Architecture assessment (conditional)
For established systems, respect approved boundaries and identify discrepancies. Do not reopen architecture for routine features. For greenfield or material constraints, compare a small number of viable options by domain complexity, integration pressure, consistency, expected change, security, team ownership, operations, cost and testability. Consult the engineering knowledge base selectively. Clean, Hexagonal and feature-first organization may complement one another; do not impose patterns merely for fashion. Record decision rationale, rejected options and consequences; request ADR approval for material changes.

## Risk-based depth
| Task | Planning depth |
| --- | --- |
| Trivial, reversible, well-defined | Compact acceptance and verification; full process optional where policy permits |
| Medium feature or complex bug | Explicit impact, contracts, phases and acceptance mapping |
| Greenfield / security / data migration / major integration | Full plan, risk-first validation, ownership, rollout/recovery and explicit approval |

Risk overrides perceived size: a one-line authorization change may need full review.

## Definition of Ready
- Original intent and non-goals preserved; measurable acceptance IDs.
- Material facts traceable and material unknowns resolved or isolated behind an explicit blocked/spike phase.
- Existing architecture and mandatory rules identified; conflicts resolved by authorized owner.
- Phases ordered by dependency and value/risk, each with a completion gate.
- Required tests, environments, external dependencies and owners identified.
- Actual approval recorded before implementation where required. A ready plan is not an approved plan.

## Examples
Good: “Phase 1 rejects invalid submissions and persists pending records; demonstrate through authenticated HTTP and database integration; external schema prerequisite owned by infrastructure team.”
Bad: “Use CQRS and implement all classes; run pytest at end.” No concrete need, no vertical gate, no acceptance mapping.
