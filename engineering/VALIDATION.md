# Validation report — v0.1.0

## Public-release cleanup

The earlier 55-file inventory and validation results below describe the original candidate. The current candidate has 53 files: the project-specific example files were removed, its configuration was generalized, and project-specific illustrative passages were removed or generalized without changing normative rule or skill instructions. The manifest and hashes were updated. Original corporate source material and ownership records were not available; the repository owner subsequently confirmed the rights necessary to publish and license the remaining content under MIT. Corporate parity, runtime permissions and historical Git evidence remain unverified.


## Local RPI smoke test and finalization (2026-12-12)

The separate disposable `normalize-name` project exercised research, plan, approved implementation and review. Research recorded the expected missing-module import failure; the plan used a direct Python function and retained its pre-approval status. The execution record quotes approval, then reports three passing unittest methods on Python 3.13.15. A fresh independent-context review independently reran the three tests and signature/metadata checks and returned APPROVE with no confirmed findings. The review inspected the complete implementation and hashes; it could not independently inspect the original approval message or a historical Git diff. Context separation does not itself guarantee independent judgment. The execution artifact's pending-review status predates the later review.

A fresh project session listed the plan skill; research was applied in the earlier session. This single task is not evidence that all skills or natural-language activation were tested. Discovery was not exercised. No Devin permission behavior, corporate integration or corporate parity was tested. Neither smoke project nor harness had a usable Git revision, limiting historical comparison. No smoke project code or task artifacts are included in this repository.

Current finalization: PyYAML 6.0.3 from an existing local cache was loaded into a temporary `venv` without pip or installation, with Python isolated mode. All four `engineering/*.yaml` files recursively, five installed skill front matters and 37 rule/knowledge front matters parsed as mappings; skill names and descriptions were checked. This is syntax and basic shape validation, not full schema validation. The manifest's 55 paths and 54 SHA-256 hashes matched after documentation updates. No dependency was installed.


## Unreleased reconciliation checks (2026-12-12)

The original package manifest has 55 entries and 54 recorded hashes; all baseline hashes matched. Static inspection of the installed package found 29 rules and 8 knowledge documents with 37 unique IDs represented in the index, 29 distinct existing profile rule paths, balanced Markdown fences, and 37 resolvable relative Markdown links. These are scoped static checks, not full YAML parsing or a behavioral pilot.

AGT-001 was compared against the supplied disposable-resource scenarios; no database or volume operations were performed. Host permission behavior and corporate parity remain unverified. The original report below describes earlier authoring checks, not checks rerun during reconciliation.

Status: **PASS for the checks listed below; candidate adoption remains unvalidated.**

## Executed checks

All checks executed locally during package creation on Python 3.13.5. No AWS or corporate systems contacted.

| Check | Result |
| --- | --- |
| Technical docs | PASS — 37 (29 rules, 8 knowledge) |
| Metadata | PASS — 37 unique technical IDs; version, kind, applicability and required sections validated |
| Related document IDs | PASS — 162 references resolved |
| Profile | PASS — 29 distinct rule paths, all 29 rules reachable; phase/tag references resolved |
| Index | PASS — all technical IDs and relative links resolve |
| YAML | PASS — profile, project configuration and quality gates parsed; manifest checked separately |
| Example config | PASS — stack tags resolve and profile version/path match |
| Python code fences | PASS — 16 parsed/compiled with Python 3.13 and executed individually |
| TOML fences | PASS — 1 parsed |
| Markdown | PASS — balanced fenced blocks and relative Markdown links in all authored content before manifest/report |
| Archive | PASS — 55 expected files, safe relative member names, CRC and manifest SHA-256 verified by packaging script |

## Executed Python examples

| File | Result |
| --- | --- |
| `knowledge/architecture/ddd.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `knowledge/architecture/design-patterns.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `knowledge/architecture/hexagonal-architecture.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `knowledge/architecture/repository-unit-of-work.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `rules/frameworks/fastapi.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `rules/frameworks/sqlalchemy.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `rules/global/code-quality.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `rules/global/error-handling.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `rules/languages/python/async-concurrency.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `rules/languages/python/data-modeling.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `rules/languages/python/iterators-generators.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `rules/languages/python/language-conventions.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `rules/languages/python/protocols.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `rules/languages/python/resource-management.md` | PASS — executed (including embedded or supplemental smoke assertions) |
| `rules/languages/python/testing.md` | PASS — pytest: 3 cases passed |
| `rules/languages/python/typing.md` | PASS — executed (including embedded or supplemental smoke assertions) |

Runtime libraries used: pytest 9.0.2, fastapi 0.128.2, pydantic 2.13.5, sqlalchemy 2.0.50, PyYAML 6.0.3.

## Cross-document review (author review, not independent)

- Compared mandatory vs consultative classification, project overrides, sync/async compatibility, transaction ownership, duplicate delivery and external schema ownership.
- Corrected CSV example to validate the illustrative row shape and close the source on early termination; added explicit total-size caveat.
- The then-present project-specific example was reviewed at authoring time; it was later removed from this candidate.
- Profile is a declarative convention; no code resolver or native Codex execution rule is claimed.

## Not verified / residual risk

- No independent model review or actual Codex/Devin RPI pilot; adherence, context overhead and improvements in generated code are unmeasured.
- No access to actual engineering-flow repository, corporate gateway, PostgreSQL schema, S3, AWS quotas/IAM or integration tests.
- Python examples are small isolated smoke tests, not production code or comprehensive type/behavior tests. SQL example is illustrative and was not executed against PostgreSQL; SQLAlchemy lifetime example used SQLite.
- Ruff/Mypy not installed in this environment; static lint/type gates NOT RUN. No dependencies installed.
- Primary documentation consulted selectively (Python typing/asyncio, FastAPI, SQLAlchemy, AWS, OWASP, Azure patterns, Codex guidance); not every external URL individually fetched or checked for availability.
- Semantic consistency review is author-led, not a guarantee that every possible cross-rule conflict is eliminated.

Recommended next step: independent review of the ZIP, then a read-only context-loading pilot and a small approved project implementation.
