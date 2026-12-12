---
id: PY-002
version: 0.1.0
kind: rule
scope: python
applies_to:
- python
- architecture-boundary
status: candidate
---

# Protocols, ABCs and dependency inversion

## Purpose and applicability

Use structural typing for meaningful substitution at application boundaries; avoid importing C# interface-per-class habits into Python.

## Mandatory instructions

- MUST keep port contracts on the owning policy/application side when the project uses ports and adapters.
- MUST preserve signature and behavioral compatibility for implementations, including error and sync/async semantics.
- MUST NOT introduce a Protocol for every concrete class or treat runtime_checkable as full type validation.

## Recommended practices

- SHOULD prefer a small Protocol when a consumer needs interchangeable I/O providers, repositories, clocks or test doubles.
- SHOULD prefer an ABC for intentional nominal hierarchies or shared template behavior.
- SHOULD prefer a Callable or plain function for a single stateless transformation.
- SHOULD use read-only properties in protocols for read-only attributes; mutable attributes impose invariance.
- SHOULD verify structural conformance with the type checker at a concrete injection point.

## Decision criteria

| Situation | Prefer |
| --- | --- |
| External storage with fake and S3 implementations | Protocol |
| Shared algorithm with mandatory subclass steps | ABC if composition is less suitable |
| One stateless mapping | Function |
| Single concrete internal service | Concrete type until substitution matters |
| Runtime shape validation | Explicit validation, not Protocol |

Protocol does not require explicit inheritance. Inheriting from a protocol can still be useful for explicit conformance or default methods, but is not mandatory.

## Examples and anti-patterns

```python
from typing import Protocol
from uuid import UUID

class UploadStore(Protocol):
    def exists(self, upload_id: UUID) -> bool: ...

class FakeStore:
    def exists(self, upload_id: UUID) -> bool:
        return True

def can_complete(store: UploadStore, upload_id: UUID) -> bool:
    return store.exists(upload_id)

store: UploadStore = FakeStore()
```
Bad: `StringTrimProtocol` plus adapter to call `str.strip()` without a meaningful variation point. Avoid marking a protocol runtime_checkable to validate method parameter or return types: it only checks attribute presence, not signatures.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Does the abstraction represent a consumer need rather than its implementation?
- [ ] Do fake and production adapters satisfy the same contract and failure behavior?
- [ ] Are framework types excluded from core ports when required?
- [ ] Does static checking verify actual injection?

## Related rules and knowledge

- ENG-001, ENG-002, PY-001, KB-002

## References

- https://peps.python.org/pep-0544/
- https://docs.python.org/3.13/library/typing.html#typing.Protocol
- https://docs.python.org/3.13/library/abc.html
