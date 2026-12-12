---
id: KB-004
version: 0.1.0
kind: knowledge
scope: architecture
applies_to:
- architecture
- persistence
- cqrs
status: candidate
---

# CQRS (Command Query Responsibility Segregation)

Consultative knowledge, not a mandate to adopt the pattern.

## Definition and problem

CQRS uses distinct models for changing state and reading state when those responsibilities need different representations or behavior. A simple separation of commands and queries is useful even without adopting full CQRS. Event sourcing, separate databases, a broker and a mediator are independent choices.

## When to consider

- Writes enforce complex invariants but reads require substantially different projections.
- Read and write workloads need independent evolution or scaling.
- Task-specific write models reduce accidental CRUD mutations of sensitive domain state.

## When not to use

- A simple CRUD model satisfies latency, consistency and complexity requirements.
- Separate models provide no measurable benefit or create avoidable synchronization work.
- The team cannot operate or reconcile asynchronous projections.

## Alternatives and decision criteria

| Level | Design |
| --- | --- |
| Conventional CRUD | Shared model and simple handlers |
| Command/query separation | Distinct use cases; same data model/store |
| CQRS with same store | Separate write domain and read projection/query model |
| CQRS with separate stores | Independent read model, synchronization and lag controls |

Start with the lowest level satisfying requirements. A command expresses business intent, may return an ID/result, and enforces invariants. A query does not request a business state change. If asynchronous projections exist, define read-after-write expectations, ordering, replay and authorization at the read side.

## Example and anti-pattern


Anti-pattern: introduce a command bus, projection worker and DynamoDB read store for a 20-row list merely because POST and GET are separate.

## Trade-offs, failure modes and security

- Different models add mapping and duplicated schema knowledge.
- Separate asynchronous stores introduce eventual consistency, replay and monitoring requirements.
- Read models can expose stale authorization or deleted personal data; apply access control and retention explicitly.
- Event sourcing is a separate decision with additional evolution and storage costs.

## Testing and review checklist

- [ ] Is there a concrete read/write requirement not met by simpler designs?
- [ ] Are authoritative state, transaction ownership and read freshness defined?
- [ ] Are projection duplicates, lag and rebuild tested when applicable?
- [ ] Is additional operational complexity approved?

## Related documents

- ENG-008, ENG-010, KB-003, KB-008

## References

- https://martinfowler.com/bliki/CQRS.html
- https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs
