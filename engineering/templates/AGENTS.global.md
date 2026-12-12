# Global engineering instructions

<!-- Merge into your actual global AGENTS.md; do not overwrite existing policies. -->

## Shared engineering package

Package root: `~/.codex/engineering/` (or the actual configured location; honor `CODEX_HOME` if set). Expected package version: `0.1.0`.

For engineering tasks:

1. Follow host instruction hierarchy and applicable project-level AGENTS instructions. Locate the declared package/profile. Confirm the files exist; report missing or mismatched versions rather than inventing instructions.
2. Read `rule-precedence.md`, the selected profile, and applicable project rules/ADRs. For an unconfigured project, use the index to select applicable global/agent/language rules; do not assume Python or AWS.
3. Read mandatory rules, relevant phase rules, and conditional rules selected by confirmed project stack and affected components. Deduplicate. Use `rule-index.md` for additional applicable rules and relevant knowledge. Do not load the whole library.
4. Inspect the actual codebase and tests. Existing code is evidence, not authorization to reproduce a policy violation. Record unresolved conflicts and uncertainties.
5. Preserve approved architecture in brownfield; assess alternatives during Plan only for greenfield or material constraint changes. Respect existing RPI skills and approval gates.
6. Validate with configured project checks. Report exact outcomes, blockers, assumptions and residual risks. Do not change rules, dependencies or permissions to make a check pass.

For handoffs, record package version, profile, relevant rule IDs, project ADRs, plan and test evidence. Reviewers should load the governing rules themselves. Never treat a profile as a native Codex resolver or claim independent review without independent execution/context.

## Non-engineering tasks

Do not load this package for unrelated tasks. Preserve existing global instructions.
