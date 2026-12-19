# Engineering Harness backlog

This is the planning reference for the existing backlog, alongside [ROADMAP.md](ROADMAP.md). The B01–B23 labels below are historical discussion references supplied by the owner, **not automatically approved definitions**. Where repository records define a narrower scope, that scope controls the historical disposition; other mappings are provisional. Status describes evidence at `v2.0.0-rc.2`, not authorization to implement or a release verdict.

**Priority:** First examine remaining useful WP04 friction: compact handoffs and decision references (B19/B21), unchanged-scope reviewer follow-up (B19/B22), then optional native usage where available (B09). RC2 already implements related simplifications; address only demonstrated gaps. Reuse recorded RC2 evidence and validate unresolved acceptance criteria only when relevant. Later priorities require demonstrated need, actual scope and any required approval.

| ID | Historical reference | RC2 evidence, disposition and next useful action |
| --- | --- | --- |
| B01 | Mandatory rules before approval | **Partial:** current guidance requires applicable rules and nontrivial plan approval; WP01 exercised related scenarios with a formal review limitation. Historical ID mapping is unconfirmed. |
| B02 | Requirements-plan consistency | **Partial:** WP01 addressed requirement mapping and contradictions; its formal delivery review remained incomplete. Mapping to this ID is unconfirmed. |
| B03 | Parallel execution with worktrees | **Partial:** WP03 demonstrated two isolated workers and integration; broader behavior is unverified. Its authoritative ID definition was not found. |
| B04 | Worker dependencies and integration | **Partial:** WP03 demonstrated combined integration and review; dependency handling beyond that observed scope is not established. Definition unconfirmed. |
| B05 | Exception harmonization | **Partial:** WP01 exercised mandatory-obligation and exception scenarios with synthetic limitations. Mapping unconfirmed; real policy exceptions require actual authority. |
| B06 | Blocked transition resolution | **Partial:** safe manual reconciliation and progress-sensitive recovery are documented; the legacy validator has unsupported recovery transitions. Further validation depends on a concrete need. Definition unconfirmed. |
| B07 | Phase metadata | **Partial/legacy:** WP01.1 observed and corrected a lowercase phase rejection; earlier validation or authoring guidance was suggested. Universal phase metadata is superseded for new tasks; ID definition unconfirmed. |
| B08 | Contextual rule selection | **Partial:** current guidance and WP01 scenarios address contextual selection and independent review; the WP01 formal gate remains incomplete. Mapping unconfirmed. |
| B09 | Usage per phase/agent | **Pending where useful:** native usage and attribution were not reliably available in WP04 research. Record actual native data or unknown; do not require metrics or invent attribution. Definition unconfirmed. |
| B10 | Installation and preflight | **Partial:** RC2 consumer installation and task pilot provide limited evidence; native role invocation and model availability were not verified. WP01.1 associated a copy omission with possible preflight improvement; definition unconfirmed. |
| B11 | Local verification and infrastructure | **Partial:** existing tests and isolated pilots provide scoped evidence. Identify a specific missing scenario before adding infrastructure; definition unconfirmed. |
| B12 | Cross-project learning | **Partial:** optional retrospective produces evidence-based proposals; automatic learning or cross-project transfer is not established. Definition unconfirmed. |
| B13 | Devin compatibility | **Pending:** a separately authorized real Devin pilot is needed before claiming support. Definition unconfirmed. |
| B14 | Workspace management | **Partial:** WP02 accepted a documentation contract; WP03 later demonstrated two worktrees. Original definition remains unresolved; do not generalize from one pilot. |
| B15 | Multi-repository support | **Unconfirmed/pending:** no delivered capability or authoritative scope established. Defer until an actual need and boundaries are known. |
| B16 | Model routing and escalation | **Partial:** configured roles exist; WP04 research found no comparable quality/cost evidence to justify routing changes. Actual usage may be unknown. Definition unconfirmed. |
| B17 | Retry and execution budgets | **Superseded in part:** RC2 replaces universal fixed counts with bounded, progress-sensitive recovery, subject to stricter rules. WP03's original B17 definition was unavailable. |
| B18 | Automated evals | **Partial:** existing tests and scenario evaluations have scoped evidence; they do not establish universal agent behavior. Extend only for a concrete gap; definition unconfirmed. |
| B19 | Context optimization | **Partial, next:** RC2 uses compact records and selective reads. Consider further handoff improvements only for observed friction, without weakening independent judgment. Definition unconfirmed. |
| B20 | Delivery management | **Partial:** RC2 documents scope, review and separate publication authority; WP02's authoritative B20 definition was unavailable. Do not infer a broader delivered system. |
| B21 | Approval and review provenance | **Closed within WP01.1 scope:** recorded decisions and review provenance with structural checks and manual assessment. Authentication and proof of judgment remain outside that scope; compact contemporaneous references may still improve handoffs. |
| B22 | Agent lifecycle and concurrency | **Addressed within WP03's observed scope:** the original candidate concerned thread limits and lifecycle; WP01.1 proposed staged provenance handoff. Further gaps need specific evidence, without weakening independence. |
| B23 | Evidence capture lifecycle | **Closed within WP01.1 scope:** canonical snapshots, check capture, freshness and exercised recovery; manual retention and trust limits remain. Durable storage and authenticated execution were not delivered. |

## Evidence and boundaries

[WP01 plan](docs/design/v2/hardening/wp01/plan.md) could not map B01/B02/B05/B08 to authoritative definitions; [WP01 completion](docs/design/v2/hardening/wp01/completion.md) defines B21–B23 as candidates. [WP01.1](docs/design/v2/hardening/wp01.1/completion.md), [WP02](docs/design/v2/hardening/wp02/completion.md) and [WP03](docs/design/v2/hardening/wp03/completion.md) record the scoped dispositions and remaining definition uncertainties. The original WP04 research and plans remain in the separate checkout and are not included in RC2; [the RC2 assessment](docs/design/v2/SIMPLIFICATION-REVIEW.md) preserves their limits and conflicting approval statements.

The [current decisions](docs/design/v2/DECISIONS.md) supersede conflicting universal event/phase evidence, fixed budgets, fresh review for every change, mandatory usage and unconditional delivery-gate mechanics. The legacy validator and snapshot helper are retained for existing legacy tasks; optional hooks are narrow and are not security boundaries. Historical criteria and results remain intact; the [current criteria](docs/design/v2/ACCEPTANCE-CRITERIA.md) govern future assessment.
