# Components and placement

Paths below are target design proposals relative to the harness root. Verify existing catalog/manifest conventions and actual host discovery before final placement. Do not replace consumer project AGENTS.md or user-level configuration wholesale.

| Component | Target | Action |
|---|---|---|
| Rules, index, precedence, profiles | `engineering/` | Reuse; only targeted proven gaps; refresh manifest when changed |
| Root instructions | `AGENTS.md` and existing merge guidance | Explicit orchestrated mode; retain manual mode and authority |
| Five phase skills | `.agents/skills/{discovery,research,plan,implement,review}/` | Minimal changes to return control to coordinator and support contracts; preserve manual behavior |
| Coordinator | `.agents/skills/rpi-orchestrate/SKILL.md` | New; dispatch, state, gates, recovery; phase procedures stay in existing skills |
| Retrospective | `.agents/skills/rpi-retrospective/SKILL.md` | New; evidence and recommendations only |
| Coordinator references/assets | under its skill directory | State contract, transition guide, templates; no duplicated rules |
| Native role definitions | `.codex/agents/` | Four small TOML profiles, verified against local CLI |
| Native config | `.codex/config.toml` only if needed | Minimal, project-local; preserve existing settings |
| Validation script | `scripts/validate_task.py` | Read-only deterministic checks, standard library preferred |
| Hook script | `scripts/rpi_hook.py` | Narrow pre/post handlers in one script; no execution engine |
| Hook registration | `.codex/hooks.json` or supported equivalent | At most two registrations; optional activation with user trust |
| Evaluations | existing `.agents/evals/` | Extend reusable scenarios and local fixtures, not corporate data |
| Documentation | existing README/merge instructions, `docs/design/v2/` | Setup, capability matrix, fallback, limitations, results |

## Native roles
| Role | Responsibility | Allowed artifacts | Default effort intent |
|---|---|---|---|
| `rpi-researcher` | Clarify material ambiguity, research evidence | requirements/research | High |
| `rpi-planner` | Build actionable incremental plan | plan | High |
| `rpi-implementer` | Execute authorized increment and checks | execution + authorized project changes | Medium |
| `rpi-reviewer` | Independently inspect actual snapshot, evidence and findings | review + safe check evidence | High |
Use supported installed model/effort values; inherit model if unsure, record actual or unknown. Do not hardcode volatile model IDs or promise cheaper inference. Each profile has identity, when to use, phase skill path, boundaries and return contract; not a second copy of skill instructions. No nested delegation or concurrent code writing. Reviewer must be a newly spawned thread on each review attempt; if host cannot supply independent context use a fresh manual session, report fallback, never claim independent gate passed in the same thread.

## Rules and context
Resolve trusted project instructions first, select actual profile only when warranted; otherwise index. Each phase reads mandatory + phase + applicable conditional rules and selected knowledge. Discovery uses existing baseline and scope/research guidance. Capture expected vs reported-read IDs, file pointers and evidence; missing mandatory rules block phase, conditional exclusions carry concise rationale. A script can compare IDs and existence, not verify cognitive reading. Test a known omitted mandatory rule case. Do not load entire library or repeat raw transcripts. Keep short skill descriptions (target under 100 tokens, measured or identified as estimate). References are read on demand. No task-specific secrets in artifacts.

## Controls and compatibility
The validator checks structure, transitions, required artifact references, matching revisions/approval, rule evidence coverage, attempt bounds and required gate evidence. It cannot attest truth, authorization identity or semantic correctness. Hook proposal: PreToolUse rejects a small, explicitly documented set of disallowed operations in active RPI scope (e.g. recognized Git publication commands without separate authority; use safe synthetic commands in tests); PostToolUse records sanitized event metadata for selected tools only. Do not parse arbitrary shell as a security boundary, auto-allow commands, or record raw commands/arguments/results. Hooks should be inert outside opted-in task scope; no global hooks. If native inputs cannot safely identify task or role, narrow scope or disable and report unsupported; do not invent context. Document observed coverage, error/timeout behavior and host limitations. Manual validator invocation at transitions remains required even with hooks. Reuse existing project commands; no central lint/test runner or dependency installer.

## Devin path
Shared rules, phase skills, state/artifacts and acceptance criteria remain host-neutral. Confirm the installed Devin version's supported skill discovery, agent profiles, context and hook behavior in its approved environment. Do not ship speculative Devin configs or claim compatibility. Record supported/partial/unsupported and manual fallback; an independent reviewer remains required for approval. No corporate artifacts in public repo.
