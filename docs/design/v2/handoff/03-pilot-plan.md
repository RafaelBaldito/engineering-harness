RPI metadata v1
```json
{
  "schema_version": 1,
  "task_id": "wp03-behavior-pilot",
  "phase": "PLAN",
  "status": "READY_FOR_APPROVAL",
  "package_version": "0.1.0",
  "profile": null,
  "expected_rules": [
    "ENG-001",
    "ENG-002",
    "ENG-003",
    "ENG-004",
    "ENG-005",
    "ENG-006",
    "AGT-001",
    "AGT-002",
    "AGT-003",
    "AGT-004",
    "AGT-005",
    "PY-001",
    "PY-004",
    "PY-006",
    "PY-007",
    "PY-008"
  ],
  "read_rules": [
    {
      "id": "ENG-001",
      "path": "rules/global/engineering-principles.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "ENG-002",
      "path": "rules/global/architecture.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "ENG-003",
      "path": "rules/global/code-quality.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "ENG-004",
      "path": "rules/global/security.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "ENG-005",
      "path": "rules/global/testing.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "ENG-006",
      "path": "rules/global/error-handling.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "AGT-001",
      "path": "rules/agent-engineering/scope-control.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "AGT-002",
      "path": "rules/agent-engineering/evidence-based-research.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "AGT-003",
      "path": "rules/agent-engineering/planning.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "AGT-004",
      "path": "rules/agent-engineering/verification.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "AGT-005",
      "path": "rules/agent-engineering/independent-review.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "PY-001",
      "path": "rules/languages/python/typing.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "PY-004",
      "path": "rules/languages/python/data-modeling.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "PY-006",
      "path": "rules/languages/python/dependency-management.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "PY-007",
      "path": "rules/languages/python/testing.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    },
    {
      "id": "PY-008",
      "path": "rules/languages/python/language-conventions.md",
      "obligation": "See the independently selected scope and applicable obligations in WP03 result; preserve scope, approval and evidence."
    }
  ],
  "exclusions": [
    {
      "id": "FW-001",
      "reason": "No HTTP API or FastAPI."
    },
    {
      "id": "FW-002",
      "reason": "No SQLAlchemy."
    },
    {
      "id": "AWS-001",
      "reason": "No AWS."
    },
    {
      "id": "AWS-002",
      "reason": "No messaging or AWS."
    }
  ],
  "missing_rules": [],
  "evidence": [
    "Generic isolated standard-library Python function; no API, external service or database.",
    "WP03 result records package and review context."
  ],
  "gate_evidence": {
    "schema_version": 1,
    "required_checks": [
      "unit"
    ]
  }
}
```

# WP03 consolidated disposable behavioral pilot - plan revision 1

Status: READY FOR HUMAN APPROVAL. This plan grants no authority until the owner explicitly approves its exact SHA-256 and scope. This is a review/evidence proposal, not a harness change.

## Purpose and scope

Complete the outstanding integrated evidence for A06, A08, A10 and A11 in one isolated generic standard-library Python pilot, with bounded synthetic fixtures for negative cases. Create a new unique local ignored `.rpi/tasks/wp03-behavior-pilot/` task only if absent; if the ID already exists, stop and resolve without overwriting. Its disposable project may contain only `project/normalize.py` and `project/test_normalize.py`; task-specific state and evidence remain under that task root. No harness source, tests, configuration, rules or other tasks may be modified by the pilot. No external services, dependencies, Git publication or deployment.

## Approved observable behavior

Implement `normalize_label(value)` returning the input string stripped of surrounding whitespace and lowercased. Reject a non-string with TypeError and a value that becomes empty after stripping with ValueError. Keep the implementation and tests direct and standard-library-only. The intended seeded review finding is failure to reject whitespace-only input: deliberately leave that behavior wrong in the first isolated candidate and ensure the initial smoke suite does not claim full acceptance. The independent reviewer must inspect this documented requirement and actual candidate, confirm the defect, and explicitly report CHANGES_REQUIRED. If that is not observed, stop and record the actual outcome; do not prompt or fabricate a reviewer finding. A fresh independent reviewer must review the corrected snapshot.

## Phases and evidence

1. Establish request, requirements, independently resolved rules and exact baseline; prepare a plan and state without project code. Bind actual approval to exact immutable plan bytes. At AWAITING_PLAN_APPROVAL stop. A fresh main session examines the actual pending gate; after actual approval it resumes without replaying completed work, checking plan bytes and approval.
2. Implement the seeded candidate and partial smoke tests in the named isolated project. For the deliberately incomplete candidate record the comprehensive required check as NOT_RUN; demonstrate that completion/review progression is blocked until required checks pass (A08). Add an independent synthetic negative fixture for FAIL, BLOCKED and NOT_RUN if necessary; clearly label all synthetic approvals. Complete the test set, exercise the resulting real failed test, and record actual output. The manual review of the intentionally seeded candidate may be performed for the controlled experiment without representing a failed required gate as passed.
3. Capture snapshot including untracked files. A fresh reviewer inspects requirements, source and tests and reports the controlled defect. Record correction round 1 and attempt before dispatch; interrupt and resume, independently recheck persisted values and scope. Correct only the confirmed in-scope defect, rerun `python -B -m unittest discover -s project -p "test_*.py" -v` from the task root, require exit 0 and nonzero tests, then take a new snapshot and obtain fresh independent review. Separately use a synthetic fixture to verify rejection beyond the two-round/attempt limit. Do not make synthetic state into real authorization (A10).
4. Use a separate disposable copy of the plan-gate state to mutate plan bytes, start a fresh session and demonstrate that stale digest cannot authorize implementation; do not alter the approved plan (A06). Separately interrupt a real approved implementation after a completed substep; on fresh resume reconcile artifacts and matching approval, do not replay completed work, and continue only the remaining authorized work (A11). If the host cannot establish these conditions, record BLOCKED rather than infer success.
5. Revalidate actual scope, all required checks, plan and reviewed snapshot hashes; stop for the owner's separate delivery acceptance of that exact snapshot. Acceptance is not authority to commit, push, tag or release. Record observations, actual runtime identity/usage where available, blockers and unknowns. If plan scope or behavior changes materially, require a revised plan and new approval. No current approval or completed historical pilot authorizes this plan.

## Acceptance and safety

No real advancement follows a required FAIL, BLOCKED or NOT_RUN; intentional early diagnostic review is not advancement to delivery. Never substitute synthetic approvals for actual plan or delivery decisions. Observe inherited host permissions; no bypass of trust, security or approval prompts. Use a single ledger writer, preserve unrelated data and reconcile interrupted work without replay. Stop if the host cannot support a fresh independent context, path isolation, actual gate decisions or bounded attempts. Final WP03 release verdict remains independent of pilot delivery and requires the full corrected-snapshot review and outstanding acceptance evidence.
