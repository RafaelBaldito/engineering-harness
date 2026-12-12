# Engineering Rules Package v0.1.0

**Candidate release** — reusable English-language engineering guidance for AI-assisted Research → Plan → Implement → Review (RPI), with a Python 3.13 / AWS API pilot. 53 files: 29 normative rule documents, 8 consultative architecture knowledge documents, 16 support/configuration/example files. No new skills, resolver, executable installer, dependency, hook or runtime is introduced.

## What is inside

| Component | Role |
| --- | --- |
| `rules/global/` | 10 global engineering rules |
| `rules/languages/python/` | 10 Python rules |
| `rules/agent-engineering/` | 5 agent conduct rules |
| `rules/frameworks/`, `rules/platforms/aws/` | 4 targeted framework/AWS rules |
| `knowledge/architecture/` | 8 optional decision documents |
| `profiles/` | Declarative Python API profile |
| `templates/`, `examples/` | AGENTS, authoring templates and optional YAML examples |
| `rule-index.md`, `rule-precedence.md`, `authoring-guidelines.md` | Navigation, governance, maintenance |
| `manifest.yaml`, `VALIDATION.md`, `CHANGELOG.md` | Inventory, actual validation, release history |

## Installation (manual, non-destructive)

1. Extract the ZIP into a staging directory. Inspect `VALIDATION.md` and review the package. Choose a shared read-accessible location, e.g. `~/.codex/engineering/` (the actual Codex home may be configured via CODEX_HOME). Copy the **contents** of the package root there; don't overwrite an existing package without reviewing differences. Alternatively vendor the versioned package within a corporate repository where permitted.
2. Merge `templates/AGENTS.global.md` into the actual global `AGENTS.md` in Codex home; preserve existing instructions. Merge `templates/AGENTS.project.md` into the actual repository root `AGENTS.md`. The template filenames are not auto-discovered. Update paths to match the environment. If using WSL vs Git Bash vs native Windows, verify path resolution and read access from the actual agent process.
3. Declare `profiles/python-api-profile.yaml` relative to the shared root; set real stack/tags and project architecture. The two optional YAML examples may be copied to `docs/engineering/project-config.yaml` and `docs/engineering/quality-gates.yaml` if useful. Keep a single canonical source of project facts.
4. Preserve current RPI skills and orchestration. In each phase load baseline + phase guidance + conditional rules, project rules and relevant ADRs; use `rule-index.md` for additional applicability and consult knowledge only for a decision. Record version and rule IDs in handoff. No automatic code/config modification is required.
5. Run a read-only pilot: ask the agent to list the resolved package root/version, profile, applicable rule IDs, project restrictions and evidence for a sample upload task. Inspect actual file reads and omitted rules. Repeat in independent reviewer context. Fix gaps before implementation.

## Context contract

`AGENTS.md` is the navigation entry point. YAML profile selection, conditional tags and precedence are **package conventions**, not native Codex rule-resolution features. The agent must explicitly read the files, and its compliance is not guaranteed. Codex native execution permission rules are a different mechanism; these Markdown documents are engineering guidance, not sandbox permissions. The host's instruction hierarchy and scope always apply. Keep global instructions short. Avoid loading the entire package at once. If no profile is appropriate, select applicable documents via the index and report uncertainty.

Example: adding an upload endpoint loads baseline + current RPI phase + FastAPI/HTTP/persistence/SQLAlchemy/architecture-boundary/AWS Lambda/S3/external-I/O guidance as relevant, plus project rules. A CQRS document is only consulted if a read/write architecture decision is necessary. Reviewer independently loads governing rules and inspects actual diff.

## Verification and adoption

See `VALIDATION.md` for the precise checks run during authoring. Treat v0.1.0 as a candidate, not corporate policy or proven agent performance. Run independent review, then pilot on a small approved project task; measure rule recall, architectural violations, test quality, needless abstractions and context overhead compared with baseline. Escalate contradictions; update docs via reviewed version changes. Do not introduce a resolver, MCP, vector database or new orchestration until the pilot identifies a concrete need.

## References

- `rule-index.md` maps IDs to documents; individual docs include primary references.
- https://learn.chatgpt.com/docs/customization/overview
- https://openai.com/index/harness-engineering/
