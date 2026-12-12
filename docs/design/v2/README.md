# V2 design package — start here

Extract this package at the Engineering Harness repository root on develop. It adds documentation only under `docs/design/v2/`, not implementation or release changes. Review existing changes before copying; do not overwrite an existing design without inspection.

Read in order: [Architecture](ARCHITECTURE.md), [Components](COMPONENTS.md), [Workflow](WORKFLOW.md), [Contracts](CONTRACTS.md), [Decisions](DECISIONS.md), [Acceptance criteria](ACCEPTANCE-CRITERIA.md).

Session sequence: [01 Core](handoff/01-core-workflow.md) -> owner gate -> [02 Reliability](handoff/02-reliability-improvement.md) -> owner gate -> [03 Independent review](handoff/03-integration-review.md). Each session uses clean context and High reasoning. Start only with 01. Read its full instructions from the file. Do not execute the other handoffs in advance. Owner reviews each result before advancing. No automatic Git actions.

Status: proposed design baseline, inspected selected public V1 sources. Local branch, complete tree and actual installed runtime not verified in this package. Path/schema choices are design proposals; Core resolves actual compatibility and records approved changes. This is not V2 implementation, nor a runtime validation report. Keep task artifacts local; do not publish corporate material.
