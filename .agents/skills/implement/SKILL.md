---
name: implement
description: Execute an approved engineering plan in verified increments. Use for coding, implementation, bug fixes, or correcting confirmed review findings; honor scope, approval, and phase gates.
---

# Implement

## Objective
Deliver the approved change incrementally, with real verification evidence and reproducible handoff.

## Inputs
Original requirements, approved plan or authorized compact scope, actual codebase, applicable instructions and configured checks. On resume, read the latest execution artifact and verify current repository state.

## Workflow
1. Resolve trusted AGENTS, package/profile, applicable rules and project ADRs. Inspect working tree and baseline revision; preserve unrelated changes. Confirm plan approval when required, scope, phase prerequisites, and Definition of Ready. Do not invent missing approval.
2. For the next authorized phase, inspect relevant code/tests and establish baseline evidence where useful. Follow project patterns if compliant. Implement the smallest coherent change; add behavior-focused regression tests and failure checks with the code. For debugging or fix findings, reproduce the problem where feasible before changing behavior.
3. Execute phase checks in the authorized environment. Record exact commands/procedures, exit codes or manual observations, expected/actual results and safe evidence pointers. Use [verification and deviations](references/verification-and-deviations.md) for gate status and escalation.
4. Do not advance past a failed or blocked mandatory gate. Diagnose and correct in scope, rerun affected checks, and record evidence. If requirements, architecture, security, contracts, dependencies or external ownership must change materially, stop affected work and request revised approval. Never edit the plan silently.
5. Update [execution log](assets/execution.md) after each phase, and before context handoff. For small tasks a compact equivalent is sufficient. Continue only within explicitly authorized scope; user may request one phase per session. Start a new session manually when context or risk warrants it; do not spawn an orchestrator.
6. Before handoff, run configured relevant broader checks, inspect the actual diff including new files, map acceptance IDs to evidence, report remaining blockers and residual risks. Stop rather than loop on repeated failures. A separate Review may be invoked by the user.

## Boundaries
No unauthorized commits, pushes, deployments, external repository edits, destructive actions, dependency changes, security weakening or test tampering. Do not treat implementer verification as independent review. Do not report production readiness from mocked-only checks.

## Exit
`IMPLEMENTED` only when all in-scope required phase and final gates pass with evidence, otherwise `PARTIAL` or `BLOCKED`. Report phase status, baseline and diff scope, tests, deviations, next action. `IMPLEMENTED` means ready for review, not independently approved or deployed.

## Coordinated mode
When delegated by an explicitly invoked `rpi-orchestrate`, perform only the assigned phase and return the artifact and status to the coordinator. The coordinator alone decides the next eligible transition; all approval and review boundaries remain in force. Direct invocation remains manual.

For coordinated implementation, report every approved required check ID, actual status and task-relative evidence in the Core contract's versioned gate evidence. Missing results are not passes.


For coordinated protocol v2, record each required check using the Core contract: pre/post input manifests, declared outputs selected before execution, actual result, and final review snapshot binding. Changed inputs, stale output or unavailable evidence block the affected gate; scope and actual execution remain manual assessments.
