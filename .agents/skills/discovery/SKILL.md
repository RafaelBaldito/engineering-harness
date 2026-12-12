---
name: discovery
description: Clarify ambiguous engineering requests and define requirements. Use for discovery, brainstorming, unclear scope, greenfield goals, or missing acceptance criteria; do not design or implement.
---

# Discovery

## Objective
Turn an uncertain intent into a concise, confirmed problem and acceptance boundary. Skip this phase when requirements are already sufficiently clear.

## Inputs
Original user request, supplied documents, trusted project instructions and available project context. Preserve the original intent and distinguish user decisions from assumptions.

## Workflow
1. Read applicable AGENTS instructions and resolve the governing engineering profile and rules, if configured. Inspect only readily available context needed to avoid unnecessary questions; leave deep technical investigation to Research.
2. Identify the problem, expected outcome, scope, constraints, acceptance criteria and unresolved choices. Do not manufacture requirements or presume a particular technology.
3. Assess whether missing information changes scope, behavior, risk or acceptance. If context is sufficient, produce the brief immediately. Otherwise ask the highest-impact question first; generally one question per turn, with a recommendation or short options when helpful. Use [clarification guidance](references/clarification.md) when uncertain.
4. Iterate only while material uncertainty remains. Separate facts, confirmed decisions, assumptions and deferred questions. Researchable technical questions belong in Research; business choices belong to the user or authorized owner.
5. Use [requirements template](assets/requirements.md) to persist the brief for nontrivial work, or provide a compact equivalent for a small task. Ask the user to confirm material decisions before considering them approved.

## Boundaries
- Read-only investigation of existing code and documentation; only authorized workflow artifact writes. No design commitment, implementation, dependency installation or external-system mutation.
- Do not ask a questionnaire by default, repeat answered questions, or block on safe reversible details. Never treat silence as approval.
- Do not expose sensitive inputs in artifacts or send them to unauthorized external tools.

## Exit
`READY` when problem, scope, observable acceptance and material business constraints are clear enough for Research; otherwise `NEEDS_INPUT`. Deferred technical questions may travel with the brief. Record source pointers and uncertainty. Hand off the brief, not the conversation transcript. Do not automatically run the next skill.

## Coordinated mode
When delegated by an explicitly invoked `rpi-orchestrate`, perform only the assigned phase and return the artifact and status to the coordinator. The coordinator alone decides the next eligible transition; all approval and review boundaries remain in force. Direct invocation remains manual.
