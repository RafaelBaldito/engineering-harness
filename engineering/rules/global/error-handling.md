---
id: ENG-006
version: 0.1.0
kind: rule
scope: global
applies_to:
- all
status: candidate
---

# Error handling and failure semantics

## Purpose and applicability

Preserve failure causes while exposing safe, stable error contracts. Errors should express the actual failure, not hide it.

## Mandatory instructions

- MUST NOT swallow exceptions, return success after an unsuccessful required operation or log-and-continue without a defined recovery policy.
- MUST distinguish expected business/validation errors, infrastructure failures, transient failures and unexpected defects.
- MUST preserve causes when translating errors and avoid exposing internal stack traces or secrets to clients.
- MUST release resources and roll back incomplete transactions on failure.

## Recommended practices

- SHOULD catch narrow exceptions at the boundary that can recover or translate them.
- SHOULD map failures centrally at API or worker boundaries; avoid duplicating log messages at every layer.
- SHOULD use stable machine-readable error codes and correlation IDs.
- SHOULD distinguish retryable failures from permanent invalid requests; keep cancellation semantics intact.

## Decision criteria

| Failure | Expected action |
| --- | --- |
| Invalid input | Stable client error, no retry |
| Missing/forbidden resource | Policy-specific 404/403 |
| Known unique conflict | Map to domain conflict after rollback |
| Timeout after side effect may have occurred | Reconcile or use idempotency before retry |
| Unexpected defect | Fail safely, log sanitized diagnostics |

Exception translation should occur where the infrastructure-specific type is known. Do not catch broadly just to convert everything into a domain error.

## Examples and anti-patterns

```python
class InvalidQuantity(ValueError):
    pass

def parse_quantity(raw: str) -> int:
    try:
        quantity = int(raw)
    except ValueError as exc:
        raise InvalidQuantity("quantity must be an integer") from exc
    if quantity <= 0:
        raise InvalidQuantity("quantity must be positive")
    return quantity
```
Anti-pattern: `except Exception: return None` around a database write; it erases the difference between not found and failed.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Are error categories and retry semantics explicit?
- [ ] Are causes preserved and sensitive details excluded from responses?
- [ ] Does cleanup occur on both success and failure?
- [ ] Can the client distinguish a conflict from a transient outage?

## Related rules and knowledge

- ENG-004, ENG-007, PY-003, FW-001

## References

- https://docs.python.org/3.13/tutorial/errors.html
- https://www.rfc-editor.org/rfc/rfc9457
