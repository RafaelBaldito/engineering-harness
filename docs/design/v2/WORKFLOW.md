# Workflow and lifecycle

## Entry
Explicit `$rpi-orchestrate` (or supported native invocation) activates coordinated mode; existing phase skill invocations remain manual and do not chain. Resolve project instructions, actual repository root and user scope. Resolve explicit task ID or safe descriptive slug with collision handling, then initialize/resume. No implicit reuse of an unrelated task; if multiple candidates or ambiguous intent, ask once. Record request and baseline, including pre-existing changes. When no usable VCS exists, record a scoped content snapshot and limitation.

## Transition contract
`state.json` is a coordination ledger, not proof. Main agent is its single writer. A transition is eligible only after verifying referenced artifacts, current relevant snapshot, status, governing rules and user authority. Use validator at transitions after Reliability is implemented; before that manually apply same contract. No automatic advance on failure.

| State | Operation / next eligible state |
|---|---|
| NEW | Resolve requirements; dispatch researcher -> RESEARCH |
| RESEARCH | Discovery if needed, research READY or bounded PARTIAL with safe rationale -> PLAN; material uncertainty -> BLOCKED |
| PLAN | Planner emits READY_FOR_APPROVAL -> AWAITING_PLAN_APPROVAL |
| AWAITING_PLAN_APPROVAL | Pause for actual user authorization tied to plan revision/digest; request changes -> PLAN; approval -> IMPLEMENT |
| IMPLEMENT | Run next approved increment, validate required checks, checkpoint. Repeat for authorized increments. All required final checks pass -> REVIEW |
| REVIEW | New reviewer inspects actual scope including untracked files. APPROVE -> AWAITING_DELIVERY_APPROVAL; CHANGES_REQUIRED -> authorized correction in IMPLEMENT if within plan and budget; INCOMPLETE -> BLOCKED until evidence recovered |
| AWAITING_DELIVERY_APPROVAL | Pause for owner acceptance of reviewed snapshot; rejection/request changes -> appropriate earlier phase with approval rules; acceptance -> COMPLETE |
| COMPLETE | Optional explicit retrospective; no automatic Git operation |
| BLOCKED | Preserve resume target, reason and action needed; resume only after actual resolution and revalidation |

Approval is not inferred from artifact text or a previous unrelated approval. Material changes to plan invalidate prior plan approval, require a revised plan and renewed authorization; do not silently overwrite approved history. Changes to reviewed snapshot invalidate review and delivery approval. Distinguish preexisting user changes, new scope and unrelated changes; stop if safe attribution cannot be established. No edits to source from the coordinator.

## Corrections and limits
- Reuse V1 verification guidance and its local failed-check retry limits; do not create a second allowance that silently resets them. Log actual attempts per failed gate and plan revision. Stop at the existing limit or sooner on policy denial, scope expansion or repeated no progress.
- Maximum two reviewer-driven correction rounds per approved plan, persisted before dispatch so restarts cannot reset it. Each round refers to specific confirmed findings, stays in approved scope and is followed by new independent review. No correction for speculative preferences; no auto expansion. A new revision requires real user approval, not a counter-reset trick. If approval scope does not include fixing findings, obtain explicit authority.
- Do not invent missing test results. Required FAIL/BLOCKED/NOT RUN blocks completion. Host denial -> report and wait, not retry via alternative tool. If optional checks omitted record rationale.

## Resume
Read state, artifacts and current scope snapshot; compare plan revision, digest, approvals, rule/package versions, phase evidence and existing diffs. Reconcile interrupted dispatch: if no trustworthy outcome, mark interrupted, inspect actual changes, determine remaining work without overwriting user changes. Re-run impacted checks when stale. A pending approval remains pending in a new session. A review tied to changed code is stale. Save next action and blocker; never replay destructive actions just because state is incomplete. No automatic rollback/reset/clean.

## Example
User: `$rpi-orchestrate Add an email normalization function and tests.` Coordinator resolves `normalize-email`, delegates Researcher, then Planner, returns plan for approval. User explicitly approves revision 1 and its correction scope. Coordinator delegates Implementer, receives real test evidence, invokes fresh Reviewer, handles at most two in-scope correction rounds. On approval, user sees scope, actual checks and residual risk; acceptance closes task. Optional `$rpi-retrospective normalize-email` reads artifacts and proposes improvements. No commit/push unless separately authorized.
