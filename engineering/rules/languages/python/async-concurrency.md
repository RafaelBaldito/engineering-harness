---
id: PY-003
version: 0.1.0
kind: rule
scope: python
applies_to:
- python
- async-io
- concurrency
- external-io
status: candidate
---

# Async I/O, structured concurrency and parallelism

## Purpose and applicability

Choose the execution model from workload, library compatibility and runtime limits. Async is cooperative I/O concurrency, not automatic CPU parallelism.

## Mandatory instructions

- MUST NOT block an event loop with synchronous network, database, file or long CPU work; use native async APIs or deliberately bounded offload.
- MUST bound external deadlines, fan-out and queued work; preserve cancellation and cleanup.
- MUST NOT share mutable database sessions across concurrent tasks or threads.
- MUST NOT rely on untracked background tasks for durable work after a request or Lambda invocation completes.
- MUST NOT call asyncio.run from an active event loop in the same thread.

## Recommended practices

- SHOULD use synchronous code when dependencies and workload are synchronous, especially for simple Lambda handlers.
- SHOULD prefer TaskGroup for related tasks requiring structured lifetime and failure propagation; use gather only with explicit semantics.
- SHOULD use asyncio.timeout for an overall async budget and configure per-client connect/read/write/pool timeouts as appropriate.
- SHOULD use a bounded queue or worker pool for large streams; a semaphore alone does not bound the number of created tasks.
- SHOULD use asyncio.to_thread for unavoidable blocking I/O with bounded concurrency and explicit underlying client timeouts; cancelling the awaiting task does not stop an already-running thread.
- SHOULD consider processes or external workers for CPU-bound Python code; Python 3.13 free-threaded builds are optional, not the default deployment assumption.

## Decision criteria

| Workload | Prefer |
| --- | --- |
| boto3 + SQLAlchemy sync | Sync handler, bounded worker threads if justified |
| Async HTTP + async DB | Async end-to-end, independent sessions per concurrent task |
| Independent async I/O | TaskGroup + bounded concurrency + deadline |
| CPU-bound Python | Measure, consider process pool/external compute |
| Durable deferred work | Queue/workflow, not fire-and-forget task |

TaskGroup cancels siblings on non-cancellation failure and raises grouped errors. For partial-success semantics, handle expected item errors within each child and return typed results. Do not suppress CancelledError; cleanup in finally and propagate it.

## Examples and anti-patterns

```python
import asyncio
from collections.abc import Awaitable, Callable

async def load_pair(fetch: Callable[[str], Awaitable[str]]) -> tuple[str, str]:
    async with asyncio.timeout(5):
        async with asyncio.TaskGroup() as group:
            first = group.create_task(fetch("uploads"))
            second = group.create_task(fetch("reports"))
    return first.result(), second.result()
```
The caller supplies genuinely async I/O with its own client timeouts. Bad: `async def handler(): return requests.get(url).json()`; the event loop still blocks. In FastAPI a sync route is offloaded, but a sync helper called directly from an async route is not automatically offloaded.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Is the call chain consistently sync or async with justified boundary offload?
- [ ] Are timeout, cancellation, task failure and cleanup tested?
- [ ] Are concurrency and task creation bounded by downstream capacity?
- [ ] Are sessions and clients scoped safely, and durable work externalized?

## Related rules and knowledge

- ENG-007, PY-005, PY-009, FW-001, FW-002, AWS-001

## References

- https://docs.python.org/3.13/library/asyncio-task.html
- https://docs.python.org/3.13/library/concurrent.futures.html
- https://fastapi.tiangolo.com/async/
- https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html
