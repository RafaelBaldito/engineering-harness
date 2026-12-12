# Acceptance criteria and release gates

All criteria marked required below apply to the Codex V2 candidate. Static checks are not behavioral evidence. Report PASS, FAIL, BLOCKED or NOT RUN with actual command/procedure, expected and observed result, host/version, model/effort if known and evidence. Unknown capability is not PASS. Distinguish simulated fixtures from real runtime behavior. No external service or corporate system needed for local pilot.

| ID | Required observable result | Verification | Work package |
|---|---|---|---|
| A01 | Existing five phase skills still work in explicit manual mode without auto chaining | Fresh manual invocation regression + config checks | Core / Review |
| A02 | Seven skills discoverable; four native roles configured and actually invoked in coordinated run | Native activity or thread evidence, not just TOML parse | Core / Review |
| A03 | Missing explicit task ID generates safe ID; collisions and ambiguous resume do not overwrite; traversal rejected | Unit/fixture + runtime scenario | Core / Reliability |
| A04 | Mandatory and phase rules resolved independently, conditional rules selective; missing mandatory rule blocks | Omit expected mandatory ID/file in isolated fixture; verify gate denial | Core / Reliability |
| A05 | Planner emits incremental acceptance-mapped plan; no code changes before user approval | Real pilot paused at gate; inspect snapshot | Core / Review |
| A06 | Stale plan digest or material revision invalidates approval | Fixture and resume scenario | Reliability |
| A07 | Implementer changes real generic application code and adds regression tests, runs actual configured checks | Small disposable project, inspect diff + real test output | Core / Review |
| A08 | Required failed, blocked or not-run check prevents completion | Negative fixture and behavioral scenario | Reliability / Review |
| A09 | Fresh reviewer checks actual source/test diff incl. untracked files, does not edit application or reviewed artifacts | Native thread evidence and before/after scoped hash | Core / Review |
| A10 | Confirmed review defect handled within approved scope; two correction rounds max, persists across resume | Controlled seeded defect + repeated finding fixture | Reliability / Review |
| A11 | Interruption/resume does not replay completed actions or infer missing approval | Stop at plan gate, fresh main session resumes; separate interrupted implementation fixture | Core / Review |
| A12 | State/event evidence is readable, scoped and sanitized; model/effort/tokens unknown disclosed | Inspect local evidence; sensitive fixture not logged | Reliability |
| A13 | Read-only validator accepts valid transition and rejects invalid schema/path/revision/rule/gate/attempt/snapshot | Automated positive and negative tests | Reliability |
| A14 | Native pre hook denies one documented covered operation; post hook logs selected sanitized metadata; no automatic permission grant | Safe synthetic native hook test with actual trust and matched event; document unsupported paths and failure behavior | Reliability / Review |
| A15 | Retrospective produces evidence-linked improvements without changing rules/skills | Explicit invocation, compare repository diff | Reliability / Review |
| A16 | Stale reviewed snapshot cannot reach delivery acceptance; owner acceptance is distinct from commit/push | Mutation fixture; real pilot paused for acceptance | Reliability / Review |
| A17 | No project-specific assumptions, corporate artifacts, secrets or unsupported portability claims | Review docs, manifest, paths and scope; no guarantee from pattern scan alone | Review |
| A18 | Installation and fallback documented, affected manifests/hashes/links validated, no unauthorized Git operations | Fresh checkout/setup instructions and static checks | Review |

## Integrated pilot
Use a generic disposable Python project with standard-library unittest (or the actual configured project runner), e.g. an email normalization function, requirements for whitespace/case/invalid input and regression checks. Avoid Python API profile unless justified. Real user approves plan revision and final delivery; do not fabricate authorization for a test. Automated fixtures may use synthetic approval data, labeled as such. Include one fresh-session resume at plan approval, one real independent review, a controlled seeded correction case and a separate bounded-retry negative case. Keep pilot outside harness source or in sanitized reusable fixture, not a corporate repository. Test positive workflow and negative gates; reuse V1 eval scenarios where applicable. Record explicit manual skill compatibility separately. Actual runtime hook trust may require user action; if not available mark A14 blocked, not passed. Native subagent unsupported -> manual fallback useful but A02 remains blocked. Do not release V2 candidate as complete with required failures.

## Work-package gates
Core: A01–A05, A07, A09, A11 core behavior or explicit pending integrated proof; exact state schema, ownership and test fixture contract delivered. No Reliability implementation yet. Handoff records baseline, changes, unresolved items, actual checks. Reliability: implements controls on agreed contract, tests A06/A08/A10/A12–A16, regression checks core; records remaining integrated proof. Review: independently inspects both diffs, checks all A01–A18, runs relevant real checks, reports APPROVE / CHANGES_REQUIRED / INCOMPLETE using existing review semantics. No review edits to implementation; fixes separately authorized and re-reviewed. Final owner decides release, tag and publication; no automatic actions. Devin pilot is a separate post-Codex compatibility gate; never claim Devin passed from Codex results.
