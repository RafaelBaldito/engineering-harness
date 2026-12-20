# Incremental and vertical delivery

Vertical slicing is a delivery strategy, not a mandate for Vertical Slice Architecture. Apply it equally to modular, layered and hexagonal systems.

## Design phases
1. Start with the smallest safe end-to-end result. For greenfield, consider a walking skeleton traversing the highest-risk real boundaries in an authorized environment.
2. Slice by user-observable behavior, integration milestone or risk reduction; avoid all entities → all repositories → all handlers → all tests. A technical-only phase is acceptable if its necessity and verification are explicit.
3. Order dependencies; each phase should leave the system coherent and testable. Incomplete features must not be exposed unsafely. Phase completion and safe exposure do not require independent implementation work for later phases to wait. Use existing release controls if needed; do not deploy without authorization.
4. Keep phase size small enough for implementation, tests and review within a practical context. If a phase has several independent behaviors or no meaningful intermediate test, split it. No arbitrary phase count or file limit.
5. Define positive, negative, integration and relevant regression checks at the point each behavior appears. Do not defer authentication, data integrity or error handling to a final hardening phase.
6. Record the required gate, command/procedure, expected result and environment. A fake may validate a contract, not prove real infrastructure integration. If a required dependency cannot be tested, mark that phase blocked/incomplete; propose an authorized environment or revised plan. Never silently waive gates.

## Gate example
AC2: completing a missing object leaves status PENDING. Automated: run existing targeted integration suite; expect missing-object response and unchanged persisted state. Manual: exercise authorized sandbox endpoint if required by the plan. If the integration environment is unavailable, report BLOCKED and do not label the phase complete.
