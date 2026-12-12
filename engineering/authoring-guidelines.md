# Authoring engineering instructions for AI agents

Version: 0.1.0. Apply when maintaining the rules, knowledge, profiles or project templates. No new skill or resolver is required.

## Instruction design

- Write short, imperative, testable instructions in technical English. One actionable idea per bullet. Define the scope and trigger before prescribing behavior.
- MUST/MUST NOT are reserved for real constraints; SHOULD expresses a strong default with documented exceptions; MAY expresses an option. Never turn a consultative pattern into a universal mandate.
- Use **few-shot** examples where interpretation is difficult: one or two small, plausible positive examples and a contrasting anti-pattern. Explain why each example is appropriate or not; avoid patterns that only rename variables without illustrating a choice.
- Use **contrastive examples** to discriminate context (sync vs async; simple CRUD vs CQRS; valid fake vs over-mocking). Avoid long generated boilerplate or examples that introduce unnecessary dependencies.
- Use **decision tables** and explicit applicability/contraindications to clarify conditional decisions. Prefer a simple conditional over elaborate prompt schemas.
- Use **progressive disclosure**: AGENTS points to the profile, index, project rules and task-relevant documents. Do not repeat entire rules in every skill or load all knowledge automatically.
- Use **context engineering**: a mandatory baseline, relevant conditional rules, phase-specific guidance, approved project decisions and evidence. Pass the same governing rule set to independent reviewers; do not inherit the implementer's rationale as authority.
- Use **verification checklists** tied to observable behavior or existing tools. Distinguish automated checks from judgment and explicitly state unavailable evidence.
- Avoid personas as substitutes for instructions, demands for hidden chain-of-thought, arbitrary length limits, redundant prompts and unsupported claims. Request concise decision rationale and evidence instead.

## Document contracts

Rules: use `templates/rule-template.md` with unique stable ID, version, kind, scope, applicability, status, purpose, normative instructions, defaults, decisions, examples, exceptions, checklist, related IDs, references. Knowledge: use `templates/knowledge-template.md`, with when/when not, alternatives, example, trade-offs, tests and sources. Both must be understandable without a whole-library read.

## Example rewrite

Weak: “Always use SOLID, CQRS and async for modern APIs.”

Better: “MUST NOT block the event loop with synchronous I/O. SHOULD use sync routes when all dependencies are synchronous. Consider distinct read/write models only if different projections or scaling needs justify them. Verify the chosen model against the dependency stack and approved architecture.”

## Source and example quality

Prefer official version-matched docs, standards and original pattern authors; include direct links. Clearly label illustrative code and external prerequisites. Check Python examples with the target parser; execute self-contained examples where feasible. Do not claim syntactic validity proves behavioral correctness. Do not quote sources at length or silently invent APIs.

## Maintenance checklist

- [ ] ID and path unique; scope and classification coherent.
- [ ] Mandatory rules compatible with other applicable rules and project precedence.
- [ ] Index, profile, related IDs and manifest updated.
- [ ] Examples and links reviewed; syntax and available execution verified.
- [ ] Change rationale, version, validation results and limitations recorded.
- [ ] Independent review and pilot evidence requested before declaring adoption complete.

## References

- https://learn.chatgpt.com/docs/customization/overview
- https://learn.chatgpt.com/docs/build-skills
- https://openai.com/index/harness-engineering/
- https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide
