# Engineering Harness V2 — Architecture

Status: proposed implementation baseline, 2026-12-12. Repository baseline: v1.0.0, commit `af9c9c5220014d02537b37bcba9d82492eea4741` (owner-reported; verify locally). Target: `develop`. This package is design, not implemented behavior or release authorization.

## Goal
Deliver one integrated, usable V2 with a minimum implementation of all seven pillars. It must develop real application code in an isolated generic pilot, preserve V1 manual use, and support interruption/resume. Prefer native host orchestration and Markdown instructions over a custom execution engine. The first implementation target is local Codex; Devin is a subsequent compatibility pilot, not a claimed supported runtime until tested.

## Logical architecture
```mermaid
flowchart TD
 U[Developer] --> O[Native main agent + rpi-orchestrate]
 O --> R[Researcher: discovery if needed + research]
 R --> P[Planner]
 P --> A{Human plan approval}
 A -->|approved| I[Implementer]
 I --> V[Independent Reviewer]
 V -->|authorized correction, bounded| I
 V -->|approve| D{Human delivery acceptance}
 D --> T[Optional manual retrospective]
 O --- S[Task state and artifacts]
 R --- S
 P --- S
 I --- S
 V --- S
 O --- C[Gate validator + selective hooks]
```
The diagram is logical, not a new execution service. Any material blocker pauses affected work. A rejected plan returns to planning; incomplete required verification blocks delivery. Each implementation increment has its own required checks. Final review is independent of implementation; every corrected snapshot receives a fresh review.

## Seven pillars
| Pillar | Minimum V2 outcome | Owner |
|---|---|---|
| Engineering Rules | Existing precedence, profile/index resolution, phase-specific rule-read evidence and missing-rule gate | Core |
| Skills | Existing five skills stay manually invocable; add orchestration and retrospective without duplicating phase procedures | Core / Reliability |
| Agents & Orchestration | Native main agent and four sequential, specialized subagents; task resolution and approvals | Core |
| Context Engineering | Fresh delegated phase threads, selective reads, short artifact-based handoffs, independent review | Core |
| Deterministic Controls | Read-only state/artifact checks plus narrow native hook guardrails; reuse project test commands | Reliability |
| Observability & Recovery | Local task ledger, phase events, evidence, attempts, resumable checkpoints | Core / Reliability |
| Continuous Improvement | Explicitly invoked retrospective with evidence and recommendations only | Reliability |

## Boundaries and authority
- Developer owns material decisions, approvals, scope and final acceptance. An approved plan authorizes only its stated scope and checks. Commit, push, deployment, external writes and other restricted operations need separate authority under governing policy.
- Main agent coordinates; it does not substitute for independent review or secretly implement application changes. Agents do not self-approve or spawn nested orchestration. Only one application writer at a time.
- Researcher and planner write designated workflow artifacts, not application code. Reviewer can write its report and run permitted checks, but not modify source/tests/config or artifacts being reviewed. These are instructions unless a verified native permission mechanism actually enforces them; parent permission inheritance must be disclosed.
- Preserve `AGT-001` and host/org sandbox decisions. Approved disposable local validation is allowed by the rule only with proven isolation and ownership. A host denial still blocks that action; no bypass, automatic approval or repeat escalation for the same denied action.
- Rules and skills are portable. Native integration config is host-specific. Do not create a universal adapter SDK, custom agent API client, workflow database, queue, daemon, RAG, custom compactor or automatic learning engine.

## Baseline evidence and scope
Published main README, AGENTS.md, skill README, research/plan/implement/review instructions, their plan/execution/review templates, verification reference, Python API profile, rule precedence, AGT-001 and eval scenarios were inspected for design. Full file tree, actual installed CLI, branch and corporate source are not verified here. First session must inspect actual paths, templates, manifests, installed capabilities and baseline before editing; reconcile discrepancies in a decision note instead of silently changing design. Existing release component versions are independent of repository version. Retain V1 validation limitations; refresh affected metadata accurately.

## Delivery model
Core Workflow -> Reliability & Improvement -> Independent Integration & Review. Sequential sessions on the same develop checkout; each records a handoff and explicit scope/evidence. These are work packages, not separate public releases. A single integrated V2 candidate is accepted only after all seven pillars meet acceptance criteria. Do not publish or tag V2 without owner approval. See [COMPONENTS](COMPONENTS.md), [WORKFLOW](WORKFLOW.md), [CONTRACTS](CONTRACTS.md), [DECISIONS](DECISIONS.md), [ACCEPTANCE-CRITERIA](ACCEPTANCE-CRITERIA.md).
