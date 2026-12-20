# Execution strategy assessment

Use this assessment inside the existing plan for nontrivial work. Keep it short when risks and dependencies are simple. State facts separately from assumptions; qualitative evidence is enough when numeric evidence is unavailable. Shared files matter when ownership overlaps or a concrete integration contract couples changes, not merely because paths repeat.

| Assessment | What to record |
| --- | --- |
| Work and dependency shape | Work units, predecessors, and whether each constraint is inherent to the work or introduced by grouping. |
| Alternatives and ownership | Plausible sequential, parallel or hybrid decomposition; task owners and integration owner where relevant. Explain if no meaningful alternative exists. |
| Consequences | Material technical, verification and coordination trade-offs, including who waits, what can be verified independently, and critical-path effects. |
| Evidence and decision | Task-specific repository, contract, test, environment or ownership evidence; consequential assumptions/uncertainty; chosen strategy and why it fits. |

Configured roles are reusable specializations; their count does not establish execution-instance count or host capacity. Capacity constraints need evidence from established host capabilities, explicit restrictions or observed availability. Treat unknown capacity as uncertainty when comparing strategies.

## Contrasting examples

**Sequential, justified.** A change replaces a serialization format used by two modules. Inspection shows both modules call a shared parser whose output contract is changing; the existing compatibility test covers both consumers only after the parser change. First change and verify the parser contract, then migrate each consumer and rerun the contract suite. The dependency is inherent at the parser boundary; splitting consumers earlier would create invalid intermediate states. One owner keeps the boundary coherent. Independent test-fixture cleanup could proceed separately but does not shorten the gated migration path. Sequential work is chosen because the observed contract coupling dominates that small independent task.

**Parallel, justified.** Two reports use separate data sources, distinct modules and independent acceptance suites; repository ownership records and tests confirm no shared symbols or generated files. Assign one owner per module, then have a coordinator run both suites and the full regression suite. A later combined release is required, but implementation does not depend on the other report. Parallel work removes independent implementation from the critical path; integration remains ordered. The evidence is the disjoint module/test ownership and separate contracts.

**Hybrid, justified.** Two independent adapters can be implemented against an existing stable interface, while a third task updates the shared registry that exposes them. Assign separate adapter owners and one registry/integration owner. Implement and unit-verify adapters independently; integrate them into the registry only after both satisfy the interface contract, then run end-to-end checks. Adapter work is independent; registry exposure is an inherent ordered integration step. This shortens implementation time while keeping shared edits serialized. The contract tests and registry ownership document support the split.

**Insufficient.** "All tasks touch the same files, so sequential work is cheaper; coordination would take too long." This gives no concrete overlapping edit, dependency, alternative decomposition, owner, verification consequence or evidence for the cost. Fields filled with these assertions remain insufficient. Inspect actual symbols and edit boundaries, compare a disjoint ownership split or explain why none works, and revise the decision using observed coupling and critical-path effects. If evidence is unavailable, mark the uncertainty instead of inventing a cost estimate.

**Insufficient capacity rationale.** "Only one implementer role is configured, so independent tasks must run sequentially." A role is a reusable specialization, and its configured count does not establish execution slots. If host capability, explicit restrictions or observed availability are unknown, record capacity as uncertain and choose a strategy from the known dependencies, ownership and other evidence. Sequential work may still be justified by those facts; parallel work is not required.
