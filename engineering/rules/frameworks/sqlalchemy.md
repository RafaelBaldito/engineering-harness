---
id: FW-002
version: 0.1.0
kind: rule
scope: framework
applies_to:
- sqlalchemy
- persistence
status: candidate
---

# SQLAlchemy 2.x sessions, transactions and pooling

## Purpose and applicability

Use SQLAlchemy 2.x according to its session/transaction model. Keep schema ownership and data integrity explicit; choose synchronous or asynchronous stack consistently.

## Mandatory instructions

- MUST isolate Session per concurrent thread/unit of work and AsyncSession per concurrent task; never share mutable sessions concurrently.
- MUST define a single commit/rollback owner per transaction and complete required writes before success/ACK.
- MUST use parameter binding, explicit query bounds and concurrency-safe writes where invariants require them.
- MUST respect external schema ownership; do not create migrations or run create_all where prohibited.
- MUST NOT assume flush equals commit or a database pool is globally shared across Lambda environments.

## Recommended practices

- SHOULD use select(), execute()/scalars(), typed Mapped and mapped_column for new 2.x code consistent with local conventions.
- SHOULD reuse Engine per suitable process/execution environment, scope sessions locally and use sessionmaker/context managers.
- SHOULD design eager/explicit loading or projections to avoid N+1 and implicit I/O, especially with AsyncSession.
- SHOULD size pool_size and max_overflow against instance count and DB connection budget; evaluate pool_pre_ping/recycle based on stale connection behavior.
- SHOULD keep transactions short, use constraints and optimistic locking/conditional updates where justified.
- SHOULD integration-test PostgreSQL-specific constraints, transactions and concurrent state changes.

## Decision criteria

For a sync BFF, `sessionmaker(engine)` creates per-operation sessions; a single engine may be reused. For Lambda approximate potential pooled connections as active/warm environments × (pool_size + max_overflow), plus other clients; idle environments may retain connections and reserved concurrency alone is not an exact cap on all live DB connections. Evaluate measured capacity, RDS Proxy and connection lifetime; no mandatory proxy. Async sessions require an async driver/engine; no implicit concurrent sharing.

## Examples and anti-patterns

```python
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy import literal

# Local illustrative example; real configuration uses approved secrets.
engine = create_engine("sqlite+pysqlite:///:memory:")
SessionLocal = sessionmaker(engine)
with SessionLocal.begin() as session:
    value = session.scalar(select(literal(1)))
assert value == 1
engine.dispose()
```
This demonstrates lifetime only, not PostgreSQL semantics. In production keep engine lifetime separate from request/session lifetime. Bad: module-global Session, commit inside every repository method, unbounded `select(Model)` or schema creation at startup against externally owned DB.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Are engine, session and transaction lifetimes separated?
- [ ] Are commits, rollbacks and conflicts tested against the target DB?
- [ ] Are queries bounded and N+1/implicit loading considered?
- [ ] Are pooling, secrets and schema ownership aligned with deployment?

## Related rules and knowledge

- ENG-008, PY-003, PY-005, KB-005, AWS-001

## References

- https://docs.sqlalchemy.org/en/20/orm/session_basics.html
- https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html
- https://docs.sqlalchemy.org/en/20/core/pooling.html
- https://docs.aws.amazon.com/lambda/latest/dg/services-rds.html
