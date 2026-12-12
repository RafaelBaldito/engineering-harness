---
id: KB-006
version: 0.1.0
kind: knowledge
scope: architecture
applies_to:
- architecture
- domain-complexity
status: candidate
---

# Domain-Driven Design (strategic and tactical)

Consultative knowledge, not a mandate to adopt the pattern.

## Definition and problem

DDD aligns software models with the business language and context in which terms have meaning. Strategic design identifies bounded contexts and relationships; tactical design models entities, value objects, aggregates, domain services and events where complexity justifies them.

## When to consider

- Business rules are complex, evolving or ambiguous across teams.
- The same term means different things in different contexts.
- Invariants need explicit ownership, lifecycle and transactional boundaries.

## When not to use

- A thin integration or CRUD feature has no meaningful domain complexity beyond validation.
- The team cannot collaborate on business language and would only copy tactical terminology.
- Creating one aggregate per table without a defined invariant adds ceremony.

## Alternatives and decision criteria

An entity has stable identity; a value object is defined by value equality and should protect its invariants. An aggregate is a consistency boundary with a root responsible for invariant-preserving changes, not a synonym for object graph. A bounded context is a semantic/model boundary, not necessarily a microservice. Prefer a transaction script for simple operations and incrementally enrich the model when rules emerge. Domain events describe facts; integration events are explicit external contracts.

## Example and anti-pattern

```python
from dataclasses import dataclass
from enum import StrEnum

class Status(StrEnum):
    PENDING = "PENDING"
    UPLOADED = "UPLOADED"

@dataclass
class Upload:
    status: Status = Status.PENDING

    def complete(self) -> None:
        if self.status is Status.UPLOADED:
            return  # explicitly chosen idempotent behavior
        self.status = Status.UPLOADED
```
Simplified domain example; actual authorization and verification occur at the relevant boundary and concurrency is enforced at persistence. Avoid treating every table as a rich aggregate or putting S3 calls inside the domain entity.

## Trade-offs, failure modes and security

- A large aggregate increases contention and transaction costs.
- A domain model is not a security perimeter by itself.
- Domain events must not be published before commit as if committed facts; external delivery needs reliability controls.
- Shared canonical models across bounded contexts can couple teams and meanings.

## Testing and review checklist

- [ ] Does the vocabulary match confirmed business terminology?
- [ ] Are aggregate invariants and allowed transitions tested?
- [ ] Are transaction boundaries and cross-context translations explicit?
- [ ] Is model richness proportional to actual domain complexity?

## Related documents

- ENG-001, ENG-008, KB-001, KB-005, KB-008

## References

- https://martinfowler.com/bliki/BoundedContext.html
- https://martinfowler.com/bliki/DDD_Aggregate.html
- https://www.domainlanguage.com/ddd/
