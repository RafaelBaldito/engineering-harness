---
name: rpi-orchestrate
description: Coordinate an explicitly requested RPI task through delegated phases, human approval gates, evidence and resumable checkpoints.
---

# RPI orchestrate

Activate only when explicitly invoked. The five phase skills remain independently invocable and never chain in manual mode. This coordinator does not implement application changes. Use the native roles, sequentially, with one writer at a time; do not create nested orchestration. If unavailable, pause and use a fresh manual session for each phase, especially review. Never claim native delegation or independence without observed evidence. Roles inherit parent permissions.

1. Resolve trusted project instructions and current scope; inspect revision and all changes including untracked files. Resolve task ID and paths using [contract](references/contract.md). Record the request, baseline and pre-existing changes. Never overwrite another task or silently reset malformed state.
2. As single ledger writer, record checkpoints and sanitized events according to the contract. At every transition manually apply its checks; the future validator and hooks are not installed by Core and cannot replace human judgment.
3. Delegate discovery if needed and research to `rpi-researcher`; then `rpi-planner`. Pass task ID, phase, paths, allowed scope, expected status and instruction entry point, not the transcript. Require phase artifacts with independently resolved rule evidence. Missing mandatory guidance blocks the affected phase.
4. For a ready plan, preserve exact bytes and digest, set AWAITING_PLAN_APPROVAL and stop for actual user approval tied to that revision, digest and scope. A prior unrelated approval or artifact status is not authorization. A material plan change requires a new revision and approval.
5. Delegate each authorized increment to `rpi-implementer`; check required results and record checkpoint. Failures, missing evidence or host denial block progress. Honor existing two-attempt failed-check limit and persist it across resume.
6. Capture actual scoped source snapshot including untracked/deleted files and pre-existing changes; delegate to a freshly spawned `rpi-reviewer` with requirements, approved plan, execution and snapshot, not implementer conversation. Reviewers may not edit reviewed material. Require a fresh review after every correction. Up to two reviewer-driven correction rounds per approved plan, only for confirmed findings within authorized scope; persist before dispatch. An incomplete review blocks.
7. On review approval, recheck snapshot and pause for actual user acceptance of that digest. Changes invalidate review and delivery approval. Acceptance does not authorize publication. Stop at COMPLETE; retrospective is a separate explicit future invocation.
8. Resume by reading the ledger and artifacts, comparing digests, authority, rule versions, scope and current snapshot. Reconcile interrupted work rather than replaying it. Keep pending approvals pending; record blockers and next action. Never clean, rollback or overwrite user changes automatically.

Phase handoff: provide only task ID, phase, paths, allowed scope and findings, expected status and skill entry point. Include the [Core contract](references/contract.md) as an instruction entry point and require its phase metadata in each designated artifact; the phase skill templates alone do not specify that metadata. Request status, artifact, concise evidence, blockers and next action. Keep secrets and transcripts out of task data. See the [fixture](assets/state.example.json).
