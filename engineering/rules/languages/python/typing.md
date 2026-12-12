---
id: PY-001
version: 0.1.0
kind: rule
scope: python
applies_to:
- python
status: candidate
---

# Python 3.13 typing and static contracts

## Purpose and applicability

Type public functions, boundaries and non-obvious internal data so static analysis can identify contract violations. Type hints do not validate untrusted data at runtime.

## Mandatory instructions

- MUST preserve project type-checking settings and fix task-introduced type errors; do not hide them with broad ignores.
- MUST validate untrusted boundary data at runtime independently of annotations.
- MUST NOT use Any or casts solely to silence a real mismatch; document narrow unavoidable escapes.

## Recommended practices

- SHOULD annotate parameters and return types of public functions, ports, use cases and adapters.
- SHOULD use built-in generics (list[T], dict[K, V]), T | None, collections.abc interfaces, TypedDict, Literal, NewType and Self where they communicate a real contract.
- SHOULD use object for unknown values and narrow with isinstance or a validated parser; avoid Any propagation.
- SHOULD use TypeVar or Python 3.12+ type parameter syntax only when actual generic behavior exists.
- SHOULD avoid mutable generic variance traps: accept Sequence[T] when only reading; accept list[T] only when mutation is part of the contract.

## Decision criteria

| Need | Type |
| --- | --- |
| Optional result | Union of T and None (`T \| None`) |
| JSON-shaped internal dict | TypedDict after validation |
| Restricted static literal values | Literal; runtime validation separate |
| Semantic ID | NewType; no runtime enforcement |
| Structural collaborator | Protocol |
| Arbitrary unvalidated value | object then narrow |

Select syntax compatible with the declared minimum Python runtime. Use typing extensions only when needed for supported versions.

## Examples and anti-patterns

```python
from collections.abc import Sequence
from typing import NewType
from uuid import UUID

UploadId = NewType("UploadId", UUID)

def first_id(ids: Sequence[UploadId]) -> UploadId | None:
    return ids[0] if ids else None
```
Bad: returning `Any` from a repository because a query is untyped. Instead validate/map the row at the adapter, and return the declared domain type. `cast()` is not validation.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Do annotations represent real behavior, including None and exceptions?
- [ ] Are external data parsed before trusting typed values?
- [ ] Is each cast or ignore narrow, justified and supported by evidence?
- [ ] Does the project's type checker pass for changed code?

## Related rules and knowledge

- PY-002, PY-004, PY-010

## References

- https://docs.python.org/3.13/library/typing.html
- https://typing.python.org/en/latest/spec/index.html
- https://mypy.readthedocs.io/en/stable/
