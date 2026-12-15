# Independent review — WP01 planning and policy hardening

- Task / plan: WP01, revision 1, `docs/design/v2/hardening/wp01/plan.md`.
- Review mode: UNKNOWN for independently verifiable isolation. This review was performed independently from the actual diff and rules in the session the requester describes as fresh; the runtime does not expose a verified distinct reviewer identity or the implementer's context. No claim that the independent gate passed follows from the request or the recorded `/clear` attestation.
- Static coverage verdict: APPROVE for the wording and scope inspected, subject to the limitations below. This is not an approval of WP01 completion or its independent delivery gate.
- Overall WP01 verdict: INCOMPLETE. Required behavioral evidence is absent, and isolation and exact test-snapshot freshness are unverified.
- Baseline / HEAD: `c4283ea3bea7dda55caaabe7b3095a8715ddcf9e`. The working-tree implementation diff contains exactly the six files listed under Snapshot below. The untracked discovery, plan, previous review and provenance are task artifacts, not implementation changes; this report is an additional authorized review artifact.
- Governing context: Engineering Rules `0.1.0` candidate, unreleased reconciliation changes; precedence and index, ENG-001–ENG-006 and AGT-001–AGT-005 independently selected for this technology-agnostic guidance and review. No Python API profile applies. ENG-010 was considered only for the HTTP scenario, alongside ENG-004; it is not universally selected. No missing mandatory rule or unresolved mandatory conflict identified for the static review. Project instructions require independent review and preserve approval boundaries.
- Supplied evidence: `review.md` reports an earlier 28-test pass and an INCOMPLETE review; `approval-and-review-provenance.md` records owner attestations.

## Summary and acceptance mapping

| Acceptance | Static coverage observed | Behavioral verification |
| --- | --- | --- |
| AC1 | Plan skill workflow 3 and 7 map source requirements and constraints and block unresolved material contradictions; plan template captures mapping and disposition. | S3 NOT RUN. |
| AC2 | Plan skill workflow 6–7 and template require actual mandatory text, overlapping obligations, scoped exception evidence and escalation of material uncertainty. | S1–S2 NOT RUN. |
| AC3 | Review skill workflow 1–2 requires independently selected rules, assessment of obligations and authority, and escalation; its boundaries retain read-only review. Conditional selection is covered by S4's expected behavior. | S2, S4, S6 NOT RUN. |
| AC4 | Coordinator skill workflow 4 and contract retain digest-bound approval, reapproval and structural-only validator meaning; plan skill and template permit proportional compact plans. Scenario descriptions preserve both manual and coordinated paths. | S5–S7 NOT RUN; prior control test evidence is supplied with freshness limitation below. |

## Confirmed findings

None found in the inspected static implementation scope. Static wording coverage is not evidence that an agent will follow these instructions in practice.

## Provenance, observations and limitations

- The plan itself still says approval was pending. The separate provenance record attests that the owner approved revision 1 and the six-file scope before implementation. Treat this as owner-supplied evidence, not independently verified runtime evidence or a digest-bound approval record. It resolves the prior absence of any stated approval but does not independently establish the precise approved bytes or timing.
- The same provenance record attests that the owner executed `/clear` before the earlier review, while explicitly saying runtime evidence was not verified and `/clear` alone does not prove isolation or distinct identity. The earlier review honestly reported UNKNOWN. The current request states this is a fresh session; neither reviewer/implementer identities nor isolation can be independently established here. The independent review gate therefore remains unverified.
- The prior review reports `python -B -m unittest discover -s tests -v`, exit 0, 28 tests. It gives the same baseline and six-file scope, but no content hashes or test-input snapshot. There is no evidence that those exact inputs match the present working tree. Reuse it as a reported historical pass, not a proven pass for this exact snapshot or for semantic behavior. No tests were repeated per request.
- Discovery notes that B01, B02, B05 and B08 have no located definitions; the plan explicitly limits its claims to the stated behaviors. An authoritative definition could change the assessment.

## Verification

| Check | Source | Result and limitation |
| --- | --- | --- |
| Plan, provenance, prior review, actual six-file diff and applicable rule text | Independently inspected | Static coverage found for AC1–AC4; no confirmed defect. |
| `git diff --check` | Independently run | No whitespace errors; Git reported LF/CRLF conversion warnings for two files. |
| Existing 28-test suite | Supplied by prior review | Reported PASS, exit 0; exact snapshot freshness unproven. Not rerun. |
| S1–S7 | Not run | NOT RUN as requested; required behavioral validation remains pending. |
| Approval / independent identity | Owner attestations and request | Approval attested; exact approved bytes and reviewer isolation not independently verified. |

## Snapshot binding

Current file SHA-256 values (working-tree bytes), recorded for this review only; these do not retroactively bind earlier tests or approval:

| File | SHA-256 |
| --- | --- |
| `.agents/evals/scenarios.md` | `c85343a235ea5802867d23a5e628452cd9d9278ee36da6519180503d391135a7` |
| `.agents/skills/plan/SKILL.md` | `01c1a000098925f1e4065f89d96b45879685e05a7142430193bc2f2954f7b82a` |
| `.agents/skills/plan/assets/plan.md` | `a4d8cfee46b81bc228f82663caf0192633ed34cbef39b5f9aa760d2c373908b2` |
| `.agents/skills/review/SKILL.md` | `f3aabb2a9c9ac45068c165bf766e2d033f1687608dddb1937948a114ca5a1a55` |
| `.agents/skills/rpi-orchestrate/SKILL.md` | `6b2cd12e881c5a153753a3615865c10c81f587d14d1ae12c58d5ab9181e4666c` |
| `.agents/skills/rpi-orchestrate/references/contract.md` | `69787994c77f88e97e82cc6a11b5aef8cf5b51ed1d13be259f7c1e762ca31494` |
| `docs/design/v2/hardening/wp01/plan.md` | `8e078b82cd5a5391ee598c166591df5fe466552fcacab0548d64efe0725429af` |
| `docs/design/v2/hardening/wp01/review.md` | `e02e27ee347b44a8d8a5e8e4fbe5bea48742c67181d4f6600994d2f2350c773e` |
| `docs/design/v2/hardening/wp01/approval-and-review-provenance.md` | `9fcc2b7b80daac7d55753c83ba00aaaa2556e4e989cbbe0f3f21d6a09a33d3d8` |

## Missing evidence and next action

No confirmed BLOCKER or MAJOR finding. Overall completion remains INCOMPLETE pending the plan's S1–S7 behavioral evidence and resolution of required approval, identity/isolation and evidence-freshness questions for the applicable gate. When authorized, collect scenario setup, host, observations and outcomes, establish a review context and approval binding sufficient for the governing workflow, and bind any refreshed required control evidence and final review to the resulting snapshot. This review does not authorize commit, merge or deployment.
