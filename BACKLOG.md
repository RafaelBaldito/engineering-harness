> The RC2 backlog and WP05 directions below are historical. Current setup is [manual installation](.agents/README.md), with native coordination and selective rule loading as described in [AGENTS.md](AGENTS.md). Legacy helpers remain for existing tasks. Target-host discovery and end-to-end simple and complex task behavior remain unverified; retain unresolved requirements for future assessment.

# Engineering Harness backlog

This is the planning reference for the existing backlog, alongside [ROADMAP.md](ROADMAP.md). The B01–B23 labels below are historical discussion references supplied by the owner, **not automatically approved definitions**. Where repository records define a narrower scope, that scope controls the historical disposition; other mappings are provisional. Status reflects RC2 and the accepted, limited post-RC2 WP04 work, not a release verdict.

**Priority:** Validate unresolved acceptance criteria only when relevant and pursue further improvements when supported by demonstrated need. The [WP04 task record](docs/design/v2/hardening/wp04-rc2.md) describes the accepted focused scope, checks, independent review and limits; live scenario trials were not run and native usage remained unknown.

## Historical consumer integration direction

The owner-approved WP05 sequence is detailed in the [roadmap](ROADMAP.md) and [discovery](docs/design/v2/wp05-discovery.md): WP05.1 targets independently reproducible single-repository setup for v2.0.0 stable, subject to release acceptance; WP05.2 targets independent multi-repository coordination for provisional v2.1.0; WP05.3 considers lifecycle improvements informed by consumer experience. These are planning directions, not delivered capabilities or approved implementation plans. Existing historical backlog definitions and evidence below remain unchanged.

| ID | Historical reference | RC2 evidence, disposition and next useful action |
| --- | --- | --- |
| B01 | Mandatory rules before approval | **Partial:** current guidance requires applicable rules and nontrivial plan approval; WP01 exercised related scenarios with a formal review limitation. Historical ID mapping is unconfirmed. |
| B02 | Requirements-plan consistency | **Partial:** WP01 addressed requirement mapping and contradictions; its formal delivery review remained incomplete. Mapping to this ID is unconfirmed. |
| B03 | Parallel execution with worktrees | **Partial:** WP03 demonstrated two isolated workers and integration; broader behavior is unverified. Its authoritative ID definition was not found. |
| B04 | Worker dependencies and integration | **Partial:** WP03 demonstrated combined integration and review; dependency handling beyond that observed scope is not established. Definition unconfirmed. |
| B05 | Exception harmonization | **Partial:** WP01 exercised mandatory-obligation and exception scenarios with synthetic limitations. Mapping unconfirmed; real policy exceptions require actual authority. |
| B06 | Blocked transition resolution | **Partial:** safe manual reconciliation and progress-sensitive recovery are documented; the legacy validator has unsupported recovery transitions. Further validation depends on a concrete need. Definition unconfirmed. |
| B07 | Phase metadata | **Partial/legacy:** WP01.1 observed and corrected a lowercase phase rejection; earlier validation or authoring guidance was suggested. Universal phase metadata is superseded for new tasks; ID definition unconfirmed. |
| B08 | Contextual rule selection | **Partial:** current guidance and WP01 scenarios address contextual selection and independent review; WP04 clarifies use of a shared handoff map without replacing independent selection. The WP01 formal gate remains incomplete; mapping unconfirmed. |
| B09 | Usage per phase/agent | **Partial:** WP04 clarifies optional reporting of exposed native values and supported attribution; native data remains unknown in this session. No collection or phase attribution is claimed. Definition unconfirmed. |
| B10 | Installation and preflight | **Partial:** RC2 consumer installation and task pilot provide limited evidence; native role invocation and model availability were not verified. WP01.1 associated a copy omission with possible preflight improvement; definition unconfirmed. |
| B11 | Local verification and infrastructure | **Partial:** existing tests and isolated pilots provide scoped evidence. Identify a specific missing scenario before adding infrastructure; definition unconfirmed. |
| B12 | Cross-project learning | **Partial:** optional retrospective produces evidence-based proposals; automatic learning or cross-project transfer is not established. Definition unconfirmed. |
| B13 | Devin compatibility | **Pending:** a separately authorized real Devin pilot is needed before claiming support. Definition unconfirmed. |
| B14 | Workspace management | **Partial:** WP02 accepted a documentation contract; WP03 later demonstrated two worktrees. Original definition remains unresolved; do not generalize from one pilot. |
| B15 | Multi-repository support | **Pending:** no delivered capability established and the historical definition remains unconfirmed. The owner-approved WP05.2 direction now identifies a future scope; detailed needs and boundaries remain to be established. |
| B16 | Model routing and escalation | **Partial:** configured roles exist; WP04 research found no comparable quality/cost evidence to justify routing changes. Actual usage may be unknown. Definition unconfirmed. |
| B17 | Retry and execution budgets | **Superseded in part:** RC2 replaces universal fixed counts with bounded, progress-sensitive recovery, subject to stricter rules. WP03's original B17 definition was unavailable. |
| B18 | Automated evals | **Partial:** existing tests and scenario evaluations have scoped evidence; they do not establish universal agent behavior. Extend only for a concrete gap; definition unconfirmed. |
| B19 | Context optimization | **Partial:** RC2 uses compact records and selective reads; WP04 specifies concise handoff pointers and evidence follow-up. Runtime effectiveness remains unverified. Definition unconfirmed. |
| B20 | Delivery management | **Partial:** RC2 documents scope, review and separate publication authority; WP02's authoritative B20 definition was unavailable. Do not infer a broader delivered system. |
| B21 | Approval and review provenance | **Closed within WP01.1 scope:** recorded decisions and review provenance with structural checks and manual assessment. Authentication and proof of judgment remain outside that scope; compact contemporaneous references may still improve handoffs. |
| B22 | Agent lifecycle and concurrency | **Addressed within WP03's observed scope:** the original candidate concerned thread limits and lifecycle; WP01.1 proposed staged provenance handoff. Further gaps need specific evidence, without weakening independence. |
| B23 | Evidence capture lifecycle | **Closed within WP01.1 scope:** canonical snapshots, check capture, freshness and exercised recovery; manual retention and trust limits remain. Durable storage and authenticated execution were not delivered. |

## Evidence and boundaries

[WP01 plan](docs/design/v2/hardening/wp01/plan.md) could not map B01/B02/B05/B08 to authoritative definitions; [WP01 completion](docs/design/v2/hardening/wp01/completion.md) defines B21–B23 as candidates. [WP01.1](docs/design/v2/hardening/wp01.1/completion.md), [WP02](docs/design/v2/hardening/wp02/completion.md) and [WP03](docs/design/v2/hardening/wp03/completion.md) record the scoped dispositions and remaining definition uncertainties. The original WP04 research and plans remain in the separate checkout and are not included in RC2; [the RC2 assessment](docs/design/v2/SIMPLIFICATION-REVIEW.md) preserves their limits and conflicting approval statements.

The [historical RC2 decisions](docs/design/v2/DECISIONS.md) supersede conflicting universal event/phase evidence, fixed budgets, fresh review for every change, mandatory usage and unconditional delivery-gate mechanics. The legacy validator and snapshot helper are retained for existing legacy tasks; optional hooks are narrow and are not security boundaries. Historical criteria and results remain intact; the [RC2 criteria](docs/design/v2/ACCEPTANCE-CRITERIA.md) are historical inputs; assess their remaining applicability against the current implementation and release scope.
