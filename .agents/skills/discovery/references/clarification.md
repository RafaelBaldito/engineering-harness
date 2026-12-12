# Adaptive clarification

## Decide whether to ask

| Missing detail | Action |
| --- | --- |
| User-visible behavior, ownership, authorization, success condition | Ask if alternatives materially differ |
| Existing route, package version, architecture | Inspect accessible evidence or defer to Research |
| Reversible implementation detail | Delegate to Plan/Implement; record assumption if meaningful |
| External access or policy boundary | Ask authorized owner or record blocker; do not invent |
| Nice-to-have feature | Mark out of scope unless requested |

Prioritize decisions by cost of being wrong, risk and reversibility. Inspect supplied documents first. Ask one high-value question at a time; a short batch is acceptable only when the questions are independent and naturally answered together. If the user cannot decide, explain trade-offs and recommend a default. Do not require them to know technical internals.

## Contrastive examples

**Unclear:** “Build a portal for uploads.” Ask: “What should the user be able to do after uploading: only submit the file, or also see its status/history?” Investigate existing authentication separately. Do not immediately ask for database schema, IAM roles or framework preference.

**Clear:** “Reject an upload completion when the object is missing, without changing its status; add regression tests.” No Discovery interview. Record the desired behavior and let Research inspect the current flow.

**Ambiguity surfaced later:** Research finds two tenants share a storage prefix. If tenant visibility is unspecified and changes access control, send a focused question back to the owner; do not assume global access.

## Exit check
- Problem and expected outcome in user terms.
- Scope and exclusions; acceptance observable without prescribing all implementation.
- Constraints and authorities; unresolved decisions clearly marked.
- No technical recommendation presented as a confirmed requirement.
