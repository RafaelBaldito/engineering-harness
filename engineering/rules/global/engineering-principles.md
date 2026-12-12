---
id: ENG-001
version: 0.1.0
kind: rule
scope: global
applies_to:
- all
status: candidate
---

# Engineering principles (SOLID, KISS, YAGNI, DRY)

## Purpose and applicability

Use these principles to reduce change cost and protect correctness, not to maximize the number of classes. Apply proportionately to the task and the approved architecture.

## Mandatory instructions

- MUST preserve business invariants and externally observable contracts unless an approved change says otherwise.
- MUST NOT introduce speculative features, abstractions, frameworks or layers without a concrete requirement.
- MUST keep security and correctness controls even when simplifying code.

## Recommended practices

- SHOULD apply SRP by grouping behavior that changes for the same business reason; avoid splitting merely by line count.
- SHOULD apply OCP at demonstrated variation points rather than predicting all future variants.
- SHOULD apply LSP by preserving preconditions, postconditions, error semantics and invariants for substitutes.
- SHOULD apply ISP by defining small consumer-oriented contracts; avoid forcing unrelated operations on clients.
- SHOULD apply DIP at meaningful policy/infrastructure boundaries; concrete local helpers need no interface.
- SHOULD prefer composition to inheritance unless a genuine substitutable hierarchy exists.
- SHOULD eliminate duplicated business knowledge, not incidental syntactic similarity. Prefer cohesion over premature shared utilities.

## Decision criteria

| Situation | Prefer |
| --- | --- |
| Single straightforward operation | Direct function or cohesive use case |
| Several interchangeable external providers | Small port + adapters |
| Similar code with different business reasons to change | Keep separate until a shared invariant emerges |
| Complex state transitions | Explicit model and tests |

KISS and YAGNI constrain the use of SOLID, not the preservation of invariants. A new abstraction should explain what changes independently, which consumer benefits and what complexity it adds.

## Examples and anti-patterns

Good: a storage port isolates the upload use case from S3 and permits a fake. Bad: `IStringTrimmer`, factory and mediator for a single `value.strip()`.

Good: two different pricing rules stay separate despite similar formulas. Bad: a generic pricing helper couples unrelated business policies and makes one change affect both.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Can the new abstraction name its consumer and reason to vary?
- [ ] Do substitutions satisfy the same behavior, not merely signatures?
- [ ] Are duplicate business rules centralized without conflating unrelated features?
- [ ] Is the implementation the smallest one that satisfies correctness and approved constraints?

## Related rules and knowledge

- ENG-002, ENG-003, PY-002, KB-007

## References

- https://martinfowler.com/bliki/Yagni.html
- https://martinfowler.com/bliki/BeckDesignRules.html
