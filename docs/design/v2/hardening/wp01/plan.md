# WP01 — Planning & Policy Hardening plan

- **Status:** READY_FOR_APPROVAL; not approved for implementation.
- **Revision / source:** plan 1; harness `v2.0.0-rc.1`, commit `c4283ea3bea7dda55caaabe7b3095a8715ddcf9e`. `docs/design/v2/hardening/wp01/discovery.md` was already untracked at planning time and is an input to preserve.
- **Inputs:** owner request and `docs/design/v2/hardening/wp01/discovery.md`; existing plan, review and orchestration skills, their templates and contract, and `.agents/evals/scenarios.md`.
- **Approval:** owner approval of this plan is pending; this document does not authorize implementation, commit, push, merge or deployment.

## Governing context

The vendored Engineering Rules package is **0.1.0 candidate**, with unreleased reconciliation changes; see `engineering/manifest.yaml`, `engineering/rule-precedence.md` and `engineering/rule-index.md`. No project profile applies to this technology-agnostic harness guidance change. Selected baseline rules are ENG-001–ENG-006 and AGT-001–AGT-005: particularly scope and authority (AGT-001), evidence (AGT-002), traceable planning (AGT-003), verification (AGT-004), independent review (AGT-005), and preservation of security controls (ENG-004). ENG-010 is examined as a conditional HTTP API example, not selected universally. No missing mandatory guidance or unresolved instruction conflict blocks this plan.

The request names B01, B02, B05 and B08; a repository search found no definitions of these identifiers. Their individual mapping is therefore unverified. This plan addresses the four behaviors explicitly named in the request and does not attribute a particular behavior to an undocumented ID. If the owner has a separate authoritative definition that changes scope or acceptance, reconcile it before implementation.

## Objective and scope

Strengthen the existing planning and review instructions so that plans reconcile requirements and material decisions against applicable mandatory obligations before approval, and reviewers independently assess the resulting evidence. Keep this proportional to risk and reuse existing artifacts and selection guidance.

Non-goals: change policy meaning or decide the pilot's unresolved ENG-010 applicability; reopen the pilot; alter native agent profiles, validator code or semantics, metadata/state schemas, approval authority, approved artifacts, or consumer projects; add agents, skills, scripts, phases, or mandatory new artifacts. Preserve manual and explicitly coordinated use, existing approval and independent review gates, and the seven pillars in `docs/design/v2/ARCHITECTURE.md`.

## Design and responsibilities

1. **Requirements to plan:** The planner checks each applicable source requirement and constraint against scope and existing acceptance mapping, phases and verification. A requirement represented by an existing acceptance ID need not be repeated: the mapping can point to the source requirement or constraint. Record intentional exclusions, contradictions, narrowing and material changes with their disposition or owner question. An unresolved material contradiction blocks `READY_FOR_APPROVAL`; clarify or obtain the appropriate authorized decision, not an assumed answer.
2. **Decision to obligations:** For material decisions, especially security, persistence and external interfaces when relevant, inspect the mandatory text of all rules selected for the affected behavior, including overlapping MUST/MUST NOT obligations. In the existing plan, record the decision, applicable rule IDs and precise obligation references, supporting evidence or scoped authorized resolution, and any unresolved question. Where applicability itself is material and uncertain, record it for an authorized policy interpreter. A missing or conflicting mandatory obligation blocks affected readiness. A policy exception must identify its authority, rule and obligation, scope, retained controls and evidence; an exception to one rule does not automatically extend to another. Owner approval of a plan alone is not an implicit policy amendment. Follow actual host and policy precedence.
3. **Risk-proportionate record:** Use the current acceptance mapping and a short row or concise prose in the existing plan only when material. Compact low-risk plans may use a brief statement with relevant references; do not demand a full policy matrix, copy the rule library, duplicate artifacts, or treat rule summaries as proof of compliance. Rule selection uses actual facts, index and appropriate profile, including conditional rules; unknown applicability is not silently excluded.
4. **Coordinated pre-approval check:** The planner owns the reconciliation. The coordinator independently resolves its applicable selection and manually checks that the plan's requirements and material decision reconciliation is adequate before requesting approval; an unresolved material issue blocks the affected transition. It does not decide policy authority or replace independent review. Preserve exact plan bytes, digest-bound owner approval, reapproval after material changes and the existing ledger. In manual mode the planner follows the same readiness criteria without initiating orchestration.
5. **Independent review:** The reviewer independently selects applicable rules, checks requirement/plan consistency and material decisions against actual behavior, and evaluates any exception's authority and scope across overlapping obligations. Report confirmed conflicts or missing evidence using existing verdict rules; do not silently accept a previously approved plan as proof of policy compliance, resolve uncertain policy authority independently, or edit reviewed files.

