---
id: KB-007
version: 0.1.0
kind: knowledge
scope: architecture
applies_to:
- architecture
- design-patterns
status: candidate
---

# Application design patterns and simpler alternatives

Consultative knowledge, not a mandate to adopt the pattern.

## Definition and problem

Patterns are named solutions to recurring design pressures, not mandatory implementation structures. Choose by problem, expected variation and cost; many object-oriented patterns collapse to functions or language features in Python.

## When to consider

- A recurring problem has a known structure and a pattern clarifies the design.
- A real variation point, construction constraint or integration mismatch exists.
- A pattern reduces coupling or cognitive load without adding unjustified ceremony.

## When not to use

- Introducing a pattern only to satisfy SOLID superficially or to mirror another language.
- A simple function, conditional or standard-library tool solves the requirement.
- The design pressure is speculative or outside the current task.

## Alternatives and decision criteria

| Pattern | Pressure | Simpler alternative / caution |
| --- | --- | --- |
| Strategy | Interchangeable algorithm | Callable or small conditional |
| Factory | Nontrivial construction | Function or constructor |
| Adapter | Incompatible external contract | Simple mapper |
| Facade | Complex subsystem interface | Cohesive module |
| Decorator | Repeatable cross-cutting behavior | Explicit function/context manager |
| Observer | Multiple interested consumers | Direct call for one consumer |
| State | Complex state-dependent behavior | Enum + explicit transition table |
| Command | Encapsulate operation intent | Function/use case |
| Specification | Composable domain predicates | Named predicate; consider SQL translation |
| Mediator | Coordination/pipeline genuinely needed | Direct invocation |
| Chain of Responsibility | Ordered processing steps | Loop of functions |
| Repository / UoW | Persistence policy / transaction | ORM Session when boundary permits |
| Transaction Script | Simple business flow | Often sufficient; extract domain as complexity grows |
| Dependency Injection | External construction/substitution | Constructor parameters or function args |

Strategy and factory are not automatically required just because there are two branches. Decorators must preserve signatures and avoid invisible business logic; observer delivery and error semantics must be clear.

## Example and anti-pattern

```python
from collections.abc import Callable

Transform = Callable[[str], str]

def normalize(value: str, transform: Transform) -> str:
    return transform(value.strip())

assert normalize(" a ", str.upper) == "A"
```
This is a lightweight Strategy when callers actually require different transforms. For a fixed transformation, call `str.upper` directly. Anti-pattern: abstract factory + singleton registry + mediator for one stable algorithm.

## Trade-offs, failure modes and security

- Global registries and singletons can hide state, lifetime and dependencies.
- Decorators and observers can hide failures, permissions or side effects.
- A generic abstraction may erase important business differences.
- Pattern combinations amplify debugging and testing cost; measure their benefit.

## Testing and review checklist

- [ ] Is the problem and reason for variation concrete?
- [ ] Was a function/direct call considered first?
- [ ] Are contracts, failure behavior and lifecycle testable?
- [ ] Does the selected pattern conform to approved architecture and dependency rules?

## Related documents

- ENG-001, ENG-003, PY-002, PY-008, KB-005

## References

- https://martinfowler.com/eaaCatalog/
- https://refactoring.guru/design-patterns/catalog
- https://docs.python.org/3.13/library/functools.html
