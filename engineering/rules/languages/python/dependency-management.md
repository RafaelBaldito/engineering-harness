---
id: PY-006
version: 0.1.0
kind: rule
scope: python
applies_to:
- python
status: candidate
---

# Python dependency management and packaging

## Purpose and applicability

Keep builds reproducible, dependencies minimal and runtime versions compatible. Respect existing corporate tooling.

## Mandatory instructions

- MUST inspect declared Python constraints, build tooling and lockfiles before changing dependencies.
- MUST NOT add or upgrade dependencies, change package registries or bypass dependency/security checks without scope and rationale.
- MUST NOT install into global Python or production infrastructure as part of a routine change.
- MUST preserve approved dependency source and secret handling; never commit registry credentials.

## Recommended practices

- SHOULD use pyproject.toml for project metadata and supported tool configuration.
- SHOULD separate runtime from development/test dependencies using the project's supported mechanism.
- SHOULD use the existing lock/constraints policy and verify a clean reproducible installation for changed dependencies.
- SHOULD prefer the standard library for simple needs and review licenses, maintenance, transitive risk and native wheel compatibility.
- SHOULD use a src layout for new distributable packages if it improves import isolation; respect existing layout.

## Decision criteria

For a new project, compare uv, Poetry or pip with constraints against corporate tooling; no global mandate to migrate. For Lambda packaging, verify architecture, Python version and Linux-compatible wheels in the actual build pipeline. A lockfile generated on one platform may require platform-specific checks.

## Examples and anti-patterns

Illustrative `pyproject.toml` metadata for a library (not a required build backend):

```toml
[project]
name = "example-upload"
version = "0.1.0"
requires-python = ">=3.13,<3.14"
dependencies = []
```
Bad: adding a general DI framework for one constructor, or replacing a corporate lockfile with unpinned pip installs.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Are dependency changes necessary, approved and reproducible?
- [ ] Does the runtime target match the build artifact and native wheels?
- [ ] Are dev dependencies excluded from deployment where appropriate?
- [ ] Were audit results and any unavailable registry checks recorded?

## Related rules and knowledge

- ENG-004, ENG-001, PY-010, AGT-001

## References

- https://packaging.python.org/en/latest/guides/writing-pyproject-toml/
- https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/
- https://pip-audit.readthedocs.io/