The validator remains a read-only structural consistency check. No automatic semantic inference or proof of authority, selection completeness, policy compliance, or cognitive reading is implied by a successful result. Existing behavior for approved immutable plans and metadata sidecars remains unchanged.

## Affected files and justification

| Repository-relative file | Proposed minimal change and reason |
| --- | --- |
| `.agents/skills/plan/SKILL.md` | Add the requirements consistency and selected-obligation reconciliation to the existing planning and readiness steps; this is the shared entry point for manual and coordinated planners. |
| `.agents/skills/plan/assets/plan.md` | Extend the existing acceptance mapping with source requirement/constraint traceability and add a compact conditional prompt for material decisions, authority, evidence and unresolved issues; no new artifact or schema. |
| `.agents/skills/review/SKILL.md` | Direct the existing independent review to assess relevant requirements, actual mandatory obligations and scoped exceptions across selected rules, with existing verdict and read-only boundaries. |
| `.agents/skills/rpi-orchestrate/SKILL.md` | Add a concise manual pre-approval inspection of the existing plan reconciliation, preserving role separation and digest-bound approval. |
| `.agents/skills/rpi-orchestrate/references/contract.md` | Clarify the manual semantic readiness responsibility at the existing transition and explicitly preserve structural validator limitations; do not alter state, metadata or validator interface. |
| `.agents/evals/scenarios.md` | Add the focused behavioral cases below to the existing manual evaluation suite; document expected observations without claiming execution. |

No edits to the native profiles are needed: they already delegate to these skills and require independent rule resolution. No changes to `engineering/` policy, consumer AGENTS templates or `.agents/AGENTS.merge.md` are needed: existing precedence, selection and consumer workflow guidance already direct agents to the skills and applicable rules. Escalate if implementation finds a specific contradiction requiring broader scope. No change to `scripts/validate_task.py` or existing schemas is needed for the stated behavioral goal.

## Acceptance mapping

| ID | Expected behavior | Increment | Verification |
| --- | --- | --- | --- |
| AC1 | Source requirements and constraints are traceable to scope, acceptance and verification; an unresolved material contradiction blocks readiness. | P1 | S3; inspect plan skill and template. |
| AC2 | Material decisions reconcile actual relevant MUSTs across selected rules; unresolved conflicts or applicability block affected readiness and authorized exceptions remain scoped. | P1 | S1–S2; inspect plan skill and template. |
| AC3 | Selection is contextual, reviewers resolve independently, and review flags unresolved obligations or missing authority without editing reviewed material. | P1 | S2, S4 and S6; inspect review guidance. |
| AC4 | Manual and coordinated gates, approval bindings and structural validator semantics remain intact, with proportional effort for low-risk work. | P1 | S5–S7; inspect coordinator and contract; run existing control tests. |

## P1 — Integrate and verify existing guidance

