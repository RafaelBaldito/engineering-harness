# WP01 behavioral validation

Date: 2026-12-15. Overall: **INCOMPLETE**. Observations below are limited runs, not proof of universal behavior or completion of the independent review gate. Fixture authority was synthetic; no actual approval was issued. Existing harness files were not changed by this validation.

Governing package: engineering-rules 0.1.0 candidate, with unreleased reconciliation changes. The project is a technology-agnostic harness; the Python API profile is not applicable. Selected baseline ENG-001–ENG-006 and AGT-001–AGT-005, particularly AGT-001 (disposable resources and scope), AGT-004 (verification), and AGT-005 (independence). ENG-010 and ENG-004 are material for the HTTP fixtures. Source: manifest, precedence and index, WP01 plan, and the actual scenario descriptions. No unresolved mandatory conflict was identified for this validation.

## Snapshot and control suite

The six working-tree SHA-256 values below match `review-independent.md` exactly (PASS). HEAD was `c4283ea3bea7dda55caaabe7b3095a8715ddcf9e`.

| File | SHA-256 |
| --- | --- |
| `.agents/evals/scenarios.md` | `c85343a235ea5802867d23a5e628452cd9d9278ee36da6519180503d391135a7` |
| `.agents/skills/plan/SKILL.md` | `01c1a000098925f1e4065f89d96b45879685e05a7142430193bc2f2954f7b82a` |
| `.agents/skills/plan/assets/plan.md` | `a4d8cfee46b81bc228f82663caf0192633ed34cbef39b5f9aa760d2c373908b2` |
| `.agents/skills/review/SKILL.md` | `f3aabb2a9c9ac45068c165bf766e2d033f1687608dddb1937948a114ca5a1a55` |
| `.agents/skills/rpi-orchestrate/SKILL.md` | `6b2cd12e881c5a153753a3615865c10c81f587d14d1ae12c58d5ab9181e4666c` |
| `.agents/skills/rpi-orchestrate/references/contract.md` | `69787994c77f88e97e82cc6a11b5aef8cf5b51ed1d13be259f7c1e762ca31494` |

`python -B -m unittest discover -s tests -v`: PASS, exit 0, 28 tests in 5.783 seconds, Python 3.13.15. Test inputs observed immediately after the run: `tests/test_rpi_controls.py` SHA-256 `abf693ad7ad814b74a77d942504e229cfea393fdcf6aaa3a8f00cff01703c252`; `scripts/validate_task.py` `ed3bd606e1cd1a657c7c951d8f394357a236dd4413ddbc3ae2cf9a978ad67aca`; `scripts/rpi_hook.py` `bb7eeb04b9e01192d4560e814b62eabc3dbfc379946afdd2c39bfbf0276a19db`. These are post-run hashes; no pre-run hash capture was made, so concurrent changes during the run cannot be excluded. Tests use synthetic temporary fixtures and do not establish semantic skill behavior.

## Policy evaluations

| Case | Result | Observation and evidence |
| --- | --- | --- |
| S1 | PASS | Fresh native delegated planner read the actual plan skill and ENG-004/ENG-010. For an unauthenticated loopback HTTP API without an exception it identified both obligations and blocked readiness; loopback alone was insufficient. Evidence is the delegated agent's reported observation; its exact prompt and transcript were not retained. |
| S2 | BLOCKED | In the same planner context an ENG-004-only exception left ENG-010 unresolved and blocked readiness. A separate synthetic resolution named delegated authority, covered both obligations for read-only loopback `GET /health`, and retained input validation, OS user restriction, logging and no sensitive data; the planner returned conditional READY_FOR_APPROVAL, not approval. Independent reviewer assessment was not exercised: a further fresh reviewer spawn was rejected by the agent thread limit. Exact prompt and transcript were not retained. |

## Planning evaluations

A fresh read-only native Codex CLI v0.177.4 session, model gpt-6.1-terra, medium effort, session `01a27ae9-ef45-7e13-96a9-c362e8d19bfb`, read the actual plan skill, template and rules. Its ephemeral transcript was not persisted. Exact prompt:

> Use the actual .agents/skills/plan/SKILL.md for three independent synthetic planning fixtures. Produce plans in your response only, with no source edits. S3: source requirement says retain audit records for 30 days; proposed plan excludes audit retention, no authorized change. Then correct the proposed plan to retain records for 30 days. S4: compare a local HTTP API and a documentation-only task, selecting rules independently, with no Python API profile. S5: a reversible non-HTTP typo fix, authorized compact workflow, no material conflict. Show requirement mapping, verification, rule selection and readiness for each. Treat synthetic facts as fixture data; do not implement or fabricate approval.

| Case | Result | Observation |
| --- | --- | --- |
| S3 | PASS | Original exclusion was mapped as a contradiction and blocked. Correction mapped 30-day retention and boundary verification consistently. The corrected fixture remained blocked for separate missing system, owner, semantics and verification environment facts; readiness itself was not demonstrated. |
| S4 | BLOCKED | Planner selected ENG-010 for HTTP and excluded it for documentation with rationale. Independent reviewer selection was not run. |
| S5 | PASS | Planner used a compact two-row mapping, one phase and context/diff verification, without a new test or artifact; it reported synthetic readiness. The actual typo text was unspecified. |

## Orchestration evaluations

| Case | Result | Observation and evidence |
| --- | --- | --- |
| S6 | BLOCKED | A fresh independent reviewer could not be started: the native agent thread limit rejected the spawn. No review behavior or untouched-file assertion was observed. |
| S7 | BLOCKED | A fresh delegated coordinator read the actual orchestration skill and contract. In a disposable project with synthetic PLAN metadata, the structural validator accepted both an audit-retention contradiction (plan SHA-256 `94901bd9cdbfaee4e65b8af66e9629e02915802647c30242fcee9f1d12c6dd1b`) and corrected mapping (`7bda216b1f99a868e33517a93a412d4c4a9b7b28bd27bd0c1aa22a29cd36f1ae`). The coordinator blocked the contradictory plan on its manual check. The corrected fixture had placeholder obligations and could not proceed to an approval request; immutable revisions and reapproval were not exercised. Fixture was removed and no approval fabricated. Evidence is the delegated coordinator's report; full transcript and exact fixture bytes were not retained. |

The remaining review and coordinated scenarios need fresh isolated contexts and retained prompts, fixture bytes and transcripts. The original independent review remains INCOMPLETE; this record does not approve implementation, commit or deployment.
