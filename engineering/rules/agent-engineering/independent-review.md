---
id: AGT-005
version: 0.1.0
kind: rule
scope: agent-engineering
applies_to:
- review
- all
status: candidate
---

# Independent engineering review

## Purpose and applicability

Review independently of the implementer where the harness supports separate contexts. The review is a judgment and evidence task, not an automatic agreement with an implementation summary.

## Mandatory instructions

- MUST compare actual diff/code and tests against approved requirements, plan, applicable rules and project constraints.
- MUST prioritize concrete defects, security, correctness, data integrity, regression and architectural violations over style preferences.
- MUST NOT invent findings, approve solely from implementer claims, or alter rules to excuse the change.
- MUST distinguish confirmed findings, suspected risks and unverified checks; include evidence and impact.
- MUST respect read-only review scope unless a separate approved fix step authorizes edits.

## Recommended practices

- SHOULD start in a fresh context with plan, diff, relevant project rules and test evidence; avoid inheriting the implementer's reasoning narrative as authority.
- SHOULD independently inspect touched code and relevant call chains, rerun selected checks when feasible.
- SHOULD use severity BLOCKER (unsafe or acceptance-critical), MAJOR (material defect), MINOR (localized low-impact issue), NOTE (nonblocking observation).
- SHOULD describe reproducible scenario, file/symbol/line if available, impact and minimal correction.
- SHOULD limit review/fix cycles by explicit workflow policy; repeated unresolved findings require human decision.

## Decision criteria

Verdict: APPROVE only when required evidence is satisfactory and no blocking/major unresolved defect; CHANGES_REQUIRED for material defects; INCOMPLETE for missing required verification. If both defects and missing evidence exist, report both and choose CHANGES_REQUIRED. Do not treat independent context as proof of independence of judgment or guaranteed correctness.

## Examples and anti-patterns

Example finding: MAJOR — `CompleteRequest.execute` trusts request status without checking S3. A client can mark a missing object as uploaded. Evidence: affected code path; remediation: verify storage via port and test missing object. Bad finding: “Use CQRS because it is best practice” without approved requirement or concrete defect.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Were requirements and rules checked against actual code rather than summaries?
- [ ] Are findings reproducible, prioritized and scoped?
- [ ] Were security, failure modes and data consistency considered?
- [ ] Does verdict match findings and missing evidence?

## Related rules and knowledge

- AGT-003, AGT-004, ENG-004, ENG-008

## References

- https://google.github.io/eng-practices/review/reviewer/
- https://openai.com/index/harness-engineering/
