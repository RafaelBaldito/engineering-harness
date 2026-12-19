# Risk-based review

## Coverage
Start with requirements and highest-impact changed boundaries. Check functional correctness; authorization/tenant isolation; validation and trust boundaries; persistence, transactions and race conditions; retries/idempotency; failure/cleanup; compatibility and contracts; dependency direction; resource consumption; tests and observability. Apply only relevant dimensions, not a checklist mandate for every task.

Trace acceptance IDs to code and tests, including negative cases. Inspect actual diff and new files, not a summary alone. Confirm tests assert behavior rather than implementation details or weakened expectations. Note pre-existing problems separately unless they invalidate acceptance. Check actual relevant commands when safe; distinguish independently run checks from reported results. Avoid production, external writes and credential exposure.

## Severity (compatible with AGT-005)
| Level | Meaning |
| --- | --- |
| BLOCKER | Unsafe or acceptance-critical defect; cannot responsibly proceed |
| MAJOR | Material correctness, reliability, security or architectural defect |
| MINOR | Localized low-impact defect or maintainability problem |
| NOTE | Nonblocking suggestion or observation |

Confirmed findings require evidence. Suspected risks are explicitly unconfirmed; missing required verification affects the verdict. A MINOR finding does not automatically block unless an actual mandatory requirement or project gate makes it material.

## Verdict
CHANGES_REQUIRED if a BLOCKER or MAJOR remains; report missing evidence too. INCOMPLETE if required checks, scope, approval or mandatory independent context are missing and no material defect is confirmed. APPROVE only when evidence supports acceptance and no material defect remains. Approval is not authorization to merge or deploy.

## Examples
Good finding: MAJOR — `CompleteRequest.execute` updates status without verifying object existence (cite actual file/line); a request can mark missing content uploaded, violating AC2; verify storage before transition and add regression test. Bad finding: “Use CQRS” with no requirement or evidence.
Good clean review: no confirmed defects; all required checks satisfied, list residual limits and inspected scope. Bad: fabricate a finding to appear thorough.

## Re-review
Verify fixed findings against the new diff and rerun affected checks. Check the rest of the changed scope for regressions. Correct in-scope findings while progress is demonstrable; stop repeated no-progress failures. The same independent reviewer may inspect changed portions and implications; use a fresh reviewer for material changes, lost independence or when policy requires. An old verdict never covers unreviewed changes.
