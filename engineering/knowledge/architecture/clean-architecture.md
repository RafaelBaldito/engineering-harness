---
id: KB-001
version: 0.1.0
kind: knowledge
scope: architecture
applies_to:
- architecture
- greenfield
- domain-complexity
status: candidate
---

# Clean Architecture

Consultative knowledge, not a mandate to adopt the pattern.

## Definition and problem

Clean Architecture places business policy inside, with implementation details outside. Its dependency rule concerns source-code dependencies: outer mechanisms depend on inner policy; runtime control may flow outward through ports. Circles are conceptual, not mandatory directories.

## When to consider

- Complex business invariants need isolation from persistence and delivery mechanisms.
- Several input/output technologies must evolve independently of policy.
- Long-lived product behavior warrants fast core tests and explicit use cases.

## When not to use

- Simple scripts or CRUD with little business logic where multiple layers only pass data through.
- Existing approved architecture meets requirements without structural changes.
- The proposed separation adds mapping and indirection without a demonstrable boundary.

## Alternatives and decision criteria

| Style | Main emphasis |
| --- | --- |
| Clean | Policy and dependency direction |
| Hexagonal | External interaction through ports/adapters |
| Vertical slice | Change locality by use case |
| Transaction script | Straightforward sequential business operation |

These can be combined. A modular monolith can have clean boundaries inside selected modules. For greenfield, document what will change independently and why the separation pays for itself.

## Example and anti-pattern

A core `complete_upload` use case consumes a storage verification port and repository; adapters translate HTTP, S3 and SQL. The composition root wires concrete classes. The domain owns allowed state transitions; framework error types stay outside.

Anti-pattern: domain imports SQLAlchemy or FastAPI to implement rules while calling itself framework-independent. Another anti-pattern: a mandatory four-layer ceremony for every trivial query.

## Trade-offs, failure modes and security

- Extra models and mapping can be costly; reuse representations when allowed by project boundaries.
- A port does not automatically ensure transactional correctness; identify the owner of commits.
- Do not confuse dependency inversion with security: authorization and trust boundaries still need enforcement.
- Misplaced shared modules can become a coupling hub.

## Testing and review checklist

- [ ] Can core behavior be tested without framework boot or a database?
- [ ] Do dependency directions match the approved rules?
- [ ] Are use cases cohesive and abstractions justified?
- [ ] Are mapping, failure and transaction semantics tested at adapters?

## Related documents

- ENG-002, PY-002, KB-002, KB-003

## References

- https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html
- https://alistair.cockburn.us/hexagonal-architecture/
