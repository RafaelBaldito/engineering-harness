# Engineering skills and manual setup

The primary session agent invokes `rpi-orchestrate` for engineering work, subject to host capabilities. It coordinates applicable discovery, research, plan, implement and review skills; skip unneeded phases. Native delegation is subject to host permissions and project instructions retain authority boundaries.

## Manual installation

Obtain a trusted source and record its revision. Inspect existing project instructions and destinations before copying; preserve local changes and resolve collisions. Copy `rpi-orchestrate`, the five workflow skills and their referenced files to the host discovery location. For Codex, manually copy the four `.codex/agents/rpi-{researcher,planner,implementer,reviewer}.toml` files into the consumer's `.codex/agents/`; retain or adapt existing roles without overwriting unknown files. The researcher uses discovery or research, the planner uses plan, the implementer uses implement, and the reviewer uses review. Install those skills at `.agents/skills/` or adapt the agent references to their actual paths. Check model availability and adapt settings only when needed.

Merge `.agents/AGENTS.merge.md` into the project instruction file, preserving existing instructions and project commands. Configure the trusted engineering rules package path and version there; use a vendored copy, accessible shared package or submodule as appropriate, and resolve multiple references under the host instruction hierarchy rather than assuming equal versions are identical. Check that the chosen host discovers the skills and native roles and can read the rules; discovery and activation vary by host. Codex CLI 0.179.0 discovered standalone project agent files without per-role registration in this repository; verify the target host rather than adding redundant entries. For nontrivial work follow the orchestrator's task-scoped record location; resume only a record for the same task.

For updates, compare the recorded source revision with the desired revision and manually merge selected changes, preserving project customizations. Do not overwrite unknown files.

Legacy validator and snapshot helpers remain for existing tasks; they are not gates for new work. Optional hooks require host trust and task opt-in, cover only documented events and are not security boundaries. The optional retrospective only recommends changes.
