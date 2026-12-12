---
id: FW-001
version: 0.1.0
kind: rule
scope: framework
applies_to:
- fastapi
- http-api
status: candidate
---

# FastAPI HTTP adapters and Pydantic v2

## Purpose and applicability

Build clear HTTP boundaries while respecting project architecture and sync/async dependencies. FastAPI is a delivery mechanism, not the owner of domain policy.

## Mandatory instructions

- MUST validate request and response contracts and enforce approved authorization per protected endpoint/resource.
- MUST NOT trust client-supplied identity or arbitrary forwarded headers; verify the gateway trust path or token locally as required.
- MUST NOT block the event loop with sync I/O inside async handlers; use sync routes for sync dependencies or deliberate offload.
- MUST keep response/error serialization free of secrets and internal fields.
- MUST ensure required commits complete before successful responses; do not rely on dependency teardown timing for commit.

## Recommended practices

- SHOULD organize APIRouter by feature, use explicit response models, status codes and dependency injection at HTTP boundaries.
- SHOULD keep handlers thin when architecture defines use cases; do not inject FastAPI Depends into core classes.
- SHOULD use Pydantic v2 model_validate/model_dump and ConfigDict where needed; choose strict/coercion behavior deliberately.
- SHOULD manage clients and engine through appropriate lifetime hooks or runtime reuse; verify ASGI adapter lifespan behavior.
- SHOULD centralize mapping of domain/application errors to HTTP and keep OpenAPI aligned.
- SHOULD limit payload and pagination; use streaming/file upload controls appropriate to infrastructure.

## Decision criteria

| Dependencies | Handler |
| --- | --- |
| boto3 + sync Session | def route; framework runs it in threadpool |
| Async HTTP + AsyncSession | async def with awaited calls |
| Mixed | Explicit boundary offload, isolated resources |

A sync helper called from async def is not automatically offloaded. FastAPI BackgroundTasks are not a durable queue. Authentication dependencies and permission checks may be separate; both are needed for protected resources.

## Examples and anti-patterns

```python
from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict

router = APIRouter()

class UploadRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    filename: str

class UploadResponse(BaseModel):
    id: str

# Illustrative public health endpoint; protected upload routes require auth.
@router.get("/health", response_model=dict[str, str])
def health() -> dict[str, str]:
    return {"status": "ok"}
```
For protected upload routes, inject a verified principal and use case via the composition boundary, authorize resource access, and return the explicit response schema. Bad: `async def` directly calling a sync SQLAlchemy session, or returning the ORM entity with internal attributes.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Are handlers consistent with sync/async libraries and session lifetimes?
- [ ] Are auth, validation, response schemas and exception mapping explicit?
- [ ] Are HTTP status codes, OpenAPI and contract tests aligned?
- [ ] Are adapter lifespan, transaction commit and gateway ownership understood?

## Related rules and knowledge

- ENG-004, ENG-010, PY-003, PY-004, FW-002, AWS-001

## References

- https://fastapi.tiangolo.com/async/
- https://fastapi.tiangolo.com/tutorial/dependencies/
- https://fastapi.tiangolo.com/tutorial/response-model/
- https://docs.pydantic.dev/latest/concepts/models/
