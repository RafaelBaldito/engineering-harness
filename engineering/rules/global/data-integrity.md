---
id: ENG-008
version: 0.1.0
kind: rule
scope: global
applies_to:
- persistence
- distributed-systems
status: candidate
---

# Data integrity, transactions and concurrency

## Purpose and applicability

Protect authoritative state and explicit consistency requirements, including concurrent writers and partial failures across systems.

## Mandatory instructions

- MUST identify source of truth, business invariants and transaction boundaries for changed writes.
- MUST enforce critical invariants using atomic operations or database constraints where supported, not only read-then-write checks.
- MUST NOT claim atomicity across independent services without an actual atomic mechanism.
- MUST commit required state before returning durable success or acknowledging a message.
- MUST define recovery for partial failures and preserve schema ownership.

## Recommended practices

- SHOULD use uniqueness, foreign keys and check constraints when ownership and schema permit.
- SHOULD use optimistic version checks, conditional writes or locking according to contention and invariants.
- SHOULD keep transactions short; avoid external network calls while holding locks unless justified.
- SHOULD consider outbox/CDC for durable DB-to-broker publication and idempotent consumers.
- SHOULD define retention, UTC timestamp handling and audit provenance.

## Decision criteria

| Operation | Candidate |
| --- | --- |
| Single relational aggregate change | Local transaction |
| Concurrent state transition | Conditional update or row lock |
| DB write plus message | Outbox/CDC with relay, or explicitly accepted reconciliation |
| Cross-service workflow | Saga or explicit state machine if required |
| Read model | Document lag and read-after-write needs |

Isolation level alone is not a substitute for understanding the actual invariant and conflict behavior.

## Examples and anti-patterns

Illustrative SQL (bind parameters through the driver):

```sql
UPDATE uploads
SET status = :new_status, version = version + 1
WHERE id = :id AND version = :expected_version AND status = :old_status;
```
Check affected row count. On zero, reload or return a conflict per contract; never blindly overwrite concurrent updates. Anti-pattern: `SELECT status` then unconditional `UPDATE` in separate transactions.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Are uniqueness, conflicts and rollback tested?
- [ ] Is commit ownership singular and explicit?
- [ ] Is there a recovery path for each cross-system failure window?
- [ ] Are timestamps, identities and state transitions unambiguous?

## Related rules and knowledge

- ENG-007, FW-002, KB-005, KB-008

## References

- https://www.postgresql.org/docs/current/transaction-iso.html
- https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html
