---
id: AWS-002
version: 0.1.0
kind: rule
scope: aws
applies_to:
- event-driven
- messaging
- aws-sqs
- aws-eventbridge
- aws-sns
- aws-step-functions
- aws-ecs
status: candidate
---

# AWS event-driven and queue-based integration

## Purpose and applicability

Choose AWS messaging and orchestration services by delivery semantics, throughput, latency, durability and failure recovery. Assume duplicates unless the complete end-to-end effect is demonstrably protected.

## Mandatory instructions

- MUST identify event identity, source of truth, delivery/ordering guarantees, retry owner and acknowledgment boundary.
- MUST make consumers idempotent or reconcile side effects; ACK/delete only after durable success.
- MUST bound concurrency, retries, message sizes and processing time; configure visibility timeout and renewal for long-running SQS consumers.
- MUST handle per-entry batch results and partial failures; do not assume HTTP 200 means every SendMessageBatch entry succeeded.
- MUST define terminal failure policy, DLQ monitoring and controlled replay; avoid automatic infinite redrive.
- MUST NOT expose sensitive event payloads or signed URLs in logs; enforce least privilege.

## Recommended practices

- SHOULD use SQS as a buffer when downstream throughput is limited; monitor oldest-message age, backlog and expiry budgets.
- SHOULD use SNS for pub/sub fan-out, EventBridge for event routing/filtering, Step Functions for explicit durable workflows, ECS workers for long-running/custom concurrency.
- SHOULD configure Lambda SQS partial batch response (ReportBatchItemFailures) when appropriate; for FIFO stop processing after first failure and report failed/unprocessed messages to preserve order.
- SHOULD set SQS visibility timeout based on processing duration; for Lambda event mapping follow AWS guidance (at least six times function timeout plus batching window) and verify actual limits.
- SHOULD use an explicit outbox/checkpoint strategy for reliable discovery-to-publication; advance checkpoint only after durable forwarding or reconciliation.
- SHOULD separate terminal malformed/expired messages from transient retryable failures; refresh expired URLs via approved source when possible.

## Decision criteria

| Requirement | Candidate |
| --- | --- |
| Absorb spikes, independent consumer pacing | SQS + bounded consumers |
| Broadcast to multiple subscribers | SNS or EventBridge according to routing needs |
| Multi-step workflow with waits and state | Step Functions Standard when durability/history needs justify |
| Long-running external downloads | ECS worker with visibility renewal and graceful shutdown |
| DB write plus event | Outbox/CDC or explicitly reconciled state machine |

Standard SQS is at-least-once and best-effort ordering. FIFO deduplication/ordering scopes do not guarantee exactly-once business effects. Distinguish Lambda batch response from ECS manual receipt-handle deletion. Step Functions execution type and integration retry semantics must be checked individually.

## Examples and anti-patterns


Bad: EventBridge fan-out directly to unlimited workers with no downstream control, or redrive every night without distinguishing poison and transient failures.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Are event contracts, idempotency and commit/ACK failure windows explicit?
- [ ] Are visibility, timeout, partial batch and FIFO behavior tested where relevant?
- [ ] Are quotas, concurrency and age/expiry monitored against SLA?
- [ ] Are DLQ replay, quarantine, privacy and external ownership defined?

## Related rules and knowledge

- ENG-007, ENG-008, ENG-009, PY-009, KB-008, AWS-001

## References

- https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html
- https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_SendMessageBatch.html
- https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html
