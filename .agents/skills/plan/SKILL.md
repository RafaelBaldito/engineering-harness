---
name: plan
description: Design an implementation plan from requirements and research. Use for technical planning, architecture decisions, feature design, or phased delivery with testable increments; do not implement.
---

# Plan

## Objective
Produce a scoped, implementable design with small, verifiable increments and explicit approval boundaries.

## Inputs
Original request, requirements and research (when applicable), current repository evidence, governing rules, approved architecture and actual quality gates.

## Workflow
1. Resolve context independently through trusted AGENTS, profile, applicable rules and project ADRs; verify research revision and recheck affected evidence if stale. Clarify material requirements or missing evidence before committing a design. Use [planning decisions](references/planning-decisions.md) if architecture or risk warrants it.
2. Preserve established architecture; assess alternatives only for greenfield or a material change. Choose the smallest sufficient design, identify contracts, data ownership, failure modes, security, operational concerns and external dependencies relevant to scope. Document assumptions and decisions requiring approval.
3. Map each source requirement and constraint to scope, acceptance criteria, implementation phases and verification. Record material exclusions, contradictions, narrowing or changes and their disposition or owner question. Prefer thin vertical increments through the necessary boundaries, each with demonstrable business value or concrete risk reduction. Read [incremental delivery](references/incremental-delivery.md) for phase design; consider a walking skeleton and early real integration for greenfield/high-risk projects.
4. For each phase, define scope, dependencies, candidate files/symbols, changes, tests and completion gate. Specify automated and functional/manual verification where appropriate, including exact commands when known, expected outcomes and environmental prerequisites. Include security and failure scenarios in the first phase that needs them. Do not defer all functional validation to the end.
5. Use [plan template](assets/plan.md). Keep the plan executable without chat history; give the implementer freedom on reversible details within contracts. Identify what requires user approval, including architecture, external ownership, dependency and schema changes as applicable.
6. Reconcile material decisions, including security, data and external interfaces where relevant, against the actual MUST/MUST NOT text across all selected rules affecting the behavior. Record concise rule and obligation references, compliance evidence or an authorized scoped resolution, and unresolved questions. For exceptions record authority, affected rules and obligations, scope, retained controls and evidence; an exception to one rule does not automatically cover another, and plan approval alone is not a policy amendment. Escalate uncertain material applicability to the authorized policy interpreter. Use the existing plan, with depth proportional to risk; compact low-risk plans need no exhaustive matrix or duplicated rule text.
7. Apply Definition of Ready: clear scope and acceptance, resolved material decisions, traceable evidence, coherent phases, known required gates and explicit blockers. An unresolved material requirements contradiction, missing mandatory guidance, or unresolved mandatory conflict or material applicability question blocks affected readiness. Request approval for nontrivial plans; distinguish `READY_FOR_APPROVAL` from actual `APPROVED` with evidence. Do not mark approval without authorization.

## Boundaries
No application code, deployment, migrations, external edits or speculative abstractions. Artifact writes only. A small well-scoped task may use a compact plan if project instructions permit; never bypass mandatory approvals or safety gates.

## Exit
`READY_FOR_APPROVAL`, `APPROVED` only with actual authorization, or `BLOCKED`. Record plan revision and sources. Stop at the approval/handoff boundary; do not automatically implement.

## Coordinated mode
When delegated by an explicitly invoked `rpi-orchestrate`, perform only the assigned phase and return the artifact and status to the coordinator. The coordinator alone decides the next eligible transition; all approval and review boundaries remain in force. Direct invocation remains manual.

For coordinated plans, include the Core contract's versioned gate evidence with the complete required check ID list before approval; never alter an approved plan to add it later.
