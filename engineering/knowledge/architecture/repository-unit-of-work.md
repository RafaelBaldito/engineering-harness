---
id: KB-005
version: 0.1.0
kind: knowledge
scope: architecture
applies_to:
- architecture
- persistence
- architecture-boundary
status: candidate
---

# Repository and Unit of Work

Consultative knowledge, not a mandate to adopt the pattern.

## Definition and problem

A repository expresses persistence operations in domain/application terms. A unit of work coordinates changes within a transaction and controls completion. SQLAlchemy Session already implements identity map and unit-of-work mechanics; a second wrapper is optional and must add a meaningful boundary.

## When to consider

- Application policy should not import ORM types, and repositories isolate meaningful aggregate or query operations.
- Several operations must commit or roll back atomically under one owner.
- A fake implementation improves isolated application tests while adapter semantics remain integration-tested.

## When not to use

- A simple approved CRUD handler can directly use the ORM without a separate abstraction.
- A generic CRUD repository would only mirror SQLAlchemy and obscure query behavior.
- An added unit-of-work wrapper would duplicate Session without exposing a needed application-level contract.

## Alternatives and decision criteria

Use a domain-specific repository port for write aggregates and a query port for projections if appropriate. Choose transaction ownership at use case/orchestration boundary or a clearly defined adapter; do not have every repository method commit. `flush()` sends pending changes to the DB but is not `commit()`. A UoW adapter can use `Session.begin()`; all involved repositories share that transaction, not a global session. Cross-system writes are not made atomic by UoW.

## Example and anti-pattern

```python
from typing import Protocol
from uuid import UUID

class UploadRepository(Protocol):
    def mark_uploaded(self, upload_id: UUID, expected_version: int) -> bool: ...
```
The boolean indicates whether an atomic transition succeeded; document conflict/not-found behavior. The application boundary decides completion and transaction ownership. A fake should model conflict behavior. Avoid `Repository[T].get_all()` and hidden commit in each `save()` when a multi-write operation must be atomic.

## Trade-offs, failure modes and security

- Hidden commits break rollback across repositories.
- Leaking lazy ORM entities beyond session scope can cause detached access or unexpected queries.
- Mock-only tests miss constraints, locking and isolation behavior.
- Overly generic filters may leak persistence implementation or allow unbounded queries.

## Testing and review checklist

- [ ] Is the port domain/consumer-specific?
- [ ] Is one transaction owner established, with rollback on errors?
- [ ] Are constraints, concurrent updates and DB errors integration-tested?
- [ ] Are query bounds and session lifetime explicit?

## Related documents

- ENG-008, PY-002, PY-005, FW-002

## References

- https://martinfowler.com/eaaCatalog/repository.html
- https://martinfowler.com/eaaCatalog/unitOfWork.html
- https://docs.sqlalchemy.org/en/20/orm/session_basics.html
- https://www.cosmicpython.com/book/preface.html
