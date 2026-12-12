---
id: PROJECT-REPLACE
version: 0.1.0
kind: project-rule
status: draft
---
# Project architecture rules — [project name]

## Status and scope

[Approved / proposed architecture; owner; applicable repositories; references to ADRs.]

## Architecture and module boundaries

- MUST [state approved deployment unit, module organization, dependency directions].
- MUST NOT [specific forbidden dependencies or structural changes].
- SHOULD [minimal abstractions, feature locality, exception procedure].

## Technology and execution model

[Language/runtime, framework, persistence, concurrency model, adapter choices. Separate confirmed choices from pending decisions.]

## Business invariants and contracts

[State transitions, identity/authorization, transactions, source of truth, public API contracts. Do not invent IDs or schemas.]

## External ownership and restrictions

[Schema/DDL, reference data, gateway, IaC, IAM, CI, protected paths, prohibited changes.]

## Resilience, security and observability

[Specific limits, failure/retry policy, data classification, logging, and operational requirements.]

## Verification

- [ ] [Dependency direction/import checks]
- [ ] [Relevant invariants, auth and error tests]
- [ ] [Configured quality gates and external integration prerequisites]

## Change governance

Record significant deviations in ADR and obtain approval. Existing code does not override mandatory rules. Apply package `rule-precedence.md` for conflicts. List relevant rule IDs rather than duplicate generic rules.
