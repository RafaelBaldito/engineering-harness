# Engineering Harness v2.0.0-rc.2 candidate baseline

Status: candidate prepared for evaluation, not a release or a claim that all acceptance criteria are met. This record describes the consolidated implementation and existing evidence; it introduces no workflow controls or publication authorization.

## Source and implementation

The candidate is the `consolidation/v2-rc2` worktree based on commit `bdea54bf4d86ef3350c14497c18afe0c6adc51f6`, plus its uncommitted consolidation changes and the three new documents identified below. The commit alone does not identify the candidate's current contents. The [approved consolidation plan and execution record](docs/design/v2/SIMPLIFICATION-PLAN.md) describes the actual changes and prior review; the [simplification review](docs/design/v2/SIMPLIFICATION-REVIEW.md) provides the historical assessment.

The implemented workflow supports lightweight work with verification and labeled self-review, and nontrivial work with actual plan approval and independent review. Native coordination is optional. The validator and snapshot helper are retained for existing legacy tasks, not as gates for new tasks; optional hooks retain their documented limitations. Engineering Rules remain `0.1.0` candidate with unreleased reconciliation. The obsolete orchestration state example was removed as part of the approved consolidation. The seven pillars and existing roadmap remain described in [architecture](docs/design/v2/ARCHITECTURE.md).

The original checkout's pending WP04 edits and artifacts remain separate and are not part of this candidate. Its conflicting plan approval statements remain unresolved; do not infer approval or completion. The approved consolidation plan is not an approval of WP04.

## Consumer pilot and existing evidence

- The Task Manager priorities pilot's `TASK-PRIORITIES.md` in the separate consumer sandbox records an approved plan, 11 passing unittest cases, a CLI smoke check and independent review approval with an independent rerun of the 11 tests. It records an initial Windows fixture cleanup failure that was corrected. This is task-scoped evidence, not a general workflow guarantee.
- The sandbox's `SANDBOX-INSTALLATION.md` reports 83 installed files matching the consolidation source, manifest and static checks, and discovery of seven skill names. Native role discovery, invocation and model availability were not verified; hooks were not installed. Installation itself did not run a workflow task. These sandbox records and the Task Manager application are outside this candidate.
- The consolidation [execution record](docs/design/v2/SIMPLIFICATION-PLAN.md) reports 36 legacy-control tests, static checks, limited synthetic and live-agent fixture trials, and an independent final review of the inspected consolidation scope with an APPROVE verdict. The live trials used synthetic premises and an informed agent; they do not prove enforcement or portability. YAML parsing was not run and manifest verification required LF normalization of checkout-converted bytes. Consult the record for its exact results and limitations.
- The earlier `normalize-name` smoke test and its limits are recorded in [.agents/VALIDATION.md](.agents/VALIDATION.md). Corporate parity, host permission behavior, broad skill activation and Devin compatibility remain unverified. The historical [release readiness assessment](docs/design/v2/handoff/release-readiness-assessment.md) retains its own incomplete verdict and criterion-specific gaps; later evidence does not automatically close them.

## Exact proposed publication scope

The candidate tree consists of all files tracked at `bdea54b`, with the current tracked Git diff applied, including deletion of `.agents/skills/rpi-orchestrate/assets/state.example.json`, plus these untracked files:

1. `CANDIDATE-BASELINE.md` (this record).
2. `docs/design/v2/SIMPLIFICATION-PLAN.md`.
3. `docs/design/v2/SIMPLIFICATION-REVIEW.md`.

This retains the supported harness distribution: all seven skills and their retained assets and references, guidance and evaluations; four native role definitions and optional hooks; the complete `engineering/` package; all three scripts and harness tests; root documentation, license and repository configuration; and the V2 design, roadmap, work-package history and historical evidence. The existing root `AGENTS.md` is repository-specific and needs adaptation by consumers. Ignored `.rpi/` data, temporary fixtures, consumer sandbox contents and the original checkout's uncommitted WP04 work are excluded. Actual publication destination and any needed public-content review remain future decisions. This scope is a proposal and does not authorize a commit, tag, push or release.

## Preparation record

The user requested the branch, correction of this baseline using existing implementation and pilot evidence, preservation of distribution and history, and `git diff --check`; behavioral validation, new controls, commit, tag and push were explicitly excluded. This is a localized, reversible documentation update; the request authorizes it without a separate plan. Engineering Rules `0.1.0` candidate with unreleased reconciliation: ENG-001 through ENG-006 and AGT-001 through AGT-005 selected from the manifest, precedence and index; no Python API profile or conditional runtime rule applies to this documentation change. Evidence: the actual worktree and tracked diff, the consolidation execution record, and the separate consumer installation and pilot records. Self-review applies to this preparation; it does not extend the earlier independent review to this new record. No behavioral validation was repeated.
