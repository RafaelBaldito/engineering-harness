---
name: rpi-review
description: Review engineering changes against requirements, plan, rules, and evidence. Use for code review, verification, regression, security, or architecture review; report findings without editing.
---

# Review

## Objective
Assess actual changes independently where execution permits. Find material defects and missing evidence without inventing problems or rubber-stamping the implementation.

## Inputs
Original requirements, approved plan/revision, actual baseline and change scope (including untracked files), implementation evidence, project instructions and governing rules. Prefer a fresh session with these artifacts, not the implementer's conversation. Record whether execution is independent or self-review; do not claim isolation you cannot establish.

## Workflow
1. Resolve the applicable engineering context yourself: trusted AGENTS, actual profile/version, phase and relevant conditional rules, project ADRs and quality gates. Verify plan approval and revision, diff baseline and working tree scope. Identify stale/incomplete inputs instead of assuming they match.
2. Read actual changed code, tests and necessary adjacent call chains. Compare requirements, acceptance IDs and approved design to behavior, including failure paths and permissions. Check requirement/plan consistency and material decisions against actual mandatory text across independently selected applicable rules, including overlapping obligations. Assess recorded exception authority, scope, retained controls and evidence; an exception to one rule does not automatically cover another. Escalate uncertain policy authority or applicability; plan approval alone does not establish compliance. Use [review methodology](references/review-method.md) for risk-based coverage and verdicts.
3. Inspect verification evidence; independently rerun relevant safe checks when feasible. Distinguish observed results, supplied evidence and unverified claims. Do not weaken checks, install tools or modify application files. If checks require writing generated caches, respect project policy and avoid source mutations.
4. Produce evidence-based findings with severity, file/symbol/line when available, reproducible scenario, impact, relevant requirement/rule and minimal remediation. Separate confirmed defects, suspected risks, optional suggestions and missing evidence. Do not invent findings or penalize an approved design based on personal preference.
5. Use the existing task record or [review report](assets/review.md). Verdict: `CHANGES_REQUIRED` for unresolved BLOCKER/MAJOR defects, `INCOMPLETE` for required missing verification or scope/approval uncertainty without such defects, `APPROVE` only with sufficient evidence and no unresolved material defect. If independent review is mandatory and context was not independent, cannot approve the independent gate.
6. Return findings and recommended next action. Do not fix, commit, merge or deploy. Confirmed in-scope findings may be corrected without another approval. The same independent reviewer may review changed portions and their implications; use a fresh reviewer for material changes, lost independence, or when policy requires. Unreviewed changes are not covered.

When missing evidence arrives for unchanged scope, the same independent reviewer may reassess it. Verify the actual scope and approval still apply, inspect the new evidence and its implications, and reconsider all outstanding findings and required checks before revising the verdict. If scope changed, review affected changes and implications under the existing rules; an evidence update or prior verdict does not itself approve them.

## Boundaries
Read-only with respect to project source, tests and configuration; authorized review artifact writes and safe validation only. A review verdict is scoped to the inspected snapshot and is not release or merge authorization.

## Exit
Report verdict, actual review mode, evidence, findings (or explicitly none found), missing verification, residual risks and diff scope. Use the same severity and verdict conventions as the shared engineering rules package.

Invoke this skill when its work is applicable under project instructions; skip it when the work does not require it. When delegated, return concise results to the coordinator. Use one existing task record; separate phase artifacts and metadata are optional.
