> Historical validation below describes earlier versions; it does not establish validation of the consolidated workflow. See the current task record for new results.

# Validation — v1.0.0

## Public distribution review

Project-specific example files and identifiable project-specific passages were removed or generalized; normative rule and skill instructions were retained. Focused checks passed: 53 engineering manifest entries and 52 hashes match; package YAML parses; 53 local Markdown links resolve; a targeted credential and machine-path pattern scan of 78 versionable files found no matches. These scans do not prove ownership, licensing or absence of sensitive content. Original authorship and permissions for the remaining vendored material are not established in available records. The repository owner subsequently confirmed the rights necessary to publish and license all remaining content under MIT; this confirmation is the basis for distribution. Existing smoke-test and corporate-parity limitations below remain.


## Local RPI smoke test and finalization (2026-12-12)

The separate disposable `normalize-name` project exercised research, plan, approved implementation and review. Research recorded the expected missing-module import failure; the plan used a direct Python function and retained its pre-approval status. The execution record quotes approval, then reports three passing unittest methods on Python 3.13.15. A fresh independent-context review independently reran the three tests and signature/metadata checks and returned APPROVE with no confirmed findings. The review inspected the complete implementation and hashes; it could not independently inspect the original approval message or a historical Git diff. Context separation does not itself guarantee independent judgment. The execution artifact's pending-review status predates the later review.

A fresh project session listed the plan skill; research was applied in the earlier session. This single task is not evidence that all skills or natural-language activation were tested. Discovery was not exercised. No Devin permission behavior, corporate integration or corporate parity was tested. Neither smoke project nor harness had a usable Git revision, limiting historical comparison. No smoke project code or task artifacts are included in this repository.

Current finalization: PyYAML 6.0.3 from an existing local cache was loaded into a temporary `venv` without pip or installation, with Python isolated mode. All four `engineering/*.yaml` files recursively, five installed skill front matters and 37 rule/knowledge front matters parsed as mappings; skill names and descriptions were checked. This is syntax and basic shape validation, not full schema validation. The manifest's 55 paths and 54 SHA-256 hashes matched after documentation updates. No dependency was installed.


## Reconstructed reconciliation evidence

The removed local baseline copies were compared before cleanup: all 55 Engineering Rules files and 21 RPI package files had active counterparts. The reconstructed differences were AGT-001 disposable-validation authority and the implementation handoff guidance, together with their changelog, validation and manifest records. Generic navigation and manual phase boundaries were retained; no TaC component was found and its historical final state remains uncertain. Original corporate diffs and the final corporate snapshot were unavailable; exact parity and actual permission behavior are not established. The source reconciliation inputs and copies were removed after the comparison; the smoke-test evidence and limitations remain above and in the Engineering Rules validation report.

Release preparation used Engineering Rules 0.1.0 candidate with unreleased reconciliation; selected ENG-001 through ENG-006 and AGT-001 through AGT-005 from the index, with no Python API profile for this documentation task. No skill or rule behavior was changed during release preparation.

## Unreleased reconciliation checks (2026-12-12)

Static checks found five skills with matching directory/name and a description, local skill resource links resolving, balanced Markdown fences, and 11 resolvable relative Markdown links. Full YAML parsing, host discovery, independent review and live behavioral evaluation were not performed. The authority/handoff wording was compared statically with the supplied scenarios and AGT-001. The original report below describes earlier authoring checks, not checks rerun during reconciliation.

## Executed checks

- PASS: exactly five skill directories, matching YAML `name` and directory names; required metadata parsed with PyYAML; naming and description length checked.
- PASS: main SKILL.md files below 500 lines; all skill-local Markdown resource links resolve; every asset and reference is directly linked.
- PASS: existing Engineering Rules Package v0.1.0 profile mandatory/phase paths checked; Discovery is documented as a conditional entry without a native phase rule; review vocabulary compared with AGT-005.
- PASS: 19 manual evaluation scenarios present. This is a presence check, not a behavioral result.
- PASS: ZIP archive integrity and byte-for-byte comparison with packaged source files (performed after report generation).

| Skill | Frontmatter characters | Whitespace-separated words | SKILL.md lines | Local resource links |
| --- | ---: | ---: | ---: | ---: |
| discovery | 228 | 29 | 27 | 2 |
| implement | 222 | 30 | 26 | 2 |
| plan | 225 | 30 | 26 | 3 |
| research | 231 | 28 | 25 | 2 |
| review | 224 | 28 | 26 | 2 |

Frontmatter was deliberately kept short (name and description only). The <100-token target is approximate: no model-specific tokenizer was available, so no exact token count is claimed.

## Not executed / limitations

- Official skills-ref CLI validation (local structural checks used instead).
- Live activation and behavioral evaluations in Codex/Devin, independent model review, corporate project integration, or runtime verification of application code.
- All external links were not individually checked. Agent Skills specification, OpenAI guidance and HumanLayer workflow guidance were consulted.
- No runtime scripts are shipped; no application code, dependencies, host config or prior package files were modified.
- The package is a pilot candidate, not a guarantee of enforcement or independent review.
