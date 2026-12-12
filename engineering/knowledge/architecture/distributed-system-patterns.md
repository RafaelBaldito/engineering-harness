---
id: KB-008
version: 0.1.0
kind: knowledge
scope: architecture
applies_to:
- architecture
- distributed-systems
- messaging
- external-io
status: candidate
---

# Distributed system and integration patterns

Consultative knowledge, not a mandate to adopt the pattern.

## Definition and problem

Distributed systems fail partially and deliver data with varying guarantees. Patterns address concrete delivery, consistency and capacity problems. They do not remove the need for source-of-truth, idempotency, observability and recovery design.

## When to consider

- Independent services and databases need reliable integration or cross-system state changes.
- Spikes exceed downstream capacity or external dependencies fail intermittently.
- Message duplication, large payloads, replay or migration are actual requirements.

## When not to use

- A single local transaction or direct call meets reliability and latency requirements.
- A broker or workflow would introduce eventual consistency without a benefit.
- Operational ownership, retention or recovery procedures are absent.

## Alternatives and decision criteria

| Pattern | Use when | Key trade-off |
| --- | --- | --- |
| Transactional Outbox | DB and publish need durable coordination | Relay lag and duplicate publication |
| Transactional Inbox | Consumer needs atomic deduplication with local writes | Retention and event identity |
| Saga | Multi-service business workflow needs compensation | No automatic global rollback/isolation |
| Retry/backoff/jitter | Transient dependency errors | Amplification; side effects require idempotency |
| Circuit Breaker | Persistent failure should fail fast | Thresholds and recovery probes |
| Bulkhead | One dependency/tenant must not exhaust all capacity | Capacity allocation |
| DLQ/quarantine | Terminal failures need inspection/replay | Ownership, retention and poison loops |
| Queue-based load leveling | Smooth spikes | Lag and expiry deadlines |
| Competing Consumers | Independent messages scale horizontally | Ordering and idempotency |
| Claim Check | Payload too large for message | Access, lifecycle and dangling references |
| Cache Aside | Repeated reads justify caching | Staleness, invalidation and authorization |
| Scatter Gather | Combine independent dependency results | Fan-out, deadline and partial success |
| Strangler Fig | Gradual legacy migration | Routing and dual-system consistency |
| Anti-Corruption Layer | External semantics differ | Mapping maintenance |
| Event Sourcing | Event history is authoritative state | Evolution, projections, replay and privacy |

Prefer local transaction first. For outbox, insert domain state and event in the same transaction; relay publishes and marks progress, accepting possible duplicates. An inbox uniqueness key and business effect belong in one local transaction when possible. For external irreversible effects use provider idempotency/reconciliation, not only an inbox flag.

## Example and anti-pattern


Anti-pattern: write DB then publish, assume both atomic, and automatically replay every DLQ item indefinitely even when signed URLs expire.

## Trade-offs, failure modes and security

- Ordering is scoped; standard queues may duplicate or reorder messages.
- Acknowledge only after durable completion. If a side effect succeeds before ACK, retry must reconcile it.
- Compensations may fail and require manual recovery; never assume Saga equals ACID.
- Messages and stored payloads need authorization, encryption, retention and redaction.
- Cache key and invalidation must preserve tenant/resource access.

## Testing and review checklist

- [ ] Are failure windows and delivery guarantees explicit for each boundary?
- [ ] Are deduplication identity, replay and retention defined?
- [ ] Are capacity, queue age and downstream quotas addressed?
- [ ] Are compensations, poison events, duplicate delivery and partial failures tested?

## Related documents

- ENG-007, ENG-008, ENG-009, AWS-002, KB-004

## References

- https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html
- https://learn.microsoft.com/en-us/azure/architecture/patterns/
- https://learn.microsoft.com/en-us/azure/architecture/patterns/saga
- https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/
