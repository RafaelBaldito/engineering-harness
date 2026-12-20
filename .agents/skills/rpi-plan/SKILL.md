---
name: rpi-plan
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
3. Map each source requirement and constraint to scope, acceptance criteria, delivery increments and verification; record material exclusions, contradictions, narrowing or changes and their disposition or owner question. Apply the Planning Technique and Output Contract below for nontrivial work. For lightweight work keep planning proportional. Specify automated and functional/manual verification where appropriate, including commands when known, expected outcomes and prerequisites. Include security and failure scenarios in the first increment that needs them; do not defer all functional validation to the end.
4. Use the [plan template](assets/plan.md) when useful, or a compact task record meeting the same required contract. Keep the plan executable without chat history; give the implementer freedom on reversible details within contracts. Identify what requires user approval, including architecture, external ownership, dependency and schema changes as applicable.
5. Reconcile material decisions, including security, data and external interfaces where relevant, against the actual MUST/MUST NOT text across all selected rules affecting the behavior. Record concise rule and obligation references, compliance evidence or an authorized scoped resolution, and unresolved questions. For exceptions record authority, affected rules and obligations, scope, retained controls and evidence; an exception to one rule does not automatically cover another, and plan approval alone is not a policy amendment. Escalate uncertain material applicability to the authorized policy interpreter. Use the existing plan, with depth proportional to risk; compact low-risk plans need no exhaustive matrix or duplicated rule text.
6. Apply Definition of Ready: clear scope and acceptance, resolved material decisions, traceable evidence, coherent phases, known required gates and explicit blockers. An unresolved material requirements contradiction, missing mandatory guidance, or unresolved mandatory conflict or material applicability question blocks affected readiness. Request approval for nontrivial plans; distinguish `READY_FOR_APPROVAL` from actual `APPROVED` with evidence. Do not mark approval without authorization.

## Planning Technique and Output Contract
For nontrivial work, use a Work Breakdown Structure (WBS) to decompose requirements into executable tasks, dependency analysis as a directed acyclic graph (DAG) to identify predecessors, execution order and safe parallel opportunities, and vertical slices to deliver demonstrable value or concrete risk reduction. Distinguish dependencies inherent in the work from those created by grouping tasks, and assess whether grouping changes the critical path or delays independently verifiable work. Implementation may overlap across delivery increments when dependencies and safe ownership permit; integration and delivery remain ordered as needed. Balance parallel opportunities against coordination overhead, incremental delivery and verification needs without requiring parallelism. Read [incremental delivery](references/incremental-delivery.md) for phase design; consider a walking skeleton and early real integration for greenfield/high-risk projects.

The plan must contain an executable task structure, not narrative alone. Each task must specify a unique ID and objective, candidate files/modules/symbols, dependencies by task ID (or none), acceptance criteria and verification method. For nontrivial work, include the compact strategy assessment in the existing plan: work units and dependencies; which constraints are inherent and which grouping creates; viable alternative decompositions; ownership and integration responsibility; material technical, verification and coordination trade-offs and their critical-path or waiting effects; task-specific evidence, consequential assumptions and uncertainty; and the chosen sequential, parallel or hybrid strategy with rationale. Explain why the selected strategy fits these facts. Shared files alone or generic coordination-cost claims do not justify a choice; identify the actual overlap, coupling or coordination activity and its effect. Do not invent numerical estimates when evidence is unavailable. When no meaningful alternative exists, say why. Record unresolved decisions, readiness status and completion gates. Detail is proportional to risk; a separate graphical DAG is not required. See [strategy assessment examples](references/strategy-assessment.md).

## Boundaries
No application code, deployment, migrations, external edits or speculative abstractions. Artifact writes only. A small well-scoped task may use a compact plan if project instructions permit; never bypass mandatory approvals or safety gates.

## Exit
`READY_FOR_APPROVAL`, `APPROVED` only with actual authorization, or `BLOCKED`. Record plan revision and sources. Stop at the approval/handoff boundary unless the user has already approved the plan; after approval continue authorized work when the host permits.

Invoke this skill when its work is applicable under project instructions; skip it when the work does not require it. When delegated, return concise results to the coordinator. Use one existing task record; separate phase artifacts and metadata are optional.
