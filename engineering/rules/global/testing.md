---
id: ENG-005
version: 0.1.0
kind: rule
scope: global
applies_to:
- all
status: candidate
---

# Risk-based testing and regression protection

## Purpose and applicability

Validate observable behavior and failure modes, choosing the cheapest test that provides credible evidence.

## Mandatory instructions

- MUST add or update relevant tests for changed behavior, including negative paths and regressions where practical.
- MUST NOT weaken assertions, delete valid tests or mock the behavior under test merely to pass.
- MUST isolate production systems and credentials from automated tests unless explicitly authorized.
- MUST accurately report commands, results and untested behavior.

## Recommended practices

- SHOULD prefer unit tests for business invariants, integration tests for storage/network semantics and contract tests for interfaces.
- SHOULD use deterministic clocks, IDs and controlled dependencies rather than sleeps or real external services in unit tests.
- SHOULD test authorization failures, duplicate events, retries, rollback and concurrency when affected.
- SHOULD use property-based tests for invariants over many inputs when the project supports them.
- SHOULD treat coverage as a signal, not a substitute for meaningful assertions.

## Decision criteria

| Risk | Evidence |
| --- | --- |
| Pure validation | Parameterized unit test |
| SQL transaction/constraint | Integration test against compatible real database |
| API response and auth | HTTP boundary/contract tests |
| Retry and duplicate delivery | Fake failure injection plus integration where available |
| Dependency direction | Import rule or architecture test |

If integration infrastructure is unavailable, record the exact blocker and remaining scenario; do not replace it with a claim that mocks proved production behavior.

## Examples and anti-patterns

For an upload transition, test pending → uploaded, repeated completion, forbidden owner and missing object. Assert the persisted state and error contract, not merely that `repository.save` was called.

Anti-pattern: reimplementing the same status conditional in the test and asserting identical outputs.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Do tests fail for a plausible regression?
- [ ] Are boundary and failure paths covered according to risk?
- [ ] Are fixtures isolated and reproducible?
- [ ] Is the distinction between executed and proposed tests explicit?

## Related rules and knowledge

- ENG-004, PY-007, AGT-004

## References

- https://martinfowler.com/articles/practical-test-pyramid.html
- https://docs.pytest.org/en/stable/explanation/goodpractices.html
