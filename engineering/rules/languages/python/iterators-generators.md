---
id: PY-009
version: 0.1.0
kind: rule
scope: python
applies_to:
- python
- streaming
- large-data
status: candidate
---

# Iterators, generators and bounded streaming

## Purpose and applicability

Process large or unbounded inputs with predictable memory and explicit resource lifetime.

## Mandatory instructions

- MUST NOT load an unbounded stream, object or CSV into memory without a justified size limit.
- MUST bound chunk, record, batch and outstanding work sizes; validate external record formats.
- MUST release streaming resources on failure and preserve backpressure.
- MUST NOT assume an iterator can be replayed or reused after exhaustion.

## Recommended practices

- SHOULD prefer iterators/generators for single-pass processing and lists for bounded collections needing random access or replay.
- SHOULD use itertools.batched for bounded batching on supported Python versions; handle the final partial batch.
- SHOULD parse CSV with the csv module, newline handling and explicit encoding; handle invalid rows per policy.
- SHOULD stream HTTP bodies to object storage or files with chunking, byte limits and timeouts; use multipart abort/cleanup on failure.
- SHOULD inspect partial batch responses and retry only failed retryable entries.

## Decision criteria

For bounded small lists, a list is appropriate. For large inputs, iterate over rows, batch publication and bound concurrency; avoid collecting all futures. Generators are lazy but individual records can still be arbitrarily large; validate sizes and total budgets. A streaming API must close resources when a consumer disconnects.

## Examples and anti-patterns

```python
import csv
from collections.abc import Iterator
from itertools import batched
from pathlib import Path

def validated_ids(path: Path) -> Iterator[str]:
    with path.open(encoding="utf-8", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, None) != ["recording_id"]:
            raise ValueError("unexpected header")
        for row in rows:
            if len(row) != 1 or not row[0] or len(row[0]) > 128:
                raise ValueError("invalid recording ID")
            yield row[0]

def record_batches(path: Path) -> Iterator[tuple[str, ...]]:
    from contextlib import closing

    with closing(validated_ids(path)) as records:
        yield from batched(records, 10)
```
Illustrative single-column CSV: adapt to the real schema, enforce total input/field size limits at ingestion, and close the outer generator if stopping early. An invalid row fails this stream; decide whether to quarantine or stop in the real workflow. Bad: `list(csv.DictReader(stream))` for an unbounded input or ignoring failed entries in a batch.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Is memory bounded by chunk/batch and queue size, not total input?
- [ ] Are malformed rows, final partial batch and early termination handled?
- [ ] Are resource closure and partial failures tested?
- [ ] Are downstream limits and retry/idempotency semantics explicit?

## Related rules and knowledge

- PY-003, PY-005, ENG-007, AWS-002

## References

- https://docs.python.org/3.13/library/itertools.html#itertools.batched
- https://docs.python.org/3.13/library/csv.html
- https://docs.python.org/3.13/reference/expressions.html#yield-expressions
