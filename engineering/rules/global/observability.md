---
id: ENG-009
version: 0.1.0
kind: rule
scope: global
applies_to:
- service
- external-io
- messaging
status: candidate
---

# Observability and operational evidence

## Purpose and applicability

Provide useful diagnostics without sensitive-data leakage or unbounded telemetry cost.

## Mandatory instructions

- MUST NOT log credentials, raw tokens, signed URLs or sensitive payloads; follow data classification and retention policies.
- MUST emit actionable failure evidence for critical operations, including safe correlation identifiers.
- MUST NOT use unbounded identifiers such as user ID, object key or request ID as metric labels by default.

## Recommended practices

- SHOULD use structured logs with operation, outcome, latency, correlation ID and safe error code.
- SHOULD propagate correlation/trace context across HTTP and messages without trusting arbitrary client identity.
- SHOULD monitor rate, errors, duration and saturation; for queues include oldest-message age, backlog, retry and DLQ counts.
- SHOULD define alerts tied to user impact or recovery deadlines and document operational response.
- SHOULD use existing instrumentation (CloudWatch, Datadog, OpenTelemetry) before adding vendors.

## Decision criteria

Logs explain individual failures; metrics expose trends and capacity; traces connect distributed spans. Choose the minimum instrumentation needed to diagnose an outage. Use request IDs in logs/traces, bounded outcome/status dimensions in metrics. Avoid duplicate exception logging at every layer.

## Examples and anti-patterns

Good structured event: `operation=complete_upload outcome=conflict error_code=INVALID_TRANSITION correlation_id=...`. Bad: dumping the request, access token and full presigned URL into a debug log.

For an expiring download URL pipeline, alert on queue age relative to remaining URL lifetime rather than only queue depth.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Can an operator trace a failed request across boundaries?
- [ ] Are logs redacted and metrics cardinality bounded?
- [ ] Are queue age or latency alarms meaningful for the SLA?
- [ ] Does telemetry distinguish retryable errors, permanent failures and successes?

## Related rules and knowledge

- ENG-004, ENG-006, ENG-007, AWS-002

## References

- https://opentelemetry.io/docs/concepts/signals/
- https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
