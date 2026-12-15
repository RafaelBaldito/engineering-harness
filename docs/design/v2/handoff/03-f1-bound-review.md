# Review ? F1 planned path correction

RPI metadata v1
```json
{
  "schema_version": 1,
  "task_id": "wp03-f1-review-evidence",
  "phase": "REVIEW",
  "status": "INCOMPLETE",
  "package_version": "0.1.0",
  "profile": null,
  "expected_rules": [
    "ENG-001",
    "ENG-002",
    "ENG-003",
    "ENG-004",
    "ENG-005",
    "ENG-006",
    "ENG-008",
    "AGT-001",
    "AGT-002",
    "AGT-003",
    "AGT-004",
    "AGT-005",
    "PY-001",
    "PY-004",
    "PY-005",
    "PY-006",
    "PY-007",
    "PY-008",
    "PY-010"
  ],
  "read_rules": [
    {
      "id": "ENG-001",
      "path": "rules/global/engineering-principles.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "ENG-002",
      "path": "rules/global/architecture.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "ENG-003",
      "path": "rules/global/code-quality.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "ENG-004",
      "path": "rules/global/security.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "ENG-005",
      "path": "rules/global/testing.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "ENG-006",
      "path": "rules/global/error-handling.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "ENG-008",
      "path": "rules/global/data-integrity.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "AGT-001",
      "path": "rules/agent-engineering/scope-control.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "AGT-002",
      "path": "rules/agent-engineering/evidence-based-research.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "AGT-003",
      "path": "rules/agent-engineering/planning.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "AGT-004",
      "path": "rules/agent-engineering/verification.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "AGT-005",
      "path": "rules/agent-engineering/independent-review.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "PY-001",
      "path": "rules/languages/python/typing.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "PY-004",
      "path": "rules/languages/python/data-modeling.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "PY-005",
      "path": "rules/languages/python/resource-management.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "PY-006",
      "path": "rules/languages/python/dependency-management.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "PY-007",
      "path": "rules/languages/python/testing.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "PY-008",
      "path": "rules/languages/python/language-conventions.md",
      "obligation": "Review applicable requirements and evidence"
    },
    {
      "id": "PY-010",
      "path": "rules/languages/python/code-quality.md",
      "obligation": "Review applicable requirements and evidence"
    }
  ],
  "exclusions": [
    {
      "id": "FW-001",
      "reason": "No FastAPI or HTTP API in correction"
    },
    {
      "id": "ENG-007",
      "reason": "No external network I/O or distributed system change"
    },
    {
      "id": "ENG-009",
      "reason": "No service or external integration change"
    }
  ],
  "missing_rules": [],
  "evidence": [
    "Direct user correction authorization recorded in authorization.md; original message not independently visible",
    "Scoped snapshot.json SHA-256 e29f336aea95de704a9327ccb4af5284a67707bda4926c053fdb258d7596b718",
    "Independent reviewer thread /root/f1_bound_review; implementer /root supplied by coordinator"
  ],
  "gate_evidence": {
    "schema_version": 1,
    "review": {
      "reviewer_id": "independent reviewer",
      "reviewer_thread": "/root/f1_bound_review",
      "implementer_thread": "/root",
      "snapshot_digest": "e29f336aea95de704a9327ccb4af5284a67707bda4926c053fdb258d7596b718"
    }
  }
}
```

