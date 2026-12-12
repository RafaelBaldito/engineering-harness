---
id: PY-010
version: 0.1.0
kind: rule
scope: python
applies_to:
- python
- quality-gates
status: candidate
---

# Python linting, formatting and static analysis

## Purpose and applicability

Use existing project configuration to produce repeatable code quality evidence; tools complement but do not replace design review.

## Mandatory instructions

- MUST inspect pyproject.toml, CI and existing lint/type/test commands before executing or changing quality gates.
- MUST NOT weaken configurations, add broad noqa/type-ignore directives or delete failing tests to obtain a green result.
- MUST report failures and unavailable tools separately from passes.

## Recommended practices

- SHOULD use Ruff lint and format where approved, Mypy or the existing type checker, pytest and coverage for behavior.
- SHOULD run read-only checks first (ruff check, ruff format --check); apply scoped formatting when authorized.
- SHOULD use import-linter or architecture tests for dependency contracts where configured.
- SHOULD use narrow suppressions with reason, file/line scope and a follow-up when necessary.
- SHOULD use pip-audit, Bandit or corporate scanners when installed; treat results as signals requiring assessment.

## Decision criteria

Example commands, adapt to repository and environment: `ruff check src tests`, `ruff format --check src tests`, `mypy src`, `pytest -q`, `lint-imports`. Run from the expected repository root through the approved environment (e.g., uv run if the repo uses uv). Do not install missing tools automatically. Run relevant integration tests separately; a unit-only result is not full validation.

## Examples and anti-patterns

An agent sees a type mismatch on an optional return. Good: narrow None or fix contract and test. Bad: `# type: ignore` over the whole file. A formatter reports unrelated legacy issues: report baseline and restrict the change; do not rewrite the entire repository.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Were configured commands and target paths respected?
- [ ] Are changes free of new lint and type failures or justified blockers?
- [ ] Are suppressed diagnostics specific and documented?
- [ ] Does review distinguish automated evidence from subjective architecture checks?

## Related rules and knowledge

- ENG-003, ENG-005, PY-006, AGT-004

## References

- https://docs.astral.sh/ruff/
- https://mypy.readthedocs.io/en/stable/
- https://import-linter.readthedocs.io/
- https://docs.pytest.org/en/stable/
