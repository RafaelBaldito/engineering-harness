# F1 correction review

RPI metadata v1
```json
{
  "schema_version": 1,
  "task_id": "wp03-f1",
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
    "AGT-001",
    "AGT-002",
    "AGT-003",
    "AGT-004",
    "AGT-005",
    "PY-001",
    "PY-004",
    "PY-006",
    "PY-007",
    "PY-008",
    "PY-010"
  ],
  "read_rules": [
    {
      "id": "ENG-001",
      "path": "rules/global/engineering-principles.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "ENG-002",
      "path": "rules/global/architecture.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "ENG-003",
      "path": "rules/global/code-quality.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "ENG-004",
      "path": "rules/global/security.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "ENG-005",
      "path": "rules/global/testing.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "ENG-006",
      "path": "rules/global/error-handling.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "AGT-001",
      "path": "rules/agent-engineering/scope-control.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "AGT-002",
      "path": "rules/agent-engineering/evidence-based-research.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "AGT-003",
      "path": "rules/agent-engineering/planning.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "AGT-004",
      "path": "rules/agent-engineering/verification.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "AGT-005",
      "path": "rules/agent-engineering/independent-review.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "PY-001",
      "path": "rules/languages/python/typing.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "PY-004",
      "path": "rules/languages/python/data-modeling.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "PY-006",
      "path": "rules/languages/python/dependency-management.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "PY-007",
      "path": "rules/languages/python/testing.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "PY-008",
      "path": "rules/languages/python/language-conventions.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    },
    {
      "id": "PY-010",
      "path": "rules/languages/python/code-quality.md",
      "obligation": "Review applicable requirements, scope, evidence and correctness."
    }
  ],
  "exclusions": [
    {
      "id": "python-api-profile",
      "reason": "Python local validation tool, no HTTP API."
    },
    {
      "id": "ENG-007/008/009",
      "reason": "No changed external integration, persistence transaction or service observability."
    }
  ],
  "missing_rules": [],
  "evidence": [
    "Independent source diff, two input hashes and 17 tests observed; plan binding, implementer thread and snapshot manifest not supplied."
  ],
  "gate_evidence": {
    "schema_version": 1,
    "plan_revision": null,
    "plan_digest": null,
    "review": {
      "reviewer_id": "wp03_f1_final",
      "reviewer_thread": "/root/wp03_f1_final",
      "implementer_thread": null,
      "snapshot_digest": null
    }
  }
}
```

- Task: WP03 F1 correction; review mode: INDEPENDENT_CONTEXT, a fresh delegated thread. Observed thread `/root/wp03_f1_final`; native role profile and implementation thread are unobserved.
- Verdict: **INCOMPLETE**. No confirmed defect in the narrow F1 correction; the structured review gate lacks an observed implementer identity, approved correction-plan revision/digest and exact snapshot manifest/digest. The coordinator's request provides the authorized correction scope and expected hashes; `03-result.md` reports owner authorization, but original authorization was not independently visible. The pilot plan is a separate proposal and must not be misrepresented as the correction plan.
- Baseline and HEAD: `2193104d9835a1c45c0ba851ce41004aa4561fb9`. Actual tracked diff: one added line in `scripts/validate_task.py` and 15 added test lines in `tests/test_rpi_controls.py`. Untracked `03-pilot-plan.md` and `03-result.md` are authorized review evidence, outside source change; their observed hashes were respectively `c41841325713412ecb8527ed564c6d487da81aec644a2b1e04d278e82467a42f` and `80a23e483a4a3cd0da306d9cfb00724ec923af3a201f9e621d5dd81d759abbeF` (case insensitive hex). Ignored files are not inventoried.
- Governing instructions: project AGENTS and RTK; engineering candidate 0.1.0 with unreleased reconciliation changes; independent selection above, no Python API profile. No unresolved mandatory conflict observed. No architecture knowledge needed for this narrow correction.

## Acceptance mapping and findings

A13 / historical F1: `validate` now invokes `safe_path(task, plan["path"], must_exist=False)` before optional digest validation. The helper rejects traversal, absolute and drive paths, reserved components and resolved escapes; safe missing future files remain permitted. The added regression covers safe paths and four unsafe forms across early transitions. Existing digest checks remain in place. No confirmed findings in the inspected F1 change. This narrow review does not establish all A13 path/schema cases or WP03 release acceptance.

## Verification

- Independently ran `python -B -m unittest discover -s tests -v`: 17 tests passed, exit 0.
- Independently ran `git diff --check 2193104d9835a1c45c0ba851ce41004aa4561fb9`: exit 0.
- SHA-256 of validator `213e12507fbcc2d6274250f6f0bb9f357359b3c5d7f8c939c5eba005474a0a9c` and tests `71ce0c846f54d7b0505c9f709ac61a4739846ac83fdba6e5d763e5632f27077d` match coordinator's snapshot values. These two hashes do not substitute for the Core manifest digest or establish its full scope.
- `03-result.md` supplies historical implementation and test evidence, not independently observed original approval or implementation identity. The requested pilot plan and result were read as evidence; the pilot remains separate and blocked per result.

## Limitations and next action

Obtain verifiable correction approval binding, observed implementer thread and a Core-compliant exact scoped manifest/digest, then request a fresh snapshot-bound independent review. This result does not approve the structured gate, merge, deploy or publish. Actual model, reasoning effort and usage are unknown.
