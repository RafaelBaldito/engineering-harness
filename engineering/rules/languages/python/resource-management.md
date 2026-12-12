---
id: PY-005
version: 0.1.0
kind: rule
scope: python
applies_to:
- python
- external-io
- persistence
status: candidate
---

# Resource lifetime and deterministic cleanup

## Purpose and applicability

Make ownership and lifetime explicit for files, sockets, SDK clients, database sessions, locks and streaming responses.

## Mandatory instructions

- MUST close or release owned resources on success, exception and cancellation.
- MUST NOT share request-scoped mutable state globally or between concurrent consumers.
- MUST ensure database commit/rollback is complete before reporting success.
- MUST bound resource consumption for untrusted or large inputs.

## Recommended practices

- SHOULD use with/async with and contextlib.ExitStack/AsyncExitStack for multiple dynamic resources.
- SHOULD reuse expensive clients/engines when supported by runtime and library; manage shutdown and stale connection recovery.
- SHOULD use try/finally when a context manager is not available.
- SHOULD stream in bounded chunks and close both source and destination on errors; abort incomplete multipart uploads where applicable.
- SHOULD manage process-local caches with bounded size, expiry and no correctness dependency on persistence.

## Decision criteria

A session is an operation-scoped mutable unit of work, not a global connection pool. An engine can be process-scoped when thread/fork behavior and runtime permit. An async client is tied to its lifecycle/event loop; do not assume arbitrary cross-loop reuse. A generator holding a file open must be exhausted or explicitly closed.

## Examples and anti-patterns

```python
from contextlib import contextmanager
from collections.abc import Iterator
from pathlib import Path
from typing import BinaryIO

@contextmanager
def open_payload(path: Path) -> Iterator[BinaryIO]:
    with path.open("rb") as stream:
        yield stream
```
Good: `with SessionLocal.begin() as session:` at a transaction boundary, with no other layer committing. Bad: a singleton session, or closing a response only on success.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Is the owner and scope of each resource identified?
- [ ] Do exceptions and cancellation close all owned resources?
- [ ] Are connection pool, file size and memory bounded?
- [ ] Are external calls outside transaction locks where possible?

## Related rules and knowledge

- PY-003, PY-009, FW-002, AWS-001

## References

- https://docs.python.org/3.13/library/contextlib.html
- https://docs.sqlalchemy.org/en/20/orm/session_basics.html
- https://docs.python.org/3.13/library/io.html