- Task: `wp03-f1-review-evidence`; requirement: direct authorization to validate planned path safety before digest exists, permit future safe artifacts, and add targeted regressions. No separately approved immutable correction plan exists; plan revision/digest fields are inapplicable to this direct correction and are deliberately absent. Consequently the Core coordinated plan-bound gate is not established.
- Review mode: INDEPENDENT_CONTEXT. This is a separate reviewer thread `/root/f1_bound_review`, assigned only the correction and evidence; implementation by coordinator `/root` is supplied by the coordinator and authorization record, not independently observed. The original user message was not directly visible in this review context; the task-local record quotes it. This is an evidence limitation, not a reason to invent a plan.
- Verdict: **INCOMPLETE** for a Core coordinated gate because an approved plan binding and execution gate evidence do not exist for this direct correction. The inspected correction itself has no confirmed material defects and its targeted behavior is supported by the checks below. This verdict is not an integration, delivery, merge or release approval.
- Baseline/HEAD: `2193104d9835a1c45c0ba851ce41004aa4561fb9`. Actual tracked diff: `scripts/validate_task.py` and `tests/test_rpi_controls.py`, both modified. Untracked `docs/design/v2/handoff/03-f1-review.md`, `03-pilot-plan.md`, and `03-result.md` are review/pilot/handoff artifacts outside this correction; the latter two's purpose and attribution are reported in `03-result.md`, not independently established. This report is also outside snapshot. Ignored task evidence exists and was not treated as source. No other tracked or nonignored untracked changes were observed before this report.
- Snapshot: `.rpi/tasks/wp03-f1-review-evidence/snapshot.json` has sorted two-file manifest, actual SHA-256 `e29f336aea95de704a9327ccb4af5284a67707bda4926c053fdb258d7596b718`; validator `213e12507fbcc2d6274250f6f0bb9f357359b3c5d7f8c939c5eba005474a0a9c`; tests `71ce0c846f54d7b0505c9f709ac61a4739846ac83fdba6e5d763e5632f27077d`. Both hashes checked twice. Baseline and manifest status match observed tracked diff. This is a scoped snapshot, not full repository review.
- Governing context: root AGENTS, the locally configured command-output instructions, review skill, Core contract v1, package candidate 0.1.0 with unreleased reconciliation changes. Selected ENG-001–006, ENG-008, AGT-001–005, PY-001, PY-004–008, PY-010. Python local file/state validation and tests are present; no Python API profile or external I/O/service rules selected. No missing mandatory guidance or unresolved conflict identified for this review.

## Acceptance mapping

| Requirement | Status | Evidence |
| --- | --- | --- |
| Unsafe planned paths rejected without digest | PASS, sampled | `validate` now calls `safe_path` unconditionally before digest check; tests exercise traversal, absolute Windows/POSIX, reserved path for NEW?RESEARCH, NEW?BLOCKED, RESEARCH?PLAN. |
| Safe future file permitted | PASS, sampled | New test exercises nonexistent `future/plan.md` for NEW?RESEARCH and NEW?BLOCKED; `must_exist=False` still resolves and checks containment. |
| Existing digest behavior | PASS, sampled | Existing stale digest and positive gate tests pass. The helper rejects escaping resolved paths; symlink behavior was inspected but not independently exercised. |
| Fresh independent review and snapshot | PARTIAL | Separate thread and manifest hashes observed; direct user authorization and implementer identity supplied by coordinator rather than independently witnessed; no approved immutable plan or coordinated execution evidence for this correction. |

## Confirmed findings

None found in the inspected correction. No BLOCKER or MAJOR identified.

## Suspected risks and scope

The test's `RESEARCH?PLAN` invalid cases are rejected before later phase metadata checks, as intended; they do not establish a complete positive PLAN transition. Other validator schema and path edge cases and WP03's broader acceptance criteria were not reviewed. The validator's structural eligibility is not proof of user authorization or correctness of evidence. The direct correction does not imply the historical pilot's independent review or broader release readiness.

## Verification

| Check | Origin | Result |
| --- | --- | --- |
| `python -B -m unittest discover -s tests -v` | Independently run | 17 tests passed, including targeted regression; temporary fixtures used. |
| `git diff --check` | Independently run | Passed. |
| `git status --short --untracked-files=all`, diff from baseline, HEAD and SHA-256 | Independently run | Scoped files and hashes above. |
| Original user authorization and implementer attribution | Supplied record/coordinator | Quoted in `.rpi/tasks/wp03-f1-review-evidence/authorization.md`; not independently witnessed. |
| Full WP03 integration, additional symlink fixtures, consumer installation | Not run | Outside assigned correction review; prior handoff identifies open gaps. |

An initial batched PowerShell rule read failed with a parser error; corrected reads followed. The combined corrected output was truncated, though files were read by command; this report's selected rules are reported-read evidence and not proof of cognitive reading. An `rg` inventory command reported absent `.github`; no quality configuration was identified by the subsequent targeted inspection.

## Blockers and next action

The review cannot represent a passing Core coordinated plan-bound gate: there is no approved correction plan, and no implementation gate artifact tied to one. Do not fabricate either. The coordinator should assess this direct-authorization review under the applicable human workflow, preserve its scope and limitations, and continue separately authorized WP03 integration and behavioral review. No source, tests, configuration or reviewed artifacts were edited by this reviewer. No merge/deploy authority is implied.
