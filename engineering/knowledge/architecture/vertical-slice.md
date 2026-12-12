---
id: KB-003
version: 0.1.0
kind: knowledge
scope: architecture
applies_to:
- architecture
- feature-first
- greenfield
status: candidate
---

# Vertical Slice Architecture

Consultative knowledge, not a mandate to adopt the pattern.

## Definition and problem

Organize code by business operation or change axis, rather than grouping every controller, service and repository globally. Each slice owns its request, handling, validation and result as appropriate; shared infrastructure remains available.

## When to consider

- Features evolve independently and delivery speed depends on change locality.
- CRUD or application workflows vary in complexity across operations.
- Cross-layer folders make one change scatter through the codebase.

## When not to use

- A shared domain invariant would be duplicated into every slice.
- Independent slices would bypass approved domain or transaction boundaries.
- Existing code already achieves locality without restructuring.

## Alternatives and decision criteria

Feature-first modules group related operations; strict vertical slices may go further and organize each operation separately. Neither requires a mediator framework, separate databases or CQRS with distinct models. A slice may use a transaction script for simple logic or a rich domain model and ports for complex behavior. In a strict hexagonal project, a slice delegates persistence to a port instead of directly importing an ORM.

## Example and anti-pattern

Example layout:

```text
uploads/
  domain/
  application/
    request_upload.py
    complete_upload.py
    list_uploads.py
  adapters/
    inbound/http.py
    outbound/postgres.py
```
This is feature-first hexagonal with vertical-slice principles, not necessarily strict VSA. In a simpler approved VSA system, a query handler may use direct ORM access. Avoid global `services/` with one giant UploadService handling unrelated features, or duplicating the same status invariant in every handler.

## Trade-offs, failure modes and security

- Copying code between slices can drift when it represents the same business rule.
- Cross-slice dependencies and shared helpers require intentional ownership.
- Separate features do not automatically imply separate deployment units or teams.
- Read and write paths still need consistent authorization and contracts.

## Testing and review checklist

- [ ] Can a feature change be localized without violating shared invariants?
- [ ] Is cross-slice sharing justified by common semantics?
- [ ] Is the dependency direction consistent with project rules?
- [ ] Do tests cover each operation and shared invariants?

## Related documents

- ENG-001, ENG-002, KB-001, KB-002, KB-004

## References

- https://www.jimmybogard.com/vertical-slice-architecture/
- https://martinfowler.com/bliki/MonolithFirst.html
