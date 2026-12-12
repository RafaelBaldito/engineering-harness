---
id: AWS-001
version: 0.1.0
kind: rule
scope: aws
applies_to:
- aws-lambda
- aws-s3
- aws-rds
status: candidate
---

# AWS Lambda runtime and serverless API engineering

## Purpose and applicability

Design Lambda applications for stateless invocations, bounded concurrency and managed runtime constraints. Verify account-specific quotas and corporate infrastructure rather than hardcoding assumptions.

## Mandatory instructions

- MUST NOT depend on warm execution environments, /tmp persistence or post-return background work for correctness.
- MUST avoid request/user data in global mutable state and apply least-privilege IAM.
- MUST configure timeouts, retry semantics and idempotency according to invocation source; bound downstream concurrency.
- MUST keep secrets and presigned URLs out of logs; verify private network connectivity and allowed destinations.
- MUST respect infrastructure ownership and approved deployment unit boundaries.

## Recommended practices

- SHOULD reuse safe SDK clients and engines across warm invocations; handle stale connections and configuration rotation.
- SHOULD use measured memory/timeout/concurrency settings and budget downstream DB connections; evaluate reserved concurrency and RDS Proxy, not default adoption.
- SHOULD keep handlers/adapters separate from reusable core logic; test actual event format and Mangum/lifespan configuration where used.
- SHOULD use S3 direct upload/download for large payloads when suitable; unique object keys, least privilege, short expiry and post-upload validation.
- SHOULD evaluate S3 gateway endpoints, Secrets Manager access and NAT based on actual VPC routes and needs.
- SHOULD consider ECS or workflow for durable/long-running jobs beyond Lambda limits; verify runtime/service quotas when designing.

## Decision criteria

| Situation | Candidate |
| --- | --- |
| Sporadic low-volume API | Single Lambda with modular routes |
| Long-running download beyond function limit | ECS/worker, not increased Lambda timeout beyond limit |
| Spiky queue workload | SQS event mapping concurrency aligned with downstream capacity |
| Relational DB | Reused engine, scoped sessions, measured pool budget; evaluate proxy |
| Browser upload | Presigned PUT with verification and lifecycle policy |

API Gateway HTTP API v2 and REST API v1 differ in events and authorization capabilities. Confirm type and trust boundary before implementation. Lambda default environments may be reused or frozen; cleanup/shutdown timing is not a correctness mechanism.

## Examples and anti-patterns


Bad: create a Lambda per endpoint automatically, log full event/token, or make a presigned PUT public through bucket policy.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Are runtime, event format, IAM, VPC and secret access verified?
- [ ] Are timeout and downstream connection/concurrency budgets justified?
- [ ] Are S3 object authorization, integrity and expiry controls explicit?
- [ ] Are warm-state, retry and partial failure assumptions tested?

## Related rules and knowledge

- ENG-004, ENG-007, FW-001, FW-002, AWS-002

## References

- https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html
- https://docs.aws.amazon.com/lambda/latest/dg/services-rds.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html
- https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html