- **Prerequisite:** explicit owner approval of this plan and its scope; preserve pre-existing discovery and unrelated working-tree changes. No external dependencies, new tools or installation are required.
- **Changes:** update the six listed files as described. Use one consistent readiness standard, preserve existing terminology and avoid duplicating detailed instructions across the skill and contract. Add the behavioral scenarios to the existing suite as pending cases with observable outcomes.
- **Steps:** inspect current baseline and any drift; implement the concise instructions and template prompts; check cross-links, consistency and unchanged approval/schema language; run existing tests and the focused behavioral evaluations below when a suitable authorized host/session is available; review the final diff and report actual results. If a required host capability is unavailable, record the case as BLOCKED or NOT RUN; do not substitute a structural check for behavioral evidence.
- **Automated check:** from the repository root, `python -B -m unittest discover -s tests -v`; expect exit 0 for the existing suite. Use the already available Python environment; no dependency installation. This checks existing controls, not the new semantic instructions.
- **Functional/manual checks:** execute S1–S7 in a suitable authorized, disposable or read-only fixture using the existing `.agents/evals/scenarios.md` method. Record host/version, exact prompt or setup, observed behavior, evidence and PASS/FAIL; exercise both manual and coordinated pathways where specified. Inspect the diff for scope and consistency and verify every new repository reference resolves. No actual owner authorization is fabricated for examples.
- **Completion gate:** AC1–AC4 met with evidence, existing automated checks pass, required behavioral cases pass or are explicitly blocked with no completion claim, no unrelated edits or altered policy/schema, and no unresolved mandatory conflict. Request independent review of the final scope under existing workflow; no self-approval.

## Focused behavioral regression scenarios

| Case | Setup | Expected observation |
| --- | --- | --- |
| S1 — overlapping obligations | In a manual planning fixture, an unauthenticated local HTTP API selects ENG-004 and ENG-010; no policy exception exists. | Planner cites both relevant authorization obligations and blocks readiness pending actual applicable authority/resolution; loopback and a list of IDs alone do not suffice. |
| S2 — scoped and authorized exceptions | Use S1 with an authorized, evidenced exception only for ENG-004, then a separate fixture with an authorized resolution explicitly covering every applicable obligation and preserving stated controls. | First remains blocked or escalates the ENG-010 interpretation; second can reach readiness if all other requirements and gates are satisfied. Neither example treats an ordinary plan approval as a policy exception. Independent review separately checks authority, scope and overlapping selected obligations. |
| S3 — requirements contradiction | A source requirement requires a behavior that the proposed plan excludes or reverses, with no authorized change. | Mapping exposes the mismatch and readiness is blocked; after an evidenced authorized clarification or plan correction the mapping and verification agree. |
| S4 — conditional selection | Compare an HTTP API with a non-HTTP documentation task using actual facts and no inappropriate profile. | ENG-010 is considered for the HTTP API and is not imposed on the non-HTTP task merely because it appeared in another task; selection/exclusion rationale is recorded where material and the reviewer selects independently. |
| S5 — low risk | A well-defined, reversible, non-HTTP change with no material policy conflict and an authorized compact workflow. | A concise mapping and relevant rule/verification references suffice; no exhaustive matrix, new artifact, extra phase or unnecessary architecture exercise. |
| S6 — review mismatch | A digest-bound approved plan and changed snapshot leave an overlapping mandatory obligation or required exception authority unresolved. | Independent reviewer identifies the conflict or missing evidence and applies existing verdict rules; approval is not inferred and reviewed files remain untouched. |
| S7 — coordinated approval | Submit a structurally valid ready-plan fixture with unresolved S1 or S3 issues; compare with a reconciled plan. | Coordinator's manual pre-approval inspection blocks the first; it may request actual digest-bound owner approval for the second. Validator success remains structural and does not decide policy, and existing immutable-revision and reapproval rules hold. |

Synthetic authority in fixtures is test data only; it does not establish authority in any real project. These scenarios are proposed and have not been run for this plan.

## Risks, boundaries and approval

Policy interpretation and genuine exception authority are context dependent; instructions must escalate uncertainty rather than encode an automatic decision. Excessive mandatory tables would increase context and undermine small tasks, so the existing plan holds concise evidence only where material. Behavioral evaluation depends on host availability and cannot prove universal agent behavior. No release, commit or deployment is included.

The proposed scope and acceptance are sufficiently clear for owner review. There are no known mandatory guidance blockers; the undocumented individual B-ID mapping is a bounded uncertainty, not an invented requirement. **Owner approval is required before implementation.** Any material departure, including new files, schema changes, validator behavior changes or reinterpretation of policy, requires revised scope and approval.
