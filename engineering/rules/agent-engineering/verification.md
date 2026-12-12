---
id: AGT-004
version: 0.1.0
kind: rule
scope: agent-engineering
applies_to:
- implementation
- review
- all
status: candidate
---

# Implementation verification and completion evidence

## Purpose and applicability

Validate changes against approved acceptance criteria and actual quality gates; report evidence instead of self-certification.

## Mandatory instructions

- MUST execute feasible relevant configured checks in the approved environment and record commands, exit status and outcome.
- MUST distinguish PASS, FAIL, NOT RUN and BLOCKED; never claim execution without evidence.
- MUST NOT weaken tests, lint, typing, security or architecture checks to get a passing result.
- MUST review the final diff for scope, requirements, regressions and accidental secrets.
- MUST disclose unresolved failures or unverified acceptance criteria before declaring completion.

## Recommended practices

- SHOULD run targeted tests during implementation and broader configured gates before handoff.
- SHOULD separate baseline failures from newly introduced failures using evidence when available.
- SHOULD capture concise output summaries and artifact paths; do not dump sensitive logs.
- SHOULD hand off the approved plan, relevant rules, diff/commit range, test evidence and open issues for independent review.
- SHOULD bound fix/review cycles according to the workflow; escalate repeated failures instead of looping.

## Decision criteria

Example evidence statuses: PASS `pytest tests/uploads -q` (exit 0, actual test count); FAIL `mypy src` (exit nonzero, summary); BLOCKED integration DB unavailable; NOT RUN load testing not requested. A required gate that cannot run means validation is incomplete, not passed. A reviewer should reproduce material checks where feasible.

## Examples and anti-patterns

Good: report that unit tests passed but PostgreSQL concurrent update behavior was not tested due to unavailable DB. Bad: label the feature production-ready based on a syntax check or claim “all tests passed” when no command ran.

## Exceptions

A SHOULD may be deviated from with a concrete rationale in the plan or review. A MUST or MUST NOT conflict requires resolution by the authorized owner before proceeding; see `rule-precedence.md`.

## Verification checklist

- [ ] Are commands, scopes, results and evidence explicit?
- [ ] Do acceptance criteria map to tests or documented verification?
- [ ] Are unexecuted/blocked checks and residual risk visible?
- [ ] Is the final diff authorized and free of accidental changes?

## Related rules and knowledge

- ENG-005, PY-010, AGT-001, AGT-005

## References

- https://docs.pytest.org/en/stable/reference/exit-codes.html
- https://openai.com/index/harness-engineering/
