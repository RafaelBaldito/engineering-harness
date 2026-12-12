# Artifact, state and context contracts

Prefer existing consumer artifact convention; fallback `.rpi/tasks/<task-id>/` as V1. Keep current Markdown templates authoritative for requirements, research, plan, execution and review. Extend minimally, never create duplicate versions of the same facts. Preserve relevant history with revision-specific filenames/sections or a project-approved immutable snapshot convention; do not change current path conventions without migration notes. State and events are local task data; ignore in consumer Git by default, except sanitized explicitly authorized evidence. No absolute personal paths or credentials in public repo.

## Task resolution
ID regex `^[a-z0-9][a-z0-9-]{0,63}$`; reject traversal, separators, reserved OS names, symlink escapes and unsafe existing paths. Explicit existing ID + matching task intent resumes; explicit conflicting ID blocks; generated slug collision gets deterministic available numeric suffix for a new task, not overwrite. Multiple plausible resumptions -> ask. Single coordinator per task; no concurrent task writes in one checkout as a V2 operating assumption, detect conflicting state/snapshot when possible. No distributed locking.

## Minimal state schema (version 1)
Illustrative JSON, use actual verified data, not placeholders for real tasks. Required keys unless noted nullable. State stored with atomic temp-file replace under task root; reject malformed/unknown schema, no silent reset. ISO UTC timestamps. Use relative paths normalized to project/task root and define path base explicitly.

```json
{
  "schema_version": 1,
  "task_id": "normalize-email",
  "state": "AWAITING_PLAN_APPROVAL",
  "updated_at": "2026-12-12T20:00:00Z",
  "request_ref": "requirements.md",
  "baseline": {"revision": "example-revision", "scope_ref": "research.md"},
  "plan": {"revision": 1, "path": "plan.md", "sha256": null},
  "plan_approval": null,
  "delivery_approval": null,
  "current_phase": null,
  "correction_rounds": 0,
  "review_snapshot": null,
  "last_transition": {"from": "PLAN", "to": "AWAITING_PLAN_APPROVAL", "evidence_ref": "plan.md"},
  "resume_state": null,
  "blocker": null,
  "next_action": "Obtain explicit plan approval"
}
```
The example uses null digest only as placeholder; actual READY_FOR_APPROVAL requires a valid plan digest. Plan hash is SHA-256 of exact approved bytes. Approval object records `plan_revision` (for plan), `digest` (plan or reviewed snapshot), `approved_by` as observed role/identifier, `evidence_ref` (user message reference or concise recorded user authorization), `scope` and `timestamp`; never fabricate an identity or approval. Keep approval outside hashed plan body to avoid self-referential hash; if V1 plan approval field must change, use separate immutable approved plan snapshot or define stable immutable plan content explicitly and document verification. Do not hash a mutable approval field and then treat old hash as current. User authorization is external; validator checks record consistency only. Delivery approval may not grant publication rights.

Review snapshot: record baseline revision, observed scoped diff (including untracked/deleted files), sorted relative file paths and content SHA-256 or explicit deletion marker, digest of canonical manifest; include relevant tests/config, distinguish preexisting changes. A manifest can be embedded in `review.md` or referenced separate evidence when needed. Scope is actual relevant working-tree changes, not only tracked `git diff`. Compute/check digest before review and delivery; review artifact is not included in its own source snapshot. Scope expansion or unknown unrelated changes require assessment; don't claim all repository state protected by a scoped hash. When unable to establish reliable snapshot, block review approval. Keep snapshot evidence local.

## Artifact ownership
| Artifact | Writer | Required content |
|---|---|---|
| requirements.md | Researcher (or existing discovery) | request, confirmed scope, unresolved decisions, acceptance IDs or inputs for planner |
| research.md | Researcher | facts vs assumptions, sources, baseline, status, applicable rule evidence |
| plan.md | Planner | revision, phases, acceptance mapping, required commands/gates, scope, approval boundary |
| execution.md | Implementer | phase status, actual commands/outcomes, rule evidence, attempts, deviations, snapshot scope |
| review.md | Reviewer | independent context evidence, actual inspected snapshot, rule evidence, verdict, findings/checks |
| state.json | Coordinator | lifecycle/checkpoint and pointers |
| events.jsonl | Coordinator and optional hook (separate hook log if concurrency unsafe) | append-only sanitized metadata |
| retrospective.md | Retrospective skill | evidence, outcomes, root-cause hypotheses, proposed changes, priorities, validation ideas |

## Handoff envelope
Main agent delegates only task ID, phase, relevant artifact paths, allowed scope/phase/finding IDs, expected output/status and applicable instruction entry point. Worker resolves rules independently; no entire transcript, duplicate source or preloaded rule library. Return only status, artifact path, concise summary, blockers/next action, and actual observed usage if available. Reviewer receives requirements, plan, execution, current scope and authority; not implementer chat or hidden reasoning. A context can still receive inherited runtime metadata; record actual independence evidence (fresh thread/session ID or observed native activity) rather than claiming perfect isolation.

## Rule-read evidence
In each phase artifact record package/profile version, expected mandatory/phase/selected conditional IDs and actual reported reads (ID, path, relevant obligation/evidence), conditional selection rationale and missing/unknown IDs. Gate compares sets and path existence against independently resolved expected baseline; no fabricated reads. Use actual profile/index and trusted precedence. For no declared package, report absence under existing V1 rules; missing declared mandatory guidance blocks. Do not force Python API profile onto generic Python project. Reviewer re-resolves applicable rules and inspects omissions.

## Events and metrics
One JSONL record per phase entry/exit, approval, blocker, correction dispatch, resume or selected hook event; fields: `schema_version`, `timestamp`, `task_id`, `event`, `phase`, `attempt`, `status`, `agent_role`, `model`, `reasoning_effort`, `evidence_ref`, optional duration/token fields. Unknown model/effort/usage is null with reason. Token counts actual provider/runtime metrics when available, estimates labeled with method and scope otherwise; don't infer exact token counts from character count or claim phase total if incomplete. Include rule IDs in phase artifacts, not duplicated full rule text in events. No prompts, raw commands, raw outputs, secrets or transcript paths in hook logs. Exact reproducible test commands can appear in sanitized execution/review artifacts. Timestamps and ordering must not imply success if run interrupted; log actual state transitions. Append failures reported; preserve state and recover safely. No external telemetry.

## Validator interface proposal
`python scripts/validate_task.py --project-root <path> --task-id <id> --transition <target>`; no writes, network or shell execution. Exit 0 eligible according to available data; 1 contract violations; 2 malformed inputs or unavailable prerequisites. JSON or readable output with exact reasons, no secrets. Validate required fields, safe paths, state transition, matching approval/digest, required rule evidence, gate status/evidence, retries and snapshot freshness as applicable. Never accept a missing required result as pass. Do not introduce a full Markdown parser or duplicate detailed reports; use small explicit machine-readable metadata blocks in existing templates only where needed, keep human-readable evidence. Define exact final schema and fixtures in Core; Reliability implements validator against it, not a second divergent schema. Document all checks it cannot enforce.
