---
id: ENG-003
version: 0.1.0
kind: rule
scope: global
applies_to:
- all
status: candidate
---

# Code quality and maintainability

## Purpose and applicability

Produce readable changes that match local conventions and reveal intent. Avoid arbitrary metrics as a proxy for design.

## Mandatory instructions

- MUST NOT silently remove validation, authorization, error handling or tests to simplify implementation.
- MUST avoid introducing hidden mutable global request state or undocumented public contract changes.
- MUST remove task-introduced dead code, debug output and placeholders before claiming completion.

## Recommended practices

- SHOULD use business-specific names, explicit units and meaningful return types.
- SHOULD keep related logic together, use guard clauses when clearer and minimize nesting.
- SHOULD prefer named parameters or a typed options object for ambiguous arguments.
- SHOULD document why a non-obvious choice exists rather than restating code.
- SHOULD isolate I/O, nondeterminism and configuration so behavior can be tested.

## Decision criteria

Extract a helper when a distinct concept or repeated invariant appears. Do not split code merely to hit a line-count target. Prefer a function to a class without state or polymorphic behavior. Use established formatting tools instead of style debates.

## Examples and anti-patterns

```python
# Ambiguous: process(records, True, False)
# Prefer explicit intent at the call site.
from collections.abc import Sequence

def select_records(records: Sequence[str], *, include_archived: bool) -> list[str]:
    return [r for r in records if include_archived or not r.startswith("archived:")]

active = select_records(["a", "archived:b"], include_archived=False)
assert active == ["a"]
```
Avoid extracting trivial single-use expressions into a hierarchy of services.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Do names communicate domain intent and units?
- [ ] Are comments and documentation consistent with behavior?
- [ ] Is every new abstraction justified and every unused artifact removed?
- [ ] Does the diff avoid unrelated formatting churn?

## Related rules and knowledge

- ENG-001, PY-008, PY-010

## References

- https://peps.python.org/pep-0020/
- https://martinfowler.com/books/refactoring.html
