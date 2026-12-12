---
id: ENG-002
version: 0.1.0
kind: rule
scope: global
applies_to:
- all
status: candidate
---

# Architecture and module boundaries

## Purpose and applicability

Protect the approved architecture while making the smallest necessary change. Architecture assessment is conditional for greenfield or a material constraint change.

## Mandatory instructions

- MUST identify established architecture, module boundaries and decision records before changing structural dependencies.
- MUST respect declared dependency directions and ownership boundaries.
- MUST NOT introduce a new deployable service, pattern, persistence engine or framework migration without approved justification.
- MUST surface contradictions between code and approved rules; existing violations are not precedents.

## Recommended practices

- SHOULD organize around cohesive change boundaries and explicit contracts.
- SHOULD prefer a single deployable modular application when independent scaling, ownership or isolation are not required.
- SHOULD add automated import or contract checks where an architecture constraint is machine-verifiable.
- SHOULD separate external adapters from core policies when the project has adopted that boundary.

## Decision criteria

| Context | Action |
| --- | --- |
| Greenfield, no approved style | Compare simple layered/feature-first, hexagonal, clean and other relevant alternatives in Plan |
| Existing project | Follow approved structure; investigate code for implementation examples |
| New requirement breaks a boundary | Escalate, record alternatives and obtain an ADR |
| Existing violation outside scope | Report; do not refactor autonomously |

Assess domain complexity, integrations, consistency, change cadence, scale, team ownership and operational costs. Vertical slices and hexagonal boundaries are compatible; do not force a false choice.

## Examples and anti-patterns

For a feature-first hexagonal BFF, a new `reports` module may use fewer layers than `uploads`, but must preserve dependency direction where project rules require it. Avoid moving domain behavior into `shared/` solely for code reuse.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Is the approved style identified with evidence?
- [ ] Are dependencies acyclic where required and core imports allowed?
- [ ] Are external repository changes listed, not silently made?
- [ ] Does a material architecture change have explicit approval?

## Related rules and knowledge

- ENG-001, KB-001, KB-002, KB-003, AGT-003

## References

- https://alistair.cockburn.us/hexagonal-architecture/
- https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html
- https://import-linter.readthedocs.io/
