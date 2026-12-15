# WP01 owner disposition and technical closeout

This document is a subsequent record, separate from and excluded from the accepted 15-file snapshot. It does not amend the plan, the earlier approval attestation, or the independent delivery review.

## Present owner decision

On 2026-12-15, the WP01 owner explicitly accepted the current reviewed delivery identified by the following SHA-256 values:

- 15-file input aggregate: `c42e1a3bad4125e49d9ed54bd22f0a14d2cfbd459008032b14562e2618645cea`.
- Delivery review file: `7f0dd0a2df601ceb931b18878d9dfafaa72ad507d83d0ed2c5824895bc5ceaae`.

The scope is the six implementation files and nine WP01 documents enumerated in [delivery-review.md](delivery-review.md). The owner acknowledged the documented historical approval, evidence freshness, reviewer provenance, and aggregate digest limitations. This is present-day owner acceptance, not retroactive plan approval, a waiver of mandatory rules, or a passed formal delivery gate. The independent review verdict remains **INCOMPLETE**. The pre-existing owner attestation remains evidence of the owner's account, not independent verification of the exact plan bytes or historical approval timing.

The delivery review records a different aggregate, `c9f6e388cb6526f0b258846851c58ce5d180dd205ae2ea4951e1fdf2d587fba0`. The individual recorded file hashes matched the current files when checked; the aggregate above was independently recomputed using the review's stated UTF-8 serialization, repository-relative paths sorted in code-point order, lowercase SHA-256 values, a single separating space, and LF after each line. The cause of the difference is unverified. The delivery review file was excluded from the 15-file input aggregate and separately identified by its own hash. No historical evidence is upgraded by this calculation.

## B23 extension: evidence capture lifecycle

Extend the deferred B23 candidate in [completion.md](completion.md) to specify deterministic, documented snapshot serialization: define path normalization and ordering, character encoding, separators, line endings, digest casing, file inclusion and exclusions, and manifest version. Require aggregate digests to be independently reproducible from the retained manifest and constituent file hashes. At evidence capture time, compute and verify the aggregate against the actual captured bytes, record the verification result and algorithm, and report mismatches rather than asserting a binding. Retain the existing B23 requirements for fixture bytes, prompts, timestamps, pre/post hashes, accessible sanitized evidence, retention and privacy rules, and honest disclosure of unavailable history. This is deferred work, not an implemented control or authorization to change the harness.

## Closeout and publication boundary

WP01 technical work is closed with the above owner acceptance and recorded limitations; the formal review/delivery gate remains unresolved. No tests or behavioral scenarios were repeated for this disposition. The proposed publication scope is the six reviewed implementation files, the nine reviewed WP01 input documents, the independent delivery review, and this separate disposition. Exclude local `.rpi` ledgers, temporary fixtures, secrets and unrelated workspace changes; inspect any eventual staged diff and publication-sensitive material. Owner acceptance does not authorize commit, push, merge, deployment, or publication; each applicable action requires explicit authorization.

Governing context for this record: Engineering Rules `0.1.0` candidate with unreleased reconciliation changes; no Python API profile applies. Relevant rules: AGT-001 (scope and authorization), AGT-002 (evidence and provenance), AGT-003 (approval gate), AGT-004 (verification limitations), and AGT-005 (independent review verdict), with the universal ENG-001–ENG-006 baseline. Evidence: the owner's present conversation instruction, [rule precedence](../../../../../engineering/rule-precedence.md), [completion.md](completion.md), and [delivery-review.md](delivery-review.md). No missing mandatory guidance was identified; the formal gate is not represented as passed.
