# Engineering rule and knowledge index

Version: 0.1.0. Package-relative paths; 37 technical documents. Rules are normative only when applicable. Knowledge is consultative.

Start with `rule-precedence.md` and the project profile, then use this index to select task-relevant documents. Read phase-specific guidance and record applicable IDs once in the task record. Do not load all documents by default.

| ID | Document | Scope / applicability | Kind |
| --- | --- | --- | --- |
| ENG-001 | [Engineering principles (SOLID, KISS, YAGNI, DRY)](rules/global/engineering-principles.md) | all | rule |
| ENG-002 | [Architecture and module boundaries](rules/global/architecture.md) | all | rule |
| ENG-003 | [Code quality and maintainability](rules/global/code-quality.md) | all | rule |
| ENG-004 | [Secure engineering and trust boundaries](rules/global/security.md) | all | rule |
| ENG-005 | [Risk-based testing and regression protection](rules/global/testing.md) | all | rule |
| ENG-006 | [Error handling and failure semantics](rules/global/error-handling.md) | all | rule |
| ENG-007 | [Resilience, retries and idempotency](rules/global/resilience.md) | external-io, messaging, distributed-systems | rule |
| ENG-008 | [Data integrity, transactions and concurrency](rules/global/data-integrity.md) | persistence, distributed-systems | rule |
| ENG-009 | [Observability and operational evidence](rules/global/observability.md) | service, external-io, messaging | rule |
| ENG-010 | [HTTP API contracts and compatibility](rules/global/api-design.md) | http-api | rule |
| PY-001 | [Python 3.13 typing and static contracts](rules/languages/python/typing.md) | python | rule |
| PY-002 | [Protocols, ABCs and dependency inversion](rules/languages/python/protocols.md) | python, architecture-boundary | rule |
| PY-003 | [Async I/O, structured concurrency and parallelism](rules/languages/python/async-concurrency.md) | python, async-io, concurrency, external-io | rule |
| PY-004 | [Python data modeling and validation boundaries](rules/languages/python/data-modeling.md) | python, data-modeling | rule |
| PY-005 | [Resource lifetime and deterministic cleanup](rules/languages/python/resource-management.md) | python, external-io, persistence | rule |
| PY-006 | [Python dependency management and packaging](rules/languages/python/dependency-management.md) | python | rule |
| PY-007 | [Python testing with pytest](rules/languages/python/testing.md) | python, testing | rule |
| PY-008 | [Python idioms, conventions and object design](rules/languages/python/language-conventions.md) | python | rule |
| PY-009 | [Iterators, generators and bounded streaming](rules/languages/python/iterators-generators.md) | python, streaming, large-data | rule |
| PY-010 | [Python linting, formatting and static analysis](rules/languages/python/code-quality.md) | python, quality-gates | rule |
| KB-001 | [Clean Architecture](knowledge/architecture/clean-architecture.md) | architecture, greenfield, domain-complexity | knowledge |
| KB-002 | [Hexagonal Architecture (Ports and Adapters)](knowledge/architecture/hexagonal-architecture.md) | architecture, integration, greenfield | knowledge |
| KB-003 | [Vertical Slice Architecture](knowledge/architecture/vertical-slice.md) | architecture, feature-first, greenfield | knowledge |
| KB-004 | [CQRS (Command Query Responsibility Segregation)](knowledge/architecture/cqrs.md) | architecture, persistence, cqrs | knowledge |
| KB-005 | [Repository and Unit of Work](knowledge/architecture/repository-unit-of-work.md) | architecture, persistence, architecture-boundary | knowledge |
| KB-006 | [Domain-Driven Design (strategic and tactical)](knowledge/architecture/ddd.md) | architecture, domain-complexity | knowledge |
| KB-007 | [Application design patterns and simpler alternatives](knowledge/architecture/design-patterns.md) | architecture, design-patterns | knowledge |
| KB-008 | [Distributed system and integration patterns](knowledge/architecture/distributed-system-patterns.md) | architecture, distributed-systems, messaging, external-io | knowledge |
| AGT-001 | [Agent scope, authority and change control](rules/agent-engineering/scope-control.md) | all | rule |
| AGT-002 | [Evidence-based research and context discovery](rules/agent-engineering/evidence-based-research.md) | all | rule |
| AGT-003 | [Planning and architecture decision control](rules/agent-engineering/planning.md) | planning, all | rule |
| AGT-004 | [Implementation verification and completion evidence](rules/agent-engineering/verification.md) | implementation, review, all | rule |
| AGT-005 | [Independent engineering review](rules/agent-engineering/independent-review.md) | review, all | rule |
| FW-001 | [FastAPI HTTP adapters and Pydantic v2](rules/frameworks/fastapi.md) | fastapi, http-api | rule |
| FW-002 | [SQLAlchemy 2.x sessions, transactions and pooling](rules/frameworks/sqlalchemy.md) | sqlalchemy, persistence | rule |
| AWS-001 | [AWS Lambda runtime and serverless API engineering](rules/platforms/aws/lambda.md) | aws-lambda, aws-s3, aws-rds | rule |
| AWS-002 | [AWS event-driven and queue-based integration](rules/platforms/aws/event-driven.md) | event-driven, messaging, aws-sqs, aws-eventbridge, aws-sns, aws-step-functions, aws-ecs | rule |

## Quick selection examples

| Task | Additional guidance beyond mandatory baseline |
| --- | --- |
| Simple FastAPI endpoint | ENG-010, ENG-009, FW-001, PY-004; persistence rules if affected |
| Hexagonal integration port | PY-002, KB-002 if design decision needed, ENG-007 for external I/O |
| DB state transition | ENG-008, FW-002, PY-005, PY-007 |
| Concurrent HTTP calls | PY-003, ENG-007, PY-005 |
| Large CSV dispatch | PY-009, AWS-002, ENG-007, ENG-008, ENG-009 |
| Greenfield architecture | ENG-002, AGT-003; relevant KB-001 through KB-008 only as needed |
| Review | AGT-005, AGT-004 plus same applicable technical rules |

Examples are illustrative, not exhaustive; select all actually applicable rules using confirmed scope.
