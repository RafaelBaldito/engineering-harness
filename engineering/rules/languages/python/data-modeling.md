---
id: PY-004
version: 0.1.0
kind: rule
scope: python
applies_to:
- python
- data-modeling
status: candidate
---

# Python data modeling and validation boundaries

## Purpose and applicability

Choose representations according to ownership and validation needs. Do not duplicate representations unless the boundary or differing lifecycle justifies it.

## Mandatory instructions

- MUST validate untrusted external data explicitly and enforce domain invariants independently when core rules matter.
- MUST NOT expose internal ORM objects or sensitive fields accidentally in public responses.
- MUST use safe defaults for mutable fields and preserve precise money/time semantics where relevant.

## Recommended practices

- SHOULD use dataclasses for internal records/value objects, frozen dataclasses for shallow immutability, and classes with methods for meaningful behavior.
- SHOULD use Pydantic v2 for HTTP/configuration validation when adopted, and TypedDict for statically shaped dictionaries, not runtime parsing.
- SHOULD use Enum or StrEnum for stable semantic values; do not assume external database IDs match enum values.
- SHOULD use Decimal with explicit rounding for money, UUID for typed identifiers, and timezone-aware UTC datetimes.
- SHOULD keep ORM, domain and transport models separate when required by architecture; use explicit mapping.
- SHOULD choose strict validation where coercion could be harmful, and explicitly allow/reject unknown fields per contract.

## Decision criteria

| Purpose | Candidate |
| --- | --- |
| Internal value object | frozen dataclass |
| Domain entity with invariants | dataclass or ordinary class with behavior |
| HTTP JSON schema | Pydantic BaseModel |
| Persistence | SQLAlchemy mapped model |
| Internal dict shape | TypedDict |

Frozen does not deeply freeze nested objects. Dataclasses and TypedDict do not enforce annotations at runtime. Avoid model_construct for untrusted Pydantic input.

## Examples and anti-patterns

```python
from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import UUID

@dataclass(frozen=True)
class UploadRef:
    id: UUID
    object_key: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
```
Bad: using one persistence object as the API response and leaking database fields. Also avoid `datetime.utcnow()` for new code; use aware UTC values.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Are invariants and boundary validation distinct?
- [ ] Are serialization, nullable fields, enum mapping and UTC explicit?
- [ ] Are mutable defaults avoided and sensitive attributes excluded?
- [ ] Do mappings preserve identity, precision and status?

## Related rules and knowledge

- PY-001, ENG-008, ENG-010, FW-001, FW-002

## References

- https://docs.python.org/3.13/library/dataclasses.html
- https://docs.python.org/3.13/library/datetime.html
- https://docs.pydantic.dev/latest/concepts/models/
