# Verification, deviations and completion

## Gate evidence
PASS = actual check met its expected result. FAIL = ran and failed. BLOCKED = prerequisite or permission prevented execution. NOT RUN = not executed, with reason. Record manual evidence only if performed; if manual verification is user-owned, ask for the result or report it pending. Never turn a missing result into PASS. Required FAIL/BLOCKED/NOT RUN prevents completion unless an authorized revised plan and governing policy explicitly change the requirement.

Run targeted tests during a phase and appropriate broader checks before handoff. Use repository-defined commands; do not invent tool configuration or alter gates to obtain green results. For already-approved fixed dependencies in an isolated local validation environment, follow AGT-001; other installations require the applicable approval. Keep baseline failures distinct with evidence. A pre-existing failure is not automatically waived. Protect secrets in output and logs.

## Validation handoff

In the existing execution artifact, record the validation environment, how its isolation and ownership were established, applicable approved scope, commands, actual results and evidence. For review, pass artifact paths and the current scope rather than repeating their contents. Reuse prior evidence only when its scope and freshness remain applicable; label checks not rerun. AGT-001 in the configured Engineering Rules package is the authority for disposable validation resources and their boundaries.

## Deviation policy
| Change | Action |
| --- | --- |
| Local naming or implementation detail within approved contract | Adapt; record material detail if relevant |
| Necessary equivalent technique with no change to scope, risk or acceptance | Document rationale and verify |
| New dependency, public contract, security policy, data schema, cross-repo work, architecture or acceptance change | Stop affected work; revise plan and obtain authorized approval |
| Unrelated defect | Report separately; do not repair outside scope |

Check each correction for a concrete change in the failing condition. Continue within scope while progress is demonstrable; do not repeat the same ineffective approach or cycle through previously failed states. Stop when progress stalls, recovery is unsafe or uncertain, or a stricter host or project limit is reached. Preserve relevant history on resume.

## Definition of Done for implementation handoff
- Approved scope implemented; system coherent at phase boundaries.
- Required phase and final gates pass, including required functional verification.
- Acceptance IDs mapped to actual evidence; unverified optional checks disclosed.
- Diff reviewed for unrelated changes, sensitive data and regressions.
- Execution artifact identifies exact baseline, changed files, outstanding issues and deviations.
- Independent review still pending unless separately performed; no commit/deploy implied.

## Contrastive examples
Good: targeted unit tests pass, real DB integration blocked by absent approved DB; phase BLOCKED, no next phase. Bad: replace the real DB test with a mock and report complete without approval.
Good: fix a small typo in local implementation without changing the contract. Bad: introduce new migrations despite external schema ownership to unblock a test.
