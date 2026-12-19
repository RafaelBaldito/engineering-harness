# Project engineering instructions

<!-- Merge into the repository's actual AGENTS.md; replace illustrative values. -->

## Engineering profile

- Package root: `~/.codex/engineering/` (adjust to configured location).
- Expected package version: `0.1.0`.
- Profile: `profiles/python-api-profile.yaml` (relative to package root; select only if appropriate).
- Stack / tags: Python 3.13, http-api, fastapi, persistence, sqlalchemy (replace with verified stack).
- Concurrency model: synchronous (replace with approved model).
- Optional structured configuration: `docs/engineering/project-config.yaml` if present; do not duplicate the same facts in both locations.

## Project architecture

- Status: [greenfield / established].
- Style, module boundaries and runtime: [approved decision or pending assessment].
- Read `docs/architecture/rules.md`, `docs/architecture/overview.md` and relevant ADRs if they exist or use the actual project locations.
- Treat project rules and ADRs as binding within their scope; do not infer unapproved architecture changes from existing violations.

## Project restrictions and ownership

- [External repositories, schema management, authorization, protected paths, deployment constraints].
- [Explicitly authorized changes and non-goals].

## Validation and handoff

Use existing `pyproject.toml`, CI and documented commands. If provided, read `docs/engineering/quality-gates.yaml` as a declarative command reference; never install missing tools or change gate settings without approval. Record exact command results and blockers.

Resolve applicable rules according to the package profile/index and task. Report rule IDs, package version, architecture decisions, acceptance criteria and evidence in the existing task record. Preserve existing skills and approval gates. Resolve mandatory conflicts before affected implementation.
