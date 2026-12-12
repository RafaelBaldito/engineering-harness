---
id: ENG-010
version: 0.1.0
kind: rule
scope: global
applies_to:
- http-api
status: candidate
---

# HTTP API contracts and compatibility

## Purpose and applicability

Design explicit, secure, stable interfaces. Respect existing API contracts and corporate gateway ownership.

## Mandatory instructions

- MUST validate input and authorization on server-side boundaries.
- MUST NOT silently change public request/response contracts or status semantics.
- MUST bound collection reads and expensive inputs; define pagination or a documented fixed limit.
- MUST use safe GET semantics: no requested business state mutation.
- MUST define a safe error representation without secrets or stack traces.

## Recommended practices

- SHOULD use resource-oriented paths, meaningful HTTP methods and explicit response models.
- SHOULD distinguish 201 created, 202 accepted, 204 no content, 400/422 validation per project, 401 unauthenticated, 403 forbidden and 409 conflict.
- SHOULD define retry/idempotency behavior for writes and deterministic ordering for lists.
- SHOULD version breaking changes according to the existing API policy and keep OpenAPI synchronized.
- SHOULD consider ETag/If-Match or explicit versions when concurrent updates can conflict.

## Decision criteria

POST creates or invokes a command; use idempotency keys where repeated creation is problematic. PUT replaces a resource representation and is defined as idempotent; PATCH can be designed idempotently but is not inherently so. 202 requires a status/recovery contract when clients need completion. A 204 response has no body.

## Examples and anti-patterns

Good: `POST /uploads` returns 201 only after PENDING is committed, plus ID and presigned URL; `GET /uploads` returns an explicitly limited ordered list. Bad: a GET endpoint that marks upload complete or returns every row and internal credentials.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Are schemas, status codes and auth requirements explicit?
- [ ] Are retry, pagination and concurrent updates defined?
- [ ] Are public contracts and compatibility tests updated?
- [ ] Are gateway/infra changes tracked in the proper repository?

## Related rules and knowledge

- ENG-004, ENG-006, ENG-008, FW-001

## References

- https://www.rfc-editor.org/rfc/rfc9110
- https://www.rfc-editor.org/rfc/rfc9457
- https://spec.openapis.org/oas/latest.html
