# RPI integration snippet — merge, do not replace existing AGENTS.md

Copy the section below into the appropriate existing global or repository `AGENTS.md` only if equivalent instructions are not already present. Reconcile rather than append duplicate policies. Do not install this file as a second AGENTS instruction file.

## Engineering workflow (RPI)

Use the installed `discovery`, `research`, `plan`, `implement` and `review` skills when applicable or explicitly requested. Use actual skill paths and existing host conventions. Resolve trusted project instructions, governing engineering package/profile, phase-specific and task-relevant rules before each phase. Do not duplicate rules inside skills; consult relevant knowledge selectively. If a declared mandatory rule is missing or conflicts, report it and stop affected work. Preserve approved project architecture.

- Discovery: clarify material ambiguities only; ask focused questions; skip when requirements are clear.
- Research: investigate facts and constraints without designing or changing application code.
- Plan: preserve established architecture; assess greenfield or material changes; split work into small vertical, testable increments with acceptance and completion gates. Obtain explicit approval before nontrivial implementation or when required by policy.
- Implement: follow approved scope, verify each phase before advancing, document evidence and escalate material deviations. Never weaken mandatory checks.
- Review: inspect actual diff and evidence; prefer a fresh session; do not claim independent review in the implementation context. Report findings, do not edit source.

Scale depth to risk. Trivial authorized changes may use a compact research/plan/verification sequence when project policy allows; never bypass mandatory security, approval, verification or review gates. Do not automatically chain skills or start an orchestration loop. Use the existing approved task-artifact location; otherwise use `.rpi/tasks/<task-id>/` (confirm repository conventions and retention). Keep requirements, research, plan, execution and review artifacts concise, version-aware and safe to share within authorized boundaries. Respect repository-specific phase extensions and quality commands. Do not commit, push, merge or deploy without explicit authorization.

Explicit `$rpi-orchestrate` activates coordinated mode when installed; direct phase invocations remain manual. Preserve human approvals and independent review.
