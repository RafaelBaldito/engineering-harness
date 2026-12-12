---
id: KB-002
version: 0.1.0
kind: knowledge
scope: architecture
applies_to:
- architecture
- integration
- greenfield
status: candidate
---

# Hexagonal Architecture (Ports and Adapters)

Consultative knowledge, not a mandate to adopt the pattern.

## Definition and problem

An application exposes and consumes ports that describe meaningful interactions. Adapters translate technology-specific inputs and outputs into those contracts. Ports may be functions, protocols or application services; the hexagon is not a fixed number of layers.

## When to consider

- External APIs, queues, databases or runtime mechanisms are significant boundaries.
- A core should run independently of HTTP, Lambda events or database SDKs.
- Substituting a fake or alternate adapter provides testing or evolution benefits.

## When not to use

- A tiny script with one stable dependency and no reusable business policy.
- Creating an interface for every class merely to conform to a directory layout.
- Replacing an approved existing style without material benefit.

## Alternatives and decision criteria

Inbound/driving adapters invoke application behavior (HTTP, CLI, event handler). Outbound/driven adapters satisfy application-owned contracts (repository, S3, external API). Use a composition root for dependency assembly. A simple read adapter can return a projection through a query port; no domain entity is required just to display data. In a stricter architecture, keep SQL out of application even for reads.

## Example and anti-pattern

```python
from typing import Protocol

class ObjectLookup(Protocol):
    def exists(self, key: str) -> bool: ...

class CompleteRequest:
    def __init__(self, objects: ObjectLookup) -> None:
        self._objects = objects

    def execute(self, key: str) -> bool:
        return self._objects.exists(key)
```
This isolates one external lookup; real completion must also authorize and atomically persist state. The S3 adapter maps not-found and permission errors appropriately. Anti-pattern: application imports boto3 and catches ClientError directly despite an approved port boundary.

## Trade-offs, failure modes and security

- Ports must express application semantics, not simply duplicate an SDK API.
- Overly generic repository contracts can hide query behavior and ownership of transactions.
- Adapters need integration tests; core unit tests alone cannot establish provider semantics.
- A shared port can couple unrelated modules if consumer needs differ.

## Testing and review checklist

- [ ] Are ports owned by their consumers and free of infrastructure types where required?
- [ ] Are concrete adapters wired only at composition boundaries?
- [ ] Do failure, idempotency and authorization semantics survive translation?
- [ ] Are dependency constraints mechanically checkable?

## Related documents

- ENG-002, PY-002, KB-001, KB-005

## References

- https://alistair.cockburn.us/hexagonal-architecture/
- https://peps.python.org/pep-0544/
