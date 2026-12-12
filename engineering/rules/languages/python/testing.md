---
id: PY-007
version: 0.1.0
kind: rule
scope: python
applies_to:
- python
- testing
status: candidate
---

# Python testing with pytest

## Purpose and applicability

Apply ENG-005 using idiomatic pytest practices and credible dependency substitutes.

## Mandatory instructions

- MUST test observable behavior, including relevant negative paths, without production credentials or real side effects by default.
- MUST NOT alter correct expectations to mask a defect or patch the function being tested.
- MUST keep tests deterministic and avoid uncontrolled network or time dependencies.

## Recommended practices

- SHOULD use arrange-act-assert, parameterization, focused fixtures and temporary directories.
- SHOULD prefer fakes for meaningful ports; use autospec/spec_set mocks where interaction is the contract.
- SHOULD patch the name where the system under test looks it up, not automatically the defining module.
- SHOULD use pytest.raises with meaningful error assertions and async support matching project configuration.
- SHOULD use a compatible real database for dialect-specific behavior and rollback/constraint tests; do not claim SQLite proves PostgreSQL semantics.
- SHOULD keep fixture scope narrow unless expensive setup and safe reset justify broader scope.

## Decision criteria

Unit tests need no network. Integration tests check adapter semantics and can use approved containers/fixtures. Contract tests validate external shapes and error behavior. For async tests use the approved pytest-asyncio/AnyIO setup, not nested asyncio.run. For timeouts, use controlled fake responses or events instead of arbitrary sleeps.

## Examples and anti-patterns

```python
import pytest

def normalize_name(value: str) -> str:
    if not value.strip():
        raise ValueError("empty name")
    return value.strip()

@pytest.mark.parametrize("raw,expected", [(" a ", "a"), ("b", "b")])
def test_normalize_name(raw: str, expected: str) -> None:
    assert normalize_name(raw) == expected

def test_reject_empty_name() -> None:
    with pytest.raises(ValueError, match="empty name"):
        normalize_name(" ")
```
Bad: a test that only asserts a mock returned its configured value.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Do tests cover success and relevant failures with meaningful assertions?
- [ ] Are mocks/fakes used at the correct boundaries?
- [ ] Are fixtures independent, resources cleaned up and async tests properly configured?
- [ ] Are exact executed commands and skipped tests reported?

## Related rules and knowledge

- ENG-005, PY-002, PY-003, AGT-004

## References

- https://docs.pytest.org/en/stable/how-to/parametrize.html
- https://docs.pytest.org/en/stable/how-to/fixtures.html
- https://docs.python.org/3.13/library/unittest.mock.html#where-to-patch
