---
id: ENG-007
version: 0.1.0
kind: rule
scope: global
applies_to:
- external-io
- messaging
- distributed-systems
status: candidate
---

# Resilience, retries and idempotency

## Purpose and applicability

Prevent transient failures, overload and duplicate delivery from cascading. Apply controls according to the actual dependency and invocation semantics.

## Mandatory instructions

- MUST configure bounded deadlines/timeouts for external operations; account for connect, read and overall budgets where applicable.
- MUST bound retries and concurrency; avoid retry amplification across layers.
- MUST protect side-effecting retries and duplicate messages with idempotency or a documented reconciliation strategy.
- MUST define terminal failure handling and avoid infinite poison-message loops.

## Recommended practices

- SHOULD use exponential backoff with jitter for appropriate transient errors and honor provider retry hints.
- SHOULD use backpressure, queue age and downstream capacity to choose concurrency limits.
- SHOULD evaluate circuit breakers only when persistent dependency failures justify them.
- SHOULD design operational replay, DLQ monitoring and quarantine before enabling automated redrive.
- SHOULD use explicit retry classification rather than retrying all exceptions.

## Decision criteria

A timeout is not evidence that the remote write did not happen. A safe GET may be retried within its deadline; POST requires a provider idempotency key or reconciliation. For retries across SDK, worker and broker, calculate the maximum total attempts and elapsed time. Prefer an existing SDK policy when it satisfies the budget.

## Examples and anti-patterns

Example: processing an SQS event with a unique business event ID records the result transactionally before acknowledgment. A duplicate retrieves the existing result. Bad: mark completed in memory, acknowledge before commit, and retry forever on a malformed message.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Are retryable errors and limits documented?
- [ ] Can duplicate and out-of-order events preserve invariants?
- [ ] Are backpressure and timeout tests present?
- [ ] Can an operator see, diagnose and safely replay terminal failures?

## Related rules and knowledge

- ENG-006, ENG-008, ENG-009, KB-008, AWS-002

## References

- https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/
- https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/
- https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker
