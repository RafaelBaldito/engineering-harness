---
id: PY-008
version: 0.1.0
kind: rule
scope: python
applies_to:
- python
status: candidate
---

# Python idioms, conventions and object design

## Purpose and applicability

Write idiomatic Python instead of mechanically translating C# or Java architecture. Follow local project tooling.

## Mandatory instructions

- MUST avoid mutable default arguments and broad imports that obscure names.
- MUST preserve project public naming conventions and avoid shadowing built-ins where it creates confusion.
- MUST NOT introduce class hierarchies, getters/setters or utility classes solely to mimic another language.

## Recommended practices

- SHOULD use snake_case for functions/variables, PascalCase for types, UPPER_CASE for constants, and explicit imports.
- SHOULD prefer functions for stateless behavior, dataclasses for structured data, properties for meaningful computed/validated attributes.
- SHOULD prefer comprehensions for simple transformations, generator expressions for lazy iteration, and readable loops for complex logic.
- SHOULD use pathlib, enumerate, zip(strict=True) when equal lengths are required, context managers and standard-library helpers.
- SHOULD use `is None` for absence, not truthiness where zero/empty is meaningful.
- SHOULD use EAFP only with narrow exceptions when appropriate; do not use exceptions to hide programmer errors.

## Decision criteria

Choose a class when state, lifecycle, invariant or substitutable behavior justifies it. A module is already a namespace; avoid static utility classes. Avoid metaprogramming and decorators unless they simplify genuine repeated behavior. PEP 8 is a default, not permission to rewrite unrelated legacy code.

## Examples and anti-patterns

```python
from collections.abc import Iterable

def nonempty_names(names: Iterable[str]) -> list[str]:
    return [clean for name in names if (clean := name.strip())]

def limit_or_default(limit: int | None) -> int:
    return 20 if limit is None else limit
```
Bad: `limit or 20` when zero is a valid explicit value; `def append(x, items=[]): ...` leaks shared state between calls.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Is code idiomatic and consistent with the local style?
- [ ] Are defaults and truthiness checks semantically correct?
- [ ] Do classes and decorators have a concrete purpose?
- [ ] Are imports and naming clear without unnecessary refactoring?

## Related rules and knowledge

- ENG-001, ENG-003, PY-004, PY-010

## References

- https://peps.python.org/pep-0008/
- https://peps.python.org/pep-0020/
- https://docs.python.org/3.13/tutorial/controlflow.html
