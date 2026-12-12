---
id: AGT-003
version: 0.1.0
kind: rule
scope: agent-engineering
applies_to:
- planning
- all
status: candidate
---

# Planning and architecture decision control

## Purpose and applicability

Produce a plan that can be implemented and independently reviewed against acceptance criteria. Preserve approved architecture; assess alternatives only when necessary.

## Mandatory instructions

- MUST translate requirements into concrete changes, acceptance criteria, affected modules, dependencies, risks and verification steps.
- MUST distinguish confirmed facts, assumptions and decisions requiring approval.
- MUST preserve established architecture and escalate material changes instead of introducing them during implementation.
- MUST obtain approval at the workflow-defined gate before executing work requiring approval.
- MUST NOT invent schemas, external contracts or implementation evidence.

## Recommended practices

- SHOULD organize work into dependency-ordered, independently verifiable steps.
- SHOULD list applicable rule IDs and project ADRs, not duplicate the entire library.
- SHOULD for greenfield compare the simplest sufficient architectures by domain, integrations, consistency, change rate, ownership and operational cost.
- SHOULD list failure paths, migrations/rollout ownership and rollback or recovery when relevant.
- SHOULD record explicit non-goals and avoid speculative abstractions.

## Decision criteria

Established BFF: plan a new feature within feature-first hexagonal boundaries, not a new architecture assessment. Greenfield: compare direct modular/feature-first, selective ports/adapters and richer domain models; choose by actual pressure. For a material runtime migration, document ADR alternatives, risks and approval. Minor implementation details may be delegated if they do not violate constraints or acceptance criteria.

## Examples and anti-patterns

Good plan step: add `CompleteRequest` use case and storage lookup port; verify authorization, missing object, repeat completion and atomic status transition. External gateway route and schema changes remain owned elsewhere. Bad: “implement with best practices” without paths, acceptance criteria or failure handling.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Is every requirement mapped to an implementation and test?
- [ ] Are architecture decisions and scope restrictions explicit?
- [ ] Are dependency order and external ownership clear?
- [ ] Are approval and remaining unknowns recorded?

## Related rules and knowledge

- ENG-002, ENG-005, AGT-001, AGT-002, AGT-004

## References

- https://adr.github.io/
- https://openai.com/index/harness-engineering/
